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

/** `/work/x/` in Arabic, `/en/work/x/` in English. */
export function localePath(lang: Lang, path = '/'): string {
  const clean = path.startsWith('/') ? path : `/${path}`;
  const withSlash = clean.endsWith('/') ? clean : `${clean}/`;
  return lang === defaultLocale ? withSlash : `/en${withSlash}`;
}

/** The same page without its language prefix. */
export function stripLocale(pathname: string): string {
  if (pathname === '/en' || pathname === '/en/') return '/';
  const path = pathname.startsWith('/en/') ? pathname.slice('/en'.length) : pathname;
  return path.startsWith('/') ? path : `/${path}`;
}

/** The other language, on the same page. */
export function switchPath(target: Lang, pathname: string): string {
  return localePath(target, stripLocale(pathname));
}
