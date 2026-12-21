// @ts-check
import { defineConfig } from 'astro/config';

/**
 * Output is fully static, which is what GitHub Pages serves.
 */
export default defineConfig({
  site: 'https://ramymohamed1.github.io',
  trailingSlash: 'always',
  build: { format: 'directory' },
});
