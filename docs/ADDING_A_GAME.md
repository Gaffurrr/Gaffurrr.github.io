# Add a game or another product

Add a product only when it may be public: this repository can be read by everyone, before and after deployment.

1. **Register it.** Copy an entry in `site/games.json`.

   | Field | Meaning |
   |---|---|
   | `slug` | Address of the game. Permanent: `hinge-courier` gives `/hinge-courier/` |
   | `kind` | Group on the home page and in the menu: `games` or `tools` |
   | `status` | `development`, `testing` or `available` |
   | `stores` | `[]` until the game is public, then the addresses of its public store pages |
   | `platforms` | For example `["Android"]` or `["Windows", "PlayStation 5"]` |
   | `color` | Background of the game's title area. White text stands on it, so it must be dark (contrast at least 4.5 : 1) |
   | `accent` | Bright colour for lines and marks on the dark page |
   | `languages` | Languages of the game |
   | `genre` | Genre in each language |
   | `short` | Approved short description of the store listing |
   | `featureAlt`, `shots` | What the feature graphic and the five screenshots show, for people who cannot see them |

2. **Add the pictures.** `site/images.py` writes web versions to `assets/<slug>/` and leaves the originals alone. See [Pictures](MAINTENANCE.md#pictures).
3. **Add the descriptions.** Copy `site/content/_template/` to `site/content/<slug>/`. Put the approved store descriptions into `about.en.html` and `about.tr.html`. The text before the first heading becomes the introduction, every heading starts a feature block, and a last line with `class="closing"` stands on its own.
4. **Write the privacy policy** from what this game really does. Check its SDKs, the merged Android manifest, saved files, purchases, consent and age handling, and read the current disclosures of each SDK. Do not copy statements from another game: Hinge Courier and Valve Budget already differ in age handling, diagnostics and what Remove Ads does.
5. **Write the support page** with the exact menu labels of the game. Contact, bug report list and the warning about sensitive data come from the shared layout.
6. **Set the status** in `site/games.json`. `development` and `testing` never show a store button. The status also sets the colour of the diamond: amber, blue or green.
7. **Add the store link when the game is public.** Set `status` to `available` and `stores` to `["https://play.google.com/store/apps/details?id=<package>"]`. The build accepts only public store pages listed in `STORES` in `build.py`, so a private test link cannot get in. For another store, add the beginning of its product addresses and its name there. Remove the "has not been released yet" notes from the policy and support texts in both languages, and update the policy's dates.
8. **Deploy** as described in the [README](../README.md#deploy).

The first two products of the registry form the chevron at the top of the home page and need a `panel.webp`. The catalogue takes any number: one column on phones, two on tablets, three on wide screens. The footer lists the first eight.

## Another kind of product

`site/strings.json` lists the kinds under `kinds`, in both languages. `tools` is prepared for game development assets and tools. As soon as a product with this kind is registered, it gets its own section on the home page and its own menu entry; until then nothing is shown.

For a new kind, add its name to `kinds` in both languages. Every product uses the same three pages (overview, support, privacy policy). If a kind needs different pages, change `build()` in `build.py`.

## Shared advertising

All games use one AdMob publisher account and the one `app-ads.txt` at the root. For a new game, create its own app and ad units in AdMob; `app-ads.txt` does not change.
