# Portfolio

One page, Arabic and English, no build step. Open `index.html` in a browser and it runs.

## Files

- `projects.js` — **the work list.** One entry per project, and the page renders from it. This is the only file to edit when a project is added or finished.
- `index.html` — the copy that is not a project: hero, stack, contact.
- `styles.css` — design tokens first (`:root`), then layout; the `@font-face` block at the top is generated from Google Fonts and the files are self-hosted here
- `main.js` — the language switch, and the renderer that builds the cards from `projects.js`
- the `*.woff2` files next to it — IBM Plex Sans Arabic and IBM Plex Mono, served from this repo
- `favicon.svg`, `og.png`

## Adding a project

1. Open `projects.js` and copy an existing entry.
2. Change `name`, `what`, `hard`, `tech` and `links`. `name`, `what`, `hard` and every link label take either a string or `{ ar, en }`.
3. Leave `published: true` and put the live link in `links` first, the repo link second.

The card is numbered and placed where the entry sits in the array, so the order in the file is the order on the page. Nothing else changes and there is nothing to rebuild.

`published: false` keeps an entry in the file but off the page: it is how something with no public link yet waits. Set it to `true` and add the link when the URL exists. Do not publish a card whose link does not resolve — a 404 on this page is worse than one project fewer.

## Publishing

This is set up to live at a GitHub Pages user site:

1. Create a public repository named `Ramymohamed1.github.io` (exactly that, it becomes the root of the domain).
2. Push these files to the `main` branch.
3. Settings → Pages → Source: deploy from branch `main`, folder `/ (root)`.

It then serves at <https://ramymohamed1.github.io/>. No Actions, no Jekyll config, no `_` folders, so nothing to configure.

Any other repo name works too; the URL just gains a path segment (`/repo-name/`).

## Editing

- Colour, type scale and spacing are all variables at the top of `styles.css`. Change `--brick` and the whole page changes accent.
- Arabic and English are written separately in `<span class="ar">` / `<span class="en">`, not generated from one another. Both live in the DOM; the switch only hides one. The cards in `main.js` are built the same way.
- Letter-spacing is deliberately `0` in Arabic (`html[data-lang="ar"] { --track: 0 }`): tracking breaks the joins between Arabic letters.

## Not done

- The work list needs JavaScript: it is built from `projects.js` on load. With scripting off, the section shows the `<noscript>` line and a link to GitHub instead of the cards.
- No dark theme.
- No analytics, no forms, no backend. Contact is a `mailto:`.
