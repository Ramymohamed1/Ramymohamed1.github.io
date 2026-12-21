/**
 * Language plumbing. Arabic is the default and lives at the root; English is
 * served under /en/. Every path is written with a leading and trailing slash so
 * that GitHub Pages serves the directory index.
 */
export const locales = ['ar', 'en'] as const;
export type Lang = (typeof locales)[number];
export const defaultLocale: Lang = 'ar';

/** A string that exists in both languages. Nothing on the site is single-language. */
export type Localized<T = string> = Record<Lang, T>;

export function isLang(value: string | undefined): value is Lang {
  return value === 'ar' || value === 'en';
}

/** Pick the value for a language. */
export function t<T>(value: Localized<T>, lang: Lang): T {
  return value[lang];
}
