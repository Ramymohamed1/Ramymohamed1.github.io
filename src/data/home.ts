/**
 * Home page copy. Every line was checked against the repositories and the live
 * builds before it was written; see README.md for the provenance rule.
 */
import type { Localized } from '../lib/i18n';

export const hero = {
  eyebrow: {
  "ar": "مطوّر باك إند وفول ستاك · المنصورة، مصر",
  "en": "Backend & full-stack developer · Mansoura, Egypt"
} as Localized,
  headline: {
  "ar": "أبني الأنظمة كاملة، من قاعدة البيانات والـAPI لآخر شاشة.",
  "en": "I build complete systems, from the database and the API to the final screen."
} as Localized,
  lead: {
  "ar": "الباك إند هو الأساس: Node.js وTypeScript وPostgreSQL، ومخططات وواجهات برمجية بتتصمم على الورق قبل الكود. وفوق ده واجهات عربية هي الأصل مش ترجمة، والاتجاه صح من أول عنصر.",
  "en": "The backend comes first: Node.js, TypeScript and PostgreSQL, with schemas and APIs designed on paper before they are written. On top of that, Arabic-first interfaces that were never a translation, with RTL right from the first element."
} as Localized,
  primaryCta: {
  "ar": "شوف الأعمال",
  "en": "See the work"
} as Localized,
  secondaryCta: {
  "ar": "كلمني",
  "en": "Get in touch"
} as Localized,
  facts: [
  {
    "k": {
      "ar": "الموقع",
      "en": "Based in"
    },
    "v": {
      "ar": "المنصورة، مصر",
      "en": "Mansoura, Egypt"
    }
  },
  {
    "k": {
      "ar": "الأساس",
      "en": "Core stack"
    },
    "v": {
      "ar": "Node.js · TypeScript · PostgreSQL",
      "en": "Node.js · TypeScript · PostgreSQL"
    }
  },
  {
    "k": {
      "ar": "التركيز",
      "en": "Focus"
    },
    "v": {
      "ar": "باك إند كامل، وواجهات عربية أصلية",
      "en": "Full backends, Arabic-first interfaces"
    }
  }
] as { k: Localized; v: Localized }[],
};

export const workHead = {
  index: {
  "ar": "01",
  "en": "01"
} as Localized,
  title: {
  "ar": "أعمال",
  "en": "Work"
} as Localized,
  lead: {
  "ar": "سبعة أنظمة. كل واحد فيه المشكلة، واللي بنيته، وأصعب جزء، والنتيجة. الصور من التطبيق نفسه وقت التحميل، على الكمبيوتر والموبايل.",
  "en": "Seven systems. Each one has the problem, what I built, the hardest part, and the outcome. The screenshots are the running app at load time, on desktop and on a phone."
} as Localized,
};

export const skills = {
  index: {
  "ar": "02",
  "en": "02"
} as Localized,
  title: {
  "ar": "الأدوات",
  "en": "Stack"
} as Localized,
  lead: {
  "ar": "اللي أستخدمه فعلًا في المشاريع اللي فوق، مش قائمة تمنّيات.",
  "en": "What the projects above actually use, not a wish list."
} as Localized,
  groups: [
  {
    "name": {
      "ar": "الباك إند",
      "en": "Backend"
    },
    "items": [
      "Node.js",
      "Express 5",
      "NestJS",
      "TypeScript",
      "Zod",
      "JWT"
    ]
  },
  {
    "name": {
      "ar": "البيانات",
      "en": "Data"
    },
    "items": [
      "PostgreSQL",
      "Prisma",
      "SQLite",
      "MongoDB / Mongoose",
      "Redis"
    ]
  },
  {
    "name": {
      "ar": "الواجهة",
      "en": "Interface"
    },
    "items": [
      "HTML / CSS",
      "EJS server rendering",
      "React",
      "Arabic type & RTL",
      "Service workers"
    ]
  },
  {
    "name": {
      "ar": "التشغيل",
      "en": "Delivery"
    },
    "items": [
      "Docker",
      "GitHub Actions",
      "OpenAPI",
      "Linux",
      "Render"
    ]
  }
] as { name: Localized; items: string[] }[],
};

export const about = {
  index: {
  "ar": "03",
  "en": "03"
} as Localized,
  title: {
  "ar": "عني",
  "en": "About"
} as Localized,
  paragraphs: [
  {
    "ar": "أنا رامي، مطوّر باك إند وفول ستاك من المنصورة. بشتغل على الجزء اللي الناس بتستخدمه فعلًا: قاعدة البيانات، والـAPI، والشاشة اللي الكاشير أو موظف الاستقبال بيقف قدامها طول اليوم.",
    "en": "I am Ramy, a backend and full-stack developer in Mansoura. I work on the part people actually use: the database, the API, and the screen the cashier or the receptionist stands in front of all day."
  },
  {
    "ar": "القواعد اللي مش ممكن تتكسر بتتكتب في قاعدة البيانات نفسها، والواجهة البرمجية بتتوثّق قبل ما تتبني، والاختبارات بتشتغل على السيرفر مش على الشاشة.",
    "en": "The rules that cannot be broken live in the database itself, the API is specified before it is built, and the tests run against the server rather than the screen."
  },
  {
    "ar": "والواجهة العربية نقطة قوة في الشغل، مش عنوان: العربية هي الأصل، والاتجاه من أول عنصر، والأرقام والمبالغ بالشكل اللي المصري بيقراه، والفاتورة العربية لازم تطلع من PDF مش عارف العربي.",
    "en": "The Arabic interface is a strength in the work, not the headline: Arabic is the original, direction is set from the first element, amounts read the way an Egyptian reads them, and an Arabic invoice has to come out of a PDF renderer that knows no Arabic at all."
  },
  {
    "ar": "وبكتب عربي وإنجليزي في نفس المنتج من غير نسختين تتباعدوا مع الوقت: محتوى واحد، وواجهتان.",
    "en": "And I write Arabic and English in the same product without two copies drifting apart: one body of content, two interfaces."
  }
] as Localized[],
  note: {
  "ar": "أغلب شغلي دلوقتي على Nexora، منصة تعلم مهارات الحاسوب اللي بتبنيها مع مطورين تانيين، وعلى InvoiceDesk.",
  "en": "Most of my work right now is Nexora, the computer-skills platform I am building with two other developers, and InvoiceDesk."
} as Localized,
};

export const contact = {
  index: {
  "ar": "04",
  "en": "04"
} as Localized,
  title: {
  "ar": "تواصل",
  "en": "Contact"
} as Localized,
  lead: {
  "ar": "عندك نظام محتاج يُبنى، أو نظام قائم محتاج يتظبط؟ ابعت سطرين عن الحالة اللي فيها، وأرد عليك بما يحتاجه الأمر قبل ما نبدأ.",
  "en": "Something that needs building, or an existing system that needs fixing? Send two lines about where it stands, and I will come back with what it takes before we start."
} as Localized,
  emailLabel: {
  "ar": "البريد",
  "en": "Email"
} as Localized,
  githubLabel: {
  "ar": "جيت هب",
  "en": "GitHub"
} as Localized,
  cta: {
  "ar": "ابعت بريد",
  "en": "Send an email"
} as Localized,
};

export type BackgroundEntry = {
  kind: 'education' | 'training' | 'employment';
  title: Localized;
  organisation: Localized;
  period: string;
  detail?: Localized;
};

/**
 * Education, training and prior employment: EMPTY ON PURPOSE.
 *
 * Nothing in this list has been supplied or verified, and the site prints
 * nothing for it while it is empty. Do not fill these in from guesswork: the
 * provenance rule in README.md says every line on the site must be something
 * the record can back. When a real entry exists, add it here with its
 * organisation, period and one line of detail; the About section renders them
 * in order, under the paragraphs above.
 */
export const background: BackgroundEntry[] = [];
