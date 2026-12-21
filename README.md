# ramymohamed1.github.io

The portfolio of Ramy Mohamed: seven systems, each written up as a case study with the problem, what was built, the hard part and the outcome. Arabic at the root, English under `/en/`.

Live: <https://ramymohamed1.github.io>

## Stack, and why

| Piece | Choice | Why |
| --- | --- | --- |
| Framework | Astro 7, static output | File-based routing and real components, with no client runtime shipped. A portfolio does not need a hydration model; it needs fast pages. |
| Language | TypeScript, strict | The content schema is the guard: a case study that is missing an English body fails the build instead of shipping half-translated. |
| Content | Astro content collections | A project is a typed data file. Adding one is adding a file, not editing markup. |
| Styling | One hand-written stylesheet | Logical properties only, so the same rules set the Arabic and the English page. No framework CSS to override. |
| i18n | Astro's built-in routing | Arabic at `/`, English at `/en/`, generated from one set of data. |
| Deployment | GitHub Pages | Static files, no server, no cost. |

There is **no client-side JavaScript**. The language switch is a link to the same page in the other language, so it works with JavaScript disabled, keeps the reader in place, and costs nothing to load.

## Structure

```
src/
  content/projects/      one YAML file per project (the data layer)
  content.config.ts      the schema every project must satisfy
  data/site.ts           site-wide facts: URL, email, GitHub, titles
  data/home.ts           home page copy, skills, about, contact
  i18n/ui.ts             interface strings, both languages
  lib/i18n.ts            locale type, path helpers, the language switch
  lib/routes.ts          every route, derived in one place
  lib/seo.ts             canonical URLs, hreflang pairs, OG locales
  lib/images.ts          screenshot sizes and the card variant
  components/            nav, footer, hero, project card, case-study section,
                         figure, contact block, skills, about, skip link,
                         analytics slot
  components/pages/      the three page templates (home, work index, case study)
  layouts/BaseLayout.astro   document shell: language, direction, head, chrome
  pages/                 routes only: ar at the root, en under /en/
  styles/global.css      the single stylesheet
public/                  fonts, screenshots, favicon, OG image, robots.txt
scripts/check-budget.mjs the performance budget, enforced on every build
```

## Adding a project

Create `src/content/projects/<slug>.yaml`. Nothing else changes: the home page card, the work index row, the Arabic and English routes, the sitemap entry and the previous/next links are all generated from it.

```yaml
slug: my-project          # must match the file name
order: 8                  # position on the page
title: { ar: ..., en: ... }
kicker: { ar: ..., en: ... }      # one line: what kind of system this is
tagline: { ar: ..., en: ... }     # one sentence, shown on the card and as the meta description
year: '2026'
role: { ar: ..., en: ... }
status: { ar: ..., en: ... }
stack: [Node.js, PostgreSQL]
links:
  - href: https://example.com/
    label: { ar: ..., en: ... }
    kind: live                      # or code
sections:
  problem: { ar: [...], en: [...] }
  built:   { ar: [...], en: [...] }
  hard:    { ar: [...], en: [...] }
  outcome: { ar: [...], en: [...] }
# optional
shots:
  desktop: my-project-desktop.webp  # in public/shots/
  mobile: my-project-mobile.webp
  alt:       { ar: ..., en: ... }
  mobileAlt: { ar: ..., en: ... }
  caption:   { ar: ..., en: ... }
privateNote: { ar: ..., en: ... }   # shown when the repository is private
noShotNote:  { ar: ..., en: ... }   # shown instead of a screenshot when there is no live build
note:        { ar: ..., en: ... }   # a caveat that belongs next to the links
```

Both languages are required by the schema. A project without a live build gets `noShotNote` and no screenshot: the page is never illustrated with something that is not the product.

Screenshots are captured from the running application at 1440x900 (desktop) and 390x844 (phone). The card variant (`-card.webp`, 800 px wide) is generated from the desktop frame with:

```bash
python3 - <<'PY'
from PIL import Image
im = Image.open('public/shots/name-desktop.webp')
im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(
    'public/shots/name-desktop-card.webp', 'WEBP', quality=78, method=6)
PY
```

## Old URLs

The previous site served `/work/<slug>.html`. Those links live in places that cannot be edited in one sweep (the GitHub profile, freelance profiles, a dossier), so every one of the seven paths is a real file under `public/work/` that redirects to the new case study with a meta refresh, carries `noindex, follow`, and points its canonical at the new URL.

GitHub Pages has no server-side redirects, so a static file at the exact old path is the only redirect it honours. This one needs no JavaScript, which keeps the zero-JavaScript promise intact, and the link in the body works even if the refresh is ignored.

## Running it

```bash
npm install
npm run dev       # local server with hot reload
npm run build     # static output in dist/
npm run preview   # serve the built output
npm run check     # astro check: types across every page and component
npm run budget    # the performance budget, measured against dist/
```

Node 22 or newer.

## Deploying

The site is a user Pages site (`ramymohamed1.github.io`), so it is served from the repository itself. Two routes are wired, and both produce the same files:

1. **GitHub Actions** (preferred). `.github/workflows/deploy.yml` builds the site, runs the type check and the budget, and deploys the artifact. It needs one repository setting: **Settings → Pages → Source: GitHub Actions**, and a repository variable `PAGES_VIA_ACTIONS=true`. Until that variable is set, the workflow still builds and checks every push but skips the deploy job, so a push never shows a red X for a setting nobody has flipped yet.
2. **Committed output** (what serves today). `npm run publish:root` copies `dist/` to the repository root and writes `.nojekyll`, so the branch-based Pages source keeps serving the site with no settings change. This is the route in use while the setting above has not been changed.

If you switch Pages to Actions, delete the committed output with `git rm -r index.html 404.html en work _astro shots fonts robots.txt sitemap-index.xml sitemap-0.xml og-default.png favicon.svg .nojekyll` and stop running `publish:root`. Nothing else depends on it.

## Performance budget

Stated before the site was built, and enforced by `npm run budget`, which fails the build rather than letting a page grow silently:

| Budget | Limit | Measured |
| --- | --- | --- |
| Largest HTML page | 30 KB | **28,987 B** |
| CSS delivered (inlined) | 18 KB | **14,313 B** |
| JavaScript | 0 B | **0 B** |
| Fonts, all woff2 | 150 KB | **90,124 B** |
| Home first load (HTML + CSS + fonts) | 320 KB | **133,424 B** |
| Largest image | 60 KB | **52,396 B** |

Lighthouse 12, mobile emulation (Moto G4, simulated 4G), against the built output:

| Page | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Home (Arabic) | 100 | 100 | 100 | 100 | 1.8 s | 0 | 0 ms |
| Case study (Arabic) | 100 | 100 | 100 | 100 | 1.8 s | 0 | 0 ms |
| Home (English) | 100 | 100 | 100 | 100 | 1.5 s | 0 | 0 ms |

How the budget is kept:

- The stylesheet is inlined, so the document has no render-blocking request.
- Fonts are subset to the Arabic and Latin blocks, served as woff2 with `font-display: swap`, and the faces used above the fold are preloaded (the Arabic subset only on Arabic pages).
- Screenshots ship an 800 px card variant, and the work list asks for it with `srcset`/`sizes` instead of downloading a 1600 px frame for a 416 px column.
- Every image has explicit dimensions and `loading="lazy"` below the fold, so nothing shifts while it loads.

## Accessibility

- One `h1` per page; `header`/`nav`/`main`/`footer` landmarks, with the navigation and the pager labelled separately.
- A skip link to `#main`, and a visible focus ring on everything focusable.
- Every screenshot has alt text in both languages, written for the language of the page it appears on.
- The language switch carries `hreflang` and `lang`, and its accessible name starts with the visible word.
- `prefers-reduced-motion` removes transitions and smooth scrolling; `prefers-contrast: more` darkens the secondary text and the rules.
- Small mono labels sit at 4.6:1 against the paper, above the 4.5:1 minimum.
- Lighthouse accessibility: 100 on the home page, the case study and the English home.

## Analytics

One slot, off by default. Set `PUBLIC_ANALYTICS_SRC` (and optionally `PUBLIC_ANALYTICS_DOMAIN`) at build time and `src/components/Analytics.astro` emits a single deferred third-party script tag. With both unset, no third-party request is made and no cookie is set. The repository ships no analytics script.

## Content provenance

**Nothing on this site may claim something the code cannot back.**

- Every number, stack item and outcome in a case study was read from the repository it describes, from that project's README, or from the running application at the moment the screenshots were taken.
- No metric is printed unless it can be pointed at: no invented user counts, no invented performance figures, no invented years of experience.
- Education, training and prior employment are not on this site. `src/data/home.ts` has an empty `background` array with the shape ready for them; the About section renders nothing until a real entry exists.
- A project with no reachable URL gets a case study without a screenshot, never a picture of something else.
- Private repositories are described, not exposed: no source, no client data, no credentials, no internal endpoints.
- Where a deployed demo runs on a free tier and may take a few seconds to wake, the page says so once, plainly, and moves on.
