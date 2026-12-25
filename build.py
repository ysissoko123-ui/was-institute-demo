#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WAS Institute — générateur de site démo bilingue (version allégée).
Contenu 100% réel (site public WAS). noindex. FR principal / EN second.
Réutilisable: ce fichier est la base du skill `generateur-site-client`."""
import os, shutil, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "img-source"); IMG = os.path.join(ROOT, "img")
os.makedirs(IMG, exist_ok=True)
ASSETS = {
    "logo1.png": "logo-wordmark.png", "left-corner-logo.png": "crest.png",
    "was-cover.jpg": "cover.jpg", "was-band.jpg": "band.jpg",
    "post-5.jpg": "students.jpg", "pic-1-2.jpg": "graduation.jpg",
    "pic-3-1.jpg": "graduation-group.jpg", "rdes.jpg": "ghana-gate.jpg",
    "flyer.jpg": "flyer.jpg",
    "guest-house-1.jpg": "log-guesthouse-1.jpg", "guest-house-3.jpg": "log-guesthouse-2.jpg",
    "guest-house-4.jpg": "log-guesthouse-3.jpg", "guest-house-5.jpg": "log-guesthouse-4.jpg",
    "room-1.jpg": "log-room-2p-1.jpg", "room-2.jpg": "log-room-2p-2.jpg",
    "workers-room-1.jpg": "log-workers-1.jpg", "workers-room-2.jpg": "log-workers-2.jpg",
}
for a, b in ASSETS.items():
    s = os.path.join(SRC, a)
    if os.path.exists(s):
        shutil.copyfile(s, os.path.join(IMG, b))

SITE = "WAS Institute"
PHONE = "00233-266-589-034"; PHONE_TEL = "00233266589034"; WA = "233266589034"
EMAIL1 = "contact@wasinstituteonline.com"; EMAIL2 = "emmanuel@wasinstituteonline.com"
ADDR = "Pig Farm, Kotobabi Road, Accra – Ghana"
YT = "https://www.youtube.com/channel/UC64uP7l3gFCS-U0vUtcmgiw"
FB = "https://www.facebook.com/WAS-institute-1827261980834058"

WA_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><path d="M16.04 3C9.4 3 4 8.4 4 15.04c0 2.12.55 4.11 1.52 5.84L4 29l8.32-1.48a12 12 0 0 0 3.72.58c6.64 0 12.04-5.4 12.04-12.04S22.68 3 16.04 3zm0 21.86c-1.15 0-2.27-.22-3.32-.66l-.24-.09-4.94.88.9-4.82-.15-.25a9.85 9.85 0 0 1-1.5-5.24c0-5.42 4.41-9.83 9.83-9.83s9.83 4.41 9.83 9.83-4.41 9.84-9.83 9.84zm5.4-7.36c-.3-.15-1.75-.86-2.02-.96-.27-.1-.47-.15-.67.15-.2.3-.76.96-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.78-1.47-1.75-1.64-2.05-.17-.3-.02-.46.13-.6.13-.13.3-.35.44-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.6-.92-2.2-.24-.57-.48-.5-.66-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.03 1.01-1.03 2.46 0 1.45 1.06 2.85 1.2 3.05.15.2 2.08 3.18 5.04 4.46.7.3 1.25.48 1.68.62.71.22 1.35.19 1.86.12.57-.09 1.75-.72 2-1.41.24-.69.24-1.28.17-1.41-.07-.12-.27-.2-.57-.35z"/></svg>')

FR, EN = "fr", "en"
def L(lang, fr, en): return fr if lang == FR else en
def esc(s): return html.escape(s)
def base_of(lang): return "" if lang == FR else "../"

# ---------- CONTENU (court, réel) ----------
COURSES = [
    ("General English","Anglais général","students.jpg"),
    ("Spoken English","Anglais parlé","graduation.jpg"),
    ("Business English","Anglais des affaires","band.jpg"),
    ("IELTS / TOEFL","IELTS / TOEFL","ghana-gate.jpg"),
]
COURSES_DESC = {
    "fr": ["Bases solides : grammaire, vocabulaire, lecture, écriture, oral.",
           "Fluidité, prononciation britannique et confiance à l’oral.",
           "Anglais professionnel : réunions, présentations, négociations.",
           "Préparation ciblée aux tests internationaux IELTS, TOEFL, TOEIC."],
    "en": ["Solid foundations: grammar, vocabulary, reading, writing, speaking.",
           "Fluency, British pronunciation and everyday speaking confidence.",
           "Professional English for meetings, presentations, negotiations.",
           "Targeted preparation for IELTS, TOEFL and TOEIC tests."],
}
IT = [("Excel avancé (N1 & N2)","Advanced Excel (L1 & L2)"),("Base de données","Database"),
      ("Design graphique","Graphic Design"),("Montage vidéo","Video Editing"),
      ("Programmation","Programming"),("QuickBooks","QuickBooks"),("Tally","Tally"),
      ("CCNA Sécurité","CCNA Security"),("Administration de bureau","Office Administration")]
LEVELS = [("A1 – A2","Débutant","Beginner","Se présenter, phrases du quotidien.","Introductions and everyday phrases."),
          ("B1 – B2","Intermédiaire","Intermediate","Conversations, travail et études.","Conversations, work and study."),
          ("C1 – C2","Maîtrise","Proficiency","Fluidité, négociations, examens.","Fluency, negotiations, exams.")]
ACCOM = [("log-guesthouse-1.jpg","Guesthouse (1 pers.)","Guesthouse (1 pers.)","85 000","85,000"),
         ("log-workers-1.jpg","Chambre travailleurs","Workers’ room","100 000","100,000"),
         ("log-room-2p-1.jpg","Hostel (2 pers.)","Hostel (2 pers.)","65 000","65,000"),
         ("log-guesthouse-3.jpg","Chambre (3 pers.)","Room (3 pers.)","55 000","55,000")]
GALLERY = [("students.jpg","Vie de campus","Campus life","wide"),
           ("graduation.jpg","Remise de diplômes","Graduation",""),
           ("ghana-gate.jpg","Étudier au Ghana","Study in Ghana",""),
           ("graduation-group.jpg","Nos diplômés","Our graduates","")]
PAGES = [("index.html","en/index.html","Accueil","Home"),
         ("cours.html","en/courses.html","Cours","Courses"),
         ("logement.html","en/accommodation.html","Logement","Accommodation"),
         ("inscription.html","en/apply.html","Inscription","Apply"),
         ("contact.html","en/contact.html","Contact","Contact")]

CSS = r"""
:root{--midnight:#08172b;--navy:#0e2b4e;--navy-2:#123a6b;--gold:#c9a24b;--gold-l:#e7cf8e;
 --ink:#111d2e;--muted:#5d6b7e;--line:#e7e1d5;--ivory:#faf8f4;--stone:#f1ece2;
 --radius:14px;--shadow:0 24px 60px -20px rgba(8,23,43,.28)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:'Inter',system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);
 background:var(--ivory);line-height:1.7;-webkit-font-smoothing:antialiased;overflow-x:hidden}
h1,h2,h3,h4{font-family:'Cormorant Garamond',Georgia,serif;color:var(--midnight);line-height:1.12;margin:0 0 .5em;font-weight:600}
h1{font-size:clamp(2.3rem,6vw,4.2rem)}h2{font-size:clamp(1.8rem,4vw,2.8rem)}h3{font-size:1.3rem}
a{color:var(--navy);text-decoration:none}img{max-width:100%;display:block}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.eyebrow{color:var(--gold);font-weight:700;letter-spacing:.26em;text-transform:uppercase;font-size:.7rem;
 display:flex;align-items:center;gap:12px;margin-bottom:12px}
.eyebrow:before{content:"";width:32px;height:1px;background:var(--gold)}
.ctr{justify-content:center}
.btn{display:inline-flex;align-items:center;gap:9px;padding:14px 28px;border-radius:2px;font-weight:600;
 font-size:.94rem;border:1px solid transparent;cursor:pointer;transition:.35s;letter-spacing:.02em}
.btn-gold{background:var(--gold);color:#20180a}.btn-gold:hover{background:var(--gold-l);transform:translateY(-2px)}
.btn-line{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.5)}.btn-line:hover{background:#fff;color:var(--midnight)}
.btn-dark{background:var(--midnight);color:#fff}.btn-dark:hover{background:var(--navy-2);transform:translateY(-2px)}
.demo-bar{background:var(--midnight);color:var(--gold-l);text-align:center;font-size:.72rem;font-weight:600;padding:8px 14px;letter-spacing:.12em;text-transform:uppercase}
header.site{position:sticky;top:0;z-index:80;background:rgba(250,248,244,.88);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;height:86px;gap:22px}
.brand{display:flex;align-items:center;gap:13px;margin-right:auto}
.brand img.crest{height:54px}.brand .wm img{height:22px}
.brand small{display:block;font-size:.6rem;letter-spacing:.22em;text-transform:uppercase;color:var(--muted);margin-top:2px}
.menu{display:flex;gap:26px;list-style:none;margin:0;padding:0}
.menu a{font-size:.9rem;font-weight:500;color:var(--ink);position:relative}
.menu a:after{content:"";position:absolute;left:0;bottom:-6px;width:0;height:1.5px;background:var(--gold);transition:.3s}
.menu a:hover:after{width:100%}
.langsw{display:flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;background:#fff}
.langsw a{padding:7px 13px;font-size:.78rem;font-weight:700;color:var(--muted)}.langsw a.on{background:var(--midnight);color:var(--gold-l)}
.navcta{background:var(--midnight);color:#fff;padding:11px 20px;border-radius:2px;font-size:.85rem;font-weight:600}
.burger{display:none;background:none;border:0;width:44px;height:44px;position:relative;cursor:pointer}
.burger span,.burger span:before,.burger span:after{content:"";position:absolute;left:9px;width:26px;height:2px;background:var(--midnight);transition:.3s}
.burger span{top:21px}.burger span:before{top:-8px}.burger span:after{top:8px}
body.menu-open .burger span{background:transparent}
body.menu-open .burger span:before{transform:rotate(45deg);top:0}
body.menu-open .burger span:after{transform:rotate(-45deg);top:0}
.mobile{position:fixed;inset:0 0 0 30%;z-index:79;background:var(--midnight);color:#fff;transform:translateX(105%);
 transition:.45s cubic-bezier(.6,0,.2,1);padding:110px 30px 40px;overflow:auto}
.mobile.open{transform:none}
.mobile a{display:block;color:#e9eef6;font-family:'Cormorant Garamond',serif;font-size:1.5rem;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.09)}
.mobile .langsw{margin-top:24px;width:fit-content}.mobile .langsw a{display:inline-block;border:0;font-family:'Inter';font-size:.8rem;padding:8px 14px;color:var(--muted)}
.mobile .langsw a.on{color:var(--gold-l);background:var(--navy-2)}
.backdrop{position:fixed;inset:0;background:rgba(8,23,43,.5);z-index:78;opacity:0;pointer-events:none;transition:.35s}
body.menu-open .backdrop{opacity:1;pointer-events:auto}
.hero{position:relative;min-height:86vh;display:flex;align-items:center;color:#fff;overflow:hidden;background:var(--midnight)}
.hero .slide{position:absolute;inset:0;opacity:0;animation:kb 21s infinite}
.hero .slide img{width:100%;height:100%;object-fit:cover}
.hero .slide:after{content:"";position:absolute;inset:0;background:linear-gradient(105deg,rgba(8,23,43,.92) 30%,rgba(8,23,43,.5))}
.hero .slide:nth-child(1){animation-delay:0s}.hero .slide:nth-child(2){animation-delay:7s}.hero .slide:nth-child(3){animation-delay:14s}
.hero .slide img{animation:zoom 21s infinite}.hero .slide:nth-child(2) img{animation-delay:7s}.hero .slide:nth-child(3) img{animation-delay:14s}
@keyframes kb{0%{opacity:0}5%{opacity:1}33%{opacity:1}38%{opacity:0}100%{opacity:0}}
@keyframes zoom{0%{transform:scale(1.02)}50%{transform:scale(1.14)}100%{transform:scale(1.02)}}
.hero .in{position:relative;z-index:2;padding:118px 0 96px;max-width:720px}
.hero .tag{display:inline-block;border:1px solid rgba(231,207,142,.5);color:var(--gold-l);border-radius:999px;
 padding:8px 18px;font-size:.76rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;margin-bottom:20px}
.hero h1{color:#fff}.hero p.lead{font-size:1.14rem;color:#dde7f4;max-width:560px;font-weight:300}
.hero .cta{display:flex;gap:14px;flex-wrap:wrap;margin-top:32px}
section{padding:88px 0}section.tight{padding:64px 0}
.alt{background:var(--stone)}.dark{background:var(--midnight);color:#dfe8f3}.dark h2{color:#fff}
.grid{display:grid;gap:24px}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.reveal{opacity:0;transform:translateY(34px);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.7,.2,1)}
.reveal.in{opacity:1;transform:none}.reveal.d1{transition-delay:.12s}.reveal.d2{transition-delay:.24s}
@media(prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none}.hero .slide,.hero .slide img{animation:none}.hero .slide:first-child{opacity:1}}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);transition:.4s}
.card:hover{transform:translateY(-6px)}.card .pad{padding:26px}
.course img{height:190px;width:100%;object-fit:cover;transition:.6s}.course:hover img{transform:scale(1.06)}
.course .pad p{color:var(--muted);font-size:.92rem;margin:0}
.chips{display:flex;flex-wrap:wrap;gap:12px}
.chip{background:#fff;border:1px solid var(--line);border-radius:999px;padding:11px 20px;font-weight:600;font-size:.9rem;transition:.3s}
.chip:hover{border-color:var(--gold);transform:translateY(-3px)}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;text-align:center}
.stat .num{font-family:'Cormorant Garamond',serif;font-size:clamp(2.4rem,6vw,3.6rem);color:var(--gold-l);font-weight:600;line-height:1}
.stat .lbl{font-size:.78rem;letter-spacing:.06em;color:#b9c8dc;text-transform:uppercase;margin-top:8px}
.band{background:linear-gradient(120deg,var(--navy),var(--midnight));color:#fff;border-radius:var(--radius);padding:48px;
 display:flex;justify-content:space-between;align-items:center;gap:32px;flex-wrap:wrap;position:relative;overflow:hidden}
.band:before{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:220px;border:1px solid rgba(231,207,142,.25);border-radius:50%}
.band h2{color:#fff;position:relative}.band .flags{color:var(--gold-l);letter-spacing:.14em;font-size:.84rem;text-transform:uppercase;margin-top:6px}
.band p{color:#cddcee;position:relative;max-width:400px}
.level{display:grid;grid-template-columns:120px 1fr;gap:20px;align-items:center;background:#fff;border:1px solid var(--line);
 border-radius:var(--radius);padding:24px;box-shadow:var(--shadow);transition:.35s}.level:hover{border-color:var(--gold)}
.cefr{font-family:'Cormorant Garamond',serif;font-size:1.5rem;color:var(--gold);font-weight:700}
.price{font-family:'Cormorant Garamond',serif;font-size:1.7rem;color:var(--navy);font-weight:700}
.price small{font-family:'Inter';font-size:.7rem;color:var(--muted)}
.gallery{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.gallery a{position:relative;overflow:hidden;border-radius:10px;display:block;cursor:zoom-in}
.gallery img{height:220px;width:100%;object-fit:cover;transition:.7s}.gallery a:hover img{transform:scale(1.08)}
.gallery .gitem.wide{grid-column:span 2}
.gallery .g-cap{position:absolute;left:0;right:0;bottom:0;padding:13px 16px;color:#fff;font-size:.8rem;
 background:linear-gradient(transparent,rgba(8,23,43,.85));opacity:0;transform:translateY(10px);transition:.4s}
.gallery a:hover .g-cap{opacity:1;transform:none}
.lightbox{position:fixed;inset:0;background:rgba(8,23,43,.94);z-index:200;display:none;align-items:center;justify-content:center;padding:30px}
.lightbox.open{display:flex}.lightbox img{max-width:92vw;max-height:86vh;border-radius:8px}
.lightbox .x{position:absolute;top:22px;right:30px;color:#fff;font-size:2rem;cursor:pointer;line-height:1}
.social{display:grid;grid-template-columns:1.3fr 1fr;gap:26px}
.ytcard{position:relative;border-radius:var(--radius);overflow:hidden;min-height:300px;display:flex;align-items:flex-end;color:#fff}
.ytcard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:.7s}.ytcard:hover img{transform:scale(1.05)}
.ytcard:before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 30%,rgba(8,23,43,.9))}
.ytcard .c{position:relative;padding:32px;z-index:2}
.play{width:68px;height:68px;border-radius:50%;background:var(--gold);display:flex;align-items:center;justify-content:center;margin-bottom:16px;transition:.35s}
.ytcard:hover .play{transform:scale(1.08)}.play svg{width:24px;height:24px;fill:#20180a;margin-left:4px}
.fbcard{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:32px;display:flex;flex-direction:column;justify-content:center;box-shadow:var(--shadow)}
label{display:block;font-weight:600;font-size:.85rem;margin:14px 0 6px}
input,select,textarea{width:100%;padding:13px 15px;border:1px solid var(--line);border-radius:8px;font:inherit;background:#fff}
input:focus,select:focus,textarea:focus{outline:2px solid var(--gold);border-color:var(--gold)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.notice{background:#fbf5e6;border:1px solid #ead29b;color:#5f4a12;border-radius:10px;padding:15px 18px;font-size:.88rem}
details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px 20px;margin-bottom:12px}
details[open]{border-color:var(--gold)}details summary{font-weight:600;cursor:pointer;color:var(--midnight)}
details p{color:var(--muted);margin:10px 0 0}
footer.site{background:var(--midnight);color:#b9c8dc;padding:64px 0 24px}
footer.site h4{color:#fff;font-family:'Inter';font-size:.74rem;letter-spacing:.2em;text-transform:uppercase}
footer.site a{color:#b9c8dc}footer.site a:hover{color:var(--gold-l)}
.fgrid{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:38px}
.fbottom{border-top:1px solid rgba(255,255,255,.12);margin-top:38px;padding-top:18px;font-size:.78rem;color:#7d92ad}
.socrow{display:flex;gap:12px;margin-top:16px}
.socrow a{width:42px;height:42px;border:1px solid rgba(255,255,255,.2);border-radius:50%;display:flex;align-items:center;justify-content:center;transition:.3s}
.socrow a:hover{background:var(--gold);border-color:var(--gold);color:#20180a}
.wa{position:fixed;right:22px;bottom:22px;background:#25D366;color:#fff;width:58px;height:58px;border-radius:50%;
 display:flex;align-items:center;justify-content:center;box-shadow:0 12px 30px rgba(0,0,0,.3);z-index:70;animation:pulse 2.6s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(37,211,102,.55)}70%{box-shadow:0 0 0 18px rgba(37,211,102,0)}100%{box-shadow:0 0 0 0 rgba(37,211,102,0)}}
@media(max-width:1024px){.menu,.navcta{display:none}.burger{display:block}
 .g4{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:1fr 1fr}
 .stats{grid-template-columns:repeat(2,1fr);gap:30px 20px}.gallery{grid-template-columns:repeat(2,1fr)}.social{grid-template-columns:1fr}}
@media(max-width:680px){.wrap{padding:0 18px}section{padding:60px 0}
 .nav{gap:10px}.brand{gap:9px}.brand img.crest{height:42px}.brand .wm img{height:17px}.brand small{display:none}
 .g2,.g3,.g4{grid-template-columns:1fr}.row{grid-template-columns:1fr}.fgrid{grid-template-columns:1fr}.band{padding:30px}
 .level{grid-template-columns:1fr;gap:8px}.hero{min-height:90vh}.hero .in{padding:96px 0 80px}.gallery .gitem.wide{grid-column:auto}}
@media(max-width:400px){.langsw a{padding:6px 10px}.brand img.crest{height:38px}.brand .wm img{height:15px}}
.calc-box{background:#fff;border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);padding:32px;margin-top:28px}
.calc-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:36px}
.field{margin-bottom:24px}.field:last-child{margin-bottom:0}
.field .lbl{display:block;font-weight:600;font-size:.85rem;margin-bottom:10px;color:var(--midnight)}
.seg{display:flex;flex-wrap:wrap;gap:8px}
.seg button{border:1px solid var(--line);background:#fff;padding:10px 16px;border-radius:999px;font:inherit;font-size:.84rem;
 font-weight:500;cursor:pointer;transition:.25s;color:var(--ink);line-height:1.3}
.seg button[aria-pressed="true"]{background:var(--midnight);color:var(--gold-l);border-color:var(--midnight)}
.seg button:hover{border-color:var(--gold)}
.switch{display:flex;gap:12px;align-items:flex-start;background:var(--stone);border:1px solid var(--line);border-radius:10px;
 padding:15px 17px;cursor:pointer;font-weight:500}
.switch input{width:auto;margin:3px 0 0}
.switch small{display:block;color:var(--muted);font-size:.78rem;margin-top:2px}
.summary{background:var(--midnight);color:#dfe8f3;border-radius:var(--radius);padding:26px}
.summary .row{display:flex;justify-content:space-between;gap:14px;padding:10px 0;border-bottom:1px solid rgba(255,255,255,.1);
 font-size:.9rem}
.summary .row span{color:#9fb2c9}.summary .row b{color:var(--gold-l);text-align:right}
.summary .total{display:flex;justify-content:space-between;gap:14px;padding:18px 0 6px;font-family:'Cormorant Garamond',serif;
 font-size:1.55rem;color:#fff;font-weight:600}
.summary .total b{color:var(--gold-l)}
.wa-btn{display:flex;align-items:center;justify-content:center;gap:10px;background:#25D366;color:#fff;padding:14px;
 border-radius:8px;font-weight:600;margin-top:20px;transition:.3s}
.wa-btn:hover{background:#1eb55a;transform:translateY(-2px)}
.wa-btn svg{width:20px;height:20px;fill:#fff}
.wa-note{font-size:.76rem;color:#9fb2c9;margin:11px 0 0;line-height:1.5}
.flag-note{font-size:.76rem;color:#e7cf8e;margin:14px 0 0;line-height:1.55;border-top:1px solid rgba(255,255,255,.12);padding-top:14px}
@media(max-width:680px){.calc-grid{grid-template-columns:1fr;gap:26px}.calc-box{padding:22px}}
"""

JS = r"""
document.addEventListener('DOMContentLoaded',function(){
  var b=document.querySelector('.burger'),m=document.querySelector('.mobile'),bd=document.querySelector('.backdrop');
  function tog(){document.body.classList.toggle('menu-open');if(m)m.classList.toggle('open');}
  if(b)b.addEventListener('click',tog);if(bd)bd.addEventListener('click',tog);
  document.querySelectorAll('.mobile a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu-open');if(m)m.classList.remove('open');});});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.14});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target,t=parseInt(el.dataset.to,10),s=0,st=t/60;
    (function r(){s+=st;if(s<t){el.textContent=Math.floor(s);requestAnimationFrame(r);}else{el.textContent=t;}})();co.unobserve(el);});},{threshold:.5});
  document.querySelectorAll('.num[data-to]').forEach(function(el){co.observe(el);});
  var lb=document.querySelector('.lightbox');
  if(lb){document.querySelectorAll('.gallery a').forEach(function(a){a.addEventListener('click',function(ev){ev.preventDefault();lb.querySelector('img').src=a.getAttribute('href');lb.classList.add('open');});});
   lb.addEventListener('click',function(ev){if(ev.target!==lb.querySelector('img'))lb.classList.remove('open');});
   document.addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('open');});}
});
document.addEventListener('DOMContentLoaded',function(){
  var box=document.getElementById('calc-app');if(!box)return;
  var EN=document.documentElement.lang==='en';
  var LOCALE=EN?'en-GB':'fr-FR';
  var WA_NUMBER='233266589034';
  var HOUSING={none:0,gh:85000,wk:100000,ho2:65000,r3:55000};
  var prog='general',house='gh',addon=false;
  function fmt(n){return n.toLocaleString(LOCALE)+' CFA';}
  function set(id,t){var el=document.getElementById(id);if(el)el.textContent=t;}
  function labelOf(id,val){var s=document.getElementById(id);var b=s?s.querySelector('button[data-val="'+val+'"]'):null;return b?b.textContent:val;}
  function bindSeg(id,cb){var s=document.getElementById(id);if(!s)return;
    s.addEventListener('click',function(e){var b=e.target.closest('button[data-val]');if(!b)return;var v=b.getAttribute('data-val');
      Array.prototype.forEach.call(s.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x.getAttribute('data-val')===v?'true':'false');});cb(v);});}
  function syncAddon(){var f=document.getElementById('field-addon'),c=document.getElementById('s-addon');if(!f||!c)return;
    var only=prog==='individual';f.hidden=only;if(only&&c.checked){c.checked=false;addon=false;}}
  function monthsVal(){var m=document.getElementById('months');return m?(parseInt(m.value,10)||1):1;}
  function updateWa(total,months){var a=document.getElementById('calc-wa');if(!a)return;
    var houseTxt=house==='none'?(EN?'no housing':'sans logement'):labelOf('seg-house',house);
    var lines=EN
      ?['Hello WAS Institute,','I would like information. Here is my estimate:','Course: '+labelOf('seg-prog',prog),
        addon?'Computer course as an add-on: yes':null,'Length: '+months+' month(s)','Accommodation: '+houseTxt,
        'Housing total: '+fmt(total),'Tuition: on request (please confirm)','Could you confirm the course and housing details?']
      :['Bonjour WAS Institute,','Je souhaite des informations. Voici mon estimation :','Cours : '+labelOf('seg-prog',prog),
        addon?"Cours d\u2019informatique en plus : oui":null,'Dur\u00e9e : '+months+' mois','Logement : '+houseTxt,
        'Total logement : '+fmt(total),'Formation : sur demande (\u00e0 valider)','Pouvez-vous me confirmer les cours et le logement ?'];
    lines=lines.filter(function(x){return x;});
    a.href='https://wa.me/'+WA_NUMBER+'?text='+encodeURIComponent(lines.join('\n'));}
  function calc(){var months=monthsVal();var h=HOUSING[house]*months;
    set('r-prog',labelOf('seg-prog',prog));set('r-months',months+(EN?' month(s)':' mois'));
    set('r-form',EN?'On request (to confirm)':'Sur demande (\u00e0 valider)');
    set('r-addon',EN?'On request (to confirm)':'Sur demande (\u00e0 valider)');
    var rowAdd=document.getElementById('row-addon');if(rowAdd)rowAdd.hidden=!(addon&&prog!=='individual');
    set('r-house',h?fmt(h):(EN?'none':'sans logement'));set('r-total',fmt(h));updateWa(h,months);}
  bindSeg('seg-prog',function(v){prog=v;syncAddon();calc();});
  bindSeg('seg-house',function(v){house=v;calc();});
  var m=document.getElementById('months');if(m)m.addEventListener('change',calc);
  var c=document.getElementById('s-addon');if(c)c.addEventListener('change',function(){addon=c.checked;calc();});
  syncAddon();calc();
});
"""

# ---------- helpers ----------
def href(lang, fr, en): return fr if lang == FR else en.split("/", 1)[-1]

def head(lang, title, desc):
    base = base_of(lang)
    return ("<!doctype html>\n<html lang=\"" + ("fr" if lang == FR else "en") + "\">\n<head>\n"
        "<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
        "<meta name=\"robots\" content=\"noindex,nofollow\">\n"
        "<title>" + esc(title) + " — " + SITE + "</title>\n"
        "<meta name=\"description\" content=\"" + esc(desc) + "\">\n"
        "<meta property=\"og:image\" content=\"" + base + "img/students.jpg\">\n"
        "<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\"><link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>\n"
        "<link href=\"https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@300;400;500;600;700&display=swap\" rel=\"stylesheet\">\n"
        "<link rel=\"stylesheet\" href=\"" + base + "styles.css?v=3\">\n</head>\n<body>\n"
        "<div class=\"demo-bar\">" + L(lang, "Maquette de démonstration — non officielle", "Demonstration mockup — unofficial") + "</div>")

def header(lang, fr_slug, en_slug):
    base = base_of(lang)
    items = "".join('<li><a href="%s">%s</a></li>' % (href(lang, f, e), esc(tfr if lang == FR else ten)) for f, e, tfr, ten in PAGES)
    mitems = "".join('<a href="%s">%s</a>' % (href(lang, f, e), esc(tfr if lang == FR else ten)) for f, e, tfr, ten in PAGES)
    if lang == FR:
        swd = '<div class="langsw desk"><a class="on" href="%s">FR</a><a href="%s">EN</a></div>' % (fr_slug, en_slug)
    else:
        swd = '<div class="langsw desk"><a href="../%s">FR</a><a class="on" href="%s">EN</a></div>' % (fr_slug, href(lang, fr_slug, en_slug))
    mlang = swd.replace("langsw desk", "langsw")
    return ("<header class=\"site\"><div class=\"wrap\"><nav class=\"nav\">"
        "<a class=\"brand\" href=\"" + href(lang, "index.html", "en/index.html") + "\"><img class=\"crest\" src=\"" + base + "img/crest.png\" alt=\"" + SITE + "\">"
        "<span><span class=\"wm\"><img src=\"" + base + "img/logo-wordmark.png\" alt=\"" + SITE + "\"></span>"
        "<small>" + L(lang, "Langues &amp; Technologies", "Languages &amp; Technologies") + "</small></span></a>"
        "<ul class=\"menu\">" + items + "</ul>" + swd
        + "<a class=\"navcta\" href=\"" + href(lang, "inscription.html", "en/apply.html") + "\">" + L(lang, "S’inscrire", "Apply") + "</a>"
        "<button class=\"burger\" aria-label=\"Menu\"><span></span></button></nav></div></header>"
        "<div class=\"backdrop\"></div><nav class=\"mobile\">" + mitems + mlang + "</nav>")

def footer(lang):
    base = base_of(lang)
    return ("<footer class=\"site\"><div class=\"wrap\"><div class=\"fgrid\">"
        "<div><img src=\"" + base + "img/logo-wordmark.png\" alt=\"" + SITE + "\" style=\"height:26px;filter:brightness(0) invert(1)\">"
        "<p style=\"margin-top:16px\">" + L(lang, "Institut de langues et de technologies à Accra, Ghana, depuis 2012. Anglais et informatique pour étudiants et professionnels, y compris la clientèle francophone d’Afrique de l’Ouest.",
        "Institute of languages and technologies in Accra, Ghana, since 2012. English and IT for students and professionals, including French-speaking learners from West Africa.") + "</p>"
        "<div class=\"socrow\"><a href=\"" + YT + "\" target=\"_blank\" rel=\"noopener\" title=\"YouTube\">▶</a>"
        "<a href=\"" + FB + "\" target=\"_blank\" rel=\"noopener\" title=\"Facebook\">f</a>"
        "<a href=\"https://wa.me/" + WA + "\" target=\"_blank\" rel=\"noopener\" title=\"WhatsApp\">✆</a></div></div>"
        "<div><h4>" + L(lang, "Contact", "Contact") + "</h4><p>" + ADDR + "<br>"
        "<a href=\"tel:" + PHONE_TEL + "\">" + PHONE + "</a><br><a href=\"mailto:" + EMAIL1 + "\">" + EMAIL1 + "</a></p></div>"
        "<div><h4>" + L(lang, "Accès rapide", "Quick access") + "</h4><p>"
        "<a href=\"" + href(lang, "index.html", "en/index.html") + "\">" + L(lang, "Accueil", "Home") + "</a><br>"
        "<a href=\"" + href(lang, "cours.html", "en/courses.html") + "\">" + L(lang, "Cours", "Courses") + "</a><br>"
        "<a href=\"" + href(lang, "logement.html", "en/accommodation.html") + "\">" + L(lang, "Logement", "Accommodation") + "</a><br>"
        "<a href=\"" + href(lang, "inscription.html", "en/apply.html") + "\">" + L(lang, "Inscription", "Apply") + "</a></p></div>"
        "</div><div class=\"fbottom\">" + L(lang, "Maquette réalisée à partir du contenu public réel de WAS Institute. Aucune affiliation.",
        "Mockup built from WAS Institute’s real public content. No affiliation.") + "</div></div></footer>"
        "<a class=\"wa\" href=\"https://wa.me/" + WA + "\" aria-label=\"WhatsApp\">💬</a>"
        "<script src=\"" + base + "scripts.js?v=3\"></script></body></html>")

def page(lang, title, desc, fr_slug, en_slug, body):
    return head(lang, title, desc) + header(lang, fr_slug, en_slug) + body + footer(lang)

def hero(lang, slides, h1, lead, tag):
    base = base_of(lang)
    sl = "".join('<div class="slide"><img src="%simg/%s" alt=""></div>' % (base, s) for s in slides)
    return ("<section class=\"hero\">" + sl + "<div class=\"wrap\"><div class=\"in reveal\">"
        "<span class=\"tag\">" + esc(tag) + "</span><h1>" + esc(h1) + "</h1><p class=\"lead\">" + esc(lead) + "</p>"
        "<div class=\"cta\"><a class=\"btn btn-gold\" href=\"https://wa.me/" + WA + "\">" + L(lang, "Parler à un conseiller", "Talk to an advisor") + "</a>"
        "<a class=\"btn btn-line\" href=\"" + href(lang, "inscription.html", "en/apply.html") + "\">" + L(lang, "S’inscrire", "Apply now") + "</a></div>"
        "</div></div></section>")

def cta_section(lang):
    return ("<section class=\"dark\"><div class=\"wrap\" style=\"text-align:center\"><div class=\"reveal\">"
        "<span class=\"eyebrow ctr\">" + L(lang, "Prêt à commencer ?", "Ready to start?") + "</span>"
        "<h2>" + L(lang, "Nouvelles classes au début de chaque mois", "New classes start at the beginning of every month") + "</h2>"
        "<p style=\"color:#b9c8dc;max-width:620px;margin:0 auto 24px\">" + L(lang, "Déposez votre dossier avant la fin du mois. Anglais ou informatique — même procédure.",
        "Submit your documents before month end. English or IT — same process.") + "</p>"
        "<a class=\"btn btn-gold\" href=\"" + href(lang, "inscription.html", "en/apply.html") + "\">" + L(lang, "Formulaire d’inscription", "Application form") + "</a></div></div></section>")

def stats_band(lang):
    data = [("2012", L(lang, "Année de création", "Founded"), False),
            ("19", L(lang, "Formations informatiques", "IT courses"), True),
            ("3", L(lang, "Niveaux d’anglais", "English levels"), True),
            ("55000", L(lang, "CFA/mois — logement dès", "CFA/month — housing from"), True)]
    parts = []
    for val, lbl, anim in data:
        if anim:
            parts.append('<div class="stat"><div class="num" data-to="%s">0</div><div class="lbl">%s</div></div>' % (val, esc(lbl)))
        else:
            parts.append('<div class="stat"><div class="num">%s</div><div class="lbl">%s</div></div>' % (val, esc(lbl)))
    return "<section class=\"dark tight\"><div class=\"wrap\"><div class=\"stats reveal\">" + "".join(parts) + "</div></div></section>"

def francophone_band(lang):
    return ("<section class=\"tight\"><div class=\"wrap\"><div class=\"band reveal\"><div><h2>"
        + L(lang, "Vous venez d’un pays francophone ?", "Coming from a French-speaking country?") + "</h2>"
        "<div class=\"flags\">Côte d’Ivoire · Guinée · Mali · Burkina Faso</div></div><div><p>"
        + L(lang, "Le Ghana vous offre l’anglais au quotidien. Admission, logement, emplois du temps et soutien étudiant : nous accompagnons les apprenants internationaux.",
        "Ghana gives you English in everyday life. Admission, accommodation, schedules and student support: we help international learners.") + "</p>"
        "<a class=\"btn btn-gold\" href=\"" + href(lang, "inscription.html", "en/apply.html") + "\">" + L(lang, "Admission internationale", "International admission") + "</a></div></div></div></section>")

def gallery_section(lang):
    base = base_of(lang)
    out = ["<section class=\"alt\"><div class=\"wrap\"><div class=\"reveal\" style=\"text-align:center;margin-bottom:32px\">",
           "<span class=\"eyebrow ctr\">" + L(lang, "Galerie", "Gallery") + "</span><h2>" + L(lang, "En images", "In pictures") + "</h2></div>",
           "<div class=\"gallery reveal\">"]
    for src, cfr, cen, w in GALLERY:
        cap = cfr if lang == FR else cen
        out.append('<a class="gitem %s" href="%simg/%s" aria-label="%s"><img src="%simg/%s" alt="%s" loading="lazy"><span class="g-cap">%s</span></a>'
                   % (w, base, src, esc(cap), base, src, esc(cap), esc(cap)))
    out.append("</div></div><div class=\"lightbox\"><span class=\"x\">×</span><img src=\"\" alt=\"\"></div></section>")
    return "".join(out)

def social_section(lang):
    base = base_of(lang)
    return ("<section><div class=\"wrap\"><div class=\"reveal\" style=\"text-align:center;margin-bottom:34px\">"
        "<span class=\"eyebrow ctr\">" + L(lang, "Suivez-nous", "Follow us") + "</span><h2>"
        + L(lang, "La vie de l’institut en vidéo", "Institute life in video") + "</h2></div>"
        "<div class=\"social reveal\"><a class=\"ytcard\" href=\"" + YT + "\" target=\"_blank\" rel=\"noopener\">"
        "<img src=\"" + base + "img/graduation-group.jpg\" alt=\"YouTube\"><div class=\"c\"><div class=\"play\">"
        "<svg viewBox=\"0 0 24 24\"><path d=\"M8 5v14l11-7z\"/></svg></div>"
        "<div style=\"font-family:'Cormorant Garamond',serif;font-size:1.7rem\">" + L(lang, "Notre chaîne YouTube", "Our YouTube channel") + "</div></div></a>"
        "<div class=\"fbcard\"><h3 style=\"margin-top:0\">" + L(lang, "Rejoignez notre communauté", "Join our community") + "</h3>"
        "<p style=\"color:var(--muted)\">" + L(lang, "Vidéos, événements et actualités de l’institut, sur YouTube et Facebook.", "Videos, events and institute news on YouTube and Facebook.") + "</p>"
        "<a class=\"btn btn-dark\" style=\"margin-top:14px\" href=\"" + YT + "\" target=\"_blank\" rel=\"noopener\">▶ " + L(lang, "Voir YouTube", "Watch on YouTube") + "</a>"
        "<a class=\"btn btn-line\" style=\"margin-top:10px;color:var(--midnight);border-color:var(--line)\" href=\"" + FB + "\" target=\"_blank\" rel=\"noopener\">f Facebook</a></div></div></div></section>")

def courses_cards(lang):
    base = base_of(lang)
    out = []
    for i, (en, fr, img) in enumerate(COURSES):
        name = fr if lang == FR else en
        desc = COURSES_DESC["fr" if lang == FR else "en"][i]
        out.append('<article class="card course reveal d%d"><img src="%simg/%s" alt="%s" loading="lazy"><div class="pad"><h3>%s</h3><p>%s</p></div></article>'
                   % (i % 3, base, img, esc(name), esc(name), esc(desc)))
    return '<div class="grid g4">' + "".join(out) + "</div>"

def it_chips(lang):
    out = ''.join('<span class="chip">%s</span>' % esc(fr if lang == FR else en) for fr, en in IT)
    return '<div class="chips reveal">' + out + "</div>"

def accom_cards(lang, compact=True):
    base = base_of(lang)
    out = []
    for img, tfr, ten, pfr, pen in ACCOM:
        name = tfr if lang == FR else ten
        price = pfr if lang == FR else pen
        out.append('<div class="card reveal"><img src="%simg/%s" alt="%s" style="height:170px;object-fit:cover" loading="lazy">'
                   '<div class="pad"><h3 style="font-size:1.05rem">%s</h3><div class="price">%s <small>%s</small></div></div></div>'
                   % (base, img, esc(name), esc(name), esc(price), L(lang, "CFA/mois", "CFA/month")))
    return '<div class="grid g4">' + "".join(out) + "</div>"

def levels_list(lang):
    out = []
    for cefr, fr, en, dfr, den in LEVELS:
        out.append('<div class="level reveal"><div class="cefr">%s</div><div><h3 style="margin:0 0 4px">%s</h3><p style="margin:0;color:var(--muted)">%s</p></div></div>'
                   % (cefr, esc(fr if lang == FR else en), esc(dfr if lang == FR else den)))
    return '<div class="grid" style="gap:16px">' + "".join(out) + "</div>"

# ---------- pages ----------
CALC_PROG = [
    ("general", "Anglais général", "General English"),
    ("tests", "Préparation tests (IELTS / TOEFL)", "Test preparation (IELTS / TOEFL)"),
    ("business", "Professionnel & Affaires", "Professional & Business"),
    ("individual", "Individuel intensif", "Intensive one-to-one"),
]
# Prix RÉELS du logement (site public WAS), CFA / mois. Formation = sur demande (aucun chiffre).
CALC_HOUSE = [
    ("none", "Sans logement", "No housing", 0),
    ("gh", "Guesthouse (1 pers.)", "Guesthouse (1 pers.)", 85000),
    ("wk", "Chambre travailleurs (1 pers.)", "Workers’ room (1 pers.)", 100000),
    ("ho2", "Hostel (2 pers.)", "Hostel (2 pers.)", 65000),
    ("r3", "Chambre (3 pers.)", "Room (3 pers.)", 55000),
]

def calculator(lang):
    def seg(id_, opts):
        b = "".join('<button type="button" data-val="%s" aria-pressed="%s">%s</button>'
                    % (v, "true" if on else "false", esc(lbl)) for v, lbl, on in opts)
        return '<div class="seg" id="%s" role="group">%s</div>' % (id_, b)
    prog = [(v, (fr if lang == FR else en), v == "general") for v, fr, en in CALC_PROG]
    house = [(v, (fr if lang == FR else en), v == "gh") for v, fr, en, p in CALC_HOUSE]
    months = "".join('<option value="%d"%s>%d</option>' % (m, " selected" if m == 3 else "", m)
                     for m in (1, 2, 3, 6, 9, 12))
    note = L(lang,
        "Chiffres du logement : site public de WAS Institute — Guesthouse 85 000, chambre travailleurs 100 000, "
        "Hostel (2) 65 000, chambre (3) 55 000 CFA par mois. Prix de la formation : non publiés → sur demande, "
        "à valider avec WAS. Aucun montant de formation n’est inventé.",
        "Housing figures: WAS Institute’s public site — Guesthouse 85,000, workers’ room 100,000, "
        "Hostel (2) 65,000, room (3) 55,000 CFA per month. Tuition price: not published → on request, "
        "to confirm with WAS. No tuition amount is invented.")
    default_msg = L(lang, "Bonjour WAS Institute, je souhaite des informations sur les cours et le logement.",
                    "Hello WAS Institute, I would like information about the courses and accommodation.")
    wa_href = "https://wa.me/" + WA + "?text=" + quote(default_msg)
    inner = (
        '<p class="eyebrow">' + L(lang, "Calculatrice de budget", "Budget calculator") + '</p>'
        '<h2>' + L(lang, "Estimez votre budget logement", "Work out your housing budget") + '</h2>'
        '<p class="lead">' + L(lang,
            "Choisissez votre programme d’anglais, la durée et le logement : le total du logement s’affiche "
            "immédiatement. La formation reste « sur demande ».",
            "Choose your English programme, length of stay and accommodation: the housing total appears "
            "instantly. Tuition stays on request.") + '</p>'
        '<div class="calc-box" id="calc-app"><div class="calc-grid"><div>'
        '<div class="field"><span class="lbl">' + L(lang, "1. Votre programme", "1. Your programme") + '</span>'
        + seg("seg-prog", prog) + '</div>'
        '<div class="field" id="field-addon"><label class="switch"><input type="checkbox" id="s-addon">'
        '<span>' + L(lang, "Ajouter le cours d’informatique", "Add the computer course")
        + '<small>' + L(lang, "En plus de l’anglais — tarif sur demande", "On top of English — price on request")
        + '</small></span></label></div>'
        '<div class="field"><label for="months">' + L(lang, "2. Durée (mois)", "2. Length (months)")
        + '</label><select id="months">' + months + '</select></div>'
        '<div class="field"><span class="lbl">' + L(lang, "3. Logement", "3. Accommodation") + '</span>'
        + seg("seg-house", house) + '</div>'
        '</div><div class="summary" aria-live="polite">'
        '<div class="row"><span>' + L(lang, "Programme", "Programme") + '</span><b id="r-prog">—</b></div>'
        '<div class="row"><span>' + L(lang, "Durée", "Length") + '</span><b id="r-months">—</b></div>'
        '<div class="row"><span>' + L(lang, "Formation", "Tuition") + '</span><b id="r-form">—</b></div>'
        '<div class="row" id="row-addon" hidden><span>' + L(lang, "Informatique en plus", "Computer course add-on")
        + '</span><b id="r-addon">—</b></div>'
        '<div class="row"><span>' + L(lang, "Logement", "Accommodation") + '</span><b id="r-house">—</b></div>'
        '<div class="total"><span>' + L(lang, "Total logement", "Housing total") + '</span><b id="r-total">—</b></div>'
        '<a class="wa-btn" id="calc-wa" href="' + wa_href + '" target="_blank" rel="noopener">' + WA_SVG + ' '
        + L(lang, "Envoyer sur WhatsApp", "Send on WhatsApp") + '</a>'
        '<p class="wa-note">' + L(lang,
            "Le message part déjà rempli avec votre programme, la durée, le logement et le total — modifiable avant l’envoi.",
            "The message is pre-filled with your programme, length, accommodation and total — editable before sending.")
        + '</p>'
        '<p class="flag-note">⚠️ ' + esc(note) + '</p></div></div></div>')
    return '<section id="budget" class="calc"><div class="wrap">' + inner + '</div></section>'

def calc_hook(lang):
    return ("<section class=\"tight\"><div class=\"wrap\"><div class=\"band reveal\"><div><h2>"
        + L(lang, "Calculez votre budget logement", "Work out your housing budget")
        + "</h2><div class=\"flags\">85 000 · 100 000 · 65 000 · 55 000 CFA"
        + L(lang, " / mois", " / month") + "</div></div><div><p>"
        + L(lang, "Programme, durée et logement : le total du logement s’affiche en un instant, et le message "
                  "WhatsApp part pré-rempli. La formation reste sur demande.",
                "Programme, length of stay and accommodation: the housing total appears instantly and the WhatsApp "
                "message is pre-filled. Tuition stays on request.") + "</p>"
        + "<a class=\"btn btn-gold\" href=\"" + href(lang, "logement.html", "en/accommodation.html") + "#budget\">"
        + L(lang, "Ouvrir la calculatrice", "Open the calculator")
        + "</a></div></div></div></section>")


def build_index(lang):
    b = hero(lang, ["students.jpg", "graduation.jpg", "ghana-gate.jpg"],
             L(lang, "Apprenez l’anglais à Accra, au Ghana", "Learn English in Accra, Ghana"),
             L(lang, "Institut de langues et de technologies à Accra depuis 2012. Anglais et informatique pour les apprenants locaux et internationaux, y compris francophones.",
                   "Institute of languages and technologies in Accra since 2012. English and IT for local and international learners, including French speakers."),
             L(lang, "Depuis 2012 · Accra, Ghana", "Since 2012 · Accra, Ghana"))
    b += stats_band(lang)
    b += francophone_band(lang)
    b += ("<section><div class=\"wrap\"><div class=\"reveal\" style=\"text-align:center;margin-bottom:38px\">"
          "<span class=\"eyebrow ctr\">" + L(lang, "Langue anglaise", "English language") + "</span><h2>"
          + L(lang, "Nos programmes d’anglais", "Our English programmes") + "</h2></div>" + courses_cards(lang) + "</div></section>")
    b += ("<section class=\"alt\"><div class=\"wrap\"><div class=\"reveal\" style=\"text-align:center;margin-bottom:30px\">"
          "<span class=\"eyebrow ctr\">" + L(lang, "Technologies", "Technology") + "</span><h2>"
          + L(lang, "Formations informatiques", "IT &amp; computer courses") + "</h2></div>" + it_chips(lang) + "</div></section>")
    b += ("<section><div class=\"wrap\"><div class=\"reveal\" style=\"text-align:center;margin-bottom:34px\">"
          "<span class=\"eyebrow ctr\">" + L(lang, "Logement étudiant", "Student accommodation") + "</span><h2>"
          + L(lang, "Logements proches du campus", "Housing close to campus") + "</h2></div>" + accom_cards(lang) + "</div></section>")
    b += calc_hook(lang)
    b += social_section(lang)
    b += gallery_section(lang)
    b += cta_section(lang)
    return b

def build_courses(lang):
    b = hero(lang, ["graduation.jpg", "students.jpg"], L(lang, "Nos cours", "Our courses"),
             L(lang, "Anglais (général, parlé, des affaires, IELTS/TOEFL) et informatique (Excel, comptabilité, design, réseaux).",
                   "English (general, spoken, business, IELTS/TOEFL) and IT (Excel, accounting, design, networking)."),
             L(lang, "Anglais &amp; informatique", "English &amp; IT"))
    b += ("<section><div class=\"wrap\"><h2 style=\"text-align:center;margin-bottom:34px\">" + L(lang, "Cours d’anglais", "English courses")
          + "</h2>" + courses_cards(lang)
          + "<h2 style=\"text-align:center;margin:60px 0 30px\">" + L(lang, "Formations informatiques", "IT courses") + "</h2>" + it_chips(lang)
          + "<div style=\"margin-top:60px\"><h2 style=\"text-align:center;margin-bottom:30px\">" + L(lang, "Niveaux", "Levels") + "</h2>"
          + levels_list(lang) + "</div>"
          + "<div class=\"notice\" style=\"margin-top:24px\">" + L(lang, "Tarifs des cours, durées et prérequis : à valider avec WAS Institute.",
          "Course fees, durations and prerequisites: to be confirmed with WAS Institute.") + "</div></div></section>")
    b += cta_section(lang); return b

def build_accom(lang):
    b = hero(lang, ["log-guesthouse-1.jpg", "log-room-2p-1.jpg"], L(lang, "Logement étudiant", "Student accommodation"),
             L(lang, "Des logements sûrs et conviviaux, à 5–15 minutes à pied du campus.",
                   "Safe, sociable housing, a 5–15 minute walk from campus."),
             L(lang, "Vie étudiante", "Student life"))
    b += ("<section><div class=\"wrap\">" + accom_cards(lang)
          + "<div class=\"notice\" style=\"margin-top:26px\">" + L(lang, "Prix issus du site public de WAS Institute. Un dépôt de 3 mois minimum s’applique. À confirmer.",
          "Prices from WAS Institute’s public site. A minimum 3-month deposit applies. To confirm.") + "</div></div></section>")
    b += calculator(lang)
    b += cta_section(lang); return b

def build_apply(lang):
    b = hero(lang, ["graduation-group.jpg"], L(lang, "Inscription", "Apply"),
             L(lang, "Anglais ou informatique : même procédure. Les classes démarrent au début de chaque mois.",
                   "English or IT: same process. Classes start at the beginning of every month."),
             L(lang, "Admissions", "Admissions"))
    steps = [[L(lang, "Remplissez le formulaire d’inscription.", "Fill in the application form."),
              L(lang, "Joignez photos, passeport (si international) et dernier diplôme.", "Attach photos, passport (if international) and last certificate."),
              L(lang, "Envoyez par e-mail à " + EMAIL1 + ".", "Email everything to " + EMAIL1 + "."),
              L(lang, "Payez les frais de dossier (non remboursables).", "Pay the application fee (non-refundable)."),
              L(lang, "Confirmation d’admission et de classe.", "Admission and class confirmation.")]]
    lis = "".join("<li>%s</li>" % esc(s) for s in steps[0])
    b += ("<section><div class=\"wrap\"><div class=\"grid g2\" style=\"align-items:start;gap:44px\">"
        "<div class=\"reveal\"><h2>" + L(lang, "Comment postuler", "How to apply") + "</h2>"
        "<ol style=\"color:var(--muted);padding-left:20px;line-height:2.1\">" + lis + "</ol>"
        "<div class=\"notice\">" + L(lang, "Admission mensuelle.", "Monthly admission.") + "</div></div>"
        "<div class=\"card reveal d1\"><div class=\"pad\"><h3 style=\"margin-top:0\">" + L(lang, "Formulaire d’inscription", "Application form") + "</h3>"
        "<form onsubmit=\"event.preventDefault();this.querySelector('.ok').hidden=false\">"
        "<div class=\"row\"><div><label>" + L(lang, "Prénom", "First name") + "</label><input required></div>"
        "<div><label>" + L(lang, "Nom", "Last name") + "</label><input required></div></div>"
        "<label>" + L(lang, "Pays", "Country") + "</label><input>"
        "<label>E-mail</label><input type=\"email\" required>"
        "<label>" + L(lang, "Téléphone / WhatsApp", "Phone / WhatsApp") + "</label><input>"
        "<label>" + L(lang, "Cours souhaité", "Course of interest") + "</label><select>"
        "<option>" + L(lang, "Anglais", "English") + "</option><option>" + L(lang, "Informatique", "IT") + "</option></select>"
        "<label>" + L(lang, "Message", "Message") + "</label><textarea rows=\"3\"></textarea>"
        "<p class=\"ok notice\" hidden style=\"margin-top:14px\">" + L(lang, "Merci. Démonstration : aucune donnée n’est envoyée.", "Thank you. Demonstration: no data is sent.") + "</p>"
        "<button class=\"btn btn-gold\" style=\"margin-top:16px\">" + L(lang, "Envoyer", "Send") + "</button></form></div></div>"
        "</div></div></section>")
    return b

def build_contact(lang):
    b = hero(lang, ["students.jpg"], L(lang, "Contactez-nous", "Contact us"),
             L(lang, "Écrivez, appelez ou passez nous voir à Accra. Réponse en anglais et en français.",
                   "Write, call or visit us in Accra. We answer in English and French."),
             L(lang, "Nous joindre", "Get in touch"))
    b += ("<section><div class=\"wrap\"><div class=\"grid g2\" style=\"align-items:start;gap:44px\">"
        "<div class=\"card reveal\"><div class=\"pad\"><h3 style=\"margin-top:0\">" + L(lang, "Coordonnées", "Details") + "</h3>"
        "<p><strong>" + L(lang, "Adresse", "Address") + "</strong><br>" + ADDR + "</p>"
        "<p><strong>" + L(lang, "Téléphone", "Phone") + "</strong><br><a href=\"tel:" + PHONE_TEL + "\">" + PHONE + "</a></p>"
        "<p><strong>E-mail</strong><br><a href=\"mailto:" + EMAIL1 + "\">" + EMAIL1 + "</a><br><a href=\"mailto:" + EMAIL2 + "\">" + EMAIL2 + "</a></p>"
        "<p><a class=\"btn btn-gold\" href=\"https://wa.me/" + WA + "\">" + L(lang, "WhatsApp", "WhatsApp") + "</a></p></div></div>"
        "<div class=\"card reveal d1\"><div class=\"pad\"><h3 style=\"margin-top:0\">" + L(lang, "Écrivez-nous", "Send a message") + "</h3>"
        "<form onsubmit=\"event.preventDefault();this.querySelector('.ok').hidden=false\">"
        "<label>" + L(lang, "Nom", "Name") + "</label><input required><label>E-mail</label><input type=\"email\" required>"
        "<label>" + L(lang, "Message", "Message") + "</label><textarea rows=\"4\" required></textarea>"
        "<p class=\"ok notice\" hidden style=\"margin-top:14px\">" + L(lang, "Démonstration : aucune donnée n’est envoyée.", "Demonstration: no data is sent.") + "</p>"
        "<button class=\"btn btn-gold\" style=\"margin-top:14px\">" + L(lang, "Envoyer", "Send") + "</button></form></div></div>"
        "</div></div></section>")
    return b

BUILDERS = {"index.html": build_index, "cours.html": build_courses, "logement.html": build_accom,
            "inscription.html": build_apply, "contact.html": build_contact}
TITLES = {
    "index.html": ("Accueil", "Home", "Institut de langues et de technologies à Accra, Ghana depuis 2012.",
                   "Institute of languages and technologies in Accra, Ghana since 2012."),
    "cours.html": ("Cours", "Courses", "Cours d’anglais et formations informatiques à Accra.",
                   "English and IT courses in Accra."),
    "logement.html": ("Logement", "Accommodation", "Logements étudiants à Accra, proches du campus.",
                      "Student accommodation in Accra, close to campus."),
    "inscription.html": ("Inscription", "Apply", "Procédure d’admission et formulaire.", "Admission process and application form."),
    "contact.html": ("Contact", "Contact", "Contactez WAS Institute à Accra.", "Contact WAS Institute in Accra.")}

open(os.path.join(ROOT, "styles.css"), "w", encoding="utf-8").write(CSS)
open(os.path.join(ROOT, "scripts.js"), "w", encoding="utf-8").write(JS)
os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
n = 0
for fr_slug, en_slug, tfr, ten in PAGES:
    bd = BUILDERS[fr_slug]
    open(os.path.join(ROOT, fr_slug), "w", encoding="utf-8").write(page(FR, TITLES[fr_slug][2], TITLES[fr_slug][0], fr_slug, en_slug, bd(FR)))
    open(os.path.join(ROOT, en_slug), "w", encoding="utf-8").write(page(EN, TITLES[fr_slug][3], TITLES[fr_slug][1], fr_slug, en_slug, bd(EN)))
    n += 2
print("OK — %d pages + styles.css + scripts.js" % n)
