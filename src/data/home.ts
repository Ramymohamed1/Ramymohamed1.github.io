/**
 * Home page copy. Every line was checked against the repositories and the live
 * builds before it was written; see README.md for the provenance rule.
 */
import type { Localized } from '../lib/i18n';

export const hero = {
  eyebrow: {
    ar: 'مطوّر باك إند وفول ستاك · المنصورة، مصر',
    en: 'Backend & full-stack developer · Mansoura, Egypt',
  } as Localized,
  headline: {
    ar: 'أبني الأنظمة كاملة، من قاعدة البيانات والـAPI لآخر شاشة.',
    en: 'I build complete systems, from the database and the API to the final screen.',
  } as Localized,
  lead: {
    ar: 'الباك إند هو الأساس: Node.js وTypeScript وPostgreSQL، ومخططات وواجهات برمجية بتتصمم على الورق قبل الكود. وفوق ده واجهات عربية هي الأصل مش ترجمة، والاتجاه صح من أول عنصر.',
    en: 'The backend comes first: Node.js, TypeScript and PostgreSQL, with schemas and APIs designed on paper before they are written. On top of that, Arabic-first interfaces that were never a translation, with RTL right from the first element.',
  } as Localized,
  primaryCta: { ar: 'شوف الأعمال', en: 'See the work' } as Localized,
  secondaryCta: { ar: 'كلمني', en: 'Get in touch' } as Localized,
  facts: [
    { k: { ar: 'الموقع', en: 'Based in' }, v: { ar: 'المنصورة، مصر', en: 'Mansoura, Egypt' } },
    {
      k: { ar: 'الأساس', en: 'Core stack' },
      v: { ar: 'Node.js · TypeScript · PostgreSQL', en: 'Node.js · TypeScript · PostgreSQL' },
    },
    {
      k: { ar: 'التركيز', en: 'Focus' },
      v: { ar: 'باك إند كامل، وواجهات عربية أصلية', en: 'Full backends, Arabic-first interfaces' },
    },
  ] as { k: Localized; v: Localized }[],
};

export const workHead = {
  index: { ar: '01', en: '01' } as Localized,
  title: { ar: 'أعمال', en: 'Work' } as Localized,
  lead: {
    ar: 'سبعة أنظمة. كل واحد فيه المشكلة، واللي بنيته، وأصعب جزء، والنتيجة. الصور من التطبيق نفسه وقت التحميل، على الكمبيوتر والموبايل.',
    en: 'Seven systems. Each one has the problem, what I built, the hardest part, and the outcome. The screenshots are the running app at load time, on desktop and on a phone.',
  } as Localized,
};

export const proof = {
  index: { ar: '02', en: '02' } as Localized,
  title: { ar: 'الأدوات والبرهان', en: 'Stack and proof' } as Localized,
  lead: {
    ar: 'الأرقام دي مش وعود: كل واحد منها تقدر تتأكد منه من مشروع منشور فوق، أو من الموقع اللي إنت واقف عليه دلوقتي.',
    en: 'These numbers are not promises: every one of them can be checked against a live project above, or against the page you are standing on right now.',
  } as Localized,
  numbers: [
    {
      value: '07',
      label: { ar: 'أنظمة كاملة، من قاعدة البيانات للشاشة', en: 'complete systems, database to screen' },
    },
    {
      value: '05',
      label: { ar: 'نسخ شغّالة على الإنترنت تفتحها دلوقتي', en: 'live builds you can open right now' },
    },
    {
      value: '00',
      label: { ar: 'كيلوبايت JavaScript في الموقع ده', en: 'KB of JavaScript on this page' },
    },
    {
      value: '02',
      label: { ar: 'لغتان بواجهة واحدة ومحتوى واحد', en: 'languages, one interface, one body of content' },
    },
  ] as { value: string; label: Localized }[],
  groups: [
    {
      name: { ar: 'الباك إند', en: 'Backend' },
      items: ['Node.js', 'Express 5', 'NestJS', 'TypeScript', 'Zod', 'JWT', 'Socket.IO'],
    },
    {
      name: { ar: 'البيانات', en: 'Data' },
      items: ['PostgreSQL', 'Prisma', 'SQLite', 'TypeORM', 'Redis'],
    },
    {
      name: { ar: 'الواجهة', en: 'Interface' },
      items: ['HTML / CSS', 'EJS server rendering', 'Arabic type & RTL', 'Service workers'],
    },
    {
      name: { ar: 'التشغيل', en: 'Delivery' },
      items: ['Docker', 'GitHub Actions', 'OpenAPI', 'Linux', 'Render', 'PDFKit'],
    },
  ] as { name: Localized; items: string[] }[],
};

export const contact = {
  index: { ar: '03', en: '03' } as Localized,
  title: { ar: 'تواصل', en: 'Contact' } as Localized,
  lead: {
    ar: 'عندك نظام محتاج يُبنى، أو نظام قائم محتاج يتظبط؟ ابعت سطرين عن الحالة اللي فيها، وأرد عليك بما يحتاجه الأمر قبل ما نبدأ.',
    en: 'Something that needs building, or an existing system that needs fixing? Send two lines about where it stands, and I will come back with what it takes before we start.',
  } as Localized,
  emailLabel: { ar: 'البريد', en: 'Email' } as Localized,
  githubLabel: { ar: 'جيت هب', en: 'GitHub' } as Localized,
};
