# -*- coding: utf-8 -*-
"""سازنده‌ی سایت: همه‌ی صفحه‌ها (فارسی و انگلیسی) را از content_site.py و media.js می‌سازد.
اجرا از ریشه‌ی ریپازیتوری:  python3 site-src/build_site.py
خروجی‌ها در ریشه‌ی ریپازیتوری نوشته می‌شوند؛ HTMLهای خروجی را دستی ویرایش نکنید.
"""
import datetime, html, json, os, re, shutil, sys

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
from content_site import *  # noqa

TODAY = datetime.date.today()
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
LANGS = ("fa", "en")


def fa_num(s): return str(s).translate(FA_DIGITS)
def esc(s): return html.escape(str(s), quote=True)

def project_aparat(v, lang, nodes=None):
    title, caption = v[lang]
    embed = "https://www.aparat.com/video/video/embed/videohash/" + v["aparat"] + "/vt/frame"
    link = "https://www.aparat.com/v/" + v["aparat"]
    label = {"fa":"تماشا در آپارات", "en":"Watch on Aparat", "ar":"المشاهدة على آپارات"}[lang]
    if nodes is not None:
        nodes.append({"@type":"VideoObject", "name":title, "description":caption,
                      "thumbnailUrl":absu("/"+v["poster"]), "embedUrl":embed,
                      "url":link, "uploadDate":v["date"], "duration":v["duration"]})
    return f"""<section id="videos" class="block" style="scroll-margin-top:90px">
      <div class="wrap" style="max-width:880px"><h2>{esc(title)}</h2>
      <iframe title="{esc(title)}" src="{embed}" srcdoc="{video_cover(v,embed,lang)}"
        style="display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:16px;margin:20px 0"
        loading="lazy" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>
      <p>{esc(caption)}</p><a class="more-link" href="{link}" target="_blank" rel="noopener">{label} ↗</a>
      </div></section>"""


def video_cover(m, embed, lang):
    label = {"fa":"پخش ویدیو", "en":"Play video", "ar":"تشغيل الفيديو"}[lang]
    doc = (f'<!doctype html><html lang="{lang}"><style>body{{margin:0}}'
           'img{width:100%;height:100%;object-fit:contain;background:#111}'
           'a{position:absolute;inset:0}a:focus-visible{outline:3px solid orange;outline-offset:-4px}'
           'span{position:absolute;bottom:6%;left:4%;color:white;background:#111c;'
           'border-radius:50%;width:clamp(36px,9vw,68px);aspect-ratio:1;display:grid;'
           'place-items:center;font-size:clamp(18px,4vw,32px)}a:hover span{background:#ad511c}</style>'
           f'<a href="{esc(embed)}?autoplay=true" aria-label="{label}">'
           f'<img src="/{esc(m["poster"])}" alt=""><span>▶</span></a></html>')
    return esc(doc)

def md(s): return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
def plain(s): return re.sub(r"<[^>]+>", "", re.sub(r"\*\*(.+?)\*\*", r"\1", s))


def jalali_year(d):
    return d.year - 621 if (d.month, d.day) >= (3, 21) else d.year - 622


# ---------------------------------------------------------------- آدرس‌ها
def url(page, L, slug=None):
    pre = "" if L == "fa" else "/en"
    if page == "index": return pre + "/"
    if page == "project": return f"{pre}/projects/{slug}.html"
    return f"{pre}/{page}.html"


def absu(path): return BASE + path


def out_path(path):
    p = path.lstrip("/")
    if p == "" or p.endswith("/"): p += "index.html"
    return os.path.join(ROOT, p)


# ---------------------------------------------------------------- داده‌ی رسانه
def load_media():
    s = open(os.path.join(SRC, "media.js"), encoding="utf-8").read()
    i = s.index("window.MEDIA = ") + len("window.MEDIA = ")
    M = json.loads(s[i:s.rindex("]") + 1])
    M = [m for m in M if m.get("aparat") or m.get("tw") or m.get("url")]
    return sorted(M, key=lambda m: m.get("d", ""), reverse=True)


MEDIA = load_media()
PROJ = {p["slug"]: p for p in PROJECTS}

# ---------------------------------------------------------------- آیکون‌ها
def svg(paths, w=24):
    return (f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


ICON = {
 "medal": '<circle cx="12" cy="8" r="6"/><path d="M8.2 13.5L7 22l5-3 5 3-1.2-8.5"/>',
 "trophy": '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/>',
 "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.3 6.4 20.2l1.1-6.2L3 9.6l6.2-.9z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "flask": '<path d="M9 3h6M10 3v6L4.5 19a2 2 0 0 0 1.8 3h11.4a2 2 0 0 0 1.8-3L14 9V3"/><path d="M7 15h10"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 "robot": '<rect x="4" y="8" width="16" height="11" rx="2"/><path d="M12 8V4M9 4h6"/><circle cx="9" cy="13" r="1.3"/><circle cx="15" cy="13" r="1.3"/><path d="M7 19v2M17 19v2"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/><path d="M3 17.5l9 5 9-5"/>',
 "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
 "refresh": '<path d="M21 12a9 9 0 1 1-2.6-6.4"/><path d="M21 4v5h-5"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 "chat": '<path d="M21 12a8.5 8.5 0 0 1-12.4 7.6L3 21l1.4-5.4A8.5 8.5 0 1 1 21 12z"/>',
 "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.8"/><path d="M21 16l-5-5-9 9"/>',
 "email": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M2 7l10 6 10-6"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
 "telegram": '<path d="M21.5 4.5L2.5 11.5l6.5 2.2 2.3 6.8 3.5-4.2 5 3.7z"/><path d="M9 13.7l12.5-9.2"/>',
 "bale": '<path d="M21 12a8.5 8.5 0 0 1-12.4 7.6L3 21l1.4-5.4A8.5 8.5 0 1 1 21 12z"/>',
 "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>',
}

# ---------------------------------------------------------------- داده‌ی ساخت‌یافته (JSON-LD)
PERSON_ID = BASE + "/#person"


def person_full(L):
    alumni = [
        {"@type": "CollegeOrUniversity", "name": "Sharif University of Technology", "alternateName": "دانشگاه صنعتی شریف",
         "sameAs": "https://en.wikipedia.org/wiki/Sharif_University_of_Technology"},
        {"@type": "CollegeOrUniversity", "name": "Iran University of Science and Technology", "alternateName": "دانشگاه علم و صنعت ایران",
         "sameAs": "https://en.wikipedia.org/wiki/Iran_University_of_Science_and_Technology"}]
    subject = []
    for m in MEDIA:
        t = "VideoObject" if (m.get("aparat") or m.get("tw")) else "NewsArticle"
        u = media_url(m)
        subject.append({"@type": t, "name": m["title_" + L], "url": u})
    return {
        "@type": "Person", "@id": PERSON_ID,
        "name": NAME[L], "alternateName": ["Hassan Nasiri Khonsari", "Hasan Nasiri Khonsari", "حسن نصیری خونساری", "Hassan Nasiri", "حسن نصیری"],
        "givenName": "Hassan" if L == "en" else "حسن", "familyName": "Nasiri Khonsari" if L == "en" else "نصیری خونساری",
        "description": plain(HOME[L]["intro"][0]), "disambiguatingDescription": DISAMBIG[L],
        "jobTitle": JOB[L],
        "hasOccupation": {"@type": "Occupation", "name": JOB[L],
                          "occupationLocation": {"@type": "Country", "name": "Iran"},
                          "skills": "Mechanical design, mechatronics, industrial robotics, custom machinery, automation, PLC, GD&T, batch production with quality control"},
        "url": BASE + "/", "image": BASE + "/hassan-720.jpg", "email": "mailto:" + EMAIL, "telephone": PHONE,
        "address": {"@type": "PostalAddress", "addressLocality": "Tehran", "addressCountry": "IR"},
        "nationality": {"@type": "Country", "name": "Iran"},
        "alumniOf": alumni,
        "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
                           "name": "MSc in Mechanical Engineering (Applied Design)", "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Sharif University of Technology"}},
                          {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
                           "name": "BSc in Mechanical Engineering", "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Iran University of Science and Technology"}}],
        "worksFor": {"@type": "Organization", "name": "Karun HiTech Solutions"},
        "award": [h["en"][0] for h in HONORS[:7]] + [h["fa"][0] for h in HONORS[:4]],
        "knowsAbout": ["Mechanical design", "Mechatronics", "Industrial robotics", "Mobile robot fleets", "Custom machinery", "Industrial automation",
                       "PLC programming", "Test rigs", "Medical test equipment", "ASTM F1223", "GD&T", "Batch production and quality control",
                       "طراحی مکانیک", "رباتیک صنعتی", "ماشین‌آلات سفارشی", "اتوماسیون صنعتی"],
        "knowsLanguage": ["fa", "en", "ar"],
        "sameAs": SAME_AS + [DOI],
        "subjectOf": subject,
    }


def person_ref(L): return {"@type": "Person", "@id": PERSON_ID, "name": NAME[L], "url": BASE + "/"}


def breadcrumbs(L, items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": absu(p)} for i, (n, p) in enumerate(items)]}


def scholarly():
    return {"@type": "ScholarlyArticle", "@id": DOI, "name": PUB["title"], "headline": PUB["title"], "url": DOI, "sameAs": DOI,
            "datePublished": PUB["year"], "isPartOf": {"@type": "Periodical", "name": PUB["journal"], "publisher": {"@type": "Organization", "name": "Nature Portfolio"}},
            "author": [{"@type": "Person", "name": n} if n != "Hasan Nasiri Khonsari" else {"@type": "Person", "@id": PERSON_ID, "name": n}
                       for n in PUB["authors_plain"]]}


def media_url(m):
    if m.get("aparat"): return "https://www.aparat.com/v/" + m["aparat"]
    if m.get("tw"): return "https://telewebion.net/episode/" + m["tw"]
    return m["url"]


def media_ld(m, L):
    common = {"name": m["title_" + L], "description": m.get("desc_" + L, ""), "about": {"@id": PERSON_ID},
              "url": media_url(m), "image": BASE + "/" + m["poster"] if m.get("poster") else None}
    if m.get("aparat") or m.get("tw"):
        o = {"@type": "VideoObject", **common, "thumbnailUrl": common["image"], "uploadDate": m.get("upload_date", m.get("d")),
             "publisher": {"@type": "Organization", "name": m.get("source_" + L, "")}}
        if m.get("aparat"): o["embedUrl"] = "https://www.aparat.com/video/video/embed/videohash/" + m["aparat"] + "/vt/frame"
    else:
        o = {"@type": "NewsArticle", **common, "headline": m["title_" + L], "datePublished": m.get("d"),
             "publisher": {"@type": "Organization", "name": m.get("source_" + L, "")}}
    return {k: v for k, v in o.items() if v}


def ld_script(nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False) + "</script>"


# ---------------------------------------------------------------- اسکلت صفحه
GA = f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_ID}');
</script>"""


def head(L, title, desc, path, alt_path, nodes, og_img="/og-image.jpg", og_type="website", extra=""):
    fa_p = path if L == "fa" else alt_path
    en_p = alt_path if L == "fa" else path
    font_css = "https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap"
    return f"""<!DOCTYPE html>
<html lang="{L}" dir="{'rtl' if L == 'fa' else 'ltr'}">
<head>
<meta charset="UTF-8">
{GA}
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(NAME[L])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{absu(path)}">
<link rel="alternate" hreflang="fa" href="{absu(fa_p)}">
<link rel="alternate" hreflang="en" href="{absu(en_p)}">
<link rel="alternate" hreflang="x-default" href="{absu(fa_p)}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/favicon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(NAME[L])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{absu(path)}">
<meta property="og:locale" content="{'fa_IR' if L == 'fa' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if L == 'fa' else 'fa_IR'}">
<meta property="og:image" content="{BASE}{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}{og_img}">
{ld_script(nodes)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{font_css}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{font_css}"></noscript>
<link rel="stylesheet" href="/assets/site.css?v={TODAY.strftime('%Y%m%d')}-{7 if path in (url("index", L), url("project", L, "postal-sorting-robots")) else 6 if path in (url("media", L), url("project", L, "knee-prosthesis-test-rig")) else 2}-dock1">
{extra}</head>
<body>
"""


def mobile_dock(L, active):
    items = [
        ("index", ("خانه", "Home"), '<path d="m3 10 9-8 9 8v10a1 1 0 0 1-1 1h-5v-8H9v8H4a1 1 0 0 1-1-1Z"/>'),
        ("services", ("خدمات", "Services"),
         '<path d="M21 6.5 17 10l-3-3 3.5-4A6 6 0 0 0 10 10.5l-7 7a2.5 2.5 0 0 0 3.5 3.5l7-7A6 6 0 0 0 21 6.5Z"/>'),
        ("projects", ("پروژه‌ها", "Projects"),
         '<rect x="2" y="7" width="20" height="14" rx="3"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M2 12q10 4 20 0M12 13v3"/>'),
        ("media", ("رسانه", "Media"),
         '<rect x="2" y="6" width="20" height="14" rx="3"/><path d="m8 2 4 4 4-4M7 20v2m10-2v2"/><path fill="currentColor" stroke="none" d="M10 9.5v7l6-3.5Z"/>'),
        ("about", ("درباره من", "About"), '<circle cx="12" cy="7" r="4"/><path d="M4 21a8 7 0 0 1 16 0"/>'),
    ]
    i = 0 if L == "fa" else 1
    label = ("دسترسی سریع", "Quick links")[i]
    links = []
    for key, names, icon in items:
        state = ' aria-current="location"' if key == active else ""
        links.append(f'<a href="{url(key,L)}"{state}><span>{svg(icon,22)}</span>{names[i]}</a>')
    return f'<div role="navigation" aria-label="{label}" class="mobile-dock">{"".join(links)}</div>'


def nav(L, active, alt_path):
    u = UI[L]
    act = ' class="active" aria-current="page"'
    links = "".join(f'<a href="{url(p, L)}"{act if p == active else ""}>{t}</a>' for p, t in u["nav"])
    other = "en" if L == "fa" else "fa"
    return f"""<nav><div class="wrap">
  <div class="menu">
    {links}
    <a href="#contact" class="nav-cta">{u["contact"]}</a>
    <a href="{alt_path}" class="lang-sw" hreflang="{other}" lang="{other}">{u["lang_label"]}</a>
    <a href="tel:{PHONE}" class="nav-phone" aria-label="{u["call"]}">{svg(ICON["phone"], 18)}</a>
  </div>
</div></nav>
{mobile_dock(L, active)}
<main>
"""


def contact_section(L):
    c = CONTACT[L]
    ext = ' target="_blank" rel="noopener"'
    def dc(k): return f' data-contact="{k}"' if k in ("telegram", "bale", "instagram", "linkedin") else ""
    links = "".join(
        f'<a href="{h}"{ext if h.startswith("http") else ""}{dc(k)}>{svg(ICON[k], 18)}<span>{t}</span></a>'
        for k, h, t in c["links"])
    return f"""<section class="block contact" id="contact"><div class="wrap">
  <h2 class="reveal">{c["h"]}</h2>
  <p class="reveal">{c["p"]}</p>
  <form class="cform reveal" id="contactForm" action="{FORMSPREE}" method="POST">
    <div class="cf-row">
      <input type="text" name="name" placeholder="{c["name"]}" aria-label="{c["name"]}" required>
      <input type="email" name="email" placeholder="{c["email"]}" aria-label="{c["email"]}" required>
    </div>
    <textarea name="message" rows="4" placeholder="{c["msg"]}" aria-label="{c["msg"]}" required></textarea>
    <button type="submit" class="cf-btn">{c["send"]}</button>
    <div class="cf-status" id="cfStatus" role="status"></div>
  </form>
  <p class="reveal" style="color:#9fb0c9; font-size:14px; margin-bottom:6px;">{c["other"]}</p>
  <div class="c-links reveal">{links}</div>
</div></section>
"""


def footer(L, motion=False, featured=False):
    u = UI[L]
    yr = fa_num(jalali_year(TODAY)) if L == "fa" else str(TODAY.year)
    links = "".join(f'<a href="{url(p, L)}">{t}</a>' for p, t in u["nav"])
    return f"""</main>
<footer>
  <div class="f-links">{links}<a href="/Resume.pdf" download>{u["resume"]}</a></div>
  © {yr} {NAME[L]} — {u["footer"]}
</footer>
<a href="tel:{PHONE}" class="fab-phone" aria-label="{u["call"]}">{svg(ICON["phone"], 18)}</a>
<script src="/assets/site.js?v={TODAY.strftime('%Y%m%d')}-{7 if featured else 3 if motion else 2}" defer></script>
</body>
</html>
"""


def profile_portrait(L, *, high_priority=False):
    priority = ' fetchpriority="high"' if high_priority else ""
    return f"""<div class="portrait">
      <picture>
        <source srcset="/hassan-720.webp" type="image/webp">
        <img src="/hassan-720.jpg" width="720" height="720" alt="{esc(NAME[L])}"{priority}>
      </picture>
    </div>"""


def page_hero(L, kk, h1, lead="", crumbs=None, meta=None, *, portrait=False):
    c = ""
    if crumbs:
        c = '<div class="crumbs">' + '<span class="sep">/</span>'.join(
            f'<a href="{p}">{n}</a>' if p else f'<span>{n}</span>' for n, p in crumbs) + "</div>"
    m = ('<div class="ph-meta">' + "".join(meta) + "</div>") if meta else ""
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    content = f'{c}<div class="kk">{kk}</div><h1>{h1}</h1>{lead_html}{m}'
    if portrait:
        content = f'<div>{content}</div>\n  {profile_portrait(L, high_priority=True)}'
    return f"""<header class="page-hero"><div class="wrap{' with-portrait' if portrait else ''}">
  {content}
</div></header>
"""


def head_block(kk, h, p=""):
    return f'<div class="head reveal"><div class="kk">{kk}</div><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'


# ---------------------------------------------------------------- کارت‌ها
def thumb(g): return re.sub(r"\.(\w+)$", r"-t.\1", g)


def media_card(m, L, detail=False):
    u = UI[L]
    t = lambda k: m.get(k + "_" + L) or m.get(k + "_fa") or m.get(k + "_en") or ""
    title = t("title")
    meta = '<div class="m-meta">' + " · ".join(x for x in (t("source"), t("date")) if x) + "</div>"
    desc = f'<p class="m-desc">{t("desc")}</p>' if t("desc") else ""
    more = f'<a class="m-more" href="{esc(m["more_url"] if m["more_url"].startswith("http") else "/" + m["more_url"])}" target="_blank" rel="noopener">{t("more")}</a>' if m.get("more_url") else ""
    poster = f'<img src="/{m["poster"]}" alt="{esc(title)}" loading="lazy" width="960" height="540">' if m.get("poster") else ""
    gal = ""
    if m.get("gallery"):
        cnt = fa_num(len(m["gallery"])) if L == "fa" else len(m["gallery"])
        btns = "".join(
            f'<button type="button" data-full="/{g}" data-alt="{esc(title)}" aria-label="{esc(u["photo"])}{fa_num(i + 1) if L == "fa" else i + 1}">'
            f'<img src="/{thumb(g)}" alt="" loading="lazy"></button>' for i, g in enumerate(m["gallery"]))
        gal = f'<div class="m-gal" data-lb><div class="m-gal-h">{u["gallery"]} ({cnt})</div><div class="m-gal-g">{btns}</div></div>'
    video = m.get("aparat") or m.get("tw")
    path = url("media/" + m["id"], L)
    links = []
    def external(href, label):
        return f'<a class="m-more" href="{esc(href)}" target="_blank" rel="noopener">{label}</a>'
    if not detail:
        label = "صفحه‌ی کامل" if L == "fa" else "Full page"
        links.append(f'<a class="m-detail" href="{path}">{label}</a>')
    if m.get("tw"):
        links.append(external("https://telewebion.net/episode/" + m["tw"], u["watch_tw"]))
    if m.get("aparat"):
        links.append(external(media_url(m), "تماشا در آپارات ↗" if L == "fa" else "Watch on Aparat ↗"))
    if not video:
        links.append(external(m["url"], t("cta") or u["read"]))
    if more:
        links.append(more)
    title_link = f'<h3><a class="m-title" href="{path}">{title}</a></h3>'
    if detail:
        if m.get("aparat"):
            player = (f'<iframe src="{esc(media_ld(m,L)["embedUrl"])}" srcdoc="{video_cover(m,media_ld(m,L)["embedUrl"],L)}" title="{esc(title)}" '
                      'allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>')
        elif video:
            player = (f'<a class="m-play" href="{esc(media_url(m))}" target="_blank" rel="noopener">'
                      f'{poster}<span class="m-pbtn"></span><span class="m-ext">{u["watch_tw"]}</span></a>')
        else:
            player = f'<a class="m-play" href="{esc(m["url"])}" target="_blank" rel="noopener">{poster}</a>'
        title_link = ""
        meta = ""
        if m.get("body_"+L):
            desc += f'<div class="m-story">{t("body")}</div>'
        for project in PROJECTS:
            if project["slug"] in m.get("projects", []):
                links.append(f'<a class="m-more" href="{url("project",L,project["slug"])}">{project[L]["title"]}</a>')
    elif video:
        embed = f' data-embed="{esc(media_ld(m,L)["embedUrl"])}"' if m.get("aparat") else ""
        player = (f'<a class="m-play" href="{path}" data-watch{embed} aria-label="{esc(u["play"] + title)}">'
                  f'{poster}<span class="m-pbtn"></span></a>')
    else:
        player = f'<a class="m-play" href="{path}">{poster}</a>'
    top = f'<div class="m-vid">{player}</div>'
    actions = '<div class="m-actions">' + "".join(links) + '</div>'
    return (f'<article class="m-card" data-id="{esc(m["id"])}">{top}'
            f'<div class="m-bd">{title_link}{meta}{desc}{actions}{gal}</div></article>')


def build_media_detail(m, L):
    key = "media/" + m["id"]
    path, alt = url(key, L), url(key, "en" if L == "fa" else "fa")
    title, desc = m["title_" + L], m["desc_" + L]
    parent = MEDIA_PAGE[L]["h1"]
    crumbs = [(UI[L]["home"], url("index", L)), (parent, url("media", L)), (title, path)]
    nodes = [person_ref(L), media_ld(m,L), breadcrumbs(L, crumbs)]
    meta = " · ".join([m["source_" + L], m["date_" + L]])
    body = (f'<main class="media-detail wrap"><a class="m-more" href="{url("media",L)}">{parent}</a>'
            f'<h1>{title}</h1><div class="m-meta">{meta}</div>{media_card(m,L,True)}</main>')
    write(path, head(L, plain(title), plain(desc), path, alt, nodes, og_img="/" + m["poster"])
          + nav(L, "media", alt) + body + contact_section(L) + footer(L))


def project_card(p, L, place="page"):
    d = p[L]
    if p["imgs"]:
        src, w, h = p.get("card_image") or p["imgs"][0][:3]
        img = f'<div class="pimg"><img src="/{src}" alt="{esc(d["title"])}" loading="lazy" width="{w}" height="{h}"></div>'
    else:
        img = f'<div class="pimg ph">{svg(ICON["robot"], 56)}</div>'
    return (f'<a class="pc reveal" href="{url("project", L, p["slug"])}" data-project="{p["slug"]}" data-place="{place}">{img}'
            f'<div class="pbd"><div class="pyr">{p["year"][0 if L == "fa" else 1]}</div><h3>{d["title"]}</h3><p>{d["short"]}</p></div></a>')


def honor_card(h, L):
    t, p = h[L]
    return (f'<div class="honor reveal{" top" if h.get("top") else ""}"><div class="ico">{svg(ICON[h["icon"]])}</div>'
            f'<div><h3>{t}</h3><p>{p}</p></div></div>')


def honors_photo(L):
    photo = HONORS_PHOTO[L]
    src = "/assets/alborz-sharif-khwarizmi-awards"
    small, medium, large = (f"{src}-{width}.webp?v=2" for width in (640, 1280, 1920))
    return f"""<figure class="honors-photo">
    <img src="{medium}" srcset="{small} 640w, {medium} 1280w, {large} 1920w"
         sizes="(max-width: 928px) calc(100vw - 50px), 878px" width="1280" height="720"
         alt="{esc(photo['alt'])}" loading="lazy" decoding="async">
    <figcaption><span>{esc(photo['caption'])}</span><a href="{large}">{esc(photo['enlarge'])}</a></figcaption>
  </figure>"""


def service_card(s, L, mini=False, link=None):
    t, p = s[L]
    proof = ""
    if s.get("proof") and not mini:
        proof = ('<div class="proof">' + UI[L]["proof"] + ": " + "".join(
            f'<a href="{url("project", L, sl)}" data-project="{sl}" data-place="services">{PROJ[sl][L]["title"]}</a>' for sl in s["proof"]) + "</div>")
    tag = "a" if link else "div"
    href = f' href="{link}"' if link else ""
    return (f'<{tag} class="svc reveal{" mini" if mini else ""}" id="{s["id"]}" data-service="{s["id"]}"{href}>'
            f'<div class="ico">{svg(ICON[s["icon"]])}</div><h3>{t}</h3><p>{p}</p>{proof}</{tag}>')


# ---------------------------------------------------------------- صفحه‌ها
def write(path, content):
    fp = out_path(path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)
    PAGES.append(path)


PAGES = []


def build_home(L):
    h, u = HOME[L], UI[L]
    path, alt = url("index", L), url("index", "en" if L == "fa" else "fa")
    nodes = [person_full(L),
             {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": NAME[L], "inLanguage": ["fa", "en"], "publisher": {"@id": PERSON_ID}},
             {"@type": "ProfilePage", "@id": absu(path) + "#page", "url": absu(path), "name": h["title"], "inLanguage": L,
              "mainEntity": {"@id": PERSON_ID}, "isPartOf": {"@id": BASE + "/#website"}, "dateModified": TODAY.isoformat()}]
    stats = "".join(f'<div class="stat reveal"><div class="n">{n}</div><div class="l">{l}</div></div>' for n, l in h["stats"])
    svcs = "".join(service_card(s, L, mini=True, link=url("services", L) + "#" + s["id"]) for s in SERVICES)
    hons = "".join(honor_card(x, L) for x in HONORS if x.get("top"))
    projs = "".join(project_card(p, L, "home") for p in PROJECTS[:6])
    meds = "".join(media_card(m, L) for m in MEDIA[:4])
    rig = next(p for p in PROJECTS if p["slug"] == "knee-prosthesis-test-rig")
    sorter = next(p for p in PROJECTS if p["slug"] == "postal-sorting-robots")
    tray = sorter["loops"][1]
    clip = rig["motion"]
    watch = presentation = ""
    if L == "en":
        talk = next(v for v in rig["videos"] if v["language"] == "en")
        watch = (f'<a class="btn btn-gold watch-talk" href="/{talk["file"]}" aria-controls="english-talk">'
                 '▶ Watch in English · 4:14</a>')
        presentation = (f'<video id="english-talk" hidden controls playsinline preload="none" '
                        f'poster="/{talk["poster"]}" src="/{talk["file"]}" aria-label="{esc(talk["en"])}"></video>')
    body = f"""<header class="hero" id="top">
  <div class="cover">
    <picture>
      <source srcset="/cover.webp" type="image/webp">
      <img src="/cover.jpg" width="2172" height="724" alt="{'نمونه‌ای از ماشین‌ها و ربات‌هایی که حسن نصیری خونساری طراحی و ساخته است' if L == 'fa' else 'Machines and robots designed and built by Hassan Nasiri Khonsari'}" fetchpriority="high">
    </picture>
  </div>
  <div class="wrap profile">
    {profile_portrait(L)}
    <div class="intro">
    <span class="eyebrow">{h["eyebrow"]}</span>
    <h1>{NAME[L]}</h1>
    <p class="headline">{h["headline"]}</p>
    <p class="lead">{h["lead"]}</p>
    <div class="btns">
      <a class="btn btn-gold" href="{url("services", L)}">{h["cta1"]}</a>
      <a class="btn btn-ghost" href="{url("projects", L)}">{h["cta2"]}</a>
      <a class="btn-link" href="/Resume.pdf" download>{u["resume"]}</a>
    </div>
    </div>
  </div>
</header>
<section class="stats" aria-label="{'در یک نگاه' if L == 'fa' else 'At a glance'}"><div class="wrap">{stats}</div></section>

<div class="wrap spotlight-wrap">
  <section class="rig-spotlight" aria-labelledby="rig-heading">
    <div class="rig-copy">
      <span>{"پروژه‌ی منتخب" if L == "fa" else "Featured project"}</span>
      <h2 id="rig-heading">{"دستگاه آزمون پروتز زانو" if L == "fa" else "Knee prosthesis test rig"}</h2>
      <p>{"در این نما، دستگاه به‌طور هم‌زمان در پنج درجه‌ی آزادی حرکت می‌کند." if L == "fa" else "I explain how I designed and calibrated this rig to test knee implants."}</p>
      {watch}<a class="btn btn-gold" data-project="{rig["slug"]}" data-place="banner" href="{url("project", L, rig["slug"])}">
        {"مشاهده‌ی جزئیات پروژه" if L == "fa" else "View project details"}
        <span aria-hidden="true">{"←" if L == "fa" else "→"}</span>
      </a>
    </div>
    {presentation}<video muted loop playsinline controls preload="none" poster="/{clip["poster"]}" src="/{clip["file"]}" aria-label="{esc(clip[L])}"></video>
  </section>
  <section class="rig-spotlight sorter-feature" aria-labelledby="sorter-heading">
    <div class="rig-copy">
      <span>{"پروژه‌ی منتخب" if L == "fa" else "Featured project"}</span>
      <h2 id="sorter-heading">{sorter[L]["title"]}</h2>
      <p>{"ربات با کج کردن سینی، مرسوله را در محل تعیین‌شده تخلیه می‌کند." if L == "fa" else "The robot tilts its tray to drop each parcel at its assigned destination."}</p>
      <a class="btn btn-gold" data-project="{sorter["slug"]}" data-place="banner" href="{url("project", L, sorter["slug"])}">
        {"مشاهده‌ی جزئیات پروژه" if L == "fa" else "View project details"}
        <span aria-hidden="true">{"←" if L == "fa" else "→"}</span>
      </a>
    </div>
    <video muted loop playsinline controls preload="none" poster="/{tray["poster"]}" src="/{tray["file"]}" aria-label="{esc(tray[L])}"></video>
  </section>
</div>
<section class="block" id="intro" style="padding-top:20px"><div class="wrap narrow">
  {head_block(h["intro_kk"], h["intro_h"])}
  <div class="reveal">{"".join(f"<p style='color:#3F454C;margin-bottom:16px'>{x}</p>" for x in h["intro"])}</div>
  <div class="center"><a class="more-link" href="{url("about", L)}">{u["more_about"]} ←</a></div>
</div></section>

<section class="block soft" id="services"><div class="wrap">
  {head_block(h["svc_kk"], h["svc_h"], h["svc_p"])}
  <div class="svc-grid">{svcs}</div>
  <div class="center"><a class="more-link" href="{url("services", L)}">{u["all_services"]} ←</a></div>
</div></section>

<section class="block" id="projects"><div class="wrap">
  {head_block(h["proj_kk"], h["proj_h"], h["proj_p"])}
  <div class="pc-grid">{projs}</div>
  <div class="center"><a class="more-link" href="{url("projects", L)}">{u["all_projects"]} ←</a></div>
</div></section>

<section class="block honors" id="honors"><div class="wrap">
  {head_block(h["hon_kk"], h["hon_h"])}
  {honors_photo(L)}
  <div class="h-grid">{hons}</div>
  <div class="center"><a class="more-link" href="{url("about", L)}#honors">{ABOUT[L]["hon_h"]} ←</a></div>
</div></section>

<section class="block media" id="media"><div class="wrap">
  {head_block(h["media_kk"], h["media_h"])}
  <div class="m-grid">{meds}</div>
  <div class="center"><a class="more-link" href="{url("media", L)}">{u["all_media"]} ←</a></div>
</div></section>
"""
    if L == "en": body = body.replace(" ←</a>", " →</a>")
    write(path, head(L, h["title"], h["desc"], path, alt, nodes, og_type="profile") + nav(L, "index", alt) + body + contact_section(L) + footer(L, featured=True))


def build_services(L):
    s, u = SERVICES_PAGE[L], UI[L]
    path, alt = url("services", L), url("services", "en" if L == "fa" else "fa")
    faq = FAQ[L]
    nodes = [person_ref(L),
             {"@type": "WebPage", "@id": absu(path) + "#page", "url": absu(path), "name": s["title"], "description": s["desc"], "inLanguage": L, "about": {"@id": PERSON_ID}},
             breadcrumbs(L, [(u["home"], url("index", L)), (s["kk"], path)]),
             {"@type": "ItemList", "name": s["svc_h"], "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": x[L][0], "description": x[L][1],
                  "provider": {"@id": PERSON_ID}, "areaServed": {"@type": "Country", "name": "Iran"}, "url": absu(path) + "#" + x["id"]}}
                 for i, x in enumerate(SERVICES + CONSULTING)]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    svcs = "".join(service_card(x, L) for x in SERVICES)
    cons = "".join(service_card(x, L) for x in CONSULTING)
    steps = "".join(f'<div class="step reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in s["steps"])
    faqh = "".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    body = page_hero(L, s["kk"], s["h1"], s["lead"], crumbs=[(u["home"], url("index", L)), (s["kk"], None)]) + f"""
<section class="block soft" id="build"><div class="wrap">
  <div class="btns" style="margin:0 0 32px">
    <a class="btn btn-gold" href="#contact">{s["inquire"]}</a>
    <a class="btn" href="{url("industrial-prototyping", L)}">{s["prototype"]}</a>
  </div>
  {head_block(s["kk"], s["svc_h"])}
  <div class="svc-grid">{svcs}</div>
  <div class="pp-cta" style="margin-top:24px"><div>
    <h2>{"برای برآورد هزینه‌ی طراحی یا ساخت چه بفرستید؟" if L == "fa" else "What do I need to estimate your project?"}</h2>
    <p>{"برای طراحی دستگاه، عملکرد مورد انتظار، ظرفیت و محدودیت فضا را بنویسید. برای تولید قطعات، جنس، تعداد، تلرانس‌های مهم و موعد تحویل را مشخص کنید. اگر نقشه یا عکس دارید، آن را با ایمیل بفرستید." if L == "fa" else "For machine design, describe the task, throughput and available space. For production, specify material, quantity, critical tolerances and delivery date. Email any drawings or photos you have."}</p></div>
    <a class="btn btn-gold" href="mailto:{EMAIL}">{"ارسال مشخصات با ایمیل" if L == "fa" else "Email project details"}</a>
  </div>
</div></section>
<section class="block" id="consulting"><div class="wrap">
  {head_block(s["kk"], s["cons_h"], s["cons_p"])}
  <div class="svc-grid two">{cons}</div>
</div></section>
<section class="block soft" id="process"><div class="wrap">
  {head_block(s["kk"], s["steps_h"])}
  <div class="steps">{steps}</div>
</div></section>
<section class="block" id="faq"><div class="wrap">
  {head_block(s["kk"], s["faq_h"])}
  <div class="faq">{faqh}</div>
</div></section>
"""
    write(path, head(L, s["title"], s["desc"], path, alt, nodes) + nav(L, "services", alt) + body + contact_section(L) + footer(L))


def build_prototyping(L):
    s, u = PROTOTYPING_PAGE[L], UI[L]
    path = url("industrial-prototyping", L)
    alt = url("industrial-prototyping", "en" if L == "fa" else "fa")
    crumbs = [(u["home"], url("index", L)), (SERVICES_PAGE[L]["kk"], url("services", L)), (s["kk"], None)]
    nodes = [
        person_ref(L),
        {"@type": "Service", "@id": absu(path) + "#service", "url": absu(path),
         "name": s["h1"], "description": s["desc"], "provider": {"@id": PERSON_ID},
         "areaServed": {"@type": "Country", "name": "Iran"}},
        breadcrumbs(L, [(name, href or path) for name, href in crumbs]),
    ]
    work = "".join(f'<div class="step"><h3>{title}</h3><p>{detail}</p></div>' for title, detail in s["work"])
    cases = "".join(project_card(PROJ[slug], L, "prototyping") for slug in (
        "postal-sorting-robots", "knee-prosthesis-test-rig", "dual-purpose-cnc",
    ))
    body = page_hero(L, s["kk"], s["h1"], s["lead"], crumbs=crumbs) + f"""
<section class="block soft"><div class="wrap">
  <div class="pp-cta"><div><h2>{s["intake_h"]}</h2><p>{s["intake"]}</p></div>
    <a class="btn btn-gold" href="#contact">{s["inquire"]}</a></div>
</div></section>
<section class="block"><div class="wrap">
  {head_block(s["kk"], s["work_h"])}
  <div class="svc-grid">{work}</div>
</div></section>
<section class="block soft"><div class="wrap">
  {head_block(s["kk"], s["proof_h"])}
  <div class="p-grid">{cases}</div>
</div></section>
"""
    write(path, head(L, s["title"], s["desc"], path, alt, nodes) + nav(L, "services", alt) + body + contact_section(L) + footer(L))


def build_projects_index(L):
    s, u = PROJECTS_PAGE[L], UI[L]
    path, alt = url("projects", L), url("projects", "en" if L == "fa" else "fa")
    nodes = [person_ref(L),
             {"@type": "CollectionPage", "@id": absu(path) + "#page", "url": absu(path), "name": s["title"], "description": s["desc"], "inLanguage": L,
              "about": {"@id": PERSON_ID}, "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": absu(url("project", L, p["slug"])), "name": p[L]["title"]} for i, p in enumerate(PROJECTS)]}},
             breadcrumbs(L, [(u["home"], url("index", L)), (s["h1"], path)])]
    cards = "".join(project_card(p, L) for p in PROJECTS)
    body = page_hero(L, s["kk"], s["h1"], s["lead"], crumbs=[(u["home"], url("index", L)), (s["h1"], None)]) + f"""
<section class="block soft"><div class="wrap"><div class="pc-grid">{cards}</div></div></section>
"""
    write(path, head(L, s["title"], s["desc"], path, alt, nodes) + nav(L, "projects", alt) + body + contact_section(L) + footer(L))


def motion_gallery(p, L):
    panels, choices = [], []
    items = [(True, clip) for clip in p["loops"]]
    photos = [(False, photo) for photo in p["imgs"]]
    items = photos + items if p.get("photo_first") else items + photos
    for is_video, item in items:
        active = not panels
        if is_video:
            label = esc(item[L])
            attrs = 'autoplay' if active else 'hidden preload="none"'
            panels.append(f'<video {attrs} muted loop controls playsinline poster="/{item["poster"]}" src="/{item["file"]}" aria-label="{label}"></video>')
            preview = f'<img src="/{item["poster"]}" alt=""><span aria-hidden="true">▶</span>'
        else:
            src, w, h, fa, en = item
            label = esc(fa if L == "fa" else en)
            hidden = "" if active else " hidden"
            loading = "eager" if active else "lazy"
            panels.append(f'<button{hidden} type="button" class="main" data-full="/{src}" data-alt="{label}" aria-label="{label}">'
                          f'<img loading="{loading}" src="/{src}" width="{w}" height="{h}" alt="{label}"></button>')
            preview = f'<img src="/{thumb(src)}" alt="">'
        if active:
            caption = label
        choices.append(f'<button type="button" aria-pressed="{str(active).lower()}" aria-label="{label}">{preview}</button>')
    return (f'<div class="pp-gal motion-gallery" data-project-gallery="{p['slug']}" data-lb><div class="motion-stage">{"".join(panels)}</div>'
            f'<div class="thumbs" role="group" aria-label="{esc(p[L]["title"])}">{"".join(choices)}</div>'
            f'<div class="cap" aria-live="polite">{caption}</div></div>')


def project_documents(slug, lang):
    doc = PROJECT_DOCUMENTS.get(slug)
    if not doc:
        return ""
    fa = lang == "fa"
    heading = "کاتالوگ و اطلاعات فنی" if fa else "Catalogue & technical data"
    labels = {"fa": "دانلود فارسی", "en": "دانلود انگلیسی"} if fa else {"en": "English PDF", "fa": "Persian PDF"}
    links = []
    for code, label in labels.items():
        if code not in doc["files"]:
            continue
        file = doc["files"][code]
        size = os.path.getsize(os.path.join(ROOT, "downloads", file)) / 1048576
        amount = f"{size:.1f}".translate(str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")) if fa else f"{size:.1f}"
        unit = "مگابایت" if fa else "MB"
        links.append(f'<a href="/downloads/{html.escape(file)}" download type="application/pdf" hreflang="{code}">'
                     f'<span><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/></svg>{label}</span>'
                     f'<small>{amount} {unit}</small></a>')
    return f"""
      <section id="catalogue" class="product-docs" aria-labelledby="docs-title">
        <img src="/downloads/{html.escape(doc["covers"][lang])}" alt="" width="90" height="127" loading="lazy">
        <div><h2 id="docs-title">{heading}</h2><bdi>{html.escape(doc["models"][lang])}</bdi>
          <div class="doc-links">{''.join(links)}</div>
        </div>
      </section>"""


def build_project(p, i, L):
    d, u = p[L], UI[L]
    path, alt = url("project", L, p["slug"]), url("project", "en" if L == "fa" else "fa", p["slug"])
    title = d.get("seo_title") or f'{d["title"]} | {NAME[L]}'
    desc = d.get("seo_desc") or d["short"] + " " + plain(d["desc"][0])
    desc = desc if len(desc) < 300 else desc[:297].rsplit(" ", 1)[0] + "…"
    og = f"/og/{p['slug']}.jpg" if p["imgs"] else "/og-image.jpg"
    imgs_abs = [BASE + "/" + im[0] for im in p["imgs"]]
    work = {"@type": "CreativeWork", "@id": absu(path) + "#work", "name": d["title"], "description": plain(" ".join(d["desc"])),
            "creator": {"@id": PERSON_ID}, "dateCreated": p["date"], "keywords": ", ".join(d["tags"]), "inLanguage": L,
            "url": absu(path)}
    if imgs_abs: work["image"] = imgs_abs
    if d["awards"]: work["award"] = d["awards"]
    nodes = [person_ref(L), work,
             {"@type": "WebPage", "@id": absu(path) + "#page", "url": absu(path), "name": title, "inLanguage": L, "mainEntity": {"@id": absu(path) + "#work"}},
             breadcrumbs(L, [(u["home"], url("index", L)), (PROJECTS_PAGE[L]["h1"], url("projects", L)), (d["title"], path)])]
    # گالری
    if p.get("loops"):
        gal = motion_gallery(p, L)
    elif p["imgs"]:
        cap = lambda im: im[3] if L == "fa" else im[4]
        src, w, hgt = p["imgs"][0][:3]
        hidden = " hidden" if p.get("motion") else ""
        main = (f'<button{hidden} type="button" class="main" data-full="/{src}" data-alt="{esc(cap(p["imgs"][0]) or d["title"])}" aria-label="{esc(d["title"])}">'
                f'<img src="/{src}" alt="{esc(d["title"] + ((" — " + cap(p["imgs"][0])) if cap(p["imgs"][0]) else ""))}" width="{w}" height="{hgt}" fetchpriority="high"></button>')
        thumbs = ""
        if len(p["imgs"]) > 1:
            thumbs = '<div class="thumbs">' + "".join(
                f'<button type="button" data-full="/{im[0]}" data-alt="{esc(cap(im) or d["title"])}" aria-label="{esc(cap(im) or d["title"])}">'
                f'<img src="/{im[0].replace(".webp", "-t.webp")}" alt="{esc(d["title"] + ((" — " + cap(im)) if cap(im) else ""))}" loading="lazy"></button>'
                for im in p["imgs"]) + "</div>"
        capline = f'<div class="cap">{cap(p["imgs"][0])}</div>' if cap(p["imgs"][0]) else ""
        gal = f'<div class="pp-gal" data-lb>{main}{capline}{thumbs}</div>'
        if p.get("motion"):
            clip = p["motion"]
            label = esc(clip[L])
            photo, motion = ("نمای دستگاه", "حرکت") if L == "fa" else ("Full view", "In motion")
            gal = (f'<div class="pp-gal rig-gallery" data-lb>{main}'
                   f'<video autoplay muted loop playsinline controls aria-label="{label}" '
                   f'poster="/{clip["poster"]}" src="/{clip["file"]}"></video>'
                   f'<div class="rig-options" role="group" aria-label="{esc(d["title"])}">'
                   f'<button type="button" aria-pressed="false"><img src="/{thumb(src)}" alt="">{photo}</button>'
                   f'<button type="button" aria-pressed="true"><img src="/{clip["poster"]}" alt="">'
                   f'<span aria-hidden="true">▶</span>{motion}</button></div>'
                   f'<div class="cap">{label}</div></div>')
    else:
        gal = f'<div class="pp-ph">{svg(ICON["image"], 64)}<span>{u["no_photo"]}</span></div>'
    vids = project_aparat(p["aparat_video"], L, nodes) if p.get("aparat_video") else ""
    if p.get("process_videos"):
        heading = "لایه‌نشانی با لیزر چگونه انجام می‌شود؟" if L == "fa" else "How does laser deposition work?"
        cards = []
        for clip in p["process_videos"]:
            title = esc(clip[L])
            player = (f'<video controls playsinline preload="none" aria-label="{title}" poster="/{clip["poster"]}">'
                      f'<source src="/{clip["file"]}" type="video/mp4"></video>')
            cards.append(f'<div class="vid-item"><div class="vid">{player}</div><div class="vid-t">{title}</div></div>')
        vids = (f'<section id="videos" class="block soft"><div class="wrap">{head_block(u["videos"], heading)}<div class="vid-grid">'
                + "".join(cards) + "</div></div></section>")
    if p.get("videos"):
        videos = sorted(p["videos"], key=lambda v: v.get("language") != L)
        def vid_html(v):
            if v.get("file"):
                vc = " v" if v.get("vertical") else ""
                details = ""
                if v.get("language") or v.get("paper"):
                    label = ("مقاله در Scientific Reports" if L == "fa" else "Read the Scientific Reports paper") if v.get("paper") else ("تماشا در آپارات" if L == "fa" else "Watch on Aparat")
                    link = DOI if v.get("paper") else v["aparat"]
                    details = f'<p>{esc(v["desc_" + L])}</p><a class="more-link" href="{esc(link)}">{label} ↗</a>'
                return (f'<div id="video-{esc(v["id"])}" class="vid-item{vc}"><div class="vid{vc}"><video aria-label="{esc(plain(v[L]))}" controls preload="none" playsinline poster="/{v["poster"]}" data-id="{esc(v["id"])}">'
                        f'<source src="/{v["file"]}" type="video/mp4"></video></div><div class="vid-t">{v[L]}</div>{details}</div>')
            return (f'<div><div class="vid"><iframe src="https://www.aparat.com/video/video/embed/videohash/{esc(v["aparat"])}/vt/frame" '
                    f'title="{esc(v[L])}" loading="lazy" allowfullscreen></iframe></div><div class="vid-t">{v[L]}</div></div>')
        one = " one" if len(p["videos"]) == 1 else ""
        vids = (f'<section id="videos" class="block soft"><div class="wrap">{head_block(u["videos"], d["title"])}<div class="vid-grid{one}">'
                + "".join(vid_html(v) for v in videos) + "</div></div></section>")
        for v in videos:
            vo = {"@type": "VideoObject", "name": v[L], "description": v.get("desc_" + L, v[L]), "uploadDate": v.get("date", p["date"]),
                  "creator": {"@id": PERSON_ID}, "about": {"@id": absu(path) + "#work"}}
            if v.get("file"):
                vo["@id"] = absu(path) + "#video-" + v["id"]
                work.setdefault("video", []).append({"@id": vo["@id"]})
                if v.get("language"):
                    vo.update(inLanguage=v["language"], sameAs=v["aparat"])
                if v.get("paper"):
                    nodes.append(scholarly())
                    vo["citation"] = work["citation"] = {"@id": DOI}
                vo.update(contentUrl=BASE + "/" + v["file"], thumbnailUrl=BASE + "/" + v["poster"], duration=v.get("duration", ""))
            else:
                vo.update(embedUrl="https://www.aparat.com/video/video/embed/videohash/" + v["aparat"] + "/vt/frame", url="https://www.aparat.com/v/" + v["aparat"])
            nodes.append({k: x for k, x in vo.items() if x})
    facts = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in d["facts"])
    awards = ("".join(f"<li>{a}</li>" for a in d["awards"]))
    rel = [m for m in MEDIA if p["slug"] in m.get("projects", [])]
    relh = (f'<section class="block media"><div class="wrap">{head_block(u["related_media"], d["title"])}<div class="m-grid">'
            + "".join(media_card(m, L) for m in rel) + "</div></div></section>") if rel else ""
    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    meta = [f'<span class="yr">{u["year"]} {p["year"][0 if L == "fa" else 1]}</span>'] + [f"<span>{t}</span>" for t in d["tags"]]
    if vids:
        video_label = "Watch in English" if L == "en" and p.get("videos") and videos[0].get("language") == "en" else u["videos"]
        meta.append(f'<a href="#videos">▶ {video_label}</a>')
    if p["slug"] in PROJECT_DOCUMENTS:
        caption = "کاتالوگ PDF" if L == "fa" else "PDF catalogue"
        meta.append(f'<a href="#catalogue">{caption}</a>')
    body = page_hero(L, PROJECTS_PAGE[L]["kk"], d["title"], d["short"],
                     crumbs=[(u["home"], url("index", L)), (PROJECTS_PAGE[L]["h1"], url("projects", L)), (d["title"], None)], meta=meta) + f"""
<section class="block"><div class="wrap">
  <div class="pp">
    <div class="reveal">{gal}{project_documents(p["slug"], L)}</div>
    <div class="pp-txt reveal">
      {"".join(f"<p>{md(x)}</p>" for x in d["desc"])}
      <div class="pp-box"><h2>{u["my_role"]}</h2><p>{d["role"]}</p></div>
      <div class="pp-box"><h2>{u["key_facts"]}</h2><table class="pp-facts">{facts}</table></div>
      {f'<div class="pp-box"><h2>{u["awards"]}</h2><ul class="pp-awards">{awards}</ul></div>' if awards else ""}
    </div>
  </div>
</div></section>
{vids}
{relh}
<section class="block" style="padding-top:20px"><div class="wrap">
  <div class="pp-cta reveal"><div><h2>{u["similar"]}</h2><p>{u["similar_p"]}</p></div>
    <div class="btns"><a class="btn btn-gold" href="#contact">{u["start_chat"]}</a><a class="btn btn-ghost" href="{TELEGRAM}" target="_blank" rel="noopener" data-contact="telegram">Telegram</a></div></div>
  <div class="pp-nav">
    <a href="{url("project", L, prev_p["slug"])}" data-project="{prev_p["slug"]}" data-place="prev"><small>{u["prev"]}</small>{prev_p[L]["title"]}</a>
    <a href="{url("project", L, next_p["slug"])}" data-project="{next_p["slug"]}" data-place="next"><small>{u["next"]}</small>{next_p[L]["title"]}</a>
  </div>
</div></section>
"""
    write(path, head(L, title, desc, path, alt, nodes, og_img=og, og_type="article", extra='<link rel="stylesheet" href="/assets/product-docs-v1.0.css">' if p["slug"] in PROJECT_DOCUMENTS else "") + nav(L, "projects", alt) + body + contact_section(L) + footer(L, motion=bool(p.get("motion")), featured=bool(p.get("loops"))))


def build_about(L):
    a, u = ABOUT[L], UI[L]
    path, alt = url("about", L), url("about", "en" if L == "fa" else "fa")
    nodes = [person_full(L), scholarly(),
             {"@type": "ProfilePage", "@id": absu(path) + "#page", "url": absu(path), "name": a["title"], "description": a["desc"], "inLanguage": L,
              "mainEntity": {"@id": PERSON_ID}, "dateModified": TODAY.isoformat()},
             breadcrumbs(L, [(u["home"], url("index", L)), (a["kk"], path)])]
    facts = "".join(f'<div class="fact"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in a["facts"])
    hons = "".join(honor_card(x, L) for x in HONORS)
    tl = ""
    for e in EXPERIENCE:
        w, t, o, dsc = e[L]
        more = f'<a class="tl-more" href="{url("project", L, e["project"])}" data-project="{e["project"]}" data-place="about">{PROJ[e["project"]][L]["title"]} ←</a>' if e.get("project") else ""
        if L == "en": more = more.replace(" ←</a>", " →</a>")
        dp = f'<p class="tl-d">{dsc}</p>' if dsc else ""
        tl += f'<div class="tl reveal"><div class="when">{w}</div><h3>{t}</h3><div class="org">{o}</div>{dp}{more}</div>'
    edu = "".join(f'<div class="card reveal"><div class="when">{w}</div><h3>{t}</h3><div class="org">{o}</div><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>'
                  for w, t, o, li in (e[L] for e in EDUCATION))
    P = PUB[L]
    def chips(cs): return "".join(f'<span class="chip">{esc(c)}</span>' for c in cs)
    skills = "".join(f'<div class="skill-cat"><h3>{t}</h3><div class="chips">{chips(cs)}</div></div>'
                     for t, cs in (s[L] for s in SKILLS))
    body = page_hero(L, a["kk"], a["h1"],
                     crumbs=[(u["home"], url("index", L)), (a["kk"], None)], portrait=True) + f"""
<section class="block" id="about"><div class="wrap">
  <div class="about">
    <div class="reveal">{"".join(f"<p>{x}</p>" for x in a["paras"])}
      <div class="btns" style="margin-top:8px"><a class="btn btn-gold" href="/Resume.pdf" download>{u["resume"]}</a></div></div>
    <div class="facts reveal">{facts}</div>
  </div>
</div></section>
<section class="block honors" id="honors"><div class="wrap">
  {head_block(a["kk"], a["hon_h"])}
  {honors_photo(L)}
  <div class="h-grid">{hons}</div>
</div></section>
<section class="block" id="experience"><div class="wrap">
  {head_block(a["kk"], a["exp_h"])}
  <div class="timeline">{tl}</div>
</div></section>
<section class="block soft" id="education"><div class="wrap">
  {head_block(a["kk"], a["edu_h"])}
  <div class="edu">{edu}</div>
  <p class="edu-note">{EDU_NOTE[L]}</p>
</div></section>
<section class="block" id="publications"><div class="wrap">
  {head_block(a["kk"], a["pub_h"])}
  <div class="pub reveal">
    <span class="jbadge">{P["badge"]}</span>
    <div class="ptitle">{PUB["title"]}</div>
    <p class="pfa">{P["abstract"]}</p>
    <div class="authors">{PUB["authors"]}</div>
    <div class="prole">{P["role"]}</div>
    <div class="pmeta">{"".join(f"<span>{x}</span>" for x in P["meta"])}</div>
    <a class="plink" href="{DOI}" target="_blank" rel="noopener">{P["link"]}</a>
  </div>
</div></section>
<section class="block soft" id="skills"><div class="wrap">
  {head_block(a["kk"], a["skills_h"])}
  <div class="reveal">{skills}</div>
</div></section>
"""
    write(path, head(L, a["title"], a["desc"], path, alt, nodes, og_type="profile") + nav(L, "about", alt) + body + contact_section(L) + footer(L))


def build_media(L):
    s, u = MEDIA_PAGE[L], UI[L]
    path, alt = url("media", L), url("media", "en" if L == "fa" else "fa")
    nodes = [person_ref(L),
             {"@type": "CollectionPage", "@id": absu(path) + "#page", "url": absu(path), "name": s["title"], "description": s["desc"], "inLanguage": L,
              "about": {"@id": PERSON_ID}, "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "item": media_ld(m, L)} for i, m in enumerate(MEDIA)]}},
             breadcrumbs(L, [(u["home"], url("index", L)), (s["h1"], path)])]
    cards = "".join(media_card(m, L) for m in MEDIA)
    body = page_hero(L, s["kk"], s["h1"], s["lead"], crumbs=[(u["home"], url("index", L)), (s["h1"], None)]) + f"""
<section class="block media"><div class="wrap"><div class="m-grid">{cards}</div></div></section>
"""
    write(path, head(L, s["title"], s["desc"], path, alt, nodes) + nav(L, "media", alt) + body + contact_section(L) + footer(L))


# ---------------------------------------------------------------- فایل‌های جانبی
def build_extras():
    # en.html قدیمی → /en/
    open(os.path.join(ROOT, "en.html"), "w", encoding="utf-8").write(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{NAME["en"]}</title>'
        f'<link rel="canonical" href="{BASE}/en/"><meta name="robots" content="noindex, follow">'
        f'<meta http-equiv="refresh" content="0; url=/en/"></head><body><a href="/en/">{NAME["en"]}</a></body></html>\n')
    # 404
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(
        head("fa", "صفحه پیدا نشد | " + NAME["fa"], "این صفحه وجود ندارد.", "/404.html", "/404.html", [person_ref("fa")]).replace(
            '<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
        + nav("fa", None, "/en/") + page_hero("fa", "۴۰۴", "این صفحه پیدا نشد", "Page not found.")
        + f'<section class="block"><div class="wrap center"><div class="btns center"><a class="btn btn-gold" href="/">خانه</a>'
          f'<a class="btn btn-gold" href="/projects.html">پروژه‌ها</a><a class="btn btn-gold" href="/en/">English</a></div></div></section>'
        + footer("fa"))
    # sitemap
    alt_of = {}
    for pth in PAGES:
        if pth.startswith("/en/"): alt_of[pth] = pth[3:] or "/"
        else: alt_of[pth] = "/en" + pth
    rows = []
    for pth in PAGES:
        fa_p = pth if not pth.startswith("/en/") else alt_of[pth]
        en_p = alt_of[pth] if not pth.startswith("/en/") else pth
        rows.append(f'  <url><loc>{absu(pth)}</loc>\n'
                    f'    <xhtml:link rel="alternate" hreflang="fa" href="{absu(fa_p)}"/><xhtml:link rel="alternate" hreflang="en" href="{absu(en_p)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{absu(fa_p)}"/></url>')
    for f in ("Resume.pdf", "bmn14-paper.pdf"):
        rows.append(f"  <url><loc>{BASE}/{f}</loc></url>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows) + "\n</urlset>\n")
    # robots
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {BASE}/sitemap.xml\n")
    # llms.txt
    lines = [f"# {NAME['en']} ({NAME['fa']})", "",
             f"> {DISAMBIG['en']} He designs custom machinery and industrial robots and follows them through fabrication, assembly and commissioning; he also offers quality-controlled batch production of industrial parts and consulting. Based in Tehran, Iran.", "",
             f"> {DISAMBIG['fa']}", "",
             "## Key facts", "",
             "- MSc in Mechanical Engineering (Applied Design), Sharif University of Technology (supervisor: Prof. Mohammad Durali); BSc, Iran University of Science and Technology.",
             "- Led the mechanical design of Iran National Post's postal sorting robots (Tensor Intelligent Machines) across three generations: 80 robots in Tehran and Kermanshah; third generation produced as a 200-unit series (1.8 m/s, ~10 kg, 55×55 cm).",
             "- Built a 6-DOF knee prosthesis constraint and stability test apparatus per ASTM F1223 — the first of its kind in Iran.",
             "- Awards: Laureate, 64th Alborz Prize (2026); 2nd Place, 26th Khwarizmi Youth Award (2025); 2nd Place, 24th Khwarizmi Youth Award (2023).",
             f"- Publication: “{PUB['title']}”, Scientific Reports, 2025 ({DOI}).",
             "- Current role: Senior Mechanical Engineer at Karun HiTech Solutions (8,000+ industrial parts delivered).",
             "- Open to: design-and-build projects, multi-robot mobile fleets, batch production of parts with QC, automation/PLC, test rigs, career and award-application consulting. Not seeking employment.", "",
             "## Pages", "",
             f"- [Home (English)]({BASE}/en/): overview", f"- [Services]({BASE}/en/services.html): what he offers, process and FAQ",
             f"- [Industrial prototyping]({BASE}/en/industrial-prototyping.html): functional prototypes, design for manufacturing and first-batch preparation",
             f"- [Projects]({BASE}/en/projects.html): all design-and-build projects", f"- [About]({BASE}/en/about.html): experience, education, awards, publication, skills",
             f"- [Media]({BASE}/en/media.html): TV interviews, documentary and news", f"- [Persian home / صفحه‌ی اصلی فارسی]({BASE}/)", ""]
    lines += ["## Projects", ""] + [f"- [{p['en']['title']}]({absu(url('project', 'en', p['slug']))}): {p['en']['short']}" for p in PROJECTS] + [""]
    lines += ["## Contact", "", f"- Email: {EMAIL}", f"- Phone: {PHONE_EN}", f"- LinkedIn: {LINKEDIN}", f"- Telegram: {TELEGRAM}", f"- Bale: {BALE}", f"- Instagram: {INSTAGRAM}", ""]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))


def build_og_images():
    try:
        from PIL import Image
    except ImportError:
        print("Pillow not installed: skipping og images (pip install pillow)"); return
    def fit(src, dst, bg=(255, 255, 255), cover=False):
        if os.path.exists(dst): return
        im = Image.open(src).convert("RGB")
        W, H = 1200, 630
        if cover:
            r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
            x, y = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((x, y, x + W, y + H)); out = im
        else:
            r = min(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
            out = Image.new("RGB", (W, H), bg); out.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        out.save(dst, quality=82, optimize=True, progressive=True)
    fit(os.path.join(ROOT, "cover.jpg"), os.path.join(ROOT, "og-image.jpg"), cover=True)
    for p in PROJECTS:
        if p["imgs"]: fit(os.path.join(ROOT, p["imgs"][0][0]), os.path.join(ROOT, "og", p["slug"] + ".jpg"))


def check():
    bad = {"ٔ": "همزه‌ی روی ه", "ۀ": "ۀ", "ي": "ي عربی", "ك": "ك عربی"}
    for pth in PAGES:
        s = open(out_path(pth), encoding="utf-8").read()
        for ch, n in bad.items():
            assert ch not in s, f"{pth}: forbidden char {n}"
        for ref in re.findall(r'(?:src|href|data-full|poster)="(/[^"#?]*)"', s):
            if ref.endswith("/") or ref.startswith("//"): continue
            assert os.path.exists(os.path.join(ROOT, ref.lstrip("/"))), f"{pth}: missing {ref}"


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(SRC, "site.css"), os.path.join(ROOT, "assets", "site.css"))
    shutil.copy(os.path.join(SRC, "site.js"), os.path.join(ROOT, "assets", "site.js"))
    build_og_images()
    for L in LANGS:
        build_home(L); build_services(L); build_prototyping(L); build_projects_index(L); build_about(L); build_media(L)
        for m in MEDIA: build_media_detail(m, L)
        for i, p in enumerate(PROJECTS): build_project(p, i, L)
    build_extras()
    check()
    print(f"built {len(PAGES)} pages")
