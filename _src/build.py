#!/usr/bin/env python3
"""يولّد كل صفحات الموقع من content.py. التشغيل: pip install segno ثم python3 _src/build.py"""
import hashlib
import json, datetime, sys
from pathlib import Path
from html import escape as E
sys.path.insert(0, str(Path(__file__).parent))
from content import *
try: import segno
except ImportError: sys.exit('pip install segno')

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://aliabbas19.github.io/'
TODAY = datetime.date.today().isoformat()
PHONE = '+9647854870424'; MAIL = 'ali.abbas.it630@gmail.com'
GP = 'https://play.google.com/store/apps/details?id=com.greenstorm.thetalook'; AS = 'https://apps.apple.com/app/id6765642789'
GOOGLE = 'https://www.google.com/maps?cid=9435561757069539413'
SOCIAL = [('LinkedIn', 'https://www.linkedin.com/in/aliabbas24/'), ('GitHub', 'https://github.com/aliabbas19'), ('Instagram', 'https://www.instagram.com/ali_abbas_2_/'), ('TikTok', 'https://www.tiktok.com/@ali_abbas_2_')]
# short fingerprint of each asset, so browsers fetch the new file as soon as it changes
VER = {f: hashlib.md5((Path(__file__).resolve().parent.parent / 'assets' / f).read_bytes()).hexdigest()[:8] for f in ('site.css', 'site.js')}
QR = segno.make('https://wa.me/9647854870424', error='m').svg_inline(border=0, dark='#1a1a1a', omitsize=True)
SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16Z" fill="currentColor"/></svg>'
BARS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>'

def path(lang, key=None):
    slug = STORY['slug'] if key == 'story' else SERVICES[key]['slug'] if key else ''
    return ('ar/' if lang == 'ar' else '') + (slug + '/' if slug else '')

class Page:
    def __init__(s, lang, key=None):
        s.lang, s.key, s.ar = lang, key, lang == 'ar'
        s.lz = '' if key else 'loading="lazy"'
        s.path = path(lang, key); s.up = '../' * s.path.count('/')
    def t(s, pair): return pair[0] if s.ar else pair[1]
    def L(s, ar, en): return ar if s.ar else en
    def to(s, key=None, lang=None): return (s.up + path(lang or s.lang, key)) or './'

    def head(s, title, desc, og, graph):
        alt = ''.join(f'<link rel="alternate" hreflang="{h}" href="{BASE}{path(l, s.key)}">\n' for h, l in (('ar', 'ar'), ('en', 'en'), ('x-default', 'en')))
        redirect = "if(/[?&]lang=ar\\b/.test(location.search))location.replace('ar/'+location.hash);" if s.path == '' else ''
        pre = ['kufi-ar', 'plex-arabic-400'] if s.ar else ['archivo', 'plex-latin-400']
        return f'''<!DOCTYPE html>
<html lang="{s.lang}" dir="{'rtl' if s.ar else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}{s.path}">
{alt}<meta name="robots" content="max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{s.L('علي عباس', 'Ali Abbas')}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}{s.path}">
<meta property="og:image" content="{BASE}assets/og/{og}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{s.L('ar_IQ', 'en_US')}">
<meta property="og:locale:alternate" content="{s.L('en_US', 'ar_IQ')}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#263a66">
<link rel="icon" href="{s.up}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{s.up}assets/icon-180.png">
{''.join(f'<link rel="preload" href="{s.up}assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' + chr(10) for f in pre)}<link rel="stylesheet" href="{s.up}assets/site.css?v={VER['site.css']}">
<script>(function(d){{{redirect}d.classList.add('js');try{{var t=localStorage.getItem('aa-theme');if(t)d.dataset.theme=t}}catch(e){{}}}})(document.documentElement)</script>
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))}</script>
</head>
<body>
<a class="skip" href="#main">{s.L('انتقل إلى المحتوى', 'Skip to content')}</a>
'''
    def header(s):
        h = '' if s.key is None else s.to()
        items = [('services', 'الخدمات', 'Services'), ('work', 'الأعمال', 'Work'), ('about', 'الخبرة', 'Experience'), ('contact', 'تواصل', 'Contact')]
        nav = ''.join(f'<a href="{"" if i == "contact" else h}#{i}">{s.L(a, e)}</a>' for i, a, e in items)
        other = 'en' if s.ar else 'ar'
        return f'''<header class="top {"pos" if s.key == "story" else s.key or ""}"><div class="wrap">
<a class="brand" href="{s.to()}">{s.L('علي عباس', 'Ali Abbas')}</a>
<nav class="nav" id="nav" aria-label="{s.L('أقسام الموقع', 'Sections')}">{nav}</nav>
<div class="tools">
<a class="tool" href="{s.to(s.key, other)}" hreflang="{other}" lang="{other}">{'English' if s.ar else 'العربية'}</a>
<button class="tool" id="theme" type="button" aria-label="{s.L('تبديل الوضع الليلي', 'Toggle dark mode')}">{SUN}</button>
<button class="tool menu" id="menu" type="button" aria-expanded="false" aria-controls="nav" aria-label="{s.L('القائمة', 'Menu')}">{BARS}</button>
</div></div></header>
'''
    def chips(s, sel):
        return '<div class="chips">' + ''.join(f'<label><input type="checkbox" name="k" value="{k}" data-name="{s.t(SERVICES[k]["name"])}" data-line="{s.t(SERVICES[k]["line"])}"{" checked" if k == sel else ""}><span>{s.t(SERVICES[k]["name"])}</span></label>' for k in ORDER) + '</div>'
    def faq(s, qs):
        d = ''.join(f'<div><dt>{s.t(q)}</dt><dd>{s.t(a)}</dd></div>' for q, a in qs)
        return f'<section class="sec faq" id="faq"><div class="wrap"><h2>{s.L("قبل ما نبدأ", "Before we start")}</h2><dl>{d}</dl></div></section>\n'
    def invoice(s, rows, big=False):
        """rows: (html, html)"""
        return f'<ol class="inv{" big" if big else ""}"><li class="hd"><span class="no">{s.L("ت", "No.")}</span><span>{s.L("المادة", "Item")}</span><span>{s.L("التفاصيل", "Details")}</span></li>' + ''.join(f'<li><span class="no"></span><h3>{a}</h3><p>{b}</p></li>' for a, b in rows) + '</ol>'
    def terms(s):
        return f'<div class="terms"><h3>{s.L("شروط الشغل", "Terms of work")}</h3><ol>' + ''.join(f'<li>{s.t(b)}</li>' for a, b in STEPS) + '</ol></div>'
    def contact(s, sel):
        return f'''<section class="sec sheet yellow contact" id="contact"><div class="wrap">
<div><h2>{s.L('احچيلي شنو تحتاج', 'Tell me what you need')}</h2>
<p>{s.L('املي الوصل ويوصلني على واتساب. عادةً أرد بنفس اليوم.', 'Fill in the order and it reaches me on WhatsApp. I usually reply the same day.')}</p>
<dl class="ways">
<div><dt>{s.L('واتساب', 'WhatsApp')}</dt><dd><a class="wa ltr" href="https://wa.me/9647854870424">+964 785 487 0424</a></dd></div>
<div><dt>{s.L('اتصال', 'Phone')}</dt><dd><a class="ltr" href="tel:{PHONE}">0785 487 0424</a></dd></div>
<div><dt>{s.L('البريد', 'Email')}</dt><dd><a class="ltr" href="mailto:{MAIL}">{MAIL}</a></dd></div>
</dl></div>
<form class="brief" id="brief" novalidate>
<label class="fld"><span>{s.L('الاسم', 'Name')}</span><input name="n" autocomplete="name" maxlength="80"></label>
<fieldset class="pick"><legend>{s.L('المطلوب', 'Order')}</legend>{s.chips(sel)}</fieldset>
<label class="fld col"><span>{s.L('التفاصيل', 'Details')}</span><textarea name="d" rows="4" maxlength="1200"></textarea></label>
<p class="err" role="alert" data-msg="{s.L('اختار خدمة أو اكتب التفاصيل حتى ينرسل الطلب.', 'Pick a service or write the details to send.')}"></p>
<div class="go"><button class="btn gold" value="wa">{s.L('أرسل على واتساب', 'Send on WhatsApp')}</button><button class="btn ghost" value="mail">{s.L('أرسل بالإيميل', 'Send by email')}</button></div>
</form></div></section>
'''
    def footer(s):
        soc = ''.join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>' for n, u in SOCIAL)
        soc += f'<a href="{GOOGLE}" target="_blank" rel="noopener">{s.L("تقييماتي على Google", "Google reviews")}</a>'
        return f'''</main>
<footer class="foot"><div class="wrap"><span>© {TODAY[:4]} {s.L('علي عباس، كربلاء، العراق', 'Ali Abbas, Karbala, Iraq')}</span>{soc}</div></footer>
<script src="{s.up}assets/site.js?v={VER['site.js']}" defer></script>
</body>
</html>
'''
    def stores(s): return f'<a href="{GP}" target="_blank" rel="noopener">Google Play</a><a href="{AS}" target="_blank" rel="noopener">App Store</a>'
    def screen(s): return f'<img class="screen" src="{s.up}work/pos-screen.webp" width="724" height="484" {s.lz} alt="{s.L("شاشة البيع في نظام كاشير العطور: البحث عن المادة، الفاتورة، والحساب السابق", "Perfume cashier system checkout screen: item search, invoice and previous balance, in Arabic")}">'
    def phones(s):
        a = [('scan', 'شاشة فحص البشرة في ThetaLook', 'ThetaLook skin scan screen'), ('analysis', 'نتيجة تحليل البشرة في ThetaLook', 'ThetaLook skin analysis result'), ('shop', 'متجر ThetaLook', 'ThetaLook shop')]
        return '<div class="phones">' + ''.join(f'<img src="{s.up}work/thetalook-{n}.webp" width="239" height="519" {s.lz} alt="{s.L(x, y)}">' for n, x, y in a) + '</div>'

# ---------- structured data ----------
def person(p):
    return {'@type': 'Person', '@id': BASE + '#ali', 'name': p.L('علي عباس', 'Ali Abbas'), 'alternateName': p.L('Ali Abbas', 'علي عباس'), 'jobTitle': p.L('مهندس برمجيات', 'Software Engineer'), 'url': BASE + path(p.lang), 'image': BASE + 'ali.jpg', 'email': 'mailto:' + MAIL, 'telephone': PHONE,
            'address': {'@type': 'PostalAddress', 'addressLocality': p.L('كربلاء', 'Karbala'), 'addressCountry': 'IQ'},
            'alumniOf': {'@type': 'CollegeOrUniversity', 'name': p.L('جامعة كربلاء', 'University of Karbala')}, 'knowsLanguage': ['ar', 'en'],
            'knowsAbout': ['Flutter', 'Mobile app development', 'Web development', 'Point of sale systems', 'Desktop software', 'Supabase', 'Network security'], 'sameAs': [u for _, u in SOCIAL] + [GOOGLE]}
def service(p, k):
    v = SERVICES[k]
    return {'@type': 'Service', '@id': f'{BASE}{path(p.lang, k)}#service', 'name': p.t(v['plural']), 'description': p.t(v['desc']), 'url': BASE + path(p.lang, k), 'provider': {'@id': BASE + '#ali'}, 'areaServed': {'@type': 'Country', 'name': p.L('العراق', 'Iraq')}}

# ---------- pages ----------
def home(lang):
    p = Page(lang); t, L = p.t, p.L
    graph = [person(p), {'@type': 'WebSite', '@id': BASE + '#site', 'url': BASE, 'name': 'Ali Abbas', 'alternateName': 'علي عباس', 'inLanguage': ['ar', 'en'], 'publisher': {'@id': BASE + '#ali'}},
             {'@type': 'ProfilePage', 'url': BASE + p.path, 'name': t(HOME['title']), 'inLanguage': lang, 'dateModified': f'{TODAY}T12:00:00+03:00', 'isPartOf': {'@id': BASE + '#site'}, 'mainEntity': {'@id': BASE + '#ali'}}] + [service(p, k) for k in ORDER]
    o = p.head(t(HOME['title']), t(HOME['desc']), f'home-{lang}', graph) + p.header()
    first = SERVICES['pos']
    o += f'''<main id="main">
<section class="hero"><div class="wrap">
<div class="hero-t">
<h1><b>{L('علي عباس', 'Ali Abbas')}</b> <span>{t(HOME['role'])}</span></h1>
<fieldset class="pick"><legend>{L('شنو تحتاج؟ اختار ويطلعلك الوصل', 'What do you need? Pick, and your receipt prints')}</legend>{p.chips('pos')}</fieldset>
<div class="go"><a class="btn gold wa" href="https://wa.me/9647854870424">{L('أرسل الطلب على واتساب', 'Send it on WhatsApp')}</a><a class="btn ghost" href="#work">{L('شوف الأعمال', 'See the work')}</a></div>
</div>
<div class="printer"><div class="slot"></div><div class="feed"><div class="paper">
<p class="nm">{L('علي عباس', 'Ali Abbas')}</p>
<p class="cn">{L('هندسة برمجيات، كربلاء', 'Software engineering, Karbala')}</p>
<hr>
<p class="row"><span>{L('التاريخ', 'Date')}</span><span class="ltr" id="when">{TODAY}</span></p>
<hr>
<ul class="items" id="items" aria-live="polite" data-none="{L('ما اخترت شي بعد', 'Nothing picked yet')}"><li><b>{t(first['name'])}</b><small>{t(first['line'])}</small></li></ul>
<hr>
<p class="row"><span>{L('الكلفة', 'Cost')}</span><b>{L('نتفق عليها قبل البدء', 'Agreed before we start')}</b></p>
<p class="row"><span>{L('الرد', 'Reply')}</span><b>{L('عادةً بنفس اليوم', 'Usually same day')}</b></p>
<hr class="qr-line">
<div class="qr">{QR}<p>{L('امسح الرمز بموبايلك وتنفتح محادثة واتساب وياي.', 'Scan with your phone to open a WhatsApp chat with me.')}</p></div>
</div></div></div>
</div></section>

<section class="sec" id="work" style="padding-bottom:clamp(36px,4vw,56px)"><div class="wrap"><div class="head" style="margin:0"><h2>{L('أنظمة شغالة اليوم', 'Systems in use today')}</h2><p>{L('بالمحلات، وبمركز صحي، وعلى متاجر التطبيقات.', 'In shops, in a health centre and on the app stores.')}</p></div></div></section>
<article class="show pos"><div class="wrap">{p.screen()}
<div><h3>{L('كاشير ومخازن لتاجر عطور بالجملة', 'Cashier and stock for a perfume wholesaler')}</h3>
<p>{L('سوق الشورجة ببغداد. كل محطة كاشير تبيع على قاعدة بيانات محلية خاصة بيها، بدون الاعتماد على الشبكة.', "Shorja market, Baghdad. Each cashier station sells on its own local database, with no network dependency.")}</p>
<ul><li>{L('مزامنة مشفّرة بين المحطات عبر USB أو الشبكة المحلية', 'Encrypted sync between stations over USB or LAN')}</li><li>{L('وصولات حرارية بالعربي وفواتير A4', 'Arabic thermal receipts and A4 invoices')}</li><li>{L('ربط الميزان، وسجل تدقيق، ومرتجعات بسعر وقت البيع', 'Scale integration, audit trail and refunds at the original price')}</li></ul>
<p class="tech">Flutter Desktop, Riverpod 2, Drift, SQLite, AES-256-GCM</p>
<p class="lk"><a href="{p.to('pos')}">{L('كيف يشتغل نظام الكاشير', 'How the cashier system works')}</a><a href="{p.to('story')}">{L('قصة هذا النظام', 'The story behind it')}</a></p></div></div></article>
<article class="show theta"><div class="wrap">
<div><h3>{L('ThetaLook، تطبيق عناية بالبشرة بالذكاء الاصطناعي', 'ThetaLook, an AI skincare app')}</h3>
<p>{L('منشور على Google Play و App Store. أبني وأطلق ميزاته بـ Flutter وأدير خادم Supabase في بيئة التشغيل.', 'Live on Google Play and the App Store. I build and ship its Flutter features and run the Supabase backend in production.')}</p>
<ul><li>{L('تحليل بشرة وروتين مخصص وأدلة مكياج', 'Skin analysis, personalised routines and makeup guides')}</li><li>{L('متجر مع تتبع الطلبات ومجتمع مع مراسلة', 'Shop with order tracking and a community with messaging')}</li><li>{L('عربي وإنجليزي بالاتجاهين', 'Arabic and English in both directions')}</li></ul>
<p class="tech">Flutter, Dart, Supabase</p><p class="lk">{p.stores()}</p></div>
{p.phones()}</div></article>
<section class="sec"><div class="wrap"><ul class="list">{''.join(f'<li><h3>{t(a)}</h3><p>{t(b)}</p><p class="tech">{c}</p></li>' for a, b, c in PROJECTS)}</ul></div></section>

<section class="sec sheet pink" id="services"><div class="wrap"><div class="head"><h2>{L('شنو أبني إلك', 'What I can build for you')}</h2><p>{L('الواجهة والكود وقاعدة البيانات والإطلاق أشتغلها بنفسي. تتعامل ويا شخص واحد.', 'I handle the interface, the code, the database and the launch myself. You deal with one person.')}</p></div>
{p.invoice([(f'<a href="{p.to(k)}">{t(SERVICES[k]["plural"])}</a>', t(SERVICES[k]["short"])) for k in ORDER], True)}
{p.terms()}</div></section>

<section class="sec" id="about"><div class="wrap">
<div class="about"><img src="{p.up}ali.jpg" width="200" height="200" loading="lazy" alt="{L('علي عباس، مهندس برمجيات', 'Ali Abbas, software engineer')}">
<div><h2>{L('منو علي عباس؟', 'Who is Ali Abbas?')}</h2><p>{L('مهندس برمجيات من كربلاء. بديت بالعمل الحر سنة 2022، وقدت قسم تطوير الموبايل والويب في Iraq Tech، وهسه أشتغل على ThetaLook. خلفيتي بالشبكات والأمن تعني إني أفهم أيضاً شلون تنشر البرامج وشلون تنحمي، مو بس شلون تنكتب.', 'A software engineer from Karbala. I started freelancing in 2022, led mobile and web development at Iraq Tech, and now work on ThetaLook. A networking and security background means I also understand how software is deployed and protected, not only how it is written.')}</p>
<div class="go"><a class="btn ghost" href="{p.up}Ali_Abbas_CV.pdf">{L('السيرة الذاتية PDF', 'Read my CV (PDF)')}</a></div></div></div>
<ol class="jobs">{''.join(f'<li><span class="t">{t(w)}</span><div><h3>{t(a)}</h3><p>{t(b)}</p></div></li>' for w, a, b in JOBS)}</ol>
<div class="cols"><div><h3>{L('الأدوات', 'Tools')}</h3><dl>{''.join(f'<div><dt>{t(a)}</dt><dd class="tech">{b}</dd></div>' for a, b in SKILLS)}</dl></div>
<div><h3>{L('الشهادات', 'Certificates')}</h3><ul>{''.join(f'<li><span>{a}</span><span>{b}</span></li>' for a, b in CERTS)}</ul></div></div>
</div></section>
'''
    o += p.faq(FAQ) + p.contact(None) + p.footer()
    return p, o

def svc(lang, k):
    p = Page(lang, k); v = SERVICES[k]; t, L = p.t, p.L
    graph = [person(p), service(p, k), {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': L('الرئيسية', 'Home'), 'item': BASE + path(lang)}, {'@type': 'ListItem', 'position': 2, 'name': t(v['plural']), 'item': BASE + p.path}]}]
    o = p.head(t(v['title']), t(v['desc']), f'{v["slug"]}-{lang}', graph) + p.header()
    media = p.screen() if v['shot'] == 'pos' else p.phones() if v['shot'] == 'theta' else ''
    story = f'<p><a class="more" href="{p.to("story")}">{t(STORY["more"])}</a></p>' if k == 'pos' else ''
    lk = f'<p class="lk">{p.stores()}</p>' if v['shot'] == 'theta' else ''
    o += f'''<main id="main">
<section class="shero {k}{' has' if media else ''}"><div class="wrap">
<nav class="crumb" aria-label="{L('مسار الصفحة', 'Breadcrumb')}"><a href="{p.to()}">{L('الرئيسية', 'Home')}</a> / <span aria-current="page">{t(v['plural'])}</span></nav>
<div class="in"><div><h1>{t(v['h1'])}</h1><p>{t(v['lead'])}</p>
<div class="go"><a class="btn gold wa" href="https://wa.me/9647854870424">{L('اسألني على واتساب', 'Ask me on WhatsApp')}</a></div>{lk}</div>{media}</div></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>{t(v['incl_h'])}</h2></div>{p.invoice([(t(a), t(b)) for a, b in v['incl']])}</div></section>
<section class="sec sheet pink"><div class="wrap case"><h2>{t(v['case_h'])}</h2><div>{''.join(f'<p>{t(c)}</p>' for c in v['case'])}{story}</div></div></section>
{p.faq(v['faq'])}<nav class="wrap other" aria-label="{L('خدمات ثانية', 'Other services')}" style="padding-bottom:clamp(56px,7vw,96px)"><span>{L('أبني أيضاً:', 'I also build:')}</span>{''.join(f'<a href="{p.to(x)}">{t(SERVICES[x]["plural"])}</a>' for x in ORDER if x != k)}</nav>
'''
    o += p.contact(k) + p.footer()
    return p, o

def story(lang):
    p = Page(lang, 'story'); v = STORY; t, L = p.t, p.L
    pub = '2026-12-22T12:00:00+03:00'
    graph = [person(p), {'@type': 'Article', 'headline': t(v['h1']), 'description': t(v['desc']), 'inLanguage': lang, 'url': BASE + p.path, 'mainEntityOfPage': BASE + p.path, 'image': [BASE + 'work/pos-screen.webp', BASE + f'assets/og/shorja-story-{lang}.jpg'], 'datePublished': pub, 'dateModified': f'{TODAY}T12:00:00+03:00', 'author': {'@id': BASE + '#ali'}, 'publisher': {'@id': BASE + '#ali'}, 'about': {'@id': f'{BASE}{path(lang, "pos")}#service'}},
             service(p, 'pos'),
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': BASE + u} for i, (n, u) in enumerate([(L('الرئيسية', 'Home'), path(lang)), (t(SERVICES['pos']['plural']), path(lang, 'pos')), (t(v['crumb']), p.path)], 1)]}]
    paras = lambda k: ''.join(f'<p>{t(x)}</p>' for x in v[k])
    hd = (L('قبل', 'Before'), L('بعد', 'After'))
    rows = ''.join(f'<li><h3>{t(a)}</h3><p data-l="{hd[0]}">{t(b)}</p><p data-l="{hd[1]}">{t(c)}</p></li>' for a, b, c in v['ba'])
    goods = [(L('جذاب', 'Jathab'), L('نص كيلو', '½ kg'), '22.58'), (L('دارج', 'Darj'), L('1 كيلو', '1 kg'), '50.00'), (L('تراب الذهب', 'Turab Al-Dahab'), L('ربع كيلو', '¼ kg'), '8.93')]
    slip = ''.join(f'<li><span>{a}<small>{b}</small></span><span class="ltr">${c}</span></li>' for a, b, c in goods)
    o = p.head(t(v['title']), t(v['desc']), f'shorja-story-{lang}', graph) + p.header()
    o += f'''<main id="main">
<article>
<header class="shero pos"><div class="wrap">
<nav class="crumb" aria-label="{L('مسار الصفحة', 'Breadcrumb')}"><a href="{p.to()}">{L('الرئيسية', 'Home')}</a> / <a href="{p.to('pos')}">{t(SERVICES['pos']['plural'])}</a> / <span aria-current="page">{t(v['crumb'])}</span></nav>
<h1>{t(v['h1'])}</h1><p>{t(v['lead'])}</p>
<div class="wide">{p.screen()}</div></div></header>
<section class="sec after-wide"><div class="wrap"><div class="head"><h2>{t(v['ba_h'])}</h2><p>{t(v['ba_p'])}</p></div>
<ul class="inv ba"><li class="hd"><span></span><span>{hd[0]}</span><span>{hd[1]}</span></li>{rows}</ul></div></section>
<section class="sec sheet pink"><div class="wrap story"><div><h2>{t(v['pr_h'])}</h2>{paras('pr')}</div>
<figure><div class="slip"><b>{L('وصل بيع', 'Sales receipt')}</b><ul>{slip}</ul><p><span>{L('المجموع', 'Total')}</span><span class="ltr">$81.51</span></p></div><figcaption>{t(v['slip_note'])}</figcaption></figure></div></section>
<section class="sec"><div class="wrap case"><h2>{t(v['sy_h'])}</h2><div>{paras('sy')}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap case"><h2>{t(v['ask_h'])}</h2><div><p>{t(v['ask_p'])}</p><ul class="ticks">{''.join(f'<li>{t(x)}</li>' for x in v['ask'])}</ul></div></div></section>
</article>
'''
    o += p.contact('pos') + p.footer()
    return p, o

pages = [home(l) for l in ('en', 'ar')] + [svc(l, k) for k in ORDER for l in ('en', 'ar')] + [story(l) for l in ('en', 'ar')]
for p, html in pages:
    if p.ar:  # keep a lone waw/baa attached to the word after it
        h, b = html.split('<body>', 1); html = h + '<body>' + b.replace(' و ', ' و&nbsp;').replace('بـ ', 'بـ&nbsp;')
    f = ROOT / p.path / 'index.html'; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(html, encoding='utf-8')

urls = ''.join(f'<url><loc>{BASE}{p.path}</loc><lastmod>{TODAY}</lastmod>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{BASE}{path(l, p.key)}"/>' for h, l in (('ar', 'ar'), ('en', 'en'), ('x-default', 'en'))) + '</url>\n' for p, _ in pages)
(ROOT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n', encoding='utf-8')
en = lambda k: SERVICES[k]
(ROOT / 'llms.txt').write_text(f'''# Ali Abbas (علي عباس)

> {HOME['desc'][1]} Based in Karbala, works with clients in Iraq and remotely. Arabic (native) and English.

Contact: WhatsApp {PHONE}, email {MAIL}

## Services (English)

''' + ''.join(f"- [{en(k)['plural'][1]}]({BASE}{path('en', k)}): {en(k)['short'][1]}\n" for k in ORDER) + '\n## الخدمات (العربية)\n\n' + ''.join(f"- [{en(k)['plural'][0]}]({BASE}{path('ar', k)}): {en(k)['short'][0]}\n" for k in ORDER) + f'''
## Profile

- [Case study: from paper and Excel to a cashier system, Shorja, Baghdad]({BASE}{path('en', 'story')})
- [قصة نظام كاشير تاجر عطور في الشورجة]({BASE}{path('ar', 'story')})
- [Home, English]({BASE}): work, experience, skills and certificates
- [الرئيسية، العربية]({BASE}ar/): الأعمال والخبرة والمهارات
- [CV (PDF)]({BASE}Ali_Abbas_CV.pdf)
- [Google Business Profile]({GOOGLE})
- [LinkedIn](https://www.linkedin.com/in/aliabbas24/)
- [ThetaLook on Google Play]({GP})
- [ThetaLook on the App Store]({AS})
''', encoding='utf-8')
(ROOT / '404.html').write_text('''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>الصفحة غير موجودة | علي عباس</title><meta name="robots" content="noindex"><link rel="icon" href="/assets/icon.svg"><link rel="stylesheet" href="/assets/site.css"></head>
<body><main class="shero" style="min-height:100svh"><div class="wrap"><h1>هالصفحة مو موجودة</h1><p>يمكن الرابط تغيّر أو انكتب غلط. <span lang="en" dir="ltr">This page doesn't exist.</span></p><div class="go"><a class="btn gold" href="/ar/">الصفحة الرئيسية</a><a class="btn ghost" href="/" lang="en">Home in English</a></div></div></main></body></html>
''', encoding='utf-8')
print(len(pages), 'pages')
