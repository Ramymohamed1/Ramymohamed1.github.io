# -*- coding: utf-8 -*-
"""All site copy, both languages. build.py renders this into static HTML."""

SITE = {
    "url": "https://ramymohamed1.github.io",
    "email": "ramyelkot9@gmail.com",
    "github": "https://github.com/Ramymohamed1",
    "name": {"ar": "رامي محمد", "en": "Ramy Mohamed"},
    "title": {
        "ar": "رامي محمد · مطوّر باك إند وفول ستاك",
        "en": "Ramy Mohamed · backend and full-stack developer",
    },
    "description": {
        "ar": "مطوّر باك إند وفول ستاك من المنصورة. أبني أنظمة كاملة على Node.js وTypeScript وPostgreSQL، من قاعدة البيانات والـAPI لحد آخر شاشة، والواجهات العربية والـRTL ميزة في الشغل.",
        "en": "Backend and full-stack developer in Mansoura, Egypt. I build complete systems on Node.js, TypeScript and PostgreSQL, from the database and the API to the final screen, with Arabic-first interfaces done right.",
    },
}

NAV = [
    {"href": "/#work", "label": {"ar": "أعمال", "en": "Work"}},
    {"href": "/#about", "label": {"ar": "عني", "en": "About"}},
    {"href": "/#contact", "label": {"ar": "تواصل", "en": "Contact"}},
]

HERO = {
    "eyebrow": {"ar": "مطوّر باك إند وفول ستاك · المنصورة، مصر", "en": "Backend and full-stack developer ·\u00a0Mansoura, Egypt"},
    "h1": {
        "ar": "أبني أنظمة كاملة، من قاعدة البيانات والـAPI لحد آخر شاشة.",
        "en": "I build complete systems, from the database and the API to the final screen.",
    },
    "lead": {
        "ar": "أشتغل على Node.js وTypeScript وPostgreSQL، وأبني الموديل والـAPI والشاشة اللي الناس بتستخدمها كل يوم. والواجهات العربية والـRTL ميزة في الشغل، مش تخصّص منفصل. والأنظمة اللي تحت دي شغّالة فعلًا: كاشير بيبيع في محل، وعيادة بتحجز بعربون، وفواتير بتطلع PDF عربي صح.",
        "en": "I work in Node.js, TypeScript and PostgreSQL: the data model, the API, and the screen people use every day. Arabic-first interfaces and correct RTL are a strength I bring to that work, not a separate speciality. The systems below are running: a cashier selling in a shop, a clinic taking deposits, invoices that print a correct Arabic PDF.",
    },
    "cta_primary": {"ar": "شوف الأعمال", "en": "See the work"},
    "cta_secondary": {"ar": "كلمني", "en": "Get in touch"},
    "facts": [
        {"k": {"ar": "الموقع", "en": "Based in"}, "v": {"ar": "المنصورة، مصر", "en": "Mansoura, Egypt"}},
        {"k": {"ar": "الأساس", "en": "Core stack"}, "v": {"ar": "Node.js · TypeScript · PostgreSQL", "en": "Node.js · TypeScript · PostgreSQL"}},
        {"k": {"ar": "التركيز", "en": "Focus"}, "v": {"ar": "الـAPI وقاعدة البيانات، ونظام كامل من الأول للآخر", "en": "APIs and data models, systems end to end"}},
    ],
}

WORK_HEAD = {
    "index": {"ar": "01", "en": "01"},
    "title": {"ar": "أعمال", "en": "Work"},
    "lead": {
        "ar": "سبعة أنظمة. كل واحد فيه المشكلة، واللي بنيته، وأصعب جزء، والنتيجة. الصور من التطبيق نفسه وقت التحميل، على الكمبيوتر والموبايل.",
        "en": "Seven systems. Each one has the problem, what I built, the hardest part, and the outcome. The screenshots are the running app at load time, on desktop and on a phone.",
    },
}

SKILLS = {
    "index": {"ar": "02", "en": "02"},
    "title": {"ar": "الأدوات", "en": "Stack"},
    "lead": {
        "ar": "اللي أستخدمه فعلًا في المشاريع اللي فوق، مش قائمة تمنّيات.",
        "en": "What the projects above actually use, not a wish list.",
    },
    "groups": [
        {
            "name": {"ar": "الباك إند", "en": "Backend"},
            "items": ["Node.js", "Express 5", "NestJS", "TypeScript", "REST APIs", "Zod", "JWT"],
        },
        {
            "name": {"ar": "البيانات", "en": "Data"},
            "items": ["PostgreSQL", "Prisma", "SQLite", "MongoDB / Mongoose", "Redis"],
        },
        {
            "name": {"ar": "الواجهة", "en": "Interface"},
            "items": ["HTML / CSS", "EJS server rendering", "React", "Service workers"],
        },
        {
            "name": {"ar": "الواجهات العربية", "en": "Arabic interfaces"},
            "items": ["Arabic type & RTL", "Bilingual content, one source", "Arabic in PDF"],
        },
        {
            "name": {"ar": "التشغيل", "en": "Delivery"},
            "items": ["Docker", "GitHub Actions", "OpenAPI", "Linux", "Render"],
        },
    ],
}

ABOUT = {
    "index": {"ar": "03", "en": "03"},
    "title": {"ar": "عني", "en": "About"},
    "paras": [
        {
            "ar": "أنا رامي، مطوّر باك إند وفول ستاك من المنصورة. شغلي بيبدأ من قاعدة البيانات والموديل، وبعدها الـAPI، وبعدها الشاشة اللي الكاشير أو موظف الاستقبال بيقف قدامها طول اليوم.",
            "en": "I am Ramy, a backend and full-stack developer in Mansoura. My work starts with the database and the data model, then the API, then the screen a cashier or a receptionist stands in front of all day.",
        },
        {
            "ar": "والواجهات العربية هي اللي بتميّز الشغل: مش ترجمة لواجهة إنجليزية، لكن العربية هي الأصل، والاتجاه من أول عنصر، والأرقام والمبالغ تُكتب بالشكل اللي المصري بيقراه، والفاتورة العربية لازم تطلع مرسومة صح في PDF لا يعرف العربية.",
            "en": "Arabic-first interfaces are what sets the work apart: not an English interface translated, but Arabic as the original, the direction set from the first element, numbers and amounts read the way an Egyptian reads them, and an Arabic invoice that has to come out correctly drawn in a PDF format that knows nothing about Arabic.",
        },
        {
            "ar": "وبكتب عربي وإنجليزي في نفس المنتج من غير نسختين تتباعدوا مع الوقت: محتوى واحد، وواجهتان.",
            "en": "And I write Arabic and English in the same product without two copies drifting apart: one body of content, two interfaces.",
        },
    ],
    "note": {
        "ar": "أغلب شغلي دلوقتي على Nexora، منصة تعلم مهارات الحاسوب اللي بتبنيها مع مطورين تانيين، وعلى InvoiceDesk.",
        "en": "Most of my work right now is Nexora, the computer-skills platform I am building with two other developers, and InvoiceDesk.",
    },
}

CONTACT = {
    "index": {"ar": "04", "en": "04"},
    "title": {"ar": "تواصل", "en": "Contact"},
    "lead": {
        "ar": "عندك نظام محتاج يُبنى، أو نظام قائم محتاج يتظبط؟ ابعت سطرين عن الحالة اللي فيها، وأرد عليك بما يحتاجه الأمر قبل ما نبدأ.",
        "en": "Something that needs building, or an existing system that needs fixing? Send two lines about where it stands, and I will come back with what it takes before we start.",
    },
    "email_label": {"ar": "البريد", "en": "Email"},
    "github_label": {"ar": "جيت هب", "en": "GitHub"},
    "cta": {"ar": "ابعت بريد", "en": "Send an email"},
}

FOOT = {
    "note": {
        "ar": "الصفحة مكتوبة بخط اليد: HTML وCSS وملف JavaScript صغير. لا إطار عمل، ولا خطوط من خادم حد تاني، ولا تحليلات.",
        "en": "This page is hand-written: HTML, CSS and one small JavaScript file. No framework, no fonts from anyone else's server, no analytics.",
    },
    "rights": {"ar": "رامي محمد", "en": "Ramy Mohamed"},
}

# --------------------------------------------------------------------------
# Projects. Facts only: every claim here is in the repository, the README, or
# the running app. `shots` is empty where no live URL exists.
# --------------------------------------------------------------------------

PROJECTS = [
    {
        "slug": "grocery-pos",
        "num": {"ar": "01", "en": "01"},
        "name": {"ar": "كاشير بقالة", "en": "Grocery POS"},
        "kicker": {"ar": "تشغيل محل", "en": "Shop operations"},
        "seo_title": {"ar": "كاشير بقالة · تشغيل محل · رامي محمد", "en": "Grocery POS · shop operations · Ramy Mohamed"},
        "tagline": {
            "ar": "محل بقالة مصري على نظام واحد: بيع بالباركود، ومخزون بيتحرك مع كل بيعة، وورديات بتقفل على درج متطابق، ومرتجعات، وآجل باسم العميل، وتقرير يومي.",
            "en": "An Egyptian grocery on one system: barcode selling, stock that moves with every sale, shifts that close on a reconciled drawer, returns, credit by customer, and a daily report.",
        },
        "year": "2026",
        "role": {"ar": "تصميم وتنفيذ كامل", "en": "Design and build, solo"},
        "status": {"ar": "يعمل الآن", "en": "Live"},
        "stack": ["Node.js 22", "node:sqlite", "Vanilla JS", "Service worker", "SQLite"],
        "links": [
            {"href": "https://grocery-pos-73ce.onrender.com/", "label": {"ar": "افتح الكاشير", "en": "Open the till"}, "kind": "live"},
        ],
        "private_note": {
            "ar": "المستودع خاص. الكود والـDEPLOY متاحين للمراجعة عند الطلب.",
            "en": "The repository is private. Code and deployment docs are available for review on request.",
        },
        "shots": {
            "desktop": "assets/shots/grocery-pos-desktop.webp",
            "mobile": "assets/shots/grocery-pos-mobile.webp",
            "alt": {
                "ar": "شاشة البيع في الكاشير: أربعة أصناف في السلة والإجمالي 213 جنيهًا",
                "en": "The sale screen: four lines in the cart, total 213 EGP",
            },
            "mobile_alt": {
                "ar": "نفس الشاشة على الموبايل: السلة فوق وأزرار الدفع الكبيرة تحت",
                "en": "The same screen on a phone: cart above, large payment buttons below",
            },
            "caption": {
                "ar": "شاشة البيع في النسخة المنشورة، وفيها 70 صنفًا مزروعًا للعرض.",
                "en": "The sale screen in the deployed build, with its 70 seeded demo products.",
            },
        },
        "problem": {
            "ar": "المحل الصغير بيبيع من الآلة، والآجل في دفتر، والمرتجع بلا فاتورة، والتقرير بيتكتب آخر اليوم. النتيجة إن صاحب المحل مش عارف فلوسه فين، والكاشير بيقف يسأل على سعر صنف.",
            "en": "A small shop sells from a machine, keeps credit in a notebook, takes returns without a receipt, and writes the day's report at closing. The owner cannot say where the money went, and the cashier stops to ask the price of an item.",
        },
        "built": [
            {
                "ar": "بيع بالباركود أو بالاسم، واختصارات لوحة مفاتيح (F1 باركود، F2 بحث، F3 نقدي، F5 آجل، Esc تفريغ السلة)، والكتابة 0.75* قبل الباركود تضرب الكمية.",
                "en": "Sale by barcode or name, with keyboard shortcuts (F1 barcode, F2 search, F3 cash, F5 credit, Esc clears the cart); typing 0.75* before a barcode multiplies the quantity.",
            },
            {
                "ar": "مرتجعات بتعرف أقصى كمية ممكن ترجعها (المباع ناقص اللي رجع قبل كده)، وآجل باسم العميل مع كشف حساب ودفعات.",
                "en": "Returns that know the maximum returnable quantity (sold minus already returned), and credit by customer name with a statement and payments.",
            },
            {
                "ar": "وردية بعُهدة تُفتح وتُقفل بالعدّ الفعلي، والنظام يحسب المتوقع ويوري الفرق زيادة أو عجز، وتقرير يومي قابل للطباعة.",
                "en": "A shift opened with a float and closed against the counted drawer, with the expected amount and the difference either way, plus a printable daily report.",
            },
            {
                "ar": "عطارة بالجرام وشرائح سعر بالوزن، وأجهزة بسيريال وضمان مدة، وسجل لتغيير الأسعار يبيّن مين غيّر السعر وامتى.",
                "en": "Spices sold by the gram with weight price tiers, appliances tracked by serial with a warranty period, and a price history that records who changed a price and when.",
            },
            {
                "ar": "البحث والبيع شغالين أوفلاين من كتالوج مخزّن على الجهاز، وفاتورة الأوفلاين تتزامن لوحدها لما الاتصال يرجع.",
                "en": "Search and sale work offline from a catalogue stored on the device, and an offline sale syncs by itself when the connection comes back.",
            },
        ],
        "hard": [
            {
                "ar": "القواعد اللي مش ممكن تتكسر مكتوبة في قاعدة البيانات نفسها: trigger يمنع بيع أو مرتجع أو دفعة بره وردية مفتوحة، وtrigger يمنع بيع أكتر من المخزون، وtrigger بيقارن المرتجع التراكمي بالمباع، وUNIQUE على السيريال، وCHECK إن إجمالي الفاتورة = مجموع سطورها. الشاشة مش هي اللي بتحمي الأرقام.",
                "en": "The rules that cannot be broken live in the database itself: a trigger refuses a sale, return or payment outside an open shift, another refuses selling more than the stock, another compares cumulative returns against what was sold, a UNIQUE index holds the serial, and a CHECK keeps the invoice total equal to its lines. The screen is not what protects the numbers.",
            },
            {
                "ar": "الفلوس أعداد صحيحة بالقروش، والكميات بالألف من الوحدة. مفيش float في أي مكان، فمافيش قرش بيضيع في التقريب.",
                "en": "Money is integer piasters and quantities are thousandths of a unit. There is no float anywhere, so no piaster disappears into rounding.",
            },
            {
                "ar": "الفاتورة الأوفلاين بتحمل client_uuid، فإعادة إرسالها آمنة: السيرفر بيرجّع نفس الفاتورة بدل ما يعمل واحدة تانية. ولو صنف اتباع أوفلاين وأكتر من كاشير باعوه في نفس الوقت، الفاتورة مش بتترفض: بتتسجل بتسوية مخزون باسم الكاشير والتقرير بيوري العدد.",
                "en": "An offline sale carries a client_uuid, so resending it is safe: the server returns the same invoice instead of making a second one. And if a line was sold offline while another cashier sold the same stock, the sale is not rejected: it is recorded with a stock adjustment in that cashier's name, and the report shows how many.",
            },
            {
                "ar": "السيرفر بيرفض يقلع لو قاعدة البيانات على مساحة هتتمسح (نفس جهاز الجذر)، وزرع البيانات التجريبية محتاج متغير صريح ومرفوض في الإنتاج، لأن قرص يقع مرة معناه محل بيخسر يومه.",
                "en": "The server refuses to boot when the database sits on a path that will be wiped (same root device), and seeding demo data needs an explicit flag that production rejects, because a disk that vanishes once means a shop loses its day.",
            },
        ],
        "outcome": [
            {
                "ar": "نسخة منشورة تعمل الآن وفيها 70 صنفًا و3 عملاء كبيانات عرض.",
                "en": "A deployed build that runs now, seeded with 70 products and 3 customers as demo data.",
            },
            {
                "ar": "سويتا اختبار على السيناريو الحقيقي: 61 فحصًا و102 فحص، صفر فشل، شغّلتهما بنفسي على الالتزام 06883f5 قبل النشر.",
                "en": "Two test suites against the real scenario: 61 checks and 102 checks, zero failures, run by me at commit 06883f5 before publishing.",
            },
        ],
    },
    {
        "slug": "invoicedesk",
        "num": {"ar": "02", "en": "02"},
        "name": {"ar": "InvoiceDesk", "en": "InvoiceDesk"},
        "kicker": {"ar": "فواتير ومستحقات", "en": "Invoicing and receivables"},
        "seo_title": {"ar": "InvoiceDesk · فواتير ومستحقات · رامي محمد", "en": "InvoiceDesk · invoicing and receivables · Ramy Mohamed"},
        "tagline": {
            "ar": "للفريلانسرز والأعمال الصغيرة: عملاء، وبنود، ومواعيد سداد، ورابط عام العميل يفتحه من غير حساب، وPDF بيطلع عربي صح.",
            "en": "For freelancers and small businesses: clients, line items, due dates, a public link the client opens with no account, and a PDF that comes out right in Arabic.",
        },
        "year": "2026",
        "role": {"ar": "تصميم وتنفيذ كامل", "en": "Design and build, solo"},
        "status": {"ar": "يعمل الآن", "en": "Live"},
        "stack": ["Express 5", "TypeScript", "Prisma", "PostgreSQL", "PDFKit", "Vitest"],
        "links": [
            {"href": "https://invoicedesk-8ezx.onrender.com/i/yN2_EMOvbb2g", "label": {"ar": "افتح فاتورة نموذجية", "en": "Open a sample invoice"}, "kind": "live"},
            {"href": "https://github.com/Ramymohamed1/invoicedesk", "label": {"ar": "الكود", "en": "Code"}, "kind": "code"},
        ],
        "shots": {
            "desktop": "assets/shots/invoicedesk-desktop.webp",
            "mobile": "assets/shots/invoicedesk-mobile.webp",
            "alt": {
                "ar": "صفحة فاتورة عامة: بيانات النشاط والعميل والبنود والإجمالي",
                "en": "A public invoice page: business details, client, line items and total",
            },
            "mobile_alt": {
                "ar": "صفحة الفاتورة على الموبايل",
                "en": "The invoice page on a phone",
            },
            "caption": {
                "ar": "الرابط العام لفاتورة INV-0002، مفتوح من غير تسجيل دخول.",
                "en": "The public link for invoice INV-0002, opened without signing in.",
            },
        },
        "problem": {
            "ar": "المستقل بيبعت الفاتورة صورة أو ملف وورد، والعميل بيرجع يسأل عن رقمها وحالتها. والأدوات الجاهزة إما إنجليزية الأول أو باشتراك شهري لحاجة بتتستخدم مرة في الشهر.",
            "en": "A freelancer sends an invoice as a photo or a Word file, and the client comes back asking for its number and whether it was paid. Off-the-shelf tools are English-first, or a monthly subscription for something used once a month.",
        },
        "built": [
            {
                "ar": "عملاء وفواتير ببنود وضريبة وترقيم لكل حساب (INV-0001، INV-0002…)، وحالة تتغيّر لوحدها إلى متأخرة في اليوم اللي بعد الاستحقاق.",
                "en": "Clients and invoices with line items, tax and per-account numbering (INV-0001, INV-0002...), with the status turning to overdue by itself the day after the due date.",
            },
            {
                "ar": "المسودة وحدها قابلة للتعديل أو الحذف، فالفاتورة المُرسلة تفضل زي ما العميل شافها.",
                "en": "Only a draft can be edited or deleted, so a sent invoice stays exactly as the client saw it.",
            },
            {
                "ar": "صفحة عامة /i/<id> بلا حساب، فيها زر تحميل PDF، وزر «دفعت الفاتورة» بيسجّل إقرارًا فقط؛ الفاتورة مش بتتحول لمدفوعة غير بتأكيدك.",
                "en": "A public /i/<id> page with no account, a PDF download, and an \"I have paid\" button that only records a claim; the invoice turns paid when you confirm it.",
            },
            {
                "ar": "إعدادات النشاط بتطبع على الفاتورة والـPDF: الاسم، الهاتف، العنوان، بادئة الترقيم، الرقم الضريبي، والشعار.",
                "en": "Business settings print on the invoice and the PDF: name, phone, address, numbering prefix, tax registration number and logo.",
            },
            {
                "ar": "وضع تجريبي: كل زائر بياخد مساحة خاصة به، فمافيش زائرين بيشوفوا فواتير بعض، وزر واحد يعيد بياناته.",
                "en": "A demo mode where each visitor gets a private workspace, so no two visitors see each other's invoices, and one button resets it.",
            },
        ],
        "hard": [
            {
                "ar": "الفاتورة العربية في PDF. PDFKit بيرسم الحروف زي ما بتديها له: لا بيوصلها ولا بيرتب السطر من اليمين. فبنيت طبقة نص: كل حرف بياخد شكله المتصل من أنواع الوصل في Unicode، والسطر بيتعاد ترتيبه بصريًا ويتكسر على عرض العمود، وكل مقطع بيترسم بالخط اللي عنده حروفه.",
                "en": "The Arabic invoice as a PDF. PDFKit draws the code points it is handed: it does not join them and does not order the line right to left. So I built the text layer: each letter takes its joined form from Unicode joining types, the line is reordered visually and wrapped to the column width, and each run is drawn in the font that has its glyphs.",
            },
            {
                "ar": "الفرق بين «العميل قال إنه دفع» و«الفاتورة مدفوعة»: الرابط العام ما ينفعش يقفل فاتورة، لأنه ممكن يتبعت لأي حد. الإقرار بيتسجل، والقرار بيفضل لصاحب الفاتورة.",
                "en": "The difference between \"the client says they paid\" and \"the invoice is paid\": a public link cannot settle an invoice, because a link can be forwarded to anyone. The claim is recorded and the decision stays with the invoice owner.",
            },
        ],
        "outcome": [
            {
                "ar": "نسخة منشورة على Render، والفاتورة اللي فوق فاتورة حقيقية من التشغيل.",
                "en": "A build deployed on Render; the invoice above is a real one from that running app.",
            },
            {
                "ar": "المستودع عام، وفيه اختبارات Vitest للـAPI.",
                "en": "The repository is public and carries Vitest tests for the API.",
            },
        ],
        "note": {
            "ar": "الرابط بيوجه للوحة التحكم، ولوحة التحكم بتحمي نفسها بحد لعدد المساحات التجريبية من نفس العنوان، فساعات بترد 429. رابط الفاتورة فوق مش متأثر.",
            "en": "The root URL leads to the dashboard, and the dashboard rate-limits demo workspaces per address, so it sometimes answers 429. The invoice link above is unaffected.",
        },
    },
    {
        "slug": "store-x",
        "num": {"ar": "03", "en": "03"},
        "name": {"ar": "Store X", "en": "Store X"},
        "kicker": {"ar": "متجر كامل", "en": "A whole store"},
        "tagline": {
            "ar": "متجر لمحل ملابس وأحذية وإلكترونيات، عربي أولًا، ولوحة إدارة بتدير الطلبات والمخزون.",
            "en": "A store for a clothing, footwear and electronics shop, Arabic-first, with an admin panel that runs orders and stock.",
        },
        "year": "2026",
        "role": {"ar": "تصميم وتنفيذ كامل", "en": "Design and build, solo"},
        "status": {"ar": "يعمل الآن", "en": "Live"},
        "stack": ["Express 5", "TypeScript", "EJS", "PostgreSQL", "No build step"],
        "links": [
            {"href": "https://store-x-yegz.onrender.com/", "label": {"ar": "افتح المتجر", "en": "Open the store"}, "kind": "live"},
            {"href": "https://github.com/Ramymohamed1/store-x", "label": {"ar": "الكود", "en": "Code"}, "kind": "code"},
        ],
        "shots": {
            "desktop": "assets/shots/store-x-desktop.webp",
            "mobile": "assets/shots/store-x-mobile.webp",
            "alt": {
                "ar": "الصفحة الرئيسية للمتجر بالعربية: شريط تنقل وقسم رئيسي وصورة منتج",
                "en": "The store's Arabic home page: navigation, hero and a product image",
            },
            "mobile_alt": {
                "ar": "نفس الصفحة على الموبايل",
                "en": "The same page on a phone",
            },
            "caption": {
                "ar": "المتجر المنشور بالعربية، لغته الافتراضية.",
                "en": "The deployed store in Arabic, its default language.",
            },
        },
        "problem": {
            "ar": "محل صغير بيبيع على فيسبوك: الطلبات في الرسائل، والمخزون في دفتر، والسعر بيتغيّر في التعليقات، ومفيش طريقة يعرف بيها صاحب المحل إيه اللي بيتباع.",
            "en": "A small shop selling through Facebook: orders in messages, stock in a notebook, prices changing in the comments, and no way for the owner to see what actually sells.",
        },
        "built": [
            {
                "ar": "صفحات مبنية على الخادم بقوالب EJS على PostgreSQL، بلا إطار عمل في المتصفح وبلا خطوة بناء.",
                "en": "Server-rendered pages from EJS templates on PostgreSQL, with no browser framework and no build step.",
            },
            {
                "ar": "أقسام وتصفية بسعر، وبحث، وصفحة منتج بمقاسات، وسلة محفوظة في قاعدة البيانات، وأكواد خصم.",
                "en": "Categories with a price filter, search, product pages with variants, a database-backed cart, and discount codes.",
            },
            {
                "ar": "دفع عند الاستلام أو تحويل InstaPay برقم مرجعي، وتتبّع الطلب برقمه ورقم الهاتف.",
                "en": "Cash on delivery or an InstaPay transfer with a reference number, and order lookup by order number and phone.",
            },
            {
                "ar": "حسابات عملاء برقم موبايل مصري يُخزَّن بصيغة E.164، ومفضلة، وتقييم للمشتري وحده، واستعادة كلمة السر بالبريد.",
                "en": "Customer accounts on an Egyptian mobile number stored in E.164, a saved wish list, ratings only a buyer can leave, and password reset by email.",
            },
            {
                "ar": "لوحة إدارة للطلبات والمخزون والأصناف والأقسام والعملاء وأكواد الخصم.",
                "en": "An admin panel for orders, stock, products, categories, customers and coupons.",
            },
        ],
        "hard": [
            {
                "ar": "العربية هي الأصل وبتضبط اتجاه الصفحة من أول عنصر، والإنجليزية بتتقرأ من نفس المحتوى مش من نسخة تانية بتتحدّث لوحدها. ده اللي بيمنع النسختين إنهم يبعدوا عن بعض بعد شهر.",
                "en": "Arabic is the original and sets the page direction from the first element; English is read from the same content rather than a second copy kept in step by hand. That is what stops the two versions drifting apart after a month.",
            },
            {
                "ar": "رقم الموبايل بيتخزن موحّدًا (+201012345678) مهما كتبه العميل، لأن كل شيء بعد كده (الدخول، الطلب، الاستعادة) بيعتمد على الرقم ده.",
                "en": "The mobile number is stored in one canonical form (+201012345678) whatever the customer typed, because everything after that (sign-in, orders, recovery) depends on that number.",
            },
            {
                "ar": "التحقق برسالة SMS لسه مش موجود: محتاج بوابة مدفوعة ومعرّف مرسل معتمد. الحقل موجود، والمسار كله بيمر من دالة واحدة، فإضافة الخطوة بعدين مش هتلمس أي شاشة.",
                "en": "SMS verification is not there yet: it needs a paid gateway and an approved sender ID. The field exists and the whole flow passes through one function, so adding the step later does not touch a single screen.",
            },
        ],
        "outcome": [
            {
                "ar": "المتجر شغال على رابط عام، وبيتعرض فيه المنتجات والأقسام والسلة والدفع.",
                "en": "The store runs at a public URL, with products, categories, cart and checkout working.",
            },
            {
                "ar": "لوحة الإدارة لسه على أنماطها القديمة، ونقلها لثيم المتجر خطوة قادمة ومكتوبة في المستودع.",
                "en": "The admin panel is still on its older stylesheet; porting it to the store theme is a next step and is written down in the repository.",
            },
        ],
    },
    {
        "slug": "nexora",
        "num": {"ar": "04", "en": "04"},
        "name": {"ar": "Nexora", "en": "Nexora"},
        "kicker": {"ar": "منصة تعليمية", "en": "Learning platform"},
        "tagline": {
            "ar": "منصة مهارات حاسوب تكيفية لمن هم بين 10 و18 سنة، مبنية على رسم بياني للمهارات وأدلة من سلوك المتعلّم.",
            "en": "An adaptive computer-skills platform for learners aged 10 to 18, built on a skill graph and evidence from what the learner actually does.",
        },
        "year": "2026",
        "role": {"ar": "الخادم ونموذج البيانات، مع مطوّرين اثنين", "en": "Server and data model, with two other developers"},
        "status": {"ar": "قيد البناء", "en": "In progress"},
        "stack": ["Express 5", "TypeScript", "PostgreSQL", "Prisma", "Redis", "Docker", "GitHub Actions"],
        "links": [
            {"href": "https://github.com/Ramymohamed1/Nexora", "label": {"ar": "الكود", "en": "Code"}, "kind": "code"},
        ],
        "shots": {},
        "no_shot_note": {
            "ar": "مفيش نسخة منشورة، فمفيش صورة. المنصة لسه بتتبني.",
            "en": "No deployed build, so no screenshot. The platform is still being built.",
        },
        "problem": {
            "ar": "مناهج الحاسوب للمراهقين بتدار بورقة وقلم: مفيش حد عارف الطالب أتقن أنهي مهارة فعلًا، ولا فين اتلخبط، ولا إيه اللي يفعله بعد كده.",
            "en": "Computer-skills curricula for teenagers run on paper: nobody knows which skill a student actually mastered, where they got stuck, or what they should do next.",
        },
        "built": [
            {
                "ar": "رسم بياني للمهارات: مجالات وكفاءات ومهارات ومتطلبات سابقة، وأنشطة مرتبطة بكل مهارة.",
                "en": "A skill graph: domains, competencies, skills and prerequisites, with activities attached to each skill.",
            },
            {
                "ar": "أنشطة من أربعة أنواع (تدريب، اختبار، بديل، محاكاة) مع تلميحات ومفاهيم خاطئة شائعة لكل نشاط.",
                "en": "Four kinds of activity (practice, quiz, alternative, simulation), each with hints and the misconceptions it is built to catch.",
            },
            {
                "ar": "محاولات المتعلّم بتتحول إلى إتقان لكل مهارة، ومنها توصيات وفجوات تعلّم.",
                "en": "A learner's attempts turn into mastery per skill, and from that into recommendations and learning gaps.",
            },
            {
                "ar": "ربط ولي الأمر بكود يمر بثلاث خطوات (طلب الطالب، موافقة ولي الأمر، تأكيد الطالب)، واشتراكات وأحداث دفع من Paymob.",
                "en": "A parent link with a three-step code flow (student requests, parent approves, student confirms), plus subscriptions and Paymob payment events.",
            },
            {
                "ar": "عقد OpenAPI مولَّد ومحفوظ في المستودع، وDocker Compose لـPostgreSQL وRedis، وتكامل مستمر يشغّل الترحيلات والبذور على قاعدة حقيقية.",
                "en": "A generated OpenAPI contract checked into the repository, Docker Compose for PostgreSQL and Redis, and CI that runs the migrations and seeds against a real database.",
            },
        ],
        "hard": [
            {
                "ar": "مفاتيح الإجابات بتعيش جوّه حمولة النشاط نفسه، فلازم كل نقطة نهاية للطالب تشيلها قبل ما ترد. أي endpoint جديد بينسى ده بيكشف الامتحان.",
                "en": "Answer keys live inside the activity payload itself, so every student-facing endpoint has to strip them before it answers. Any new endpoint that forgets this leaks the quiz.",
            },
            {
                "ar": "قاعدة الوصول المدفوع مكتوبة مرة واحدة: اشتراك فعّال أو ملغي ولسه متجدد. والقاعدة إن التلميحات ممنوعة على الاختبار والتشخيص والتحدي، قاعدة بترفضها قاعدة البيانات نفسها، مش الشاشة.",
                "en": "The paid-access rule is written once: a subscription that is active or cancelled and still renewing. And hints are forbidden on quizzes, diagnostics and challenges, a rule the database refuses, not the screen.",
            },
            {
                "ar": "نموذج البيانات نفسه: 33 جدولًا مترابطًا (مهارات، متطلبات، محاولات، إتقان، توصيات، أولياء أمور، اشتراكات، أحداث دفع، سجل تدقيق). أي تغيير في المهارات بيمس 33 مكانًا، فالمخطط هو التصميم.",
                "en": "The data model itself: 33 related tables (skills, prerequisites, attempts, mastery, recommendations, parents, subscriptions, payment events, audit log). A change to how skills work touches all of them, so the schema is the design.",
            },
        ],
        "outcome": [
            {
                "ar": "محتوى المنهج مبذور: مجال واحد، 3 كفاءات، 8 مهارات، 19 درسًا، 388 نشاطًا، 513 تلميحًا، 42 مفهومًا خاطئًا.",
                "en": "The curriculum is seeded: 1 domain, 3 competencies, 8 skills, 19 lessons, 388 activities, 513 hints, 42 misconceptions.",
            },
            {
                "ar": "بيانات عرض بحجم حقيقي: 5,000 طالب و4,359 ولي أمر و820 اشتراكًا و1,091 حدث دفع، كلها وهمية، وكلها على example.com.",
                "en": "Demo data at real scale: 5,000 students, 4,359 parents, 820 subscriptions and 1,091 payment events, all fictional and all on example.com.",
            },
        ],
    },
    {
        "slug": "dental-clinic",
        "num": {"ar": "05", "en": "05"},
        "name": {"ar": "عيادة أسنان", "en": "Dental clinic"},
        "kicker": {"ar": "حجز وعربون", "en": "Booking and deposits"},
        "tagline": {
            "ar": "حجز مواعيد عيادة أسنان مع عربون يُسترد أو يُحتجز بقاعدة واضحة، وشاشة لموظف الاستقبال.",
            "en": "Dental appointment booking with a deposit that is refunded or kept by a stated rule, plus the receptionist's screen.",
        },
        "year": "2026",
        "role": {"ar": "تصميم وتنفيذ كامل", "en": "Design and build, solo"},
        "status": {"ar": "نموذج عرض", "en": "Demo"},
        "stack": ["Node.js", "Express", "SQLite", "Server-rendered views", "node:test"],
        "links": [],
        "shots": {},
        "private_note": {
            "ar": "المستودع خاص، والعيادة والأطباء والأسعار كلها بيانات وهمية للعرض. مفيش فلوس حقيقية ولا مزوّد دفع بيتواصل معاه.",
            "en": "The repository is private. The clinic, doctors and prices are fictional demo data. No real money moves and no payment provider is contacted.",
        },
        "no_shot_note": {
            "ar": "مفيش نسخة منشورة، فمفيش صورة. النموذج بيشتغل محليًا بأمر واحد.",
            "en": "No deployed build, so no screenshot. The demo runs locally with one command.",
        },
        "problem": {
            "ar": "العيادة بتحجز بالتليفون، والعربون بيتحوّل على InstaPay بلا إثبات، والإلغاء في آخر ساعة بيسيب كرسي فاضي وفلوس معلّقة.",
            "en": "The clinic books by phone, the deposit moves over InstaPay with no proof, and a cancellation in the last hour leaves an empty chair and money in limbo.",
        },
        "built": [
            {
                "ar": "حجز في أربع خطوات، الفتحة بتتحجز من لحظة اختيار الموعد مش من خطوة الدفع، والمبلغ بيبان من الخطوة التانية.",
                "en": "A four-step booking where the slot is held from the moment it is picked, not at the payment step, and the amount is shown from step two.",
            },
            {
                "ar": "حالة العربون: أُنشئ، قيد المعالجة، مدفوع، فاشل، استرداد معلّق، ومسترد، وكل انتقال بيتسجل في سجل الأحداث.",
                "en": "Deposit states: initiated, processing, paid, failed, refund pending, refunded, with every transition written to an event log.",
            },
            {
                "ar": "شاشة الاستقبال: أجندة اليوم بشرائح الحجز والعربون، ملف المريض، وخريطة الأسنان.",
                "en": "The reception screen: the day's agenda with booking and deposit chips, the patient file, and a tooth chart.",
            },
            {
                "ar": "شاشة للمريض يدير بيها حجزه بالكود ورقم الهاتف، ويعيد الجدولة قبل الموعد بساعتين.",
                "en": "A patient screen to manage a booking with the code and phone number, and to reschedule up to two hours before the appointment.",
            },
            {
                "ar": "الموقع التعريفي للعيادة بيتولّد من مولد وصفحات، والـAPI هو المنتج: الصفحات بتعرض اللي الـAPI بيرجّعه ولا تقرر فلوس ولا حالة.",
                "en": "The clinic's public site is generated output from a generator and its data; the API is the product, and the pages render what it returns without deciding money or state.",
            },
        ],
        "hard": [
            {
                "ar": "الحجز مش بيتأكد غير بحدث دفع مُتحقَّق منه، مش بنداء من المتصفح. وده الفرق بين نظام يقبل عربون ونظام بيصدّق أي حد بيقول إنه دفع.",
                "en": "A booking is confirmed only by a verified payment event, not by a call from the browser. That is the difference between a system that takes a deposit and one that believes anyone who says they paid.",
            },
            {
                "ar": "نافذة الاسترداد بتتقاس من أول موعد حجزه المريض، مش من الموعد الحالي. تأجيل الموعد بينقل الحجز ويسيب المرساة، فمفيش حد بيحوّل إلغاء متأخر إلى استرداد كامل بتأجيله شهر.",
                "en": "The refund window is measured from the first appointment the patient booked, not the current one. Rescheduling moves the booking and keeps the anchor, so nobody turns a late cancellation into a full refund by moving it a month out.",
            },
            {
                "ar": "الفتحة بتتاخد في نفس المعاملة اللي بتحرر القديمة، فإعادة الجدولة اللي بتفشل بتسيب الحجز الأصلي سليم. والشبكة بخطوة 30 دقيقة، والخدمة اللي مدتها 45 دقيقة بتاخد خليتين وتهدر 15.",
                "en": "New cells are claimed in the same transaction that releases the old ones, so a failed reschedule leaves the original booking intact. The grid step is 30 minutes, so a 45-minute service claims two cells and wastes 15.",
            },
            {
                "ar": "كود الحجز من مولّد أرقام عشوائية آمن (32^8 احتمالًا)، والكود لوحده مش كفاية: إدارة الحجز محتاجة رقم الهاتف معاه. وبيانات المريض بتتحفظ على الحجز لحد ما العربون يتأكد، فمحدش يقدر يعرف إن رقمًا ما مسجل عند العيادة بمجرد إنه كتبه.",
                "en": "Booking codes come from a CSPRNG (32^8 possibilities), and a code alone is not enough: managing a booking also needs the phone number. Patient details stay on the booking until a deposit is verified, so nobody can detect that a phone number is registered by typing it.",
            },
        ],
        "outcome": [
            {
                "ar": "نموذج شغال بالكامل: حجز، عربون، أجندة، ملف مريض، وإعادة جدولة.",
                "en": "A complete working demo: booking, deposit, agenda, patient file and rescheduling.",
            },
            {
                "ar": "39 اختبارًا على المنطق الحسّاس: الفتحات، التزامن، حالات العربون، قواعد الاسترداد، والتشديد.",
                "en": "39 tests over the sensitive logic: slots, concurrency, deposit states, refund rules and hardening.",
            },
        ],
    },
    {
        "slug": "tazakr",
        "num": {"ar": "06", "en": "06"},
        "name": {"ar": "تذكّر", "en": "Tazakr"},
        "kicker": {"ar": "تطبيق ويب مثبَّت", "en": "Installable web app"},
        "tagline": {
            "ar": "أذكار الصباح والمساء بمصادرها، وورد قرآن يومي بيفتكر صفحتك، ومواقيت صلاة محسوبة على جهازك.",
            "en": "Morning and evening adhkar with their sources, a daily Quran portion that remembers your page, and prayer times computed on your own device.",
        },
        "year": "2026",
        "role": {"ar": "تصميم وتنفيذ كامل", "en": "Design and build, solo"},
        "status": {"ar": "يعمل الآن", "en": "Live"},
        "stack": ["Vanilla JS", "Service worker", "Offline storage", "GitHub Pages"],
        "links": [
            {"href": "https://ramymohamed1.github.io/tazakr/", "label": {"ar": "افتح التطبيق", "en": "Open the app"}, "kind": "live"},
            {"href": "https://github.com/Ramymohamed1/tazakr", "label": {"ar": "الكود", "en": "Code"}, "kind": "code"},
        ],
        "shots": {
            "desktop": "assets/shots/tazakr-desktop.webp",
            "mobile": "assets/shots/tazakr-mobile.webp",
            "alt": {
                "ar": "الشاشة الرئيسية: الذكر القادم، ومواقيت الصلاة للمنصورة، وبطاقات الأذكار والورد",
                "en": "The home screen: the next dhikr, prayer times for Mansoura, and cards for adhkar and the daily portion",
            },
            "mobile_alt": {
                "ar": "الشاشة الرئيسية على الموبايل",
                "en": "The home screen on a phone",
            },
            "caption": {
                "ar": "الشاشة الرئيسية بعد اختيار المنصورة، والمواقيت محسوبة على الجهاز.",
                "en": "The home screen after choosing Mansoura, with prayer times computed on the device.",
            },
        },
        "problem": {
            "ar": "تطبيقات الأذكار إما إعلانات، أو بتفتح على النت، أو بتنسى وردك. واللي بيقرأ كل يوم عايز يفتح، يقرأ، ويعرف فاضل له إيه.",
            "en": "Adhkar apps are either full of ads, need a connection, or forget where you stopped. Someone reading every day wants to open it, read, and know what is left.",
        },
        "built": [
            {
                "ar": "أذكار الصباح والمساء بمصادرها، وعدّاد لكل ذكر، وبطاقة للذكر القادم.",
                "en": "Morning and evening adhkar with their sources, a counter per dhikr, and a card for the next one.",
            },
            {
                "ar": "ورد قرآن يومي بيفتكر الصفحة اللي وقفت عندها، مع المصحف كامل (604 صفحات).",
                "en": "A daily Quran portion that remembers the page you stopped on, with the full mushaf (604 pages).",
            },
            {
                "ar": "مواقيت صلاة محسوبة على الجهاز لـ1,636 مدينة (منها 134 مدينة مصرية)، بلا خدمة خارجية.",
                "en": "Prayer times computed on the device for 1,636 cities (134 of them in Egypt), with no external service.",
            },
            {
                "ar": "بيعمل بلا إنترنت بعد أول زيارة، وبيتثبت على الشاشة الرئيسية، والخطوط والبيانات كلها من الموقع نفسه.",
                "en": "Works offline after the first visit, installs to the home screen, and loads its fonts and data from the same site.",
            },
        ],
        "hard": [
            {
                "ar": "حساب المواقيت بنفسه على الجهاز: مفيش API، لأن التطبيق لازم يفتح في الفجر وفي مكان مقطوع فيه النت. الحساب بيعتمد على إحداثيات المدينة والمنطقة الزمنية بتاعتها، والتوقيت المعروض هو توقيت المدينة اللي اخترتها مش توقيت الجهاز.",
                "en": "Computing the times on the device itself: no API, because the app has to open at dawn and in a place with no connection. The calculation uses the city's coordinates and its own timezone, and the clock shown is the chosen city's, not the phone's.",
            },
            {
                "ar": "الأوفلاين: service worker بيخزن الأصول والبيانات، والاختيار نفسه محفوظ على الجهاز، فالتطبيق بيفتح ويشتغل بعد أول زيارة.",
                "en": "Offline: a service worker caches the assets and the data, and the chosen city is stored on the device, so the app opens and works after the first visit.",
            },
            {
                "ar": "العربية في واجهة كاملة: خط عربي محمّل من الموقع، واتجاه من أول عنصر، وأرقام تُعرض كما تُقرأ.",
                "en": "Arabic across the whole interface: a font served from the site, direction from the first element, and numbers shown the way they are read.",
            },
        ],
        "outcome": [
            {
                "ar": "منشور على GitHub Pages، وبيتثبت على الشاشة الرئيسية زي أي تطبيق.",
                "en": "Deployed on GitHub Pages, and it installs to the home screen like any app.",
            },
            {
                "ar": "الصور فوق من النسخة المنشورة، بعد اختيار مدينة.",
                "en": "The screenshots above are the deployed build, after picking a city.",
            },
        ],
    },
    {
        "slug": "reservation-api",
        "num": {"ar": "07", "en": "07"},
        "name": {"ar": "حجز طاولات المطاعم", "en": "Restaurant reservations API"},
        "kicker": {"ar": "واجهة برمجية مع فريق", "en": "API, with a team"},
        "tagline": {
            "ar": "واجهة برمجية لحجز الطاولات: سعة لكل فترة، تحقق من الهاتف برمز، وتحديثات بتوصل للمتصفح فورًا.",
            "en": "A booking API: capacity per slot, phone verification with a code, and updates that reach the browser the moment they happen.",
        },
        "year": "2026",
        "role": {"ar": "ثلاث وحدات داخل مشروع فريق", "en": "Three modules inside a team project"},
        "status": {"ar": "مع فريق", "en": "Team project"},
        "stack": ["NestJS", "TypeScript", "PostgreSQL", "TypeORM", "Redis", "Socket.IO"],
        "links": [
            {"href": "https://github.com/Ramymohamed1/restaurant-reservation-api", "label": {"ar": "الكود", "en": "Code"}, "kind": "code"},
        ],
        "shots": {},
        "no_shot_note": {
            "ar": "مفيش نسخة منشورة، فمفيش صورة: ده API مش واجهة.",
            "en": "No deployed build and no screenshot: this is an API, not an interface.",
        },
        "problem": {
            "ar": "المطعم بيحجز بالتليفون على ورق، فالفترة اللي فيها 8 كراسي بتتقفل وهي فاضية، والعميل بيسأل عن حجز محدش شايفه.",
            "en": "A restaurant books by phone on paper, so a slot with eight covers gets closed while it is empty, and a guest asks about a booking nobody can see.",
        },
        "built": [
            {
                "ar": "وحدة التصنيفات كاملة: الكيان والـDTOs والخدمة والكونترولر، مع إعداد رفع الصور على Cloudinary اللي بتحتاجه.",
                "en": "The categories module end to end: entity, DTOs, service and controller, with the Cloudinary upload setup it needs.",
            },
            {
                "ar": "نهايتا تعديل الحجز وحذفه، وبثّ الحدثين لكل من فاتح الصفحة عبر WebSocket بدل انتظار إعادة تحميل.",
                "en": "Reservation update and delete endpoints, with both events pushed to everyone with the page open over WebSocket instead of waiting for a reload.",
            },
            {
                "ar": "إصلاح توليد الفترات وفحص الإتاحة: كان بيعرض فترات محجوزة على إنها متاحة، وبقى يستبعد المحجوز فعلًا.",
                "en": "A fix to slot generation and the availability check: it was offering already-booked slots as free, and now excludes what is booked.",
            },
        ],
        "hard": [
            {
                "ar": "السعة: الفترة مش رقم في عمود، هي مجموع حجوزات متداخلة عليها، والتحديث لازم يوصل لكل عميل مفتوح في نفس اللحظة اللي الحجز بيتغير فيها. الاثنان مع بعض هما المشكلة، مش أي واحد فيهم.",
                "en": "Capacity: a slot is not a number in a column, it is the sum of the bookings that overlap it, and a change has to reach every open client at the moment the booking changes. The two together are the problem, not either one.",
            },
        ],
        "outcome": [
            {
                "ar": "المستودع نسخة من مشروع الفريق (رخصة MIT)، وفيه ثلاثة التزامات بتاعتي موثّقة بروابط.",
                "en": "The repository is a fork of the team project (MIT), carrying my three commits with links to each.",
            },
            {
                "ar": "المشروع بيشتغل على PostgreSQL وRedis، وبيتحقق من الهاتف بـTwilio.",
                "en": "The project runs on PostgreSQL and Redis, and verifies phones through Twilio.",
            },
        ],
    },
]

# Order on the home page follows the list above.
