// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

/**
 * Arabic is the default locale and is served from the root; English is served
 * from /en/. Output is fully static, which is what GitHub Pages serves.
 */
export default defineConfig({
  site: 'https://ramymohamed1.github.io',
  trailingSlash: 'always',
  build: {
    format: 'directory',
    // The stylesheet is small enough to travel with the document, which removes
    // the one render-blocking request the page had.
    inlineStylesheets: 'always',
  },
  integrations: [
    sitemap({
      i18n: { defaultLocale: 'ar', locales: { ar: 'ar-EG', en: 'en-US' } },
      // The 404 page is not a document anyone should land on from a search.
      filter: (page) => !page.includes('/404'),
    }),
  ],
  i18n: {
    defaultLocale: 'ar',
    locales: ['ar', 'en'],
    routing: { prefixDefaultLocale: false },
  },
});
