# Design system

**Status:** approved by the owner on 28 December 2026 (phase P11.2A.2, completed). The approval covers the visual design, layout, studio identity, game pages and support pages. Changes to these need the owner's approval.

Everything is in `site/style.css`, starting with the tokens. Change a token rather than a single place.

## Idea

The studio is black, off-white and red; the games bring the colour. The logo gives the shapes: the chevron and the diamond. The home page builds them from real gameplay, the diamond marks availability and list items. No gradients, glow, shadows or rounded cards. Only game icons are rounded, as on a phone.

## Tokens

| Token | Use |
|---|---|
| `--black` | Header, home page hero, footer. The logo file has a black background and must stand on it |
| `--page`, `--surface`, `--raised`, `--line` | Page, cards and panels, hover, dividers |
| `--text`, `--soft` | Main text, secondary text |
| `--red`, `--red-hover` | Main action, current menu entry, link underline. Never small text on dark: the contrast is too low |
| `--game`, `--accent` | Colours of the current game, from `site/games.json` |
| `--t-…` | Type sizes from small to hero |
| `--s1` to `--s5` | Spacing |
| `--wide`, `--read` | Width of pages (84rem) and of long texts (43rem) |

Typeface: Archivo. Headings use its wide style.

## Parts

| Part | Class | Note |
|---|---|---|
| Page width | `.wrap` | Everything lines up with it, the header included |
| Main action | `.button` | One per view |
| Second action | `.button.quiet` | |
| Availability | `.status` with `development`, `testing` or `available` | Always with words, never colour alone |
| Catalogue | `.cards`, `.card` | The whole card is one link |
| Game menu | `.gamebar` | Same place on all pages of a game |
| Feature blocks | `.features` | Two or three columns, by number |
| Screenshots | `.shots` | 9 : 16; five fit on wide screens, smaller ones scroll sideways |
| Help panel | `.report` | Same content on every support page |
| Long text | `.prose` | Policies and support |
| Contents list | `.toc`, `.toc-small` | Beside the policy on wide screens, a fold-out on small ones |

Picture ratios: feature graphic 1024 : 500, banner 1400 : 438 (2 : 1 on phones), chevron piece 2.8 : 1, screenshots 9 : 16.

## Widths

| From | Change |
|---|---|
| 0 | One column; the menu stands under the logo |
| 44rem | Hero and catalogue in two columns |
| 48rem | Menu beside the logo; the header stays at the top |
| 60rem | Text pairs and the footer in columns |
| 64rem | Contents list and help panel beside the text |
| 72rem | Catalogue in three columns, from three games on |

## Rules

- Keep the keyboard focus visible and text contrast at 4.5 : 1 or more.
- Use a picture once per page.
- The only animation is the chevron closing when the home page opens. It is off for people who prefer reduced motion.
- No scripts are needed. Add one only for something HTML and CSS cannot do.
