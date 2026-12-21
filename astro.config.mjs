// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

/**
 * Arabic is the default locale and is served from the root; English is served
 * from /en/. Output is fully static, which is what GitHub Pages serves.
 *
 * Three environment knobs, all defaulted to the live site:
 *   OUT_DIR   where the build lands (dist, dist-dark, ...)
 *   SITE_URL  the canonical origin, so a preview build points at itself
 *   PREVIEW   "1" marks every page noindex,nofollow and drops the sitemap
 */
const preview = process.env.PREVIEW === '1';

export default defineConfig({
  site: process.env.SITE_URL ?? 'https://ramymohamed1.github.io',
  trailingSlash: 'always',
  build: {
    format: 'directory',
    inlineStylesheets: 'always',
  },
  outDir: process.env.OUT_DIR ?? 'dist',
  integrations: preview
    ? []
    : [
        sitemap({
          i18n: { defaultLocale: 'ar', locales: { ar: 'ar-EG', en: 'en-US' } },
          filter: (page) => !page.includes('/404'),
        }),
      ],
  i18n: {
    defaultLocale: 'ar',
    locales: ['ar', 'en'],
    routing: { prefixDefaultLocale: false },
  },
});
