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

## app-ads.txt (not added yet)

Add it only with the real AdMob publisher ID. A file that does not list your own ID can restrict ad serving. Create `app-ads.txt` in this folder with the line AdMob shows under *Apps → View all apps → app-ads.txt*:

```
google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
```

Then:

1. In Play Console, set *Store settings → Store listing contact details → Website* to `https://gaffurrr.github.io/`. AdMob finds the file through this field.
2. Link the Play listing to the app in AdMob.
3. Wait at least 24 hours, then check the app-ads.txt status in AdMob. The file being reachable does not by itself mean it is verified.
