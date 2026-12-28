# Add a game

Add a game only when it may be public: this repository can be read by everyone, before and after deployment.

1. **Register it.** Copy an entry in `site/games.json`.

   | Field | Meaning |
   |---|---|
   | `slug` | Address of the game. Permanent: `hinge-courier` gives `/hinge-courier/` |
   | `status` | `development`, `testing` or `available` |
   | `storeUrl` | `null` until the game is public |
   | `color` | Colour of the game page. White text stands on it, so it must be dark (contrast at least 4.5 : 1) |
   | `languages` | Languages of the game |
   | `short` | Approved short description of the store listing |
   | `featureAlt`, `shots` | What the feature graphic and the five screenshots show, for people who cannot see them |

2. **Add the pictures.** `site/images.py` writes web versions to `assets/<slug>/` and leaves the originals alone. See [Pictures](MAINTENANCE.md#pictures).
3. **Add the descriptions.** Copy `site/content/_template/` to `site/content/<slug>/`. Put the approved store descriptions into `about.en.html` and `about.tr.html`.
4. **Write the privacy policy** from what this game really does. Check its SDKs, the merged Android manifest, saved files, purchases, consent and age handling, and read the current disclosures of each SDK. Do not copy statements from another game: Hinge Courier and Valve Budget already differ in age handling, diagnostics and what Remove Ads does.
5. **Write the support page** with the exact menu labels of the game. Contact, bug report list and the warning about sensitive data come from the shared layout.
6. **Set the status** in `site/games.json`. `development` and `testing` never show a store button.
7. **Add the store link when the game is public.** Set `status` to `available` and `storeUrl` to `https://play.google.com/store/apps/details?id=<package>`. The build accepts only this form, so a private test link cannot get in. Remove the "has not been released yet" notes from the policy and support texts in both languages, and update the policy's dates.
8. **Deploy** as described in the [README](../README.md#deploy).

The first two games of the registry form the chevron at the top of the home page. The catalogue takes any number of games.

## Shared advertising

All games use one AdMob publisher account and the one `app-ads.txt` at the root. For a new game, create its own app and ad units in AdMob; `app-ads.txt` does not change.
