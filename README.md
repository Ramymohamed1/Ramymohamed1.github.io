# Portfolio

One page, Arabic and English, no build step. Open `index.html` in a browser and it runs.

## Files

- `index.html` — all the copy, in both languages, side by side
- `styles.css` — design tokens first (`:root`), then layout; the `@font-face` block at the top is generated from Google Fonts and the files are self-hosted here
- `main.js` — the language switch, 22 lines
- the `*.woff2` files next to it — IBM Plex Sans Arabic and IBM Plex Mono, served from this repo
- `favicon.svg`

## Publishing

This is set up to live at a GitHub Pages user site:

1. Create a public repository named `Ramymohamed1.github.io` (exactly that, it becomes the root of the domain).
2. Push these files to the `main` branch.
3. Settings → Pages → Source: deploy from branch `main`, folder `/ (root)`.

It then serves at <https://ramymohamed1.github.io/>. No Actions, no Jekyll config, no `_` folders, so nothing to configure.

Any other repo name works too; the URL just gains a path segment (`/repo-name/`).

## Editing

- Colour, type scale and spacing are all variables at the top of `styles.css`. Change `--brick` and the whole page changes accent.
- Arabic and English are written separately in `<span class="ar">` / `<span class="en">`, not generated from one another. Both live in the DOM; the switch only hides one.
- Letter-spacing is deliberately `0` in Arabic (`html[data-lang="ar"] { --track: 0 }`): tracking breaks the joins between Arabic letters.

## Not done

- No dark theme.
- No analytics, no forms, no backend. Contact is a `mailto:`.
- No `og:image`, so link previews show text only.
