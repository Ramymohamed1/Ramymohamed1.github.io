#!/usr/bin/env node
/**
 * Copy the built site to the repository root.
 *
 * This repository is a GitHub Pages *user* site, which Pages serves from the
 * branch itself. Committing the output keeps the live site working without
 * touching repository settings; the Actions workflow deploys the same files
 * once Pages is switched to GitHub Actions. See README.md.
 */
import { cp, rm, writeFile, readdir } from 'node:fs/promises';
import { join } from 'node:path';

const ROOT = '.';
const DIST = 'dist';

// Only ever remove paths this script itself produces.
const OWNED = [
  'index.html',
  '404.html',
  'en',
  'work',
  '_astro',
  'shots',
  'fonts',
  'robots.txt',
  'sitemap-index.xml',
  'sitemap-0.xml',
  'og-default.png',
  'favicon.svg',
  '.nojekyll',
];

for (const name of OWNED) await rm(join(ROOT, name), { recursive: true, force: true });

const entries = await readdir(DIST, { withFileTypes: true });
for (const entry of entries) {
  await cp(join(DIST, entry.name), join(ROOT, entry.name), { recursive: true });
}

// GitHub Pages runs Jekyll on branch sources unless this file is present, and
// Jekyll would drop the `_astro` directory.
await writeFile(join(ROOT, '.nojekyll'), '');

console.log(`published ${entries.length} top-level entries from ${DIST}/ to the repository root`);
