import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

/** Every human-readable string on the site exists in Arabic and in English. */
const localized = z.object({ ar: z.string().min(1), en: z.string().min(1) });
const localizedLines = z.object({
  ar: z.array(z.string().min(1)).min(1),
  en: z.array(z.string().min(1)).min(1),
});

const shots = z.object({
  desktop: z.string().min(1),
  mobile: z.string().min(1),
  /** A second desktop frame, when one screen cannot carry the whole claim. */
  extra: z.string().min(1).optional(),
  extraAlt: localized.optional(),
  alt: localized,
  mobileAlt: localized,
  caption: localized,
});

/**
 * One file per project. Adding a project means adding one YAML file here; no
 * page, route or component has to change, because the routes are generated from
 * this collection.
 */
const projects = defineCollection({
  loader: glob({ pattern: '**/*.yaml', base: './src/content/projects' }),
  schema: z.object({
    slug: z.string().regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/),
    order: z.number().int().positive(),
    title: localized,
    kicker: localized,
    tagline: localized,
    year: z.string().regex(/^\d{4}$/),
    role: localized,
    status: localized,
    stack: z.array(z.string().min(1)).min(1),
    links: z
      .array(
        z.object({
          href: z.string().url(),
          label: localized,
          kind: z.enum(['live', 'code']),
        }),
      )
      .default([]),
    /** Shown when the repository is private: what a reader can and cannot see. */
    privateNote: localized.optional(),
    /** Shown instead of a screenshot when no live build exists. */
    noShotNote: localized.optional(),
    /** A caveat that belongs with the links, e.g. a rate-limited dashboard. */
    note: localized.optional(),
    shots: shots.optional(),
    sections: z.object({
      problem: localizedLines,
      built: localizedLines,
      hard: localizedLines,
      outcome: localizedLines,
    }),
  }),
});

export const collections = { projects };
