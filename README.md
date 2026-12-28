# Kwintet Games website

The website of Kwintet Games at <https://gaffurrr.github.io/>, served by GitHub Pages from the root of `main`.

The pages are plain HTML and CSS. A small Python script fills shared layouts with texts and writes the finished pages into this folder, so GitHub Pages only serves files. No JavaScript, cookies, tracking or requests to other sites.

- [Design system](docs/DESIGN.md)
- [Add a game or another product](docs/ADDING_A_GAME.md)
- [Maintain texts, pictures, policies and ads](docs/MAINTENANCE.md)

## Addresses

| Page | English | Türkçe |
|---|---|---|
| Home and game catalogue | `/` | `/tr/` |
| About the studio | `/about/` | `/tr/about/` |
| Support for all games | `/support/` | `/tr/support/` |
| Game | `/<game>/` | `/tr/<game>/` |
| Privacy policy | `/<game>/privacy/` | `/tr/<game>/privacy/` |
| Support | `/<game>/support/` | `/tr/<game>/support/` |
| Authorised ad sellers | `/app-ads.txt` | |

Games: `hinge-courier`, `valve-budget`. These addresses are used in Google Play and inside the games. **Never rename or remove a published one.**

## Structure

| Path | Content | Edit? |
|---|---|---|
| `site/games.json` | Product registry: name, kind, status, store links, platforms, genre, colours, short texts, picture descriptions. Its order is the order on the home page | yes |
| `site/strings.json` | Interface texts and the shared part of the support pages | yes |
| `site/content/<game>/` | `about`, `privacy` and `support` in each language | yes |
| `site/content/_studio/` | The principles on the About page | yes |
| `site/content/_template/` | Starting texts for a new game | yes |
| `site/templates/` | Page layouts | yes |
| `site/style.css` | Style sheet. `build.py` puts it into every page | yes |
| `site/images.py` | Makes the web versions of pictures | yes |
| `build.py` | Writes and checks the pages | yes |
| `assets/` | Font, logo and pictures | yes |
| `app-ads.txt`, `.nojekyll` | Served as they are | with care |
| `index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `about/`, `support/`, `tr/`, `<game>/` | **Written by `build.py`** | no |

This repository is public and GitHub Pages serves every committed file, the sources included. Do not commit confidential information, unannounced games or private test links. `internal/` is ignored by Git and stays on your computer.

## Work locally

Needs Python 3.9 or newer, without extra packages (`site/images.py` also needs Pillow).

```
python build.py
python build.py --check
python -m http.server
```

1. `build.py` writes all pages. It writes nothing if it finds a mistake.
2. `--check` changes nothing. It fails if a page is outdated, a link or picture is missing, a `TODO` is left, or a store link does not fit the status. File names must match exactly, because GitHub Pages distinguishes upper and lower case and Windows does not.
3. Then open <http://localhost:8000/>. Opening the files directly does not work, because links start at the root of the site.

## Deploy

1. Run `python build.py`, then `python build.py --check`.
2. Look at the changed pages in both languages, on a wide and a narrow window.
3. Commit the sources **and** the generated pages, and push to `main`.
4. In GitHub, *Actions → pages build and deployment* must finish. It usually takes a few minutes.
5. Open the changed addresses and `/app-ads.txt` on the live site. Only then enter new addresses elsewhere.

To undo a deployment, revert the commit and push.

### If the live site looks wrong

GitHub Pages tells browsers to keep every file for ten minutes. In December 2026 this broke a release: browsers combined the new pages with the previous `style.css`, which had the same address. Since then every page contains its own styles, so a page is either completely old or completely new.

| You see | Reason and remedy |
|---|---|
| The previous version | The browser or GitHub still has a copy. Wait ten minutes, then reload with Ctrl+F5 |
| A replaced picture still shows the old one | Same reason. If it matters, give the new picture a new file name |
| A new page is missing | The deployment has not finished or has failed: *Actions → pages build and deployment* |
| A picture is missing | It was not committed. Run `git status` |

Do not add `?v=2` to an address: the GitHub servers ignore it. Do not move the styles back into a separate file with a fixed name.

## Google Play Console

| Field | Value |
|---|---|
| Store settings → Store listing contact details → Website | `https://gaffurrr.github.io/` |
| Hinge Courier → App content → Privacy policy | `https://gaffurrr.github.io/hinge-courier/privacy/` |
| Valve Budget → App content → Privacy policy | `https://gaffurrr.github.io/valve-budget/privacy/` |

Contact e-mail: `kwintetgames@gmail.com`. The policy must also be linked inside the game.

## app-ads.txt

`app-ads.txt` authorises Google to sell the ad space of all Kwintet Games apps. It is one line with the AdMob publisher ID. One publisher account needs one file at the root of the site; games do not get their own.

After it is deployed:

1. Compare `https://gaffurrr.github.io/app-ads.txt` with the line AdMob shows under *Apps → View all apps → app-ads.txt*. They must be identical.
2. In Play Console, set *Grow users → Store presence → Store settings → Store listing contact details → Website* to `https://gaffurrr.github.io/`. AdMob finds the file through this field.
3. Once the Play listing is live, link it to the app in AdMob.
4. Wait at least 24 hours (a new website can take up to 7 days), then check the app-ads.txt status in AdMob. A reachable file does not by itself mean it is verified.

Add a line only when an ad network gives you its exact record. Never remove the Google line while a game uses AdMob.
