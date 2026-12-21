import { localePath, type Lang } from './i18n';

/** Every route on the site is derived here, so a path is never typed twice. */
export const homePath = (lang: Lang): string => localePath(lang, '/');
export const workPath = (lang: Lang): string => localePath(lang, '/work/');
export const projectPath = (lang: Lang, slug: string): string => localePath(lang, `/work/${slug}/`);
export const sectionAnchor = (lang: Lang, id: string): string => `${homePath(lang)}#${id}`;
