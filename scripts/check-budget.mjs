#!/usr/bin/env node
/**
 * Performance budget, enforced against the built output.
 *
 * These are the numbers that were stated before the site was built. If a build
 * breaks one, this script fails and prints by how much: the target does not
 * move, the build does.
 */
import { readdir, stat, readFile } from 'node:fs/promises';
import { join, extname } from 'node:path';

const DIST = 'dist';

const BUDGET = {
  html: 30 * 1024, // per page, uncompressed, stylesheet included
  css: 18 * 1024, // all CSS delivered, inlined or linked
  js: 0, // nothing is shipped to the browser
  fonts: 150 * 1024, // all woff2 together
  image: 60 * 1024, // per file
  firstLoad: 320 * 1024, // HTML + CSS + fonts for the home page
};

async function walk(dir) {
  const out = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) out.push(...(await walk(path)));
    else out.push(path);
  }
  return out;
}

const sizes = [];
for (const path of await walk(DIST)) sizes.push({ path, size: (await stat(path)).size });

const group = (ext) => sizes.filter((entry) => extname(entry.path) === ext);
const total = (list) => list.reduce((sum, entry) => sum + entry.size, 0);
const largest = (list) => list.reduce((max, entry) => Math.max(max, entry.size), 0);

const homeHtml = await readFile(join(DIST, 'index.html'), 'utf8');
const inlineCss = [...homeHtml.matchAll(/<style>([\s\S]*?)<\/style>/g)].reduce(
  (sum, match) => sum + match[1].length,
  0,
);
const cssDelivered = total(group('.css')) + inlineCss;
const home = sizes.find((entry) => entry.path === join(DIST, 'index.html')).size;

let failed = false;

function report(name, measured, limit) {
  const ok = measured <= limit;
  if (!ok) failed = true;
  console.log(
    `${ok ? 'ok  ' : 'FAIL'} ${name.padEnd(22)} ${String(measured).padStart(7)} B   budget ${String(limit).padStart(7)} B` +
      (ok ? '' : `   over by ${measured - limit} B`),
  );
}

report('largest HTML page', largest(group('.html')), BUDGET.html);
report('CSS delivered', cssDelivered, BUDGET.css);
report('JavaScript', total(group('.js')), BUDGET.js);
report('fonts, all woff2', total(group('.woff2')), BUDGET.fonts);
report('home first load', home + cssDelivered + total(group('.woff2')), BUDGET.firstLoad);

const images = group('.webp');
const heavy = images.filter((entry) => entry.size > BUDGET.image);
if (heavy.length > 0) {
  failed = true;
  for (const entry of heavy) console.log(`FAIL image ${entry.path} ${entry.size} B, budget ${BUDGET.image} B`);
} else {
  report('images, largest', largest(images), BUDGET.image);
}

if (failed) {
  console.error('\nbudget failed');
  process.exit(1);
}
console.log('\nbudget met');
