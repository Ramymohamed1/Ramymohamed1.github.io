/* The work list. One entry per project — index.html renders this file.
 *
 * To add a project: copy an entry, change the fields, done. Nothing else to touch.
 * Fields:
 *   id         slug, only used to find the entry
 *   name       "Name", or { ar, en } when the two differ
 *   published  false keeps the entry in this file but off the page (use it for
 *              something with no public link yet). Set it to true, add the link
 *              to `links`, and it appears, numbered, in this order.
 *   live       true puts the dot next to the state label
 *   state      { ar, en } the small label: "Live", "In progress", "Soon"
 *   what       { ar, en } one paragraph: what it does
 *   hard       { ar, en } one paragraph: the part that was actually hard
 *   tech       array of short strings, drawn as chips
 *   links      array of { href, label: { ar, en } } — only links that resolve
 *   note       optional { ar, en } small line under the links
 *
 * Order in this array is the order on the page; the numbers are generated.
 */
window.PROJECTS = [
  {
    "id": "invoicedesk",
    "name": "InvoiceDesk",
    "published": true,
    "live": true,
    "state": {
      "ar": "يعمل الآن",
      "en": "Live"
    },
    "what": {
      "ar": "تطبيق فواتير للمستقلين: عملاء، وفواتير ببنود وضريبة، ورابط عام يفتحه العميل بلا حساب، والفاتورة نفسها PDF بالعربية أو الإنجليزية.",
      "en": "An invoicing app for freelancers: clients, invoices with line items and tax, a public link a client opens without an account, and the same invoice as a PDF in Arabic or English."
    },
    "hard": {
      "ar": "الفاتورة العربية في PDF. PDFKit يرسم الحروف كما تُعطى له: لا يوصلها ولا يرتب السطر من اليمين. فبنيتُ طبقة النص بنفسي: كل حرف يأخذ شكله المتصل من أنواع الوصل في Unicode، والسطر يُعاد ترتيبه بصريًا ويُكسر على عرض العمود، وكل مقطع يُرسم بالخط الذي يملك حروفه، نسخ عربي للنص العربي وهيلفيتيكا للأرقام.",
      "en": "Arabic invoices as PDF. PDFKit draws the code points it is handed: no letter shaping, no right-to-left order. So I built the text layer: each letter takes its joined form from Unicode joining types, the line is reordered visually and wrapped to the column width, and each run is drawn in the font that has its glyphs, a Naskh face for Arabic and Helvetica for numbers."
    },
    "tech": [
      "Express 5",
      "TypeScript",
      "Prisma",
      "PostgreSQL",
      "PDFKit",
      "Vitest"
    ],
    "links": [
      {
        "href": "https://invoicedesk-8ezx.onrender.com/i/yN2_EMOvbb2g",
        "label": {
          "ar": "افتح فاتورة نموذجية",
          "en": "Open a sample invoice"
        }
      },
      {
        "href": "https://github.com/Ramymohamed1/invoicedesk",
        "label": {
          "ar": "الكود",
          "en": "Code"
        }
      }
    ],
    "note": {
      "ar": "استضافة مجانية: أول تحميل قد يتأخر دقيقة.",
      "en": "Free hosting: the first load can take a minute."
    }
  },
  {
    "id": "store-x",
    "name": "Store X",
    "published": true,
    "live": true,
    "state": {
      "ar": "يعمل الآن",
      "en": "Live"
    },
    "what": {
      "ar": "متجر كامل، لا واجهة فقط: خادم Express بـTypeScript، وصفحات تُبنى على الخادم بقوالب EJS، وقاعدة PostgreSQL مباشرة، وفوقها واجهة عربية أول بنسخة إنجليزية مطابقة. وفيه أقسام وسلة ومفضلة وتتبّع طلب ولوحة إدارة.",
      "en": "A whole store, not just pages: an Express server in TypeScript, pages built on the server from EJS templates, a PostgreSQL database used directly, and an Arabic-first storefront with a mirrored English version. It has categories, a cart, a wishlist, order tracking and an admin panel."
    },
    "hard": {
      "ar": "العربية هي الأصل وتضبط اتجاه الصفحة من أول عنصر، والإنجليزية تُقرأ من نفس المحتوى لا من نسخة ثانية تُحدَّث وحدها. والاتجاه التالي أن يغيّر الثيم المتجر كله من نفس الرموز، لا من ملف أنماط منفصل لكل شكل.",
      "en": "Arabic is the original and sets the direction of the page from the first element; English reads the same content rather than a second copy kept in step by hand. The direction from there is for a theme to restyle the whole store from the same tokens, not from a separate stylesheet per look."
    },
    "tech": [
      "Express 5",
      "TypeScript",
      "PostgreSQL",
      "EJS",
      "RTL"
    ],
    "links": [
      {
        "href": "https://store-x-yegz.onrender.com",
        "label": {
          "ar": "افتح المتجر",
          "en": "Open the store"
        }
      },
      {
        "href": "https://github.com/Ramymohamed1/store-x",
        "label": {
          "ar": "الكود",
          "en": "Code"
        }
      }
    ],
    "note": {
      "ar": "استضافة مجانية: أول تحميل قد يتأخر دقيقة.",
      "en": "Free hosting: the first load can take a minute."
    }
  },
  {
    "id": "todoapp",
    "name": "Todoapp",
    "published": true,
    "live": false,
    "state": {
      "ar": "واجهة وخادم",
      "en": "Client + server"
    },
    "what": {
      "ar": "تطبيق مهام كامل في مستودع واحد: واجهة React وواجهة خلفية Express على MongoDB. مشاريع، ومهام لها موعد وأولوية ووسوم، وتصفية وبحث وترتيب، ولوحة إحصاءات.",
      "en": "A full todo app in one repo: a React client and an Express API on MongoDB. Projects, todos with a due date, priority and tags, filtering, search and sorting, and a stats dashboard."
    },
    "hard": {
      "ar": "كل قراءة وكتابة تبقى داخل حساب صاحبها، والاختبارات تُثبت ذلك: مستخدم ثانٍ لا يرى مهام الأول، ويحصل على 404 إن طلب واحدة بمعرّفها مباشرة. والدخول برمز وصول قصير العمر مع رمز تحديث يُستبدل في كل استخدام ويُخزَّن مُجزَّأً.",
      "en": "Every read and write stays inside the account that owns it, and the tests prove it: a second user sees none of the first user's todos and gets a 404 if they ask for one by its id. Sign-in uses a short-lived access token with a refresh token that rotates on every use and is stored hashed."
    },
    "tech": [
      "Express 5",
      "TypeScript",
      "MongoDB",
      "React 18",
      "Vite",
      "Vitest"
    ],
    "links": [
      {
        "href": "https://todo-app-mpn1.onrender.com/",
        "label": {
          "ar": "افتح التطبيق",
          "en": "Open the app"
        }
      },
      {
        "href": "https://github.com/Ramymohamed1/todo-app",
        "label": {
          "ar": "الكود",
          "en": "Code"
        }
      }
    ],
    "note": {
      "ar": "استضافة مجانية: أول تحميل قد يتأخر دقيقة.",
      "en": "Free hosting: the first load can take a minute."
    }
  },
  {
    "id": "tazakr",
    "name": {
      "ar": "تذكّر",
      "en": "Tazakr"
    },
    "published": true,
    "live": true,
    "state": {
      "ar": "يعمل الآن",
      "en": "Live"
    },
    "what": {
      "ar": "أذكار الصباح والمساء بمصادرها، وورد قرآن يومي يتذكّر موضعك، ومواقيت صلاة محسوبة لـ 1,636 مدينة مصرية.",
      "en": "Morning and evening adhkar with their sources, a daily Quran portion that remembers where you stopped, and prayer times computed for 1,636 Egyptian cities."
    },
    "hard": {
      "ar": "مواقيت الصلاة تُحسب على الجهاز نفسه بلا خدمة خارجية، والموقع يعمل بلا إنترنت بعد أول زيارة، ويُثبَّت على الشاشة الرئيسية.",
      "en": "Prayer times are computed on the device with no outside service, the site keeps working offline after the first visit, and it installs to the home screen."
    },
    "tech": [
      "JavaScript",
      "Service worker",
      "Offline storage",
      "On-device prayer times"
    ],
    "links": [
      {
        "href": "https://ramymohamed1.github.io/tazakr/",
        "label": {
          "ar": "افتح الموقع",
          "en": "Open the site"
        }
      },
      {
        "href": "https://github.com/Ramymohamed1/tazakr",
        "label": {
          "ar": "الكود",
          "en": "Code"
        }
      }
    ],
    "note": null
  },
  {
    "id": "restaurant-reservation",
    "name": {
      "ar": "حجز طاولات المطاعم",
      "en": "Restaurant reservation"
    },
    "published": true,
    "live": false,
    "state": {
      "ar": "مع فريق",
      "en": "With a team"
    },
    "what": {
      "ar": "واجهة برمجية لحجز طاولات المطاعم: سعة كل فترة زمنية، وتحقّق من رقم الهاتف برمز، وتحديثات تصل للمتصفح مباشرة. بُني مع فريق مطوّرين، وهذا نصيبي منه: وحدة التصنيفات كاملة، ونهايتا تعديل الحجز وحذفه مع بثّهما لكل من فتح الصفحة، وإصلاح توليد الفترات وفحص الإتاحة.",
      "en": "An API for booking restaurant tables: capacity per time slot, phone verification with a code, and updates pushed to the browser live. Built with a team of developers. My part was the categories module end to end, the reservation update and delete endpoints with their live push, and the fix to slot generation and the availability check."
    },
    "hard": {
      "ar": "الفترات: كان المولّد يعرض فترات محجوزة على أنها متاحة. أصلحتُ التوليد وفحص الإتاحة بحيث يُستبعد ما حُجز فعلًا، وربطتُ التعديل والحذف ببثّ فوري لكل من فتح الصفحة بدل انتظار إعادة تحميلها.",
      "en": "Slots: the generator was offering already-booked slots as free. I corrected the generation and the availability check so what is booked is excluded, and wired update and delete to a live push for everyone with the page open instead of waiting for a reload."
    },
    "tech": [
      "NestJS",
      "TypeScript",
      "PostgreSQL",
      "Redis",
      "Socket.IO",
      "Cloudinary"
    ],
    "links": [
      {
        "href": "https://github.com/Ramymohamed1/restaurant-reservation-api",
        "label": {
          "ar": "الكود",
          "en": "Code"
        }
      }
    ],
    "note": null
  },
  {
    "id": "burger-rush",
    "name": {
      "ar": "Burger Rush",
      "en": "Burger Rush"
    },
    "published": false,
    "live": true,
    "state": {
      "ar": "قريبًا",
      "en": "Soon"
    },
    "what": {
      "ar": "لعبة إدارة مطعم برجر ثلاثية الأبعاد تعمل في المتصفح: أنت من يقف على الشواية ويجهّز الطلب ويمشيه للزبون على الترابيزة. مبنية بـthree.js بلا خطوة بناء، باللمس والفأرة على الهاتف والحاسوب، بلا تسجيل ولا خادم.",
      "en": "A 3D burger-restaurant game that runs in the browser: you stand at the grill, build the order and walk it to the customer's table. Built with three.js and no build step, touch and mouse on phone and desktop, no login and no server."
    },
    "hard": {
      "ar": "التحكم من الهاتف أولًا: عصا افتراضية وزر واحد، والكاميرا تتبع الشخصية بدل ما تعرض المحل كله، والحفظ في المتصفح يبقى بعد الريفريش.",
      "en": "Phone-first controls: a virtual stick and one action button, a camera that follows the character instead of showing the whole shop, and progress kept in the browser so it survives a refresh."
    },
    "tech": [
      "three.js",
      "JavaScript",
      "WebGL",
      "No build step"
    ],
    "links": [],
    "note": null
  }
];
