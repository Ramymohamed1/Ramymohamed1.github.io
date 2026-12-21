# ramymohamed1.github.io

The portfolio. Static HTML, one stylesheet, one small script. No framework, no build step needed to view it: open `index.html` and it runs.

Live at **<https://ramymohamed1.github.io/>**.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | The home page: hero, the seven case studies, stack, about, contact. |
| `work/*.html` | One page per project: the problem, what was built, the hardest part, the outcome. |
| `styles.css` | Design tokens first (`:root`), then layout. Every colour, size and space is a variable. |
| `main.js` | The Arabic/English switch. Nothing else. |
| `assets/shots/*.webp` | Screenshots of the running apps, desktop (1440 wide) and phone (390 wide). |
| `build/` | The generator that writes the HTML from `build/content.py`, and the content itself. |
| `*.woff2` | IBM Plex Sans Arabic and IBM Plex Mono, served from this repository. |
| `og.png`, `og.html` | The Open Graph image, and the page it was rendered from. |

## Editing

The copy lives in `build/content.py`: one dictionary per project, both languages side by side. Edit it, then:

```bash
python3 build/build.py .
```

That rewrites `index.html`, every `work/*.html`, `404.html`, `sitemap.xml` and `robots.txt`. Python 3 with no packages.

If you would rather edit the HTML directly, that works too: the pages are plain static files. Just know that the next `build.py` run overwrites them, so put the change in `content.py` if you intend to rebuild later.

## The two languages

Both languages are in the HTML at once, each in a `<span class="ar">` or `<span class="en">`, and `main.js` hides one. That means the page is complete and readable without JavaScript (it shows Arabic), search engines see both, and switching costs nothing.

`<html>` carries `lang` and `dir`, and the switch sets them: Arabic is `rtl`, English is `ltr`. Layout is written in logical properties (`margin-inline`, `padding-inline-start`, `inset-inline`) so the same rules mirror correctly.

Letter-spacing is `0` in Arabic (`html[data-lang="ar"] { --track: 0 }`): tracking breaks the joins between Arabic letters.

## Adding a project

1. Copy a project dictionary in `build/content.py`.
2. Give it a `slug`, the two languages of `name`, `tagline`, `problem`, `built`, `hard`, `outcome`, its `stack`, and its `links`.
3. Screenshots go in `assets/shots/` and are named in `shots`. If the project has no deployed build, leave `shots` empty: the page then carries a short note instead of an image. Do not use a mockup or a screenshot of something else.
4. Run `python3 build/build.py .`

## Rules this page follows

- No claim without a source: every statement is in the project's repository, its README, or the running app.
- A screenshot is only ever the deployed app, loaded in a browser at that width.
- No analytics, no fonts or scripts from anyone else's server, no cookies.
- Live links are checked before each publish.

## Publishing

GitHub Pages, `main`, `/ (root)`. No Actions, no Jekyll config.
