/**
 * Interface strings. Arabic is the original, English is written to match it,
 * not translated word for word. Content lives in src/content and src/data;
 * only chrome lives here.
 */
import type { Lang } from '../lib/i18n';

export const languages: Record<Lang, string> = { ar: 'العربية', en: 'English' };

export type UiStrings = {
  skipToContent: string;
  switchTo: string;
  switchLabel: string;
  nav: { work: string; about: string; contact: string };
  navLabel: string;
  homeLabel: string;
  caseStudy: string;
  allWork: string;
  role: string;
  status: string;
  stack: string;
  links: string;
  problem: string;
  built: string;
  hard: string;
  outcome: string;
  pagerLabel: string;
  previous: string;
  next: string;
  mobileCaption: string;
  workTitle: string;
  workIntro: string;
  viewCase: string;
  notFoundTitle: string;
  notFoundBody: string;
  backHome: string;
  emailSubject: string;
  footerNote: string;
  rights: string;
  otherLangNote: string;
};

export const ui: Record<Lang, UiStrings> = {
  ar: {
    skipToContent: 'تخطَّ إلى المحتوى',
    switchTo: 'English',
    switchLabel: 'تغيير اللغة إلى الإنجليزية',
    nav: {
      work: "أعمال",
      about: "البرهان",
      contact: "تواصل",
    },
    navLabel: 'التنقل الرئيسي',
    homeLabel: 'الصفحة الرئيسية',
    caseStudy: 'دراسة حالة',
    allWork: 'كل الأعمال',
    role: 'الدور',
    status: 'الحالة',
    stack: 'التقنيات',
    links: 'روابط',
    problem: 'المشكلة',
    built: 'اللي بنيته',
    hard: 'أصعب جزء',
    outcome: 'النتيجة',
    pagerLabel: 'التنقل بين الأعمال',
    previous: 'السابق',
    next: 'التالي',
    mobileCaption: 'نفس الشاشة على موبايل بعرض 390 بكسل.',
    workTitle: 'أعمال',
    workIntro: 'سبعة أنظمة، كل واحد بصفحة كاملة فيها المشكلة واللي بنيته وأصعب جزء والنتيجة.',
    viewCase: 'افتح دراسة الحالة',
    notFoundTitle: 'الصفحة مش موجودة.',
    notFoundBody: 'الرابط قديم أو فيه حرف غلط.',
    backHome: 'الرئيسية',
    emailSubject: 'شغل جديد',
    footerNote:
      'الموقع مبني بـAstro ومولّد كصفحات ثابتة. مفيش JavaScript من طرف ثالث، والخطوط مستضافة مع الموقع نفسه.',
    rights: "رامي محمد",
    otherLangNote: 'الصفحة دي متاحة بالإنجليزي كمان.',
  },
  en: {
    skipToContent: 'Skip to content',
    switchTo: 'العربية',
    switchLabel: 'Switch the language to Arabic',
    nav: {
      work: "Work",
      about: "Proof",
      contact: "Contact",
    },
    navLabel: 'Main navigation',
    homeLabel: 'Home',
    caseStudy: 'Case study',
    allWork: 'All work',
    role: 'Role',
    status: 'Status',
    stack: 'Stack',
    links: 'Links',
    problem: 'The problem',
    built: 'What I built',
    hard: 'The hard part',
    outcome: 'Outcome',
    pagerLabel: 'Work navigation',
    previous: 'Previous',
    next: 'Next',
    mobileCaption: 'The same screen on a phone, 390 px wide.',
    workTitle: 'Work',
    workIntro: 'Seven systems, each with its own page: the problem, what I built, the hard part and the outcome.',
    viewCase: 'Open the case study',
    notFoundTitle: 'This page does not exist.',
    notFoundBody: 'The link is old, or a character in it is wrong.',
    backHome: 'Home',
    emailSubject: 'New work',
    footerNote:
      'Built with Astro and shipped as static pages. No third-party JavaScript, and the fonts are served from this site.',
    rights: "Ramy Mohamed",
    otherLangNote: 'This page is also available in Arabic.',
  },
};
