# Maintenance

After every change run `python build.py` and `python build.py --check`, then deploy as described in the [README](../README.md#deploy).

## Languages

English is at `/`, Turkish at `/tr/`. Every page exists in both, and the language link leads to the same page in the other language.

- Change both languages together. Texts are in `site/strings.json`, `site/games.json` and `site/content/<game>/`.
- Use the labels the player sees in the game in that language.
- A third language needs entries in `LANGS` in `build.py`, in both JSON files and in every content folder. The language link in `site/templates/base.html` shows only one other language and would have to become a list.

## Pictures

```
python site/images.py <slug> --icon icon.png --feature feature.png --hero scene.png 230 870 --panel gameplay.png 592 978 --shots en Screenshots/en --shots tr Screenshots/tr --pick 1 2 4 5 6
```

It writes the icon (256 px), the feature graphic (two sizes, and JPEG for link previews), the banner of the game page (two sizes), the gameplay piece for the chevron on the home page and five screenshots per language (540 x 960). `--hero` (3.2 : 1) and `--panel` (2.8 : 1) take a picture and the first and last row to use. Choose rows without words, because both languages share them. Pictures should stay below about 70 KB each. Use approved store pictures and never put the originals into this repository.

## Privacy policies

- Files: `site/content/<game>/privacy.<language>.html`. The list of contents is made from the headings.
- A policy describes one game. Compare it with the game before every release and after every change of an SDK, permission, purchase, saved file, age or consent setting.
- Change the "Last updated" date in both languages. Publish significant changes before the version they apply to is released.
- Keep the policy, the Data safety form in Play Console and the behaviour of the game consistent.
- Do not promise what the owner cannot do, such as deleting data that Google or Unity holds.
- The owner approves every change of substance.

## Support pages

- Files: `site/content/<game>/support.<language>.html`. The opening part for all games is in `site/strings.json` (`writeUs`, `report…`, `neverSend`).
- The page must not ask for passwords, card details, Google sign-in, full receipts or advertising IDs.
- The contact address is in `build.py` (`MAIL`), `site/templates/base.html` and the content files. Search for it when it changes.

## app-ads.txt and AdMob

See the [README](../README.md#app-adstxt).

## Font

The site uses Archivo (SIL Open Font License, `assets/archivo-OFL.txt`), reduced to Latin letters with Turkish. Another alphabet needs a new font file.
