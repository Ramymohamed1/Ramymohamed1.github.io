import { defaultLocale, localePath, stripLocale, type Lang } from './i18n';
import { site } from '../data/site';

/** Absolute URL for a path on this site. Paths already carry their slashes. */
export function absoluteUrl(path: string): string {
  return new URL(path, site.url).href;
}

export type Alternates = { lang: string; href: string }[];

/**
 * The same page in both languages, plus an x-default that points at Arabic.
 * A reader who lands on either version can be sent to the other one, and a
 * search engine is told the two pages are one document.
 */
export function alternatesFor(path: string): Alternates {
  const base = stripLocale(path);
  const ar = absoluteUrl(localePath('ar', base));
  const en = absoluteUrl(localePath('en', base));
  return [
    { lang: 'ar', href: ar },
    { lang: 'en', href: en },
    { lang: 'x-default', href: defaultLocale === 'ar' ? ar : en },
  ];
}

export const ogLocale: Record<Lang, string> = { ar: 'ar_EG', en: 'en_US' };
export const ogLocaleAlternate: Record<Lang, string> = { ar: 'en_US', en: 'ar_EG' };
