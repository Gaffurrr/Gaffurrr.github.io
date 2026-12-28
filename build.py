"""Builds the Kwintet Games website into this folder.

python build.py           write all pages, sitemap.xml, robots.txt and 404.html
python build.py --check   change nothing; fail if a page is outdated, incomplete or has a broken link

Sources are in site/. app-ads.txt is maintained by hand and never written here.
"""
import html
import json
import re
import sys
from pathlib import Path
from string import Template
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
ORIGIN = "https://gaffurrr.github.io"
MAIL = '<a href="mailto:kwintetgames@gmail.com">kwintetgames@gmail.com</a>'
LANGS = {"en": "", "tr": "/tr"}
SHOTS = 5
STORE = "https://play.google.com/store/apps/details?id="

esc = html.escape
games = json.loads((SITE / "games.json").read_text(encoding="utf-8"))
strings = json.loads((SITE / "strings.json").read_text(encoding="utf-8"))


def template(name, /, **values):
    return Template((SITE / "templates" / f"{name}.html").read_text(encoding="utf-8")).substitute(values)


def content(game, page, lang):
    return (SITE / "content" / game["slug"] / f"{page}.{lang}.html").read_text(encoding="utf-8").rstrip()


def text(lang, /, **values):
    """UI strings of a language as escaped template values, with {game} and similar filled in."""
    return {k: esc(v.format(mail="{mail}", **values)).replace("{mail}", MAIL)
            for k, v in strings[lang].items() if isinstance(v, str)}


def page(lang, path, title, description, body, image="/assets/kwintet-games-logo.png", game=None, current=""):
    t = text(lang, game=game["name"] if game else "", short="")
    base = LANGS[lang]
    other = next(code for code in LANGS if code != lang)
    subnav = ""
    if game:
        items = [("", t["overview"]), ("support/", t["support"]), ("privacy/", t["privacy"])]
        links = "".join(
            f'<a href="{base}/{game["slug"]}/{sub}"{" aria-current=page" if sub == current else ""}>{label}</a>'
            for sub, label in items)
        subnav = (f'<nav class="subnav" aria-label="{t["gameNav"]}" style="--game:{game["color"]}">'
                  f'<div class="wrap">{links}</div></nav>')
    return template(
        "base", **t, lang=lang, base=base, title=esc(title), description=esc(description),
        url=f"{ORIGIN}{base}{path}", urlEn=ORIGIN + path, urlTr=f"{ORIGIN}/tr{path}", image=ORIGIN + image,
        otherLang=other, otherName=strings[other]["languageName"], otherHref=LANGS[other] + path,
        subnav=subnav, body=body)


def status(game, lang):
    return [esc(x) for x in strings[lang]["statuses"][game["status"]]]


def store_button(game, lang):
    if game["status"] != "available":
        return ""
    return f'<a class="button" href="{esc(game["storeUrl"])}">{esc(strings[lang]["googlePlay"])}</a>'


def home(lang):
    t, base = text(lang, game="", short=""), LANGS[lang]
    cards = "\n".join(template(
        "card", **text(lang, game=game["name"], short=""), base=base, slug=game["slug"], name=esc(game["name"]),
        status=status(game, lang)[0], short=esc(game[lang]["short"]), featureAlt=esc(game[lang]["featureAlt"]),
        store=store_button(game, lang)) for game in games)
    panels = "\n".join(
        f'<a href="{base}/{g["slug"]}/"><img src="/assets/{g["slug"]}/hero.webp" alt="{esc(g["name"])}"></a>'
        for g in games[:2])
    help_links = "\n".join(
        f'<li><a href="{base}/{g["slug"]}/support/">{esc(strings[lang]["supportFor"].format(game=g["name"]))}</a>'
        f'<a href="{base}/{g["slug"]}/privacy/">{esc(strings[lang]["privacyFor"].format(game=g["name"]))}</a></li>'
        for g in games)
    body = template("home", **t, mail=MAIL, cards=cards, panels=panels, helpLinks=help_links)
    return page(lang, "/", strings[lang]["homeTitle"], strings[lang]["homeDescription"], body)


def overview(game, lang):
    s, own = strings[lang], game[lang]
    shots = "\n".join(
        f'<li><img src="/assets/{game["slug"]}/{lang}-{i}.webp" alt="{esc(alt)}" width="540" height="960"'
        f'{"" if i < 4 else " loading=lazy"}></li>' for i, alt in enumerate(own["shots"], 1))
    label, note = status(game, lang)
    body = template(
        "game", **text(lang, game=game["name"], short=""), base=LANGS[lang], slug=game["slug"], color=game["color"],
        name=esc(game["name"]), status=label, statusNote=note, short=esc(own["short"]),
        featureAlt=esc(own["featureAlt"]), store=store_button(game, lang), shots=shots,
        about=content(game, "about", lang), languages=", ".join(s["languageNames"][x] for x in game["languages"]))
    short = own["short"].rstrip(".")
    return page(lang, f'/{game["slug"]}/', s["gameTitle"].format(game=game["name"], short=short), short + ".",
                body, f'/assets/{game["slug"]}/feature.jpg', game)


def privacy(game, lang):
    s, article, toc = strings[lang], content(game, "privacy", lang), []

    def anchor(match):
        toc.append(f'<li><a href="#section-{len(toc) + 1}">{match[1]}</a></li>')
        return f'<h2 id="section-{len(toc)}">{match[1]}</h2>'

    article = re.sub(r"<h2>(.*?)</h2>", anchor, article)
    head, dates, rest = article.partition("</time></p>\n")  # title and dates stand above the contents list
    body = template("privacy", contents=esc(s["contents"]), toc="\n".join(toc), head=head + dates.rstrip(), article=rest.strip())
    return page(lang, f'/{game["slug"]}/privacy/', s["privacyTitle"].format(game=game["name"]) + " | Kwintet Games",
                s["privacyDescription"].format(game=game["name"]), body,
                f'/assets/{game["slug"]}/feature.jpg', game, "privacy/")


def support(game, lang):
    s = strings[lang]
    body = template("support", **text(lang, game=game["name"], short=""),
                    items="\n".join(f"<li>{esc(x)}</li>" for x in s["reportList"]),
                    article=content(game, "support", lang))
    return page(lang, f'/{game["slug"]}/support/', s["supportPageTitle"].format(game=game["name"]) + " | Kwintet Games",
                s["supportDescription"].format(game=game["name"]), body,
                f'/assets/{game["slug"]}/feature.jpg', game, "support/")


def build():
    paths = ["/"] + [f'/{g["slug"]}/{sub}' for g in games for sub in ("", "privacy/", "support/")]
    out = {}
    for lang, base in LANGS.items():
        out[f"{base}/index.html"] = home(lang)
        for game in games:
            folder = f'{base}/{game["slug"]}/'
            out[folder + "index.html"] = overview(game, lang)
            out[folder + "privacy/index.html"] = privacy(game, lang)
            out[folder + "support/index.html"] = support(game, lang)
    out["/404.html"] = template("404")
    out["/robots.txt"] = f"User-agent: *\nAllow: /\nDisallow: /site/\nDisallow: /docs/\nSitemap: {ORIGIN}/sitemap.xml\n"
    urls = "".join(f"  <url><loc>{ORIGIN}{base}{p}</loc></url>\n" for p in paths for base in LANGS.values())
    out["/sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                           f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    return {ROOT / name.lstrip("/"): body for name, body in out.items()}


def problems(out):
    """Mistakes that would reach players: wrong registry entries, leftovers and links to nothing."""
    found = []
    for game in games:
        name, url = game["slug"], game["storeUrl"]
        if (game["status"] == "available") != bool(url):
            found.append(f"{name}: storeUrl belongs to status 'available', and only to it")
        if url and not url.startswith(STORE):
            found.append(f"{name}: storeUrl must be the public listing, {STORE}...")
        for lang in LANGS:
            if len(game[lang]["shots"]) != SHOTS:
                found.append(f"{name}: {lang} needs {SHOTS} screenshot descriptions")
    for file, body in out.items():
        name = file.relative_to(ROOT).as_posix()
        if file.suffix != ".html":
            continue
        if "TODO" in body:
            found.append(f"{name}: contains TODO")
        here = f"{ORIGIN}/{name.removesuffix('index.html')}"
        for link in re.findall(r'(?:href|src|content)="([^"]+)"', body):
            url = urlparse(urljoin(here, link))
            # content="" also holds plain text; only site addresses matter there
            if f"{url.scheme}://{url.netloc}" != ORIGIN or (f'content="{link}"' in body and not link.startswith(ORIGIN)):
                continue
            target = ROOT / url.path.lstrip("/")
            if url.path.endswith("/"):
                target /= "index.html"
            if target not in out and not target.is_file():
                found.append(f"{name}: broken link {link}")
            if url.fragment and f'id="{url.fragment}"' not in out.get(target, ""):
                found.append(f"{name}: missing anchor {link}")
    return found


def main():
    out = build()
    errors = problems(out)
    if "--check" in sys.argv:
        errors += [f"{f.relative_to(ROOT).as_posix()}: outdated, run python build.py" for f, body in out.items()
                   if not f.is_file() or f.read_text(encoding="utf-8") != body]
    elif not errors:
        for file, body in out.items():
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(body, encoding="utf-8", newline="\n")
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(out)} files {'checked' if '--check' in sys.argv else 'written'}")


if __name__ == "__main__":
    main()
