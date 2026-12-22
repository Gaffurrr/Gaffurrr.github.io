# Kwintet Games publisher pages

Temporary publisher website, served by GitHub Pages from the root of `main`. Plain HTML and CSS, no build step.

| Page | English | Türkçe |
|---|---|---|
| Home | `/` | `/tr/` |
| Valve Budget privacy policy | `/valve-budget/privacy/` | `/tr/valve-budget/privacy/` |
| Valve Budget support | `/valve-budget/support/` | `/tr/valve-budget/support/` |

Local preview: `python -m http.server` in this folder, then open `http://localhost:8000/`.

## Editing

Every page is a plain file. Change both languages together. When a privacy policy changes, update its "Last updated" date in both languages.

## app-ads.txt

`app-ads.txt` in this folder authorises Google to sell the ad space of Kwintet Games apps. It is one line with the AdMob publisher ID.

After it is deployed:

1. Compare `https://gaffurrr.github.io/app-ads.txt` with the line AdMob shows under *Apps → View all apps → app-ads.txt*. They must be identical.
2. In Play Console, set *Grow users → Store presence → Store settings → Store listing contact details → Website* to `https://gaffurrr.github.io/`. AdMob finds the file through this field.
3. Once the Play listing is live, link it to the app in AdMob.
4. Wait at least 24 hours (a new website can take up to 7 days), then check the app-ads.txt status in AdMob. A reachable file does not by itself mean it is verified.
