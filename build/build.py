# -*- coding: utf-8 -*-
"""Render the static site from content.py. No dependencies beyond the stdlib."""

import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
URL = C.SITE["url"]
ROLE = C.SITE["title"]["en"]  # "Ramy Mohamed · backend and full-stack developer"


def esc(s):
    return html.escape(s, quote=True)


def pair(value, tag="span", cls=None, lang_attr=True):
    """One bilingual string as two spans."""
    if isinstance(value, str):
        return esc(value)
    classes = f' class="{cls}"' if cls else ""
    lang = ' lang="ar"' if lang_attr else ""
    lang2 = ' lang="en"' if lang_attr else ""
    return (
        f"<{tag}{classes}{lang}>{esc(value['ar'])}</{tag}>"
        f"<{tag}{classes}{lang2}>{esc(value['en'])}</{tag}>"
    )


def inline(value):
    return f'<span class="ar" lang="ar">{esc(value["ar"])}</span><span class="en" lang="en">{esc(value["en"])}</span>'


def head(title, description, rel, canonical, og_title=None, og_desc=None, extra="",
         title_ar="", title_en="", desc_ar="", desc_en=""):
    og_title = og_title or title
    og_desc = og_desc or description
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl" data-lang="ar" data-title-ar="{esc(title_ar or title)}" data-title-en="{esc(title_en or title)}" data-desc-ar="{esc(desc_ar or description)}" data-desc-en="{esc(desc_en or description)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#F6F3EC">
<meta name="author" content="Ramy Mohamed">
<link rel="canonical" href="{esc(canonical)}">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{rel}styles.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ramy Mohamed">
<meta property="og:title" content="{esc(og_title)}">
<meta property="og:description" content="{esc(og_desc)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:image" content="{URL}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(ROLE)}">
<meta property="og:locale" content="ar_EG">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(og_title)}">
<meta name="twitter:description" content="{esc(og_desc)}">
<meta name="twitter:image" content="{URL}/og.png">
{extra}</head>
<body>
<a class="skip" href="#main">{inline({'ar': 'تخطَّ إلى المحتوى', 'en': 'Skip to content'})}</a>
"""


def header(rel):
    nav = "".join(
        f'<a href="{rel}{item["href"].lstrip("/").replace("#", "" if False else "#")}">{inline(item["label"])}</a>'
        for item in C.NAV
    )
    # Build nav links relative to the page depth: anchors stay on the home page.
    links = []
    for item in C.NAV:
        href = item["href"]
        if href.startswith("/#"):
            links.append(f'<a href="{rel}index.html{href[1:]}">{inline(item["label"])}</a>')
        else:
            links.append(f'<a href="{rel}{href.lstrip("/")}">{inline(item["label"])}</a>')
    nav = "".join(links)
    return f"""<header class="bar">
  <div class="wrap bar-in">
    <a class="brand" href="{rel}index.html" aria-label="Ramy Mohamed · home">
      <span class="ar" lang="ar">رامي محمد</span><span class="en" lang="en">Ramy Mohamed</span>
    </a>
    <nav class="nav" aria-label="Sections">
      {nav}
    </nav>
    <div class="lang" role="group" aria-label="Language">
      <button type="button" data-set-lang="ar" aria-pressed="true" lang="ar">عربي</button>
      <button type="button" data-set-lang="en" aria-pressed="false" lang="en">EN</button>
    </div>
  </div>
</header>
<main id="main">
"""


def footer(rel):
    return f"""</main>
<footer class="foot">
  <div class="wrap foot-in">
    <p class="mono">{inline(C.FOOT['note'])}</p>
    <p class="mono foot-id"><span class="ar" lang="ar">© 2026 رامي محمد</span><span class="en" lang="en">© 2026 Ramy Mohamed</span></p>
  </div>
</footer>
<script src="{rel}main.js" defer></script>
</body>
</html>
"""


def section_head(index, title, lead=None):
    out = ['<div class="sec-head">']
    out.append(f'<p class="idx mono">{inline(index)}</p>')
    out.append(f'<h2>{inline(title)}</h2>')
    if lead:
        out.append(f'<p class="sec-lead">{inline(lead)}</p>')
    out.append("</div>")
    return "".join(out)


def work_card(p, rel):
    """One row in the work index."""
    shots = p.get("shots") or {}
    if shots:
        media = (
            f'<div class="card-shot"><img src="{rel}{shots["desktop"]}" alt="{esc(shots["alt"]["ar"])}" '
            f'width="1600" height="1000" loading="lazy" decoding="async"></div>'
        )
    else:
        media = (
            '<div class="card-shot card-shot-type" aria-hidden="true">'
            f'<span class="mono">{inline(p["num"])}</span>'
            f'<span class="type-label">{inline({"ar": "دراسة حالة", "en": "Case study"})}</span></div>'
        )
    return f"""<li class="card">
  <a class="card-link" href="{rel}work/{p['slug']}.html">
    <div class="card-body">
      <p class="card-meta mono"><span>{inline(p['num'])}</span><span>{inline(p['kicker'])}</span></p>
      <h3>{inline(p['name'])}</h3>
      <p class="card-tag">{inline(p['tagline'])}</p>
      <p class="chips">{''.join(f'<span>{esc(t)}</span>' for t in p['stack'][:4])}</p>
    </div>
    {media}
  </a>
</li>"""


def home():
    rel = ""
    h = head(
        C.SITE["title"]["ar"] + " · Ramy Mohamed",
        C.SITE["description"]["ar"],
        rel,
        URL + "/",
        og_title=ROLE,
        og_desc=C.SITE["description"]["en"],
        title_ar=C.SITE["title"]["ar"], title_en=C.SITE["title"]["en"],
        desc_ar=C.SITE["description"]["ar"], desc_en=C.SITE["description"]["en"],
        extra=(
            '<script type="application/ld+json">'
            '{"@context":"https://schema.org","@type":"Person","name":"Ramy Mohamed",'
            '"alternateName":"رامي محمد","url":"' + URL + '/","jobTitle":"Backend and Full-Stack Developer",'
            '"address":{"@type":"PostalAddress","addressLocality":"Mansoura","addressCountry":"EG"},'
            '"sameAs":["' + C.SITE["github"] + '"],'
            '"knowsAbout":["Node.js","TypeScript","PostgreSQL","REST APIs","Prisma","Express","NestJS","Arabic RTL interfaces"]}'
            "</script>\n"
        ),
    )
    body = [header(rel), '<div class="wrap">']

    # hero
    body.append('<section class="hero" aria-labelledby="h-hero">')
    body.append(f'<p class="eyebrow mono"><span class="dot" aria-hidden="true"></span>{inline(C.HERO["eyebrow"])}</p>')
    body.append(f'<h1 id="h-hero">{inline(C.HERO["h1"])}</h1>')
    body.append(f'<p class="lead">{inline(C.HERO["lead"])}</p>')
    body.append('<div class="cta-row">')
    body.append(f'<a class="btn" href="#work">{inline(C.HERO["cta_primary"])}<span class="btn-arrow" aria-hidden="true">↓</span></a>')
    body.append(f'<a class="btn btn-ghost" href="mailto:{C.SITE["email"]}">{inline(C.HERO["cta_secondary"])}<span class="btn-arrow" aria-hidden="true">↗</span></a>')
    body.append("</div>")
    body.append('<dl class="facts">')
    for f in C.HERO["facts"]:
        body.append(f'<div><dt class="mono">{inline(f["k"])}</dt><dd>{inline(f["v"])}</dd></div>')
    body.append("</dl>")
    body.append("</section>")

    # work
    body.append('<section class="sec" id="work" aria-labelledby="h-work">')
    body.append(section_head(C.WORK_HEAD["index"], C.WORK_HEAD["title"], C.WORK_HEAD["lead"]).replace("<h2>", '<h2 id="h-work">'))
    body.append('<ol class="cards">')
    for p in C.PROJECTS:
        body.append(work_card(p, rel))
    body.append("</ol></section>")

    # skills
    body.append('<section class="sec" id="stack" aria-labelledby="h-stack">')
    body.append(section_head(C.SKILLS["index"], C.SKILLS["title"], C.SKILLS["lead"]).replace("<h2>", '<h2 id="h-stack">'))
    body.append('<dl class="skills">')
    for g in C.SKILLS["groups"]:
        body.append(f'<div><dt>{inline(g["name"])}</dt><dd>{"".join(f"<span>{esc(i)}</span>" for i in g["items"])}</dd></div>')
    body.append("</dl></section>")

    # about
    body.append('<section class="sec" id="about" aria-labelledby="h-about">')
    body.append(section_head(C.ABOUT["index"], C.ABOUT["title"]).replace("<h2>", '<h2 id="h-about">'))
    body.append('<div class="prose">')
    for para in C.ABOUT["paras"]:
        body.append(f"<p>{inline(para)}</p>")
    body.append(f'<p class="aside">{inline(C.ABOUT["note"])}</p>')
    body.append("</div></section>")

    # contact
    body.append('<section class="sec contact" id="contact" aria-labelledby="h-contact">')
    body.append(section_head(C.CONTACT["index"], C.CONTACT["title"]).replace("<h2>", '<h2 id="h-contact">'))
    body.append(f'<p class="contact-lead">{inline(C.CONTACT["lead"])}</p>')
    body.append('<div class="contact-links">')
    body.append(
        f'<a class="big-link" href="mailto:{C.SITE["email"]}">'
        f'<span class="mono">{inline(C.CONTACT["email_label"])}</span>'
        f'<span class="big-link-v" dir="ltr">{C.SITE["email"]}</span></a>'
    )
    body.append(
        f'<a class="big-link" href="{C.SITE["github"]}" rel="me">'
        f'<span class="mono">{inline(C.CONTACT["github_label"])}</span>'
        f'<span class="big-link-v" dir="ltr">github.com/Ramymohamed1</span></a>'
    )
    body.append("</div></section>")

    body.append("</div>")
    body.append(footer(rel))
    return "".join([h] + body)


def case_study(p, rel="../"):
    canonical = f"{URL}/work/{p['slug']}.html"
    seo = p.get("seo_title") or {}
    title = seo.get("en") or f"{p['name']['en']} · Ramy Mohamed"
    title_ar = seo.get("ar") or f"{p['name']['ar']} · رامي محمد"
    desc = p["tagline"]["en"]
    h = head(
        title, desc, rel, canonical, og_title=title, og_desc=desc,
        title_ar=title_ar, title_en=title,
        desc_ar=p["tagline"]["ar"], desc_en=desc,
    )
    body = [header(rel), '<article class="case">', '<div class="wrap">']
    body.append(f'<p class="crumb"><a href="{rel}index.html#work">← <span class="ar" lang="ar">كل الأعمال</span><span class="en" lang="en">All work</span></a></p>')
    body.append(f'<p class="eyebrow mono">{inline(p["num"])} · {inline(p["kicker"])} · {p["year"]}</p>')
    body.append(f'<h1 class="case-h1">{inline(p["name"])}</h1>')
    body.append(f'<p class="case-tag">{inline(p["tagline"])}</p>')

    # meta
    body.append('<dl class="case-meta">')
    body.append(f'<div><dt class="mono">{inline({"ar": "الدور", "en": "Role"})}</dt><dd>{inline(p["role"])}</dd></div>')
    body.append(f'<div><dt class="mono">{inline({"ar": "الحالة", "en": "Status"})}</dt><dd>{inline(p["status"])}</dd></div>')
    body.append(f'<div><dt class="mono">{inline({"ar": "التقنيات", "en": "Stack"})}</dt><dd>{" · ".join(esc(t) for t in p["stack"])}</dd></div>')
    if p.get("links"):
        links = "".join(
            '<a href="' + esc(l["href"]) + '"' + (' rel="me"' if l["kind"] == "code" else "") + ">"
            + inline(l["label"]) + '<span aria-hidden="true"> ↗</span></a>'
            for l in p["links"]
        )
        body.append(f'<div><dt class="mono">{inline({"ar": "روابط", "en": "Links"})}</dt><dd class="case-links">{links}</dd></div>')
    body.append("</dl>")

    shots = p.get("shots") or {}
    if shots:
        body.append('<figure class="shot shot-wide">')
        body.append(
            f'<img src="{rel}{shots["desktop"]}" alt="{esc(shots["alt"]["ar"])}" width="1600" height="1000" decoding="async">'
        )
        body.append(f'<figcaption class="mono">{inline(shots["caption"])}</figcaption>')
        body.append("</figure>")
    else:
        note = p.get("no_shot_note")
        body.append(f'<p class="no-shot">{inline(note)}</p>')

    def block(title_ar, title_en, items, cls=""):
        out = [f'<section class="case-sec{cls}">']
        out.append(f'<h2>{inline({"ar": title_ar, "en": title_en})}</h2>')
        out.append("<ul>" if isinstance(items, list) else "<p>")
        if isinstance(items, list):
            for it in items:
                out.append(f"<li>{inline(it)}</li>")
            out.append("</ul>")
        else:
            out.append(f"{inline(items)}</p>")
        out.append("</section>")
        return "".join(out)

    body.append(block("المشكلة", "The problem", p["problem"], " case-lead"))
    body.append(block("اللي بنيته", "What I built", p["built"]))
    body.append(block("أصعب جزء", "The hard part", p["hard"]))

    if shots:
        body.append('<figure class="shot shot-narrow">')
        body.append(
            f'<img src="{rel}{shots["mobile"]}" alt="{esc(shots["mobile_alt"]["ar"])}" width="780" height="1688" loading="lazy" decoding="async">'
        )
        body.append(
            '<figcaption class="mono">'
            + inline({"ar": "نفس الشاشة على موبايل بعرض 390 بكسل.", "en": "The same screen on a 390px phone."})
            + "</figcaption>"
        )
        body.append("</figure>")

    body.append(block("النتيجة", "Outcome", p["outcome"]))

    if p.get("private_note"):
        body.append(f'<p class="aside">{inline(p["private_note"])}</p>')
    if p.get("note"):
        body.append(f'<p class="aside">{inline(p["note"])}</p>')

    # prev / next
    idx = C.PROJECTS.index(p)
    prev_p = C.PROJECTS[idx - 1] if idx > 0 else C.PROJECTS[-1]
    next_p = C.PROJECTS[idx + 1] if idx < len(C.PROJECTS) - 1 else C.PROJECTS[0]
    body.append('<nav class="pager" aria-label="More work">')
    body.append(
        f'<a class="pager-a" href="{rel}work/{prev_p["slug"]}.html"><span class="mono">← {inline({"ar": "السابق", "en": "Previous"})}</span>'
        f'<span class="pager-t">{inline(prev_p["name"])}</span></a>'
    )
    body.append(
        f'<a class="pager-a pager-next" href="{rel}work/{next_p["slug"]}.html"><span class="mono">{inline({"ar": "التالي", "en": "Next"})} →</span>'
        f'<span class="pager-t">{inline(next_p["name"])}</span></a>'
    )
    body.append("</nav>")

    body.append("</div></article>")
    body.append(footer(rel))
    return "".join([h] + body)


def not_found():
    rel = "/"
    h = head("404 · Ramy Mohamed", "Page not found.", rel, URL + "/404.html")
    body = [header(rel), '<div class="wrap">']
    body.append('<section class="hero hero-404">')
    body.append('<p class="eyebrow mono">404</p>')
    body.append(f'<h1>{inline({"ar": "الصفحة مش موجودة.", "en": "This page is not here."})}</h1>')
    body.append(f'<p class="lead">{inline({"ar": "الرابط قديم أو فيه حرف غلط.", "en": "The link is old, or one character off."})}</p>')
    body.append(f'<p class="cta-row"><a class="btn" href="{rel}index.html">{inline({"ar": "الرئيسية", "en": "Home"})}</a></p>')
    body.append("</section></div>")
    body.append(footer(rel))
    return "".join([h] + body)


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", path, len(text), "bytes")


def main():
    write("index.html", home())
    for p in C.PROJECTS:
        write(f"work/{p['slug']}.html", case_study(p))
    write("404.html", not_found())

    urls = [URL + "/"] + [f"{URL}/work/{p['slug']}.html" for p in C.PROJECTS]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sitemap.append(f"  <url><loc>{u}</loc></url>")
    sitemap.append("</urlset>")
    write("sitemap.xml", "\n".join(sitemap) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")


if __name__ == "__main__":
    main()
