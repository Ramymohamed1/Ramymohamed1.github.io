#!/usr/bin/env node
/**
 * Mounts a built direction under /preview/<name>/ as a self-contained folder.
 *
 * The build is the same one the site will ship; only the root-absolute URLs are
 * rewritten to carry the prefix, so the folder can be dropped into the
 * repository and opened from the live host without touching the site itself.
 *
 *   node scripts/make-preview.mjs <name> <distDir>
 *
 * Removal is the same one step: delete preview/<name>/.
 */
import { cp, readdir, readFile, rm, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const [name, dist] = process.argv.slice(2);
if (!name || !dist) {
  console.error('usage: node scripts/make-preview.mjs <name> <distDir>');
  process.exit(1);
}

const out = join('preview', name);
await rm(out, { recursive: true, force: true });
await cp(dist, out, { recursive: true });

async function walk(dir) {
  const found = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) found.push(...(await walk(path)));
    else if (entry.name.endsWith('.html')) found.push(path);
  }
  return found;
}

const prefix = `/preview/${name}`;
let touched = 0;

for (const file of await walk(out)) {
  const before = await readFile(file, 'utf8');
  const after = before
    .replace(/(href|src)="\/(?!preview\/)/g, `$1="${prefix}/`)
    .replace(/, \/shots\//g, `, ${prefix}/shots/`)
    .replace(/url\((['"]?)\/fonts\//g, `url($1${prefix}/fonts/`);
  if (after !== before) touched += 1;
  await writeFile(file, after);
}

await writeFile(
  join(out, 'robots.txt'),
  'User-agent: *\nDisallow: /\n\n# A design preview, reachable by its URL only.\n',
);

console.log(`${out}: ${touched} pages rewritten, folder ready`);
