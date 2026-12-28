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
# Public store pages only: a private test link does not match and stops the build.
STORES = {"https://play.google.com/store/apps/details?id=": "Google Play"}

esc = html.escape
games = json.loads((SITE / "games.json").read_text(encoding="utf-8"))
strings = json.loads((SITE / "strings.json").read_text(encoding="utf-8"))


def css():
    """The style sheet goes into every page, so a cached old one can never meet a new page."""
    source = (SITE / "style.css").read_text(encoding="utf-8")
    return re.sub(r"\s+", " ", re.sub(r"/\*.*?\*/", "", source, flags=re.S)).strip()


def template(name, /, **values):
    return Template((SITE / "templates" / f"{name}.html").read_text(encoding="utf-8")).substitute(values)


def content(slug, page, lang):
    return (SITE / "content" / slug / f"{page}.{lang}.html").read_text(encoding="utf-8").rstrip()


def text(lang, /, **values):
    """UI strings of a language as escaped template values, with {game} filled in."""
    values = {"game": "", "short": "", "store": "", **values}
    return {k: esc(v.format(mail="{mail}", **values)).replace("{mail}", MAIL)
            for k, v in strings[lang].items() if isinstance(v, str)}


def kinds():
    """Product groups that have something to show, in the order of strings.json."""
    return [kind for kind in strings["en"]["kinds"] if any(g["kind"] == kind for g in games)]


def navigation(lang, path):
    base, s = LANGS[lang], strings[lang]
    section = next((g["kind"] for g in games if path.startswith(f'/{g["slug"]}/')), None)
    items = [("/", s["homeNav"], path == "/" and "page")]
    items += [(f"/#{kind}", s["kinds"][kind], section == kind and "true") for kind in kinds()]
    items += [(f"/{key}/", s[key], path == f"/{key}/" and "page") for key in ("about", "support")]
    return "\n".join(f'<a href="{base}{href}"{f" aria-current={current}" if current else ""}>{esc(label)}</a>'
                     for href, label, current in items)


def page(lang, path, title, description, body, image="/assets/kwintet-games-logo.png", game=None):
    t, base = text(lang), LANGS[lang]
    other = next(code for code in LANGS if code != lang)
    gamebar = theme = ""
    if game:
        theme = f' style="--game:{game["color"]};--accent:{game["accent"]}"'
        tabs = "\n".join(
            f'<a href="{base}/{game["slug"]}/{sub}"{" aria-current=page" if path.endswith(game["slug"] + "/" + sub) else ""}>{label}</a>'
            for sub, label in (("", t["overview"]), ("support/", t["support"]), ("privacy/", t["privacy"])))
        gamebar = template("gamebar", slug=game["slug"], name=esc(game["name"]), tabs=tabs, gameNav=t["gameNav"])
    game_links = "\n".join(f'<li><a href="{base}/{g["slug"]}/">{esc(g["name"])}</a></li>' for g in games[:8])
    return template(
        "base", **t, lang=lang, base=base, title=esc(title), description=esc(description), css=css(), theme=theme,
        url=f"{ORIGIN}{base}{path}", urlEn=ORIGIN + path, urlTr=f"{ORIGIN}/tr{path}", image=ORIGIN + image,
        otherLang=other, otherName=strings[other]["languageName"], otherHref=LANGS[other] + path, mail=MAIL,
        nav=navigation(lang, path), gamebar=gamebar, body=body, gameLinks=game_links,
        gamesTitle=esc(strings[lang]["kinds"]["games"]))


def facts(game, lang):
    """What cards and game pages say about a game."""
    stores = "".join(
        f'<a class="button" href="{esc(url)}">{esc(strings[lang]["store"].format(store=store_name(url)))}</a>'
        for url in game["stores"])
    return dict(
        base=LANGS[lang], slug=game["slug"], name=esc(game["name"]), short=esc(game[lang]["short"]),
        featureAlt=esc(game[lang]["featureAlt"]), genreName=esc(game[lang]["genre"]),
        platforms=esc(", ".join(game["platforms"])), statusKey=game["status"],
        status=esc(strings[lang]["statuses"][game["status"]]), stores=stores)


def store_name(url):
    return next((name for prefix, name in STORES.items() if url.startswith(prefix)), None)


def home(lang):
    s, base = strings[lang], LANGS[lang]
    panels = "\n".join(
        f'<a href="{base}/{g["slug"]}/"><img src="/assets/{g["slug"]}/panel.webp" alt="{esc(g["name"])}" width="1080" height="386"></a>'
        for g in games[:2])
    catalogue = "\n".join(template(
        "catalogue", id=kind, title=esc(s["kinds"][kind]),
        cards="\n".join(template("card", **text(lang, game=g["name"]), **facts(g, lang))
                        for g in games if g["kind"] == kind)) for kind in kinds())
    body = template("home", **text(lang), base=base, panels=panels, catalogue=catalogue, first=kinds()[0])
    return page(lang, "/", s["homeTitle"], s["homeDescription"], body)


def about(lang):
    s = strings[lang]
    body = template("about", **text(lang), base=LANGS[lang], principles=sections(content("_studio", "about", lang)))
    return page(lang, "/about/", s["aboutTitle"], s["aboutDescription"], body)


def support_home(lang):
    s = strings[lang]
    rows = "\n".join(template("support-row", **text(lang, game=g["name"]), **facts(g, lang)) for g in games)
    body = template("support-home", **text(lang), rows=rows, mail=MAIL, report=report(lang))
    return page(lang, "/support/", s["supportHome"] + " | Kwintet Games", s["supportHomeDescription"], body)


def report(lang):
    items = "\n".join(f"<li>{esc(x)}</li>" for x in strings[lang]["reportList"])
    return template("report", **text(lang), items=items)


def sections(article):
    """Wraps every heading and what follows it, so that they can stand in columns."""
    return "\n".join(f"<section>\n<h2>{part.strip()}\n</section>" for part in article.split("<h2>")[1:])


def overview(game, lang):
    s, own = strings[lang], game[lang]
    shots = "\n".join(
        f'<li><img src="/assets/{game["slug"]}/{lang}-{i}.webp" alt="{esc(alt)}" width="540" height="960" loading="lazy"></li>'
        for i, alt in enumerate(own["shots"], 1))
    article, closing, last = content(game["slug"], "about", lang).partition('<p class="closing">')
    lead = article.split("<h2>")[0].strip()
    body = template("game", **text(lang, game=game["name"]), **facts(game, lang), shots=shots, lead=lead,
                    features=sections(article), closing=closing + last,
                    languages=esc(", ".join(s["languageNames"][x] for x in game["languages"])))
    short = own["short"].rstrip(".")
    return page(lang, f'/{game["slug"]}/', s["gameTitle"].format(game=game["name"], short=short), short + ".",
                body, f'/assets/{game["slug"]}/feature.jpg', game)


def privacy(game, lang):
    s, article, toc = strings[lang], content(game["slug"], "privacy", lang), []

    def anchor(match):
        toc.append(f'<li><a href="#section-{len(toc) + 1}">{match[1]}</a></li>')
        return f'<h2 id="section-{len(toc)}">{match[1]}</h2>'

    article = re.sub(r"<h2>(.*?)</h2>", anchor, article)
    head, dates, rest = article.partition("</time></p>\n")  # title and dates stand above the contents list
    body = template("privacy", contents=esc(s["contents"]), toc="\n".join(toc), head=head + dates.rstrip(),
                    article=rest.strip())
    return page(lang, f'/{game["slug"]}/privacy/', s["privacyTitle"].format(game=game["name"]) + " | Kwintet Games",
                s["privacyDescription"].format(game=game["name"]), body, f'/assets/{game["slug"]}/feature.jpg', game)


def support(game, lang):
    s = strings[lang]
    body = template("support", **text(lang, game=game["name"]), report=report(lang),
                    article=content(game["slug"], "support", lang), base=LANGS[lang], slug=game["slug"])
    return page(lang, f'/{game["slug"]}/support/', s["supportPageTitle"].format(game=game["name"]) + " | Kwintet Games",
                s["supportDescription"].format(game=game["name"]), body, f'/assets/{game["slug"]}/feature.jpg', game)


def build():
    out = {}
    for lang, base in LANGS.items():
        out[f"{base}/index.html"] = home(lang)
        out[f"{base}/about/index.html"] = about(lang)
        out[f"{base}/support/index.html"] = support_home(lang)
        for game in games:
            folder = f'{base}/{game["slug"]}/'
            out[folder + "index.html"] = overview(game, lang)
            out[folder + "privacy/index.html"] = privacy(game, lang)
            out[folder + "support/index.html"] = support(game, lang)
    urls = "".join(f"  <url><loc>{ORIGIN}{name.removesuffix('index.html')}</loc></url>\n" for name in out)
    out["/404.html"] = template("404", css=css())
    out["/robots.txt"] = f"User-agent: *\nAllow: /\nDisallow: /site/\nDisallow: /docs/\nSitemap: {ORIGIN}/sitemap.xml\n"
    out["/sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                           f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    return {ROOT / name.lstrip("/"): body for name, body in out.items()}


def problems(out):
    """Mistakes that would reach players: wrong registry entries, leftovers and links to nothing."""
    found = []
    for game in games:
        name = game["slug"]
        if (game["status"] == "available") != bool(game["stores"]):
            found.append(f"{name}: stores belong to status 'available', and only to it")
        found += [f"{name}: {url} is not a public store page listed in STORES" for url in game["stores"] if not store_name(url)]
        if game["kind"] not in strings["en"]["kinds"]:
            found.append(f"{name}: unknown kind {game['kind']}")
        for lang in LANGS:
            if len(game[lang]["shots"]) != SHOTS:
                found.append(f"{name}: {lang} needs {SHOTS} screenshot descriptions")
    # Exact names: Windows ignores upper and lower case, GitHub Pages does not.
    files = {"/" + f.relative_to(ROOT).as_posix() for f in (ROOT / "assets").rglob("*")}
    for file, body in out.items():
        name = file.relative_to(ROOT).as_posix()
        if file.suffix != ".html":
            continue
        if "TODO" in body:
            found.append(f"{name}: contains TODO")
        found += [f"{name}: missing file {path}" for path in sorted(set(re.findall(r"/assets/[\w./-]+", body)) - files)]
        here = f"{ORIGIN}/{name.removesuffix('index.html')}"
        for link in re.findall(r'href="([^"]+)"', body):
            url = urlparse(urljoin(here, link))
            if f"{url.scheme}://{url.netloc}" != ORIGIN or url.path.startswith("/assets/"):
                continue
            target = ROOT / url.path.lstrip("/")
            if url.path.endswith("/"):
                target /= "index.html"
            if target not in out:
                found.append(f"{name}: broken link {link}")
            elif url.fragment and f'id="{url.fragment}"' not in out[target]:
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
