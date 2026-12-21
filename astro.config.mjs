// @ts-check
import { defineConfig } from 'astro/config';

/**
 * Arabic is the default locale and is served from the root; English is served
 * from /en/. Output is fully static, which is what GitHub Pages serves.
 */
export default defineConfig({
  site: 'https://ramymohamed1.github.io',
  trailingSlash: 'always',
  build: { format: 'directory' },
  i18n: {
    defaultLocale: 'ar',
    locales: ['ar', 'en'],
    routing: { prefixDefaultLocale: false },
  },
});
