#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur de la maquette bilingue WAS Institute (démonstration).
Contenu 100% issu du site réel ; rien d'inventé. Non publiée, noindex."""
import os, shutil, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "img-source")
IMG = os.path.join(ROOT, "img")
os.makedirs(IMG, exist_ok=True)

# --- visuels réels repris du site de WAS Institute ---
ASSETS = {
    "logo1.png": "logo-wordmark.png",
    "left-corner-logo.png": "crest.png",
    "was-cover.jpg": "cover.jpg",
    "was-band.jpg": "band.jpg",
    "post-5.jpg": "class-1.jpg",
    "pic-1-2.jpg": "class-2.jpg",
    "pic-3-1.jpg": "campus.jpg",
    "rdes.jpg": "study.jpg",
    "flyer.jpg": "flyer.jpg",
    "guest-house-1.jpg": "log-guesthouse-1.jpg",
    "guest-house-3.jpg": "log-guesthouse-2.jpg",
    "guest-house-4.jpg": "log-guesthouse-3.jpg",
    "guest-house-5.jpg": "log-guesthouse-4.jpg",
    "room-1.jpg": "log-room-2p-1.jpg",
    "room-2.jpg": "log-room-2p-2.jpg",
    "workers-room-1.jpg": "log-workers-1.jpg",
    "workers-room-2.jpg": "log-workers-2.jpg",
}
for a, b in ASSETS.items():
    s = os.path.join(SRC, a)
    if os.path.exists(s):
        shutil.copyfile(s, os.path.join(IMG, b))

PHONE = "00233-266-589-034"
PHONE_TEL = "00233266589034"
WA = "233266589034"
EMAILS = ["contact@wasinstituteonline.com", "emmanuel@wasinstituteonline.com"]
ADDR = {"fr": "Pig Farm, Kotobabi Road, Accra – Ghana",
        "en": "Pig Farm, Kotobabi Road, Accra – Ghana"}

# ---------------- CONTENU (réel) ----------------
ENGLISH_COURSES = [
    ("General English", "Anglais général", "Grammaire, vocabulaire, lecture, écriture, écoute et expression orale pour bâtir des bases solides.",
     "Grammar, vocabulary, reading, writing, listening and speaking to build solid foundations."),
    ("Spoken English", "Anglais parlé", "Fluidité, prononciation (anglais britannique) et confiance à l'oral au quotidien.",
     "Fluency, British English pronunciation and everyday speaking confidence."),
    ("Business English", "Anglais des affaires", "Anglais professionnel pour réunions, présentations, négociations et communication au travail.",
     "Professional English for meetings, presentations, negotiations and workplace communication."),
    ("Academic English", "Anglais académique", "Compétences d'anglais pour les études, la recherche et la réussite universitaire.",
     "English skills for academic studies, research and university success."),
    ("IELTS Preparation", "Préparation IELTS", "Préparation ciblée aux tests internationaux IELTS.",
     "Targeted preparation for the IELTS international test."),
    ("TOEFL / TOEIC", "TOEFL / TOEIC", "Préparation aux tests TOEFL et TOEIC.",
     "Preparation for the TOEFL and TOEIC tests."),
]
IT_COURSES = [
    ("Advanced Excel (L1 & L2)", "Excel avancé (N1 & N2)"),
    ("Tally", "Tally"),
    ("Saari Compta", "Saari Compta"),
    ("QuickBooks", "QuickBooks"),
    ("Database", "Base de données"),
    ("Graphic Design", "Design graphique"),
    ("Graphic & Web Design", "Design graphique & web"),
    ("Video Editing", "Montage vidéo"),
    ("Programming", "Programmation"),
    ("IT Specialist", "Spécialiste IT"),
    ("Computer Fundamentals (L1 & L2)", "Informatique (N1 & N2)"),
    ("CCNA Routing & Switching", "CCNA Routage & Commutation"),
    ("CCNA Security", "CCNA Sécurité"),
    ("Office Administration", "Administration de bureau"),
]
LEVELS = [
    ("Beginner", "Débutant", "A1 – A2", "Partir de zéro : alphabet, phrases du quotidien, se présenter.",
     "Start from zero: everyday phrases and introductions."),
    ("Intermediate", "Intermédiaire", "B1 – B2", "Conversations courantes, travail et études en anglais.",
     "Everyday conversations, work and study in English."),
    ("Proficiency", "Avancé / Maîtrise", "C1 – C2", "Fluidité, présentations, négociations et examens internationaux.",
     "Fluency, presentations, negotiations and international exams."),
]
ACCOM = [
    ("log-guesthouse-1.jpg", "Guesthouse (1 pers.)", "Guesthouse (1 pers.)", "85 000 CFA", "85000 CFA",
     ["Ventilateur de plafond", "Table & chaise", "TV", "Frigo", "Douche & WC", "À 5–15 min à pied"]),
    ("log-workers-1.jpg", "Chambre spéciale travailleurs (1 pers.)", "Special room for workers (1 pers.)", "100 000 CFA", "100000 CFA",
     ["WiFi", "Climatisation", "Ventilateur de plafond", "Table & chaise", "TV", "Frigo", "Douche & WC"]),
    ("log-room-2p-1.jpg", "Chambre hostel (2 pers.)", "Hostel room (2 pers.)", "65 000 CFA", "65000 CFA",
     ["Ventilateur de plafond", "Table & chaise", "TV", "Frigo", "Douche & WC"]),
    ("log-guesthouse-3.jpg", "Chambre (3 pers.)", "Room (3 pers.)", "55 000 CFA", "55000 CFA",
     ["Ventilateur de plafond", "Table & chaise", "TV", "Frigo", "Douche & WC"]),
]

PAGES = [
    ("index.html", "en/index.html", "Accueil", "Home"),
    ("cours-anglais.html", "en/english-courses.html", "Cours d'anglais", "English Courses"),
    ("cours-informatique.html", "en/it-courses.html", "Informatique", "IT Courses"),
    ("niveaux.html", "en/levels.html", "Niveaux", "Levels"),
    ("logement.html", "en/accommodation.html", "Logement", "Accommodation"),
    ("inscription.html", "en/apply.html", "Inscription", "Apply"),
    ("a-propos.html", "en/about.html", "À propos", "About"),
    ("faq.html", "en/faq.html", "FAQ", "FAQ"),
    ("contact.html", "en/contact.html", "Contact", "Contact"),
]

FR, EN = "fr", "en"

def L(lang, fr, en): return fr if lang == FR else en

def t(lang, fr, en): return html.escape(fr if lang == FR else en)

# ---------------- CSS ----------------
CSS = """
:root{
  --navy:#0b2545; --navy-2:#123a6b; --blue:#1c6dd0; --blue-l:#3d8bea;
  --gold:#e8b23a; --ink:#16202c; --muted:#5a6b7b; --line:#e3e9f0;
  --bg:#f6f8fb; --white:#fff; --radius:16px; --shadow:0 12px 40px rgba(11,37,69,.10);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:'Inter',system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;
  color:var(--ink);background:var(--white);line-height:1.6;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:'Playfair Display',Georgia,serif;line-height:1.15;color:var(--navy);margin:0 0 .5em}
h1{font-size:clamp(2rem,4.4vw,3.4rem)}
h2{font-size:clamp(1.6rem,3vw,2.4rem)}
h3{font-size:1.2rem}
a{color:var(--blue);text-decoration:none}
img{max-width:100%;display:block}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}
.demo-bar{background:var(--gold);color:#3a2c00;text-align:center;font-size:.82rem;
  font-weight:600;padding:7px 14px;letter-spacing:.02em}
header.site{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.92);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:26px;height:76px}
.brand{display:flex;align-items:center;gap:12px;font-weight:800;color:var(--navy)}
.brand img{height:52px;width:auto}
.brand small{display:block;font-weight:500;font-size:.68rem;color:var(--muted);letter-spacing:.14em;text-transform:uppercase}
.nav ul{display:flex;gap:20px;list-style:none;margin:0;padding:0;margin-left:auto}
.nav a.navlink{color:var(--ink);font-weight:500;font-size:.94rem}
.nav a.navlink:hover{color:var(--blue)}
.langsw{display:flex;border:1px solid var(--line);border-radius:999px;overflow:hidden}
.langsw a{padding:6px 12px;font-size:.82rem;font-weight:700;color:var(--muted)}
.langsw a.on{background:var(--navy);color:#fff}
.btn{display:inline-block;padding:13px 24px;border-radius:999px;font-weight:700;font-size:.95rem;
  border:0;cursor:pointer;transition:.2s}
.btn-p{background:var(--blue);color:#fff}
.btn-p:hover{background:var(--navy);transform:translateY(-1px)}
.btn-g{background:var(--gold);color:#3a2c00}
.btn-o{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.6)}
.btn-o:hover{background:rgba(255,255,255,.12)}
.burger{display:none;background:none;border:0;font-size:1.6rem;color:var(--navy);margin-left:auto}
.hero{position:relative;color:#fff;background:var(--navy)}
.hero img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.42}
.hero .in{position:relative;padding:96px 0 84px;max-width:820px}
.hero h1{color:#fff}
.hero p.lead{font-size:1.16rem;color:#e8f0fb;max-width:640px}
.pill{display:inline-block;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);
  color:#fff;border-radius:999px;padding:6px 15px;font-size:.8rem;font-weight:600;margin-bottom:18px}
.cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
section{padding:66px 0}
section.alt{background:var(--bg)}
.kicker{color:var(--blue);font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:.76rem}
.grid{display:grid;gap:22px}
.g2{grid-template-columns:repeat(2,1fr)}
.g3{grid-template-columns:repeat(3,1fr)}
.g4{grid-template-columns:repeat(4,1fr)}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:26px;box-shadow:var(--shadow)}
.card h3{margin-top:0}
.card.flat{box-shadow:none}
.band{background:linear-gradient(120deg,var(--navy),var(--navy-2));color:#fff;border-radius:var(--radius);
  padding:44px;display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap}
.band h2{color:#fff;margin:0}
.flags{font-size:.95rem;color:#cfe0f5;margin-top:8px}
.rcard{background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);display:flex;flex-direction:column}
.rcard img{height:190px;object-fit:cover}
.rcard .b{padding:20px}
.price{font-family:'Playfair Display',serif;font-size:1.5rem;color:var(--navy);font-weight:700}
.price small{font-size:.72rem;color:var(--muted);font-weight:500}
.feat{list-style:none;padding:0;margin:10px 0 0;font-size:.9rem;color:var(--muted)}
.feat li{padding:3px 0 3px 20px;position:relative}
.feat li:before{content:"";position:absolute;left:0;top:11px;width:8px;height:8px;border-radius:50%;background:var(--gold)}
.list-check{list-style:none;padding:0}
.list-check li{padding:8px 0 8px 30px;position:relative;border-bottom:1px solid var(--line)}
.list-check li:before{content:"✓";position:absolute;left:0;color:var(--blue);font-weight:800}
.level{display:grid;grid-template-columns:110px 1fr;gap:18px;align-items:center;
  background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow)}
.level .cefr{font-family:'Playfair Display',serif;font-size:1.5rem;color:var(--blue);font-weight:700}
form .row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
label{display:block;font-weight:600;font-size:.86rem;margin:14px 0 6px}
input,select,textarea{width:100%;padding:12px 14px;border:1px solid var(--line);border-radius:10px;
  font:inherit;background:#fff}
input:focus,select:focus,textarea:focus{outline:2px solid var(--blue-l);border-color:var(--blue-l)}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin-bottom:12px}
details summary{font-weight:700;cursor:pointer;color:var(--navy)}
details p{color:var(--muted);margin:10px 0 0}
footer.site{background:var(--navy);color:#c9d8ee;padding:56px 0 26px;margin-top:10px}
footer.site a{color:#c9d8ee}
footer.site h4{color:#fff;font-family:'Inter';font-size:.8rem;letter-spacing:.14em;text-transform:uppercase}
.fgrid{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:36px}
.fbottom{border-top:1px solid rgba(255,255,255,.14);margin-top:34px;padding-top:18px;font-size:.82rem;color:#8fa8c8}
.wa{position:fixed;right:20px;bottom:20px;background:#25D366;color:#fff;width:58px;height:58px;
  border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.25);z-index:60}
.notice{background:#fff8e6;border:1px solid #f0d9a0;color:#6b5200;border-radius:12px;padding:16px 20px;font-size:.9rem}
@media(max-width:1024px){.nav ul{display:none}.burger{display:block}
  .g4{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:1fr 1fr}}
@media(max-width:680px){.g2,.g3,.g4{grid-template-columns:1fr}.form .row{grid-template-columns:1fr}
  .fgrid{grid-template-columns:1fr}.band{padding:30px}.hero .in{padding:64px 0 56px}}
"""

def head(lang, title, desc, fr_slug, en_slug):
    other = en_slug if lang == FR else fr_slug
    css_href = "styles.css" if lang == FR else "../styles.css"
    logo = "img/crest.png" if lang == FR else "../img/crest.png"
    wm = "img/logo-wordmark.png" if lang == FR else "../img/logo-wordmark.png"
    return f"""<!doctype html>
<html lang="{'fr' if lang==FR else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)} — WAS Institute</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)} — WAS Institute of Languages">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{('../' if lang==EN else '')}img/cover.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{css_href}">
</head>
<body>
<div class="demo-bar">{L(lang,'MAQUETTE DE DÉMONSTRATION — proposition de refonte, non officielle, non indexée.','DEMONSTRATION MOCKUP — redesign proposal, unofficial, not indexed.')}</div>"""

def href_for(lang, fr_slug, en_slug):
    return fr_slug if lang == FR else en_slug.split("/", 1)[-1]

def nav(lang, fr_slug, en_slug, active):
    logo = "img/crest.png" if lang == FR else "../img/crest.png"
    wm = "img/logo-wordmark.png" if lang == FR else "../img/logo-wordmark.png"
    out = ['<header class="site"><div class="wrap"><nav class="nav">',
           f'<a class="brand" href="{href_for(lang, "index.html", "en/index.html")}">',
           f'<img src="{logo}" alt="WAS Institute"><span><img src="{wm}" style="height:20px" alt="WAS Institute"><small>{L(lang,"Langues &amp; Technologies","Languages &amp; Technologies")}</small></span></a>',
           '<ul>']
    for (f, e, tfr, ten) in PAGES:
        href = href_for(lang, f, e)
        label = tfr if lang == FR else ten
        cls = ' class="navlink"'
        out.append(f'<li><a{cls} href="{href}">{html.escape(label)}</a></li>')
    out.append('</ul>')
    # language switcher
    if lang == FR:
        out.append(f'<div class="langsw"><a class="on" href="{fr_slug}">FR</a><a href="{en_slug}">EN</a></div>')
    else:
        out.append(f'<div class="langsw"><a href="../{fr_slug}">FR</a><a class="on" href="{en_slug.split("/",1)[-1]}">EN</a></div>')
    out.append(f'<button class="burger" aria-label="Menu">☰</button>')
    out.append('</nav></div></header>')
    return "".join(out)

def footer(lang):
    if lang == FR:
        base = ""
        f = lambda s: s
    else:
        base = "../"
        f = lambda s: s
    home = L(lang, "index.html", "../en/index.html")
    return f"""<footer class="site"><div class="wrap">
<div class="fgrid">
<div>
  <img src="{base}img/logo-wordmark.png" alt="WAS Institute" style="height:26px;filter:brightness(0) invert(1)">
  <p style="margin-top:14px">{L(lang,'Institut de langues et de technologies à Accra, Ghana, depuis 2012. Cours d’anglais et d’informatique pour étudiants et professionnels, y compris la clientèle francophone d’Afrique de l’Ouest.','Institute of languages and technologies in Accra, Ghana, since 2012. English and IT courses for students and professionals, including French-speaking learners from West Africa.')}</p>
</div>
<div>
  <h4>{L(lang,'Contact','Contact')}</h4>
  <p>{ADDR[lang]}<br>
  <a href="tel:{PHONE_TEL}">{PHONE}</a><br>
  <a href="mailto:{EMAILS[0]}">{EMAILS[0]}</a><br>
  <a href="mailto:{EMAILS[1]}">{EMAILS[1]}</a></p>
</div>
<div>
  <h4>{L(lang,'Accès rapide','Quick access')}</h4>
  <p><a href="{home}">{L(lang,'Accueil','Home')}</a><br>
  <a href="{L(lang,'cours-anglais.html','../en/english-courses.html')}">{L(lang,"Cours d’anglais",'English courses')}</a><br>
  <a href="{L(lang,'logement.html','../en/accommodation.html')}">{L(lang,'Logement','Accommodation')}</a><br>
  <a href="{L(lang,'inscription.html','../en/apply.html')}">{L(lang,'Inscription','Apply')}</a></p>
</div>
</div>
<div class="fbottom">{L(lang,'Maquette de démonstration réalisée à partir du contenu public réel de WAS Institute. Aucune affiliation. Les tarifs et mentions non vérifiés sont marqués « à valider ».','Demonstration mockup built from WAS Institute’s real public content. No affiliation. Unverified prices and claims are marked “to confirm”.')}</div>
</div></footer>
<a class="wa" href="https://wa.me/{WA}" aria-label="WhatsApp" title="WhatsApp">💬</a>
</body></html>"""

def page(lang, title, desc, fr_slug, en_slug, body):
    return head(lang, title, desc, fr_slug, en_slug) + nav(lang, fr_slug, en_slug, fr_slug if lang==FR else en_slug) + body + footer(lang)

# ---------------- BODY BUILDERS ----------------
def hero(lang, img, h1, lead, kicker=None):
    base = "" if lang == FR else "../"
    k = f'<span class="pill">{html.escape(kicker)}</span>' if kicker else ''
    return f"""<section class="hero"><img class="bg" src="{base}img/{img}" alt="">
<div class="wrap"><div class="in">{k}<h1>{html.escape(h1)}</h1><p class="lead">{html.escape(lead)}</p>
<div class="cta">
<a class="btn btn-g" href="https://wa.me/{WA}">{L(lang,'Parler à l’équipe (WhatsApp)','Chat on WhatsApp')}</a>
<a class="btn btn-o" href="{L(lang,'inscription.html','../en/apply.html')}">{L(lang,'S’inscrire','Apply now')}</a>
</div></div></div></section>"""

def francophone_band(lang):
    return f"""<section><div class="wrap"><div class="band">
<div><h2>{L(lang,'Vous venez d’un pays francophone ?','Coming from a French-speaking country?')}</h2>
<p class="flags">{L(lang,'Côte d’Ivoire · Guinée · Mali · Burkina Faso · et plus','Côte d’Ivoire · Guinea · Mali · Burkina Faso · and more')}</p></div>
<div style="max-width:420px">
<p style="color:#dbe9fb">{L(lang,'Le Ghana vous offre l’anglais au quotidien. Nous accompagnons les apprenants internationaux : programmes d’anglais, admission, logement, emplois du temps et soutien étudiant.','Ghana gives you English in everyday life. We support international learners: English programmes, admission, accommodation, schedules and student support.')}</p>
<a class="btn btn-g" href="{L(lang,'inscription.html','../en/apply.html')}">{L(lang,'Admission internationale','International admission')}</a>
</div></div></div></section>"""

def course_cards(lang, items, with_desc):
    out = ['<div class="grid g3">']
    for c in items:
        name = c[1] if lang == FR else c[0]
        desc = (c[2] if lang == FR else c[3]) if with_desc else L(lang,'Cours pratique, en petits groupes.','Practical, small-group course.')
        out.append(f'<div class="card"><h3>{html.escape(name)}</h3><p style="color:var(--muted);font-size:.92rem">{html.escape(desc)}</p></div>')
    out.append('</div>')
    return "".join(out)

def cta_section(lang):
    return f"""<section class="alt"><div class="wrap" style="text-align:center">
<span class="kicker">{L(lang,'Prêt à commencer ?','Ready to start?')}</span>
<h2>{L(lang,'Nouvelles classes au début de chaque mois','New classes start at the beginning of every month')}</h2>
<p style="color:var(--muted);max-width:620px;margin:0 auto 22px">{L(lang,'Déposez votre dossier avant la fin du mois. Anglais ou informatique — même procédure d’admission.','Submit your documents before the end of the month. English or IT — same admission process.')}</p>
<a class="btn btn-p" href="{L(lang,'inscription.html','../en/apply.html')}">{L(lang,'Formulaire d’inscription','Application form')}</a>
</div></section>"""

# ---- pages ----
def build_index(lang):
    base = "" if lang == FR else "../"
    b = hero(lang, "cover.jpg",
             L(lang,'Apprenez l’anglais à Accra, au Ghana','Learn English in Accra, Ghana'),
             L(lang,'Institut de langues et de technologies à Accra depuis 2012. Cours d’anglais général, parlé, des affaires et académique, préparation IELTS/TOEFL, et formations informatiques — pour les apprenants locaux et internationaux, y compris francophones.',
                   'Institute of languages and technologies in Accra since 2012. General, spoken, business and academic English, IELTS/TOEFL preparation and IT training — for local and international learners, including French speakers.'),
             kicker=L(lang,'Depuis 2012 · Accra, Ghana','Since 2012 · Accra, Ghana'))
    b += francophone_band(lang)
    b += f"""<section><div class="wrap">
<span class="kicker">{L(lang,'Nos cours','Our courses')}</span>
<h2>{L(lang,'Cours d’anglais','English courses')}</h2>
{course_cards(lang, ENGLISH_COURSES, True)}
<div style="margin-top:34px"></div>
<span class="kicker">{L(lang,'Technologies','Technology')}</span>
<h2>{L(lang,'Formations informatiques','IT courses')}</h2>
{course_cards(lang, [ (c[0],c[1],'','') for c in IT_COURSES ], False)}
<p style="margin-top:22px"><a href="{L(lang,'cours-informatique.html','../en/it-courses.html')}">{L(lang,'Voir toutes les formations informatiques →','See all IT courses →')}</a></p>
</div></section>"""
    b += f"""<section class="alt"><div class="wrap">
<span class="kicker">{L(lang,'Pourquoi WAS Institute','Why WAS Institute')}</span>
<h2>{L(lang,'Une méthode pratique, centrée sur l’oral','A practical, speaking-centred approach')}</h2>
<div class="grid g2" style="margin-top:12px">
<ul class="list-check">
<li>{L(lang,'Enseignants d’anglais expérimentés','Experienced English teachers')}</li>
<li>{L(lang,'Anglais parlé et prononciation britannique','Spoken English & British pronunciation')}</li>
<li>{L(lang,'Petits groupes, suivi individualisé','Small groups, individual attention')}</li>
<li>{L(lang,'Soutien aux étudiants internationaux','Support for international students')}</li>
</ul>
<ul class="list-check">
<li>{L(lang,'Préparation IELTS, TOEFL, TOEIC','IELTS, TOEFL, TOEIC preparation')}</li>
<li>{L(lang,'Formations informatiques certifiantes','IT training programmes')}</li>
<li>{L(lang,'Logement à 5–15 min à pied','Accommodation 5–15 min walk away')}</li>
<li>{L(lang,'Classes au début de chaque mois','Classes start every month')}</li>
</ul>
</div></div></section>"""
    b += f"""<section><div class="wrap">
<span class="kicker">{L(lang,'Logement étudiant','Student accommodation')}</span>
<h2>{L(lang,'Des logements sûrs et proches du campus','Safe housing close to campus')}</h2>
<div class="grid g4" style="margin-top:12px">"""
    for img, tfr, ten, pfr, pen, feats in ACCOM:
        name = tfr if lang == FR else ten
        price = pfr if lang == FR else pen
        fl = "".join(f"<li>{html.escape(f)}</li>" for f in feats)
        b += f'<div class="rcard"><img src="{base}img/{img}" alt="{html.escape(name)}"><div class="b"><h3>{html.escape(name)}</h3><div class="price">{html.escape(price)} <small>{L(lang,"/ mois","/ month")}</small></div><ul class="feat">{fl}</ul></div></div>'
    b += f"""</div>
<p style="margin-top:22px"><a href="{L(lang,'logement.html','../en/accommodation.html')}">{L(lang,'Détails du logement →','Accommodation details →')}</a></p>
</div></section>"""
    b += cta_section(lang)
    return b

def build_english(lang):
    b = hero(lang, "class-1.jpg",
             L(lang,'Cours d’anglais à Accra','English language courses in Accra'),
             L(lang,'Anglais général, parlé, des affaires et académique, préparation aux tests internationaux. Apprenez dans un pays anglophone, avec un accompagnement complet.',
                   'General, spoken, business and academic English, plus international test preparation. Learn in an English-speaking country with full support.'),
             kicker=L(lang,'Langue anglaise','English language'))
    b += f"""<section><div class="wrap"><h2>{L(lang,'Nos programmes d’anglais','Our English programmes')}</h2>
{course_cards(lang, ENGLISH_COURSES, True)}</div></section>"""
    b += f"""<section class="alt"><div class="wrap"><h2>{L(lang,'Niveaux','Levels')}</h2>
<div class="grid" style="gap:16px">"""
    for en, fr, cefr, dfr, den in LEVELS:
        name = fr if lang == FR else en
        d = dfr if lang == FR else den
        b += f'<div class="level"><div class="cefr">{cefr}</div><div><h3 style="margin:0 0 4px">{html.escape(name)}</h3><p style="margin:0;color:var(--muted)">{html.escape(d)}</p></div></div>'
    b += f"""</div>
<div class="notice" style="margin-top:22px">{L(lang,'Test de niveau : le format et le tarif exacts sont à valider avec WAS Institute.','Level test: exact format and fee to be confirmed with WAS Institute.')}</div>
</div></section>"""
    b += cta_section(lang)
    return b

def build_it(lang):
    b = hero(lang, "study.jpg",
             L(lang,'Formations informatiques','IT & computer training'),
             L(lang,'De la bureautique à la comptabilité et aux réseaux : Excel avancé, QuickBooks, Tally, Saari Compta, design, vidéo, programmation et CCNA.',
                   'From office skills to accounting and networking: advanced Excel, QuickBooks, Tally, Saari Compta, design, video, programming and CCNA.'),
             kicker=L(lang,'Technologies de l’information','Information technology'))
    b += f"""<section><div class="wrap"><h2>{L(lang,'Liste des formations','Course list')}</h2>
{course_cards(lang, [ (c[0],c[1],'','') for c in IT_COURSES ], False)}
<div class="notice" style="margin-top:22px">{L(lang,'Durées, prérequis et tarifs de chaque module : à valider avec WAS Institute.','Each module’s duration, prerequisites and fees: to be confirmed with WAS Institute.')}</div>
</div></section>"""
    b += cta_section(lang)
    return b

def build_levels(lang):
    b = hero(lang, "band.jpg",
             L(lang,'Des niveaux clairs, du débutant à la maîtrise','Clear levels, from beginner to proficiency'),
             L(lang,'WAS Institute organise l’anglais en trois niveaux. À votre arrivée, votre niveau est situé pour vous placer dans le bon groupe.',
                   'WAS Institute organises English into three levels. On arrival, your level is assessed so you join the right group.'),
             kicker=L(lang,'Parcours d’apprentissage','Learning path'))
    b += f'<section><div class="wrap"><div class="grid" style="gap:16px">'
    for en, fr, cefr, dfr, den in LEVELS:
        name = fr if lang == FR else en
        d = dfr if lang == FR else den
        b += f'<div class="level"><div class="cefr">{cefr}</div><div><h3 style="margin:0 0 4px">{html.escape(name)}</h3><p style="margin:0;color:var(--muted)">{html.escape(d)}</p></div></div>'
    b += '</div></div></section>'
    b += cta_section(lang)
    return b

def build_accom(lang):
    base = "" if lang == FR else "../"
    b = hero(lang, "log-guesthouse-1.jpg",
             L(lang,'Logement étudiant','Student accommodation'),
             L(lang,'Venir étudier à Accra peut être votre première expérience loin de chez vous. Nos logements vous permettent de vivre en autonomie dans un cadre sûr et convivial, à 5–15 minutes à pied du campus.',
                   'Coming to study in Accra may be your first time away from home. Our accommodation lets you enjoy independence in safe, sociable surroundings, a 5–15 minute walk from campus.'),
             kicker=L(lang,'Vie étudiante','Student life'))
    b += '<section><div class="wrap"><h2>' + L(lang,'Nos options de logement','Our accommodation options') + '</h2><div class="grid g2">'
    for img, tfr, ten, pfr, pen, feats in ACCOM:
        name = tfr if lang == FR else ten
        price = pfr if lang == FR else pen
        fl = "".join(f"<li>{html.escape(f)}</li>" for f in feats)
        b += f'<div class="rcard"><img src="{base}img/{img}" alt="{html.escape(name)}"><div class="b"><h3>{html.escape(name)}</h3><div class="price">{html.escape(price)} <small>{L(lang,"/ mois","/ month")}</small></div><ul class="feat">{fl}</ul></div></div>'
    b += '</div>'
    b += f"""<div class="notice" style="margin-top:22px">{L(lang,'Les prix ci-dessus proviennent du site public actuel de WAS Institute. Un dépôt de 3 mois minimum s’applique (règle du foyer). À confirmer pour chaque session.','The prices above come from WAS Institute’s current public site. A minimum 3-month deposit applies (hostel rule). To confirm per session.')}</div>
</div></section>"""
    b += cta_section(lang)
    return b

def build_apply(lang):
    b = hero(lang, "campus.jpg",
             L(lang,'Inscription','Apply'),
             L(lang,'Anglais ou informatique : la procédure d’admission est la même. Les nouvelles classes démarrent au début de chaque mois — déposez votre dossier avant la fin du mois.',
                   'English or IT: the admission process is the same. New classes start at the beginning of every month — submit your documents before month end.'),
             kicker=L(lang,'Admissions','Admissions'))
    b += f"""<section><div class="wrap"><div class="grid g2" style="align-items:start">
<div>
<h2>{L(lang,'Comment postuler','How to apply')}</h2>
<ol class="list-check" style="counter-reset:s">
<li>{L(lang,'Remplissez le formulaire d’inscription (ci-contre).','Fill in the application form (on the right).')}</li>
<li>{L(lang,'Joignez : photos d’identité fond blanc, copie du passeport (international) et du dernier diplôme (JHS/SHS).','Attach: white-background passport photos, copy of your passport (international) and last certificate (JHS/SHS).')}</li>
<li>{L(lang,'Envoyez le tout par e-mail à '+EMAILS[0]+'.','Email everything to '+EMAILS[0]+'.')}</li>
<li>{L(lang,'Payez les frais de dossier (non remboursables) par Mobile Money, chèque ou espèces.','Pay the application fee (non-refundable) by Mobile Money, cheque or cash.')}</li>
<li>{L(lang,'Après vérification, un entretien peut être demandé selon le cours.','After review, an interview may be requested depending on the course.')}</li>
<li>{L(lang,'Décision d’admission et confirmation de classe.','Admission decision and class confirmation.')}</li>
</ol>
<div class="notice">{L(lang,'Documents supplémentaires possibles au cas par cas. Admission mensuelle.','Extra documents may be required case by case. Monthly admission.')}</div>
</div>
<div class="card">
<h3>{L(lang,'Formulaire d’inscription','Application form')}</h3>
<form onsubmit="event.preventDefault();document.getElementById('ok').hidden=false">
<div class="row">
<div><label>{L(lang,'Prénom','First name')}</label><input required></div>
<div><label>{L(lang,'Nom','Last name')}</label><input required></div>
</div>
<label>{L(lang,'Pays','Country')}</label><input>
<label>{L(lang,'E-mail','Email')}</label><input type="email" required>
<label>{L(lang,'Téléphone / WhatsApp','Phone / WhatsApp')}</label><input>
<label>{L(lang,'Cours souhaité','Course of interest')}</label>
<select>
<option>{L(lang,'Anglais général','General English')}</option>
<option>{L(lang,'Anglais parlé','Spoken English')}</option>
<option>{L(lang,'Anglais des affaires','Business English')}</option>
<option>{L(lang,'Préparation IELTS / TOEFL','IELTS / TOEFL preparation')}</option>
<option>{L(lang,'Formation informatique','IT course')}</option>
</select>
<label>{L(lang,'Besoin d’un logement ?','Need accommodation?')}</label>
<select><option>{L(lang,'Oui','Yes')}</option><option>{L(lang,'Non','No')}</option></select>
<label>{L(lang,'Message','Message')}</label><textarea rows="3"></textarea>
<p id="ok" hidden class="notice" style="margin-top:14px">{L(lang,'Merci. Ceci est une démonstration : aucune donnée n’est envoyée ni conservée.','Thank you. This is a demonstration: no data is sent or stored.')}</p>
<button class="btn btn-p" style="margin-top:16px">{L(lang,'Envoyer la demande','Send application')}</button>
</form>
</div>
</div></div></section>"""
    return b

def build_about(lang):
    b = hero(lang, "class-2.jpg",
             L(lang,'À propos de WAS Institute','About WAS Institute'),
             L(lang,'Institut de langues et de technologies à Accra, Ghana, depuis 2012. Des milliers d’apprenants accompagnés vers l’anglais, les études et l’emploi.',
                   'Institute of languages and technologies in Accra, Ghana, since 2012. Thousands of learners supported towards English, study and work.'),
             kicker=L(lang,'Qui sommes-nous','Who we are'))
    b += f"""<section><div class="wrap"><div class="grid g2">
<div>
<h2>{L(lang,'Notre institut','Our institute')}</h2>
<p>{L(lang,'WAS Institute of Languages est une école d’anglais à Accra, engagée à offrir une formation de niveau international aux étudiants, professionnels, entreprises et apprenants internationaux. Depuis 2012, nous aidons des milliers d’apprenants à gagner la confiance et les compétences de communication nécessaires à leurs études, leur emploi et leurs opportunités internationales.','WAS Institute of Languages is an English language school in Accra, committed to world-class English education for students, professionals, businesses and international learners. Since 2012 we have helped thousands of learners build the confidence and communication skills needed for education, employment and international opportunities.')}</p>
<p>{L(lang,'Nos cours couvrent l’anglais général, parlé, des affaires et académique, la préparation IELTS/TOEFL et la communication professionnelle. Nos formateurs donnent des leçons pratiques et interactives, axées sur des progrès mesurables.','Our courses cover general, spoken, business and academic English, IELTS/TOEFL preparation and professional communication. Our instructors give practical, interactive, results-driven lessons.')}</p>
</div>
<div class="card">
<h3>{L(lang,'Vision','Vision')}</h3>
<p style="color:var(--muted)">{L(lang,'Devenir le meilleur institut de langues et de technologies, reconnu pour une formation professionnelle de haute qualité dans un environnement bienveillant et professionnel.','To become the best institute of languages and technologies, acclaimed for high-quality vocational training in a friendly, professional environment.')}</p>
<h3 style="margin-top:20px">{L(lang,'Mission','Mission')}</h3>
<p style="color:var(--muted)">{L(lang,'Avoir un impact et transformer durablement les apprenants par la maîtrise de l’anglais et des compétences technologiques.','To impact and transform learners through English mastery and technology skills.')}</p>
</div>
</div>
<div class="notice" style="margin-top:24px">{L(lang,'Éléments de preuve (accréditations, nombre d’apprenants, taux de réussite, avis) : à compléter avec les données réelles de WAS Institute. Rien n’est inventé dans cette maquette.','Trust elements (accreditations, learner numbers, success rate, reviews): to be completed with WAS Institute’s real data. Nothing is invented in this mockup.')}</div>
</div></section>"""
    b += cta_section(lang)
    return b

def build_faq(lang):
    faqs = [
        (L(lang,'Où se trouve WAS Institute ?','Where is WAS Institute?'),
         L(lang,'À Pig Farm, Kotobabi Road, Accra – Ghana.','At Pig Farm, Kotobabi Road, Accra – Ghana.')),
        (L(lang,'Quand commencent les cours ?','When do classes start?'),
         L(lang,'Les nouvelles classes démarrent au début de chaque mois. Le dossier doit être déposé avant la fin du mois précédent.','New classes start at the beginning of each month. Documents must be submitted before the previous month ends.')),
        (L(lang,'Faut-il un visa ou des documents particuliers ?','Do I need a visa or special documents?'),
         L(lang,'Les étudiants internationaux doivent fournir une copie de passeport et le dernier diplôme (JHS/SHS). La situation visa dépend de votre pays — à vérifier auprès de WAS Institute.','International students must provide a passport copy and last certificate (JHS/SHS). Visa requirements depend on your country — check with WAS Institute.')),
        (L(lang,'Proposez-vous un logement ?','Do you offer accommodation?'),
         L(lang,'Oui : guesthouse, chambre pour travailleurs, hostel (2 ou 3 personnes), à 5–15 minutes à pied du campus.','Yes: guesthouse, workers’ room and hostel rooms (2 or 3 people), a 5–15 minute walk from campus.')),
        (L(lang,'Quels sont les frais de formation ?','What are the tuition fees?'),
         L(lang,'Le tarif des cours est à valider avec WAS Institute (aucun prix public aujourd’hui). Les frais de dossier sont non remboursables.','Course fees are to be confirmed with WAS Institute (no public price today). Application fees are non-refundable.')),
        (L(lang,'Puis-je payer par Mobile Money ?','Can I pay by Mobile Money?'),
         L(lang,'Oui, les paiements peuvent se faire par transfert Mobile Money, chèque ou espèces.','Yes, payments can be made by Mobile Money transfer, cheque or cash.')),
    ]
    items = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q,a in faqs)
    b = hero(lang, "band.jpg",
             L(lang,'Questions fréquentes','Frequently asked questions'),
             L(lang,'Tout ce que demandent les futurs étudiants avant de s’inscrire.',
                   'Everything prospective students ask before applying.'),
             kicker=L(lang,'Aide','Help'))
    b += f'<section><div class="wrap"><div style="max-width:820px;margin:0 auto">{items}</div></div></section>'
    b += cta_section(lang)
    return b

def build_contact(lang):
    base = "" if lang == FR else "../"
    b = hero(lang, "flyer.jpg",
             L(lang,'Contactez-nous','Contact us'),
             L(lang,'Écrivez, appelez ou passez nous voir à Accra. Notre équipe d’admissions répond en anglais et en français.',
                   'Write, call or visit us in Accra. Our admissions team answers in English and French.'),
             kicker=L(lang,'Nous joindre','Get in touch'))
    b += f"""<section><div class="wrap"><div class="grid g2" style="align-items:start">
<div class="card">
<h3>{L(lang,'Coordonnées','Details')}</h3>
<p><strong>{L(lang,'Adresse','Address')}</strong><br>{ADDR[lang]}</p>
<p><strong>{L(lang,'Téléphone','Phone')}</strong><br><a href="tel:{PHONE_TEL}">{PHONE}</a></p>
<p><strong>E-mail</strong><br><a href="mailto:{EMAILS[0]}">{EMAILS[0]}</a><br><a href="mailto:{EMAILS[1]}">{EMAILS[1]}</a></p>
<p><a class="btn btn-p" href="https://wa.me/{WA}">{L(lang,'Discuter sur WhatsApp','Chat on WhatsApp')}</a></p>
</div>
<div class="card">
<h3>{L(lang,'Écrivez-nous','Send us a message')}</h3>
<form onsubmit="event.preventDefault();document.getElementById('ok2').hidden=false">
<label>{L(lang,'Nom','Name')}</label><input required>
<label>E-mail</label><input type="email" required>
<label>{L(lang,'Message','Message')}</label><textarea rows="4" required></textarea>
<p id="ok2" hidden class="notice" style="margin-top:14px">{L(lang,'Démonstration : aucune donnée n’est envoyée.','Demonstration: no data is sent.')}</p>
<button class="btn btn-p" style="margin-top:14px">{L(lang,'Envoyer','Send')}</button>
</form>
</div>
</div></div></section>"""
    return b

BUILDERS = {
    "index.html": build_index, "cours-anglais.html": build_english,
    "cours-informatique.html": build_it, "niveaux.html": build_levels,
    "logement.html": build_accom, "inscription.html": build_apply,
    "a-propos.html": build_about, "faq.html": build_faq, "contact.html": build_contact,
}
TITLES = {
    "index.html": ("Accueil","Home","Institut de langues et de technologies à Accra, Ghana depuis 2012 — anglais et informatique.","Institute of languages and technologies in Accra, Ghana since 2012 — English and IT."),
    "cours-anglais.html": ("Cours d’anglais","English courses","Cours d’anglais général, parlé, des affaires et académique, préparation IELTS/TOEFL.","General, spoken, business and academic English, IELTS/TOEFL preparation."),
    "cours-informatique.html": ("Formations informatiques","IT courses","Excel avancé, QuickBooks, Tally, Saari Compta, design, vidéo, programmation, CCNA.","Advanced Excel, QuickBooks, Tally, Saari Compta, design, video, programming, CCNA."),
    "niveaux.html": ("Niveaux","Levels","Trois niveaux d’anglais : débutant, intermédiaire, maîtrise (A1→C2).","Three English levels: beginner, intermediate, proficiency (A1→C2)."),
    "logement.html": ("Logement","Accommodation","Logements étudiants à Accra à 5–15 min à pied du campus.","Student accommodation in Accra, a 5–15 minute walk from campus."),
    "inscription.html": ("Inscription","Apply","Procédure d’admission et formulaire pour l’anglais ou l’informatique.","Admission process and application form for English or IT."),
    "a-propos.html": ("À propos","About","WAS Institute of Languages, Accra — vision et mission.","WAS Institute of Languages, Accra — vision and mission."),
    "faq.html": ("FAQ","FAQ","Questions fréquentes des futurs étudiants.","Frequently asked questions from prospective students."),
    "contact.html": ("Contact","Contact","Contactez WAS Institute à Accra : adresse, téléphone, e-mail, WhatsApp.","Contact WAS Institute in Accra: address, phone, email, WhatsApp."),
}

with open(os.path.join(ROOT, "styles.css"), "w", encoding="utf-8") as f:
    f.write(CSS)

count = 0
for fr_slug, en_slug, tfr, ten in PAGES:
    builder = BUILDERS[fr_slug]
    # FR
    p = page(FR, TITLES[fr_slug][2], TITLES[fr_slug][0], fr_slug, en_slug, builder(FR))
    with open(os.path.join(ROOT, fr_slug), "w", encoding="utf-8") as f:
        f.write(p)
    # EN
    en_dir = os.path.join(ROOT, "en")
    os.makedirs(en_dir, exist_ok=True)
    pe = page(EN, TITLES[fr_slug][3], TITLES[fr_slug][1], fr_slug, en_slug, builder(EN))
    with open(os.path.join(ROOT, en_slug), "w", encoding="utf-8") as f:
        f.write(pe)
    count += 2

print(f"OK — {count} pages générées + styles.css")
