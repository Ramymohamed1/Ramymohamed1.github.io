/**
 * Site-wide facts. Everything here is verifiable: the address is the one the
 * repository deploys to, the email is the one published on the profile, and the
 * description says only what the case studies below it can back.
 */
import type { Localized } from '../lib/i18n';

export const site = {
  url: "https://ramymohamed1.github.io",
  email: "ramyelkot9@gmail.com",
  github: "https://github.com/Ramymohamed1",
  whatsapp: "https://wa.me/201095943993",
  whatsappDisplay: "01095943993",
  name: {
  "ar": "رامي محمد",
  "en": "Ramy Mohamed"
} as Localized,
  title: {
  "ar": "رامي محمد · مطوّر باك إند وفول ستاك",
  "en": "Ramy Mohamed · Backend and full-stack developer"
} as Localized,
  description: {
  "ar": "مطوّر باك إند وفول ستاك. أبني الأنظمة كاملة: قاعدة البيانات والـAPI وصولًا لآخر شاشة، بواجهات عربية أصلية واتجاه RTL صحيح. Node.js وTypeScript وPostgreSQL.",
  "en": "Backend and full-stack developer. I build complete systems, from the database and the API to the final screen, with Arabic-first interfaces and correct RTL. Node.js, TypeScript, PostgreSQL."
} as Localized,
  ogImage: '/og-default.png',
  ogImageAlt: {
    ar: 'بطاقة الموقع: اسم رامي محمد ووصف قصير',
    en: 'Site card: the name Ramy Mohamed and a one-line description',
  } as Localized,
  locale: { ar: 'ar_EG', en: 'en_US' } as Record<'ar' | 'en', string>,
} as const;

export type Social = { label: string; href: string };

export const socials: Social[] = [
  { label: 'WhatsApp', href: 'https://wa.me/201095943993' },
    { label: 'GitHub', href: site.github },
];
