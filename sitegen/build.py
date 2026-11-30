#!/usr/bin/env python3
"""Static site generator: McAlpin Dental Group demo (RGWebD). Facts + sources: notes.md."""
import json, shutil, sys
from pathlib import Path
from html import escape as e
from PIL import Image, ImageDraw, ImageFont
GEN=Path(__file__).parent
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else GEN.parent/'site'
BASE='https://rgwebd.github.io/mcalpindental-demo/'
REPO='/mcalpindental-demo/'
NAME='McAlpin Dental Group'
PHONE='(904) 269-1048'; TEL='tel:+19042691048'; EMAIL='mcalpindental@gmail.com'
ST='1563 Kingsley Ave, Suite 107'; CITY='Orange Park, FL 32073'; ADDR=f'{ST}, {CITY}'
GMAPS='https://www.google.com/maps/place/McAlpin+Dental+Group/@30.1660592,-81.7296653,17z/data=!4m6!3m5!1s0x88e5c5d22c8e926b:0x159cc33a1a07256c'
FB='https://www.facebook.com/100053518544287'
DIR='https://www.google.com/maps/dir/?api=1&destination=McAlpin+Dental+Group%2C+1563+Kingsley+Ave+%23107%2C+Orange+Park%2C+FL+32073'
MAPEMBED='https://www.google.com/maps?q=McAlpin+Dental+Group,+1563+Kingsley+Ave+%23107,+Orange+Park,+FL+32073&z=16&output=embed'
PAY='https://bestcardteam.com/Payments/?Profile=mcalpindentalWEB'
FORM_NEW='https://mcalpindental.com/wp-content/uploads/2019/02/McAlpin_NewPatientForms.pdf'
FORM_UPD='https://mcalpindental.com/wp-content/uploads/2019/02/McAlpinForm_MedicalUpdate.pdf'
APPT='contact.html#appointment'
RATING='5.0'; NREV=262

# ---------------- assets ----------------
A=OUT/'assets'
if A.exists(): shutil.rmtree(A)
(A/'img').mkdir(parents=True)
for f in (GEN/'img').glob('*.webp'): shutil.copy(f,A/'img'/f.name)
(A/'fonts').mkdir()
for f in (GEN/'fonts').glob('*.woff2'): shutil.copy(f,A/'fonts'/f.name)
(A/'styles.css').write_text((GEN/'fonts'/'faces.css').read_text()+'\n'+(GEN/'src'/'styles.css').read_text())
shutil.copy(GEN/'src'/'script.js',A/'script.js')
for f in ['logo-h-dark-on-light.svg','logo-h-light-on-dark.svg','emblem.svg','emblem-light.svg','favicon.svg','logo-stacked.svg']: shutil.copy(GEN/'brand'/f,A/f)
shutil.copy(GEN/'brand'/'favicon.ico',OUT/'favicon.ico'); shutil.copy(GEN/'brand'/'fav-180.png',OUT/'apple-touch-icon.png'); shutil.copy(GEN/'brand'/'fav-512.png',A/'icon-512.png')
# OG image
og=Image.open(GEN/'img'/'team-seated.webp').convert('RGB'); W,H=og.size
og=og.crop((int(W*.2),0,int(W*.2)+int(H*1200/630),H)).resize((1200,630),Image.LANCZOS).convert('RGBA')
ov=Image.new('RGBA',(1200,630),(0,0,0,0)); dr=ImageDraw.Draw(ov)
for x in range(0,620): dr.line([(x,0),(x,630)],fill=(12,30,60,int(240-max(0,x-420)*1.2)))
og=Image.alpha_composite(og,ov)
mk=Image.open(GEN/'brand'/'fav-512.png').convert('RGBA').resize((120,120)); og.alpha_composite(mk,(56,60))
dr=ImageDraw.Draw(og)
def tf(fn,sz,ax=None):
    f=ImageFont.truetype(str(GEN/'fonts'/fn),sz)
    if ax:
        try: f.set_variation_by_axes(ax)
        except Exception: pass
    return f
try:
    fb=tf('fraunces-normal-300_900.woff2',76); 
    try: fb.set_variation_by_name('Bold')
    except Exception: pass
    fs=tf('manrope-normal-400_800.woff2',27)
except Exception: fb=fs=ImageFont.load_default()
dr.text((56,230),'McAlpin',font=fb,fill=(255,255,255)); dr.text((56,315),'Dental Group',font=fb,fill=(143,224,198))
dr.text((58,430),'Family dentistry · Orange Park, FL',font=fs,fill=(220,228,240)); dr.text((58,474),'★ 5.0 · 262 Google reviews',font=fs,fill=(244,201,93))
og.convert('RGB').save(A/'og-image.jpg',quality=86)

DIM={}
def dims(n):
    if n not in DIM: DIM[n]=Image.open(GEN/'img'/f'{n}.webp').size
    return DIM[n]
def pic(n,alt,cls='',eager=False,attrs=''):
    w,h=dims(n); c=f' class="{cls}"' if cls else ''
    load='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="assets/img/{n}.webp" width="{w}" height="{h}" alt="{e(alt)}"{c} {load} decoding="async" {attrs}>'

# ---------------- icons ----------------
P={'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
'cal':'<rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/>',
'pin':'<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
'mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
'card':'<rect x="2" y="5" width="20" height="14" rx="3"/><path d="M2 10h20M6 15h4"/>',
'doc':'<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
'shield':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
'heart':'<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
'home':'<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
'flag':'<path d="M4 22V4m0 0s1-1 4-1 5 2 8 2 4-1 4-1v11s-1 1-4 1-5-2-8-2-4 1-4 1"/>',
'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
'clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
'wind':'<path d="M9.6 4.6A2 2 0 1 1 11 8H2m10.6 11.4A2 2 0 1 0 14 16H2m15.7-8.3A2.5 2.5 0 1 1 19.5 12H2"/>',
'spark':'<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>','star':'<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
'fb':'<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>'}
def ic(n,sw=2): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
TOOTH='M30 16C19 16 13 26 14.5 39C16 52 22 59 24 72C26 84 29.5 90 34.5 90C40.5 90 41.5 79 43.5 69.5C44.7 64 46.8 61.5 50 61.5C53.2 61.5 55.3 64 56.5 69.5C58.5 79 59.5 90 65.5 90C70.5 90 74 84 76 72C78 59 84 52 85.5 39C87 26 81 16 70 16C62 16 57 21 50 21C43 21 38 16 30 16Z'
def tooth_svg(cls='tp',fill='none',stroke='currentColor',sw=6): return f'<svg viewBox="8 10 84 86" aria-hidden="true"><path class="{cls}" d="{TOOTH}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/></svg>'

# ---------------- data ----------------
CATS=[('preventive','Preventive','Cleanings, gum care and digital X-rays.'),
      ('comfort','Comfort & sedation','Options for patients who feel nervous in the chair.'),
      ('restorative','Restorative','Repair, protect and replace teeth.'),
      ('cosmetic','Cosmetic','Change the look of your smile.'),
      ('laser','Laser & TMJ','Newer services from continuing education.')]
CATN={k:n for k,n,_ in CATS}
SERV=[
 ('routine-cleanings','Routine Cleanings','preventive','Regular hygiene visits to clean your teeth and check on your gums.'),
 ('gum-treatments','Non-Surgical Gum Treatments','preventive','Care for gum health that doesn’t involve surgery.'),
 ('digital-radiographs','Low-Radiation Digital Radiographs','preventive','Digital X-rays that help the doctor see what’s happening below the surface.'),
 ('nitrous-oxide','Nitrous Oxide Sedation','comfort','Often called laughing gas: an option for patients who feel anxious about treatment.'),
 ('oral-sedation','Anti-Anxiety Oral Sedation','comfort','Oral sedation for dental anxiety, part of Dr. Ryan’s focus on helping patients overcome dental fears.'),
 ('fillings','Fillings','restorative','Repair a cavity and restore the tooth’s shape.'),
 ('crowns','Crowns (metal free available)','restorative','A cap that covers and protects a damaged tooth. Metal-free crowns are available.'),
 ('bridges','Fixed Bridges','restorative','A fixed replacement that fills the gap left by missing teeth.'),
 ('root-canals','Root Canals','restorative','Treatment inside a damaged or infected tooth so the tooth can be kept.'),
 ('extractions','Extractions','restorative','Removing a tooth when it can’t be saved or needs to come out.'),
 ('dentures','Partial and Complete Dentures','restorative','Removable replacements for some or all of your teeth.'),
 ('implant-prosthesis','Implant Retained Prosthesis','restorative','Replacement teeth held in place by dental implants.'),
 ('veneers','Veneers','cosmetic','Thin coverings bonded to the front of teeth to change how they look.'),
 ('teeth-whitening','Teeth Whitening','cosmetic','Brighten the shade of your natural teeth.'),
 ('invisalign','Invisalign','cosmetic','Invisalign clear aligners to straighten teeth step by step.'),
 ('laser-therapy','Laser Therapy','laser','Laser dentistry, one of the services Dr. Ryan added through continuing education.'),
 ('tmj-botox','TMJ/TMD Therapeutic Botox','laser','Therapeutic Botox for jaw joint (TMJ/TMD) concerns.'),
]
NS=len(SERV)
GREV=[ # Google, verbatim, checked 2026-11-29
 ('Sean Halliday','4 months ago','On 07-06-26, I was scheduled to have a tooth repaired with final disposition having a crown. Doctor McAlpin and his team were very punctual. Doctor McAlpin was an absolute wizard during the entire process from explaining what to expect, managing discomfort and perfected the procedure flawlessly. I could have not asked for a better experience.  Thank you, Sean Halliday'),
 ('STACY OLEARY','a month ago','Best dental experience in Jacksonville. Staff were amazing, upfront and honest. Not a Dental Mill for those who have had that experience in the past.'),
 ('K K','2 months ago','Dr. Ryan and his staff are the best!  My family and I have been going to McAlpin Dental for years.  One of the best dentist in Orange Park!'),
 ('DJ7Semi','a month ago','Phenomenal experience with Dr McAlpin and his high speed team. Clean and polished facility too! Definitely recommend without question!'),
]
SNIPS=['Best staff, dentistry and service in the area.','It’s also brand new, super clean office space with brand new equipment.','Love love love this place and the staff can’t wait to go back!']
OLDREV=[ # testimonials published on mcalpindental.com/testimonials (source label as shown there)
 ('Pam W.','Facebook','These people are like family to me. Everyone is so nice and thoughtful. I receive very good dental care and Dr Ryan is awesome!'),
 ('Pamela J','Google','I have a been a patient of Dr. McAlpin\'s for several years.  I cannot say enough positive things about this practice.  Dr. McAlpin and his staff are are genuinely concerned with giving their patients the very best dental care.  They are also some of the most kind and caring people one would ever want to meet, making their patients feel comfortable and respected.  I would recommend this practice to anyone.'),
 ('Stephanie H.','Facebook','This is the most professional office that I have ever been to. Dr. Ryan McAlpin and his staff are all amazing and they are always making sure you are very comfortable during your visit. This is the best dentist office that I have ever been to.'),
 ('Michelle D.','Google','I\'ve been coming here for over 9 years and I must say the excellent service and care given by Dr McAlpin and staff is consistently awesome.'),
 ('Linda S.','Google','Great team of people! Everybody is friendly and professional. They do a great job keeping my teeth healthy and my smile big. If your looking for a dentist that you want to come back to, this is the place. I’ve been coming here for years.'),
 ('Jill B.','Facebook','This place is like family. I am never uncomfortable and am always impressed with the personalized service I receive. An added plus - they have great music choices!'),
 ('John B','Google','I have made McAlpin Dental my primary dentist. Dr Ryan McAlpin and his staff have improved the health of my mouth. Dr Ryan has had to give me shots to do some of the work. I have had many dentists give me shots to make me feel no pain during a filling or crown. In the years I have known Dr Ryan I have never felt the needle go into my gums when he anesthetizes me. He is very gentle.  I would recommend McAlpin Dental to anyone.'),
 ('Ashley A.','Facebook','The Dr McAlpin and staff are amazing! They just cleaned my teeth and did a great job compared to my past cleanings and did I mention terrible experiences in the past. I will definitely be back in 6 months for my cleaning again. They are my lifesaver.'),
 ('Dave M.','Facebook','The entire staff does an excellent job at making sure you\'re comfortable and any procedure is as pain free as possible. Dr McAlpin always takes the time to explain things, and makes sure the patient is an active part of the process.'),
 ('Tammy W.','Facebook','The McAlpin Group is a fantastic and professional team. The staff all care about your comfort and treat you with the upmost respect. Highly recommend.'),
 ('Ruby C','Google','Love love this place , where quality Dentistry and cleanings are done with the best staff ever, love you all!!'),
 ('Patti Y.','Google','I have been seeing the McAlpin dental group since 2000. I have never had a bad or hurting experience.  The staff and dentist are outstanding,  professional and courteous. I have and will continue to recommend the McAlpin dental group for dental procedures.'),
]
FAQ=[
 ('Where is McAlpin Dental Group?','Our office is at 1563 Kingsley Ave, Suite 107, Orange Park, FL 32073, in the Kingsley on the Hill office park between Park Ave. and Blanding Blvd. It is convenient to Eagle Harbor, Pace Island and Fleming Island, and only minutes from I-295.'),
 ('How do I make an appointment?',f'Call {PHONE}, or send an appointment request with your preferred days and time and the team will get back to you to confirm availability.'),
 ('Do you offer early appointments?','Yes. The practice is now offering 7 AM appointments. Call to ask about availability.'),
 ('Can I fill out my paperwork before my visit?','Yes. Download the new patient forms or the existing patient medical update form, print and fill them out at home, and hand them to the receptionist when you sign in.'),
 ('Can I pay my bill online?','Yes. Use the secure online payment page. Touchless payment, including Apple Pay and contactless cards, is also accepted in the office.'),
 ('I get nervous at the dentist. What are my options?','Dr. Ryan has a special focus on helping patients overcome dental fears and anxiety. The practice offers nitrous oxide sedation and anti-anxiety oral sedation. Ask which option fits you.'),
 ('Do you see veterans through the VA?','Yes. Alongside private patients, Dr. Ryan and his team serve veterans through the Department of Veterans Affairs (VA).'),
 ('Do you offer Invisalign?','Yes. Invisalign clear aligners are among the services offered, along with veneers and teeth whitening.'),
]

# ---------------- layout ----------------
NAVL=[('index.html','Home'),('services.html','Services'),('dr-ryan-mcalpin.html','Dr. Ryan'),('patients.html','Patients'),('reviews.html','Reviews'),('contact.html','Contact')]
def stars(r=5.0,cls=''):
    return f'<span class="stars {cls}" role="img" aria-label="{r} out of 5 stars">★★★★★<i style="--w:{r/5*100:.1f}%" aria-hidden="true">★★★★★</i></span>'
def head(fn,title,desc,crumb=None,extra_ld=None,ogimg='assets/og-image.jpg'):
    url=BASE+('' if fn=='index.html' else fn)
    ld=[LD_BIZ]
    bc=[{'@type':'ListItem','position':1,'name':'Home','item':BASE}]
    if crumb: bc.append({'@type':'ListItem','position':2,'name':crumb,'item':url})
    ld.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':bc})
    if extra_ld: ld+=extra_ld
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta name="theme-color" content="#0C1E3C"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}{ogimg}">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/fraunces-normal-300_900.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/manrope-normal-400_800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">{lds}</head>'''
def navbar(fn):
    li=''.join(f'<li><a href="{h}"{" aria-current=page" if h==fn else ""}>{t}</a></li>' for h,t in NAVL)
    ml=''.join(f'<a class="l" href="{h}"{" aria-current=page" if h==fn else ""}>{t}</a>' for h,t in NAVL)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="nav onDark"><a class="brand" href="index.html" aria-label="{NAME} home"><img class="dk" src="assets/logo-h-dark-on-light.svg" width="337" height="100" alt="{NAME}"><img class="ld" src="assets/logo-h-light-on-dark.svg" width="337" height="100" alt="" aria-hidden="true"></a>
<nav aria-label="Main"><ul>{li}</ul></nav><div class="ctas"><a class="btn ghost" href="{TEL}">{ic('phone')}{PHONE}</a><a class="btn pri mag" href="{APPT}">{ic('cal')}Request visit</a></div>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Menu"><span></span></button></header>
<div id="mnav" role="dialog" aria-label="Menu">{ml}<div class="ctas"><a class="btn pri" href="{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn lite" href="{APPT}">{ic('cal')}Request an appointment</a></div></div>'''
def footer():
    sv=''.join(f'<li><a href="services.html#{s[0]}">{e(s[1])}</a></li>' for s in SERV[:6])
    pg=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAVL)
    return f'''<footer><div class="wrap"><div class="fg">
<div><img class="logo" src="assets/logo-h-light-on-dark.svg" width="337" height="100" alt="{NAME}" loading="lazy"><p>Comprehensive dentistry for the entire family in Orange Park, Florida, delivered in a professional, friendly and comfortable manner.</p><p><a href="{GMAPS}" rel="noopener">{stars(5.0)} {RATING} · {NREV} Google reviews</a></p></div>
<div><h4>Pages</h4><ul>{pg}</ul></div>
<div><h4>Popular services</h4><ul>{sv}<li><a href="services.html">All {NS} services →</a></li></ul></div>
<div><h4>Visit</h4><ul><li><a href="{DIR}" rel="noopener">{ST}<br>{CITY}</a></li><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Hours: please call to confirm<br>Now offering 7 AM appointments</li><li><a href="{FB}" rel="noopener">Facebook</a> · <a href="{GMAPS}" rel="noopener">Google</a></li></ul></div>
</div><div class="base"><span>© <span data-year>2026</span> {NAME}, P.A. · Orange Park, FL</span><span>Design preview by <a href="https://github.com/RGWebD">RGWebD</a></span></div></div></footer>
<div class="mbar" aria-label="Quick actions"><a class="btn pri" href="{TEL}">{ic('phone')}Call</a><a class="btn lite" href="{APPT}">{ic('cal')}Request visit</a></div>
<div class="demo" role="note">Design preview by RGWebD <button aria-label="Dismiss preview note">×</button></div>
<script src="assets/script.js" defer></script></body></html>'''
def page(fn,title,desc,body,crumb=None,ld=None,intro=''):
    return head(fn,title,desc,crumb,ld)+'<body>'+intro+navbar(fn)+'<main id="main">'+body+'</main>'+footer()
def phero(kick,h1,lead,art,crumb,extra=''):
    return f'''<section class="phero"><div class="aur" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div><div class="giant" aria-hidden="true">{e(crumb.split()[0])}</div>
<div class="wrap phero-g"><div><div class="crumbs"><a href="index.html">Home</a> / {e(crumb)}</div><div class="kick">{kick}</div><h1>{h1}</h1><p class="lead">{lead}</p>{extra}</div>{art}</div></section>'''
def ctaband(h,lead,word='SMILE'):
    return f'''<section class="ctaband"><div class="aur" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div><div class="giant" aria-hidden="true">{word}</div><div class="wrap" data-r>
<div class="kick">Ready when you are</div><h2>{h}</h2><p class="lead">{lead}</p><a class="bigtel" href="{TEL}">{PHONE}</a>
<div class="ctas"><a class="btn pri xl mag" href="{APPT}">{ic('cal')}Request an appointment</a><a class="btn ghost xl" href="{DIR}" rel="noopener">{ic('pin')}Get directions</a></div></div></section>'''

# ---------------- JSON-LD ----------------
LD_BIZ={'@context':'https://schema.org','@type':'Dentist','@id':BASE+'#practice','name':NAME,'alternateName':['McAlpin Dental','McAlpin Dental Group, P.A.'],'url':BASE,
 'image':[BASE+'assets/img/team-seated.webp',BASE+'assets/img/suite-107-lobby.webp'],'logo':BASE+'assets/icon-512.png','telephone':'+1-904-269-1048','email':EMAIL,'priceRange':'$$',
 'address':{'@type':'PostalAddress','streetAddress':'1563 Kingsley Ave, Suite 107','addressLocality':'Orange Park','addressRegion':'FL','postalCode':'32073','addressCountry':'US'},
 'geo':{'@type':'GeoCoordinates','latitude':30.1660592,'longitude':-81.7296653},'hasMap':GMAPS,
 'areaServed':['Orange Park','Eagle Harbor','Pace Island','Fleming Island','Clay County, FL'],
 'sameAs':[GMAPS,FB,'https://mcalpindental.com/'],'medicalSpecialty':'Dentistry','isAcceptingNewPatients':True,
 'paymentAccepted':'Online payment, Apple Pay, contactless cards',
 'aggregateRating':{'@type':'AggregateRating','ratingValue':RATING,'reviewCount':NREV,'bestRating':'5','worstRating':'1'},
 'review':[{'@type':'Review','author':{'@type':'Person','name':n},'reviewRating':{'@type':'Rating','ratingValue':5,'bestRating':5},'reviewBody':t,'publisher':{'@type':'Organization','name':'Google'}} for n,a,t in GREV],
 'employee':{'@type':'Person','@id':BASE+'dr-ryan-mcalpin.html#dr-ryan','name':'Dr. Ryan McAlpin','jobTitle':'Dentist','alumniOf':[{'@type':'CollegeOrUniversity','name':'University of Florida'},{'@type':'CollegeOrUniversity','name':'University of North Florida'}]},
 'availableService':[{'@type':'MedicalProcedure','name':s[1],'url':BASE+'services.html#'+s[0]} for s in SERV]}

# ================= HOME =================
INTRO=f'''<div class="intro" aria-hidden="true"><svg viewBox="8 10 84 90"><path class="t" d="{TOOTH}"/><path class="g" d="M27 30C29 25 33 23.5 37.5 24"/><path class="s" d="M22 97C38 106 62 106 78 97" transform="translate(0 -6)"/></svg><p>McAlpin Dental Group<small>ORANGE PARK · FLORIDA</small></p><button type="button">Skip</button></div>'''
def arch(link_prefix='services.html'):
    import math
    order=[s for c,_,_ in CATS for s in SERV if s[2]==c]
    n=len(order); out=[]
    for k,s in enumerate(order):
        th=math.radians(168-k*(156/(n-1)))
        x=50+44*math.cos(th); y=90-80*math.sin(th); a=90-math.degrees(th)
        out.append(f'<button class="tooth" type="button" style="--x:{x:.2f}%;--y:{y:.2f}%;--a:{a:.1f}deg" data-c="{s[2]}" data-cat="{e(CATN[s[2]])}" data-n="{e(s[1])}" data-d="{e(s[3])}" data-h="{link_prefix}#{s[0]}" aria-pressed="false" aria-label="{e(s[1])}">{tooth_svg(sw=5)}</button>')
    s0=order[0]
    pts=[(500+440*math.cos(math.radians(t)),(90-80*math.sin(math.radians(t)))*6.2) for t in range(178,1,-2)]
    dpath='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    gum=f'<svg class="gum" viewBox="0 0 1000 620" preserveAspectRatio="none" aria-hidden="true"><path d="{dpath}" fill="none" stroke="rgba(82,146,128,.13)" stroke-width="70" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/><path d="{dpath}" fill="none" stroke="rgba(82,146,128,.4)" stroke-width="1.5" stroke-dasharray="4 8" vector-effect="non-scaling-stroke"/></svg>'
    return f'''<div class="dent" role="group" aria-label="Service selector: {NS} services arranged as a dental arch">
{gum}
{''.join(out)}<div class="say" aria-live="polite"><div class="cat">{e(CATN[s0[2]])}</div><h3>{e(s0[1])}</h3><p>{e(s0[3])}</p><a href="{link_prefix}#{s0[0]}">More →</a></div></div>
<div class="legend"><span><i style="background:var(--mint);box-shadow:inset 0 0 0 2px var(--sage2)"></i>General, restorative &amp; cosmetic</span><span><i style="background:#D4E1F7;box-shadow:inset 0 0 0 2px var(--blue)"></i>Comfort &amp; sedation</span><span>Hover, tap or use arrow keys</span></div>'''
def odo(v,label,small=''):
    return f'<div class="stat" data-r><div class="odo" data-odo="{v}">{v}</div><span class="sr">{v}</span><p>{label}</p>{f"<small>{small}</small>" if small else ""}</div>'
mq_items=''.join(f'<span>{tooth_svg(sw=7)}{e(s[1])}</span>' for s in SERV)
rv_slides=''.join(f'<div class="sl"><blockquote>{e(t)}</blockquote><div class="who">{stars(5,"lt")}<span>{e(n)}</span><small>{a} · Google review</small></div></div>' for n,a,t in GREV)+ \
 f'<div class="sl"><blockquote>{e(OLDREV[1][2])}</blockquote><div class="who">{stars(5,"lt")}<span>{e(OLDREV[1][0])}</span><small>Google review, as published on their website</small></div></div>'
home=f'''
<section class="hero"><div class="aur" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div><div class="giant" aria-hidden="true">smile</div>
<div class="wrap hero-g"><div>
<div class="kick">Family dentistry · Orange Park, FL</div>
<h1><span class="ln"><span>Calm, caring</span></span><span class="ln"><span>dentistry for</span></span><span class="ln"><span><em class="a">the whole family.</em></span></span></h1>
<p class="lead">Dr. Ryan McAlpin and his team provide comprehensive dentistry in a professional, friendly and comfortable manner. McAlpin Dental has cared for Orange Park and the surrounding areas for over 30 years.</p>
<div class="trust"><a class="chip" href="reviews.html">{stars(5.0)} {RATING} · {NREV} Google reviews</a><span class="chip"><span class="dot" aria-hidden="true"></span>Now offering 7 AM appointments</span></div>
<div class="ctas"><a class="btn pri xl mag" href="{TEL}">{ic('phone')}Call {PHONE}</a><a class="btn ghost xl" href="{APPT}">{ic('cal')}Request appointment</a></div>
</div>
<div class="art" data-r="zoom"><div class="arch">{pic('team-seated','Dr. Ryan McAlpin seated in front of his five team members in navy scrubs at McAlpin Dental',eager=True)}</div>
<div class="cap"><b>{RATING}</b>{stars(5.0,'lt')}<br>{NREV} Google reviews</div>
<div class="ring" aria-hidden="true"><svg class="rt" viewBox="0 0 150 150"><defs><path id="rc" d="M75 75m-58 0a58 58 0 1 1 116 0a58 58 0 1 1-116 0"/></defs><text><textPath href="#rc">calm · caring · comfortable · orange park · </textPath></text></svg><img src="assets/emblem-light.svg" width="62" height="62" alt=""></div>
</div></div></section>
<div class="mq" aria-hidden="true"><div class="tr">{mq_items}{mq_items}</div></div>

<section class="sec arch-sec"><div class="wrap" style="text-align:center"><div class="kick" data-r>{NS} services, one familiar office</div><h2 data-r>Everything your smile needs, <em class="a">under one roof.</em></h2><p class="lead" data-r style="margin-inline:auto">Preventive, restorative, cosmetic and comfort care for the whole family. Pick a tooth to explore.</p>
{arch()}</div></section>

<section class="sec"><div class="wrap"><div class="grid2" style="align-items:end;margin-bottom:40px"><div><div class="kick" data-r>Why patients stay for years</div><h2 data-r>A hometown practice that <em class="a">feels like family.</em></h2></div><p class="lead" data-r>“Caring staff” comes up in 44 Google reviews and “comfortable atmosphere” in 22. Here is what sets the practice apart.</p></div>
<div class="grid4">
<article class="card" data-r data-tilt><span class="num">01</span><div class="ic">{ic('home')}</div><h3>Born and raised here</h3><p>Dr. Ryan grew up in Orange Park and started working in his father’s dental practice at 16.</p></article>
<article class="card" data-r data-tilt><span class="num">02</span><div class="ic">{ic('heart')}</div><h3>Gentle with nerves</h3><p>A special focus on helping patients overcome dental fears, with nitrous oxide and oral sedation available.</p></article>
<article class="card" data-r data-tilt><span class="num">03</span><div class="ic">{ic('flag')}</div><h3>Families and veterans</h3><p>Private patients of every age, plus veterans served through the Department of Veterans Affairs (VA).</p></article>
<article class="card" data-r data-tilt><span class="num">04</span><div class="ic">{ic('sun')}</div><h3>7 AM appointments</h3><p>Now offering early appointments. Call {PHONE} to ask what’s open.</p></article>
</div></div></section>

<section class="sec dark" style="padding-top:clamp(64px,8vw,100px);padding-bottom:clamp(64px,8vw,100px)"><div class="grain" aria-hidden="true"></div><div class="wrap"><div class="stats">
{odo(RATING+'★','Google rating','From '+str(NREV)+' reviews')}{odo(str(NREV),'Google reviews','Checked Nov 2026')}{odo('30+','Years caring for Orange Park','As stated by the practice')}{odo(str(NS),'Dental services','Listed on their site')}
</div></div></section>

<section class="sec"><div class="wrap breathe"><div data-r="left"><div class="orb" aria-hidden="true"><span class="o1"></span><span class="o2"></span><span class="o3"></span><div class="lbl">Ready?<small>tap start</small></div></div></div>
<div data-r="right"><div class="kick">Nervous about the dentist?</div><h2>Take a breath. <em class="a">We’ll go at your pace.</em></h2>
<p class="lead">Dr. Ryan is dedicated to a comfortable, welcoming visit, with a special focus on helping patients overcome dental fears and anxiety. Ask about the comfort options on the service list:</p>
<ul class="tick"><li>Nitrous oxide sedation</li><li>Anti-anxiety oral sedation</li><li>A team that takes time to explain every step</li></ul>
<div class="ctas"><button class="btn blue" type="button" data-breathe aria-pressed="false">{ic('wind')}<span>Start a 14-second breath</span></button><a class="btn ghost" href="services.html#comfort">Comfort options</a></div></div></div></section>

<section class="sec" style="background:#EAF2EE"><div class="wrap"><div class="grid2" style="align-items:end;margin-bottom:34px"><div><div class="kick" data-r>Patients say it best</div><h2 data-r><span class="shine">{RATING} stars</span> from {NREV} Google reviews.</h2></div><div data-r><div class="snips">{''.join(f'<span>“{e(s)}”</span>' for s in SNIPS)}</div></div></div>
<div class="rv" data-r><div class="vp"><div class="tk">{rv_slides}</div></div><div class="ctl"><button class="prev" aria-label="Previous review">←</button><button class="next" aria-label="Next review">→</button><div class="dots"></div><a href="reviews.html" style="margin-left:auto;font-weight:750;color:var(--blue)">All reviews →</a></div></div></div></section>

<section class="sec"><div class="wrap"><div class="kick" data-r>Explore</div><h2 data-r>Get to know <em class="a">McAlpin Dental.</em></h2>
<div class="grid4" style="margin-top:34px">
<a class="tz" href="dr-ryan-mcalpin.html" data-r>{pic('dr-ryan-portrait','Portrait of Dr. Ryan McAlpin in gray scrubs')}<div class="in"><span class="src" style="background:rgba(255,255,255,.15);color:#fff">Meet the doctor</span><h3>Dr. Ryan McAlpin</h3><p>UF-trained, Orange Park born and raised.</p><span class="go">Read his story →</span></div></a>
<a class="tz" href="patients.html" data-r>{pic('suite-107-lobby','The waiting area at Suite 107 with an octagonal mirror, a potted palm and the suite door')}<div class="in"><span class="src" style="background:rgba(255,255,255,.15);color:#fff">Patients</span><h3>Forms &amp; payments</h3><p>Print forms ahead and pay online.</p><span class="go">Patient info →</span></div></a>
<a class="tz gfx" href="reviews.html" data-r><div class="big">{RATING}{stars(5.0)}</div><div class="in"><span class="src" style="background:rgba(255,255,255,.15);color:#fff">Reviews</span><h3>{NREV} Google reviews</h3><p>Plus 12 testimonials from their site.</p><span class="go">Read them →</span></div></a>
<a class="tz" href="contact.html" data-r>{pic('kingsley-sign','The Kingsley on the Hill office park sign listing McAlpin Dental')}<div class="in"><span class="src" style="background:rgba(255,255,255,.15);color:#fff">Visit</span><h3>Find Suite 107</h3><p>Kingsley Ave, between Park Ave. and Blanding Blvd.</p><span class="go">Map &amp; directions →</span></div></a>
</div></div></section>
{ctaband('Come see the <em class="a">McAlpin Dental difference.</em>','Call the office or send a request with your preferred days and time. The team will get back to you to confirm availability.')}
'''

# ================= SERVICES =================
cat_secs=''
for k,(cid,cn,cd) in enumerate(CATS):
    cards=''.join(f'<article class="svc" id="{s[0]}" data-r><div class="tt" style="color:{"var(--blue)" if cid=="comfort" else "var(--sage)"}">{tooth_svg(sw=6)}</div><h3>{e(s[1])}</h3><p>{e(s[3])}</p></article>' for s in SERV if s[2]==cid)
    extra=''
    if cid=='comfort':
        extra=f'''<div class="grid2" style="margin-top:40px"><div class="frame wide" data-r="left" style="transform:rotate(-1deg)">{pic('suite-107-lobby','Calm waiting area outside Suite 107 with a potted palm and octagonal mirror','',attrs='style="object-position:50% 45%"')}</div><div data-r="right"><h3>Dental anxiety is common. You don’t have to white-knuckle it.</h3><p class="lead">Dr. Ryan’s passion is compassionate, personalized care, with a special focus on helping patients overcome dental fears and anxiety. Tell the team how you feel when you book, and ask whether nitrous oxide or oral sedation is a fit for your visit.</p><a class="btn blue" href="{TEL}">{ic('phone')}Talk it through: {PHONE}</a></div></div>'''
    bg=' style="background:#EAF2EE"' if k%2 else ''
    cat_secs+=f'<section class="sec svc-cat" id="{cid}"{bg}><div class="wrap"><div class="cat-g"><div class="cat-h" data-r="left"><span class="bn" aria-hidden="true">{k+1:02d}</span><div class="kick">{e(cn)}</div><h2>{e(cn)}</h2><p class="lead">{e(cd)}</p><a class="btn pri" href="{APPT}" style="margin-top:8px">{ic("cal")}Request a visit</a></div><div class="svc-list">{cards}</div></div>{extra}</div></section>'
services=phero('Our services','Comprehensive dentistry for <em class="a">your entire family.</em>','At McAlpin Dental, we take pride in providing comprehensive dentistry for your entire family, with exceptional care in a calm and professional environment using state-of-the-art equipment and technology.',
 f'<div class="frame tall" data-r="zoom">{pic("team-standing","Dr. Ryan McAlpin in a blue polo standing with five team members in front of a framed painting",eager=True,attrs="style=\"object-position:50% 30%\"")}</div>','Services',
 '<nav class="catnav" aria-label="Service categories">'+''.join(f'<a href="#{c}">{n}</a>' for c,n,_ in CATS)+'</nav>')+ \
 f'<section class="sec arch-sec"><div class="wrap" style="text-align:center"><div class="kick" data-r>Interactive overview</div><h2 data-r>{NS} services, <em class="a">tooth by tooth.</em></h2>{arch("")}</div></section>'+cat_secs+ \
 ctaband('Not sure which service you need? <em class="a">Just ask.</em>','Call the office and the team will help you find the right appointment.','CARE')

# ================= DR RYAN =================
dr=phero('Meet the doctor','Dr. Ryan <em class="a">McAlpin</em>','Born and raised in Orange Park, Florida, and dedicated to high-quality dentistry in a comfortable and welcoming environment.',
 f'<div class="frame tall" data-r="zoom">{pic("dr-ryan-smile","Dr. Ryan McAlpin smiling in gray scrubs",eager=True,attrs="style=\"object-position:50% 20%\"")}</div>','Dr. Ryan McAlpin')+f'''
<section class="sec"><div class="wrap grid2" style="align-items:start"><div class="prose" data-r>
<div class="kick">His story</div><h2>Dentistry runs <em class="a">in the family.</em></h2>
<p>Dr. Ryan McAlpin was born and raised in Orange Park, Florida. After graduating from Ridgeview High School in 2000, he attended the University of North Florida, where he earned an Associate of Arts degree. He continued his education at the University of Florida, graduating in 2008 with a bachelor’s degree in Food Science and Human Nutrition and a Doctorate of Dental Medicine.</p>
<p>His passion for dentistry began at age 16, when he started working in his father’s dental practice. That early experience gave him a strong appreciation for compassionate, personalized dental care. Today he is dedicated to high-quality dentistry in a comfortable and welcoming environment, with a special focus on helping patients overcome dental fears and anxiety.</p>
<p class="pull">“Come see the McAlpin Dental difference!”</p>
<p>Committed to continuing education and advancements in dentistry, Dr. Ryan offers a wide range of services, including laser dentistry, Invisalign clear aligners and oral sedation. His goal is to make sure every patient receives exceptional care tailored to their individual needs.</p>
</div><div data-r="right">
<div class="facts">
<div class="fact"><b>Orange Park</b><span>Born and raised</span></div>
<div class="fact"><b>UF · 2008</b><span>Doctorate of Dental Medicine</span></div>
<div class="fact"><b>Age 16</b><span>Started in his father’s practice</span></div>
<div class="fact"><b>Past president</b><span>Clay County Dental Society</span></div>
<div class="fact"><b>VA</b><span>Serving our nation’s veterans</span></div>
<div class="fact"><b>Laser · Invisalign</b><span>Plus oral sedation</span></div>
</div>
<div class="tl" aria-label="Education and career milestones"><span class="bar" aria-hidden="true"></span>
<div class="st" data-n="16"><h3>First job in dentistry</h3><p>Starts working in his father’s dental practice at age 16.</p></div>
<div class="st" data-n="00"><h3>Ridgeview High School</h3><p>Graduates in 2000, then earns an Associate of Arts at the University of North Florida.</p></div>
<div class="st" data-n="08"><h3>University of Florida</h3><p>Graduates in 2008 with a bachelor’s in Food Science and Human Nutrition and a Doctorate of Dental Medicine.</p></div>
<div class="st" data-n="★"><h3>Community leader</h3><p>Past president of the Clay County Dental Society; supports local organizations and foundations benefiting local schools.</p></div>
</div></div></div></section>
<section class="sec dark"><div class="grain" aria-hidden="true"></div><div class="wrap grid2"><div data-r="left"><div class="kick">Outside the office</div><h2>A busy, <em class="a">happy household.</em></h2><p class="lead">Dr. Ryan enjoys spending time with his wife, Jessica, and their two children. In his free time he enjoys golfing, playing soccer and traveling with his family.</p></div>
<div data-r="right"><div class="stats" style="grid-template-columns:1fr 1fr">{odo('2','Children')}{odo('7','Chickens')}{odo('3','Dogs')}{odo('2','Cats')}</div></div></div></section>
<section class="sec"><div class="wrap grid2"><div class="frame wide" data-r="left" style="transform:rotate(-1.2deg)">{pic('team-standing','Dr. Ryan McAlpin with the McAlpin Dental team')}</div>
<div data-r="right"><div class="kick">Private patients &amp; veterans</div><h2>Lasting relationships, <em class="a">built on trust.</em></h2><p class="lead">At McAlpin Dental Group, Dr. Ryan cares for individuals and families throughout the community through the practice’s private patient services, while also serving our nation’s veterans through the Department of Veterans Affairs (VA).</p><p>Whether it’s a longtime patient, a new family or a veteran, Dr. Ryan and his team are committed to personalized, compassionate dental care.</p><div class="ctas"><a class="btn pri" href="{APPT}">{ic('cal')}Schedule with Dr. Ryan</a></div></div></div></section>
'''+ctaband('Ready to meet <em class="a">Dr. Ryan?</em>','New families, longtime patients and veterans are all welcome.','HELLO')
DR_LD=[{'@context':'https://schema.org','@type':'Person','@id':BASE+'dr-ryan-mcalpin.html#dr-ryan','name':'Dr. Ryan McAlpin','jobTitle':'Dentist','worksFor':{'@id':BASE+'#practice'},'image':BASE+'assets/img/dr-ryan-smile.webp','homeLocation':{'@type':'Place','name':'Orange Park, Florida'},
 'alumniOf':[{'@type':'HighSchool','name':'Ridgeview High School'},{'@type':'CollegeOrUniversity','name':'University of North Florida'},{'@type':'CollegeOrUniversity','name':'University of Florida'}],
 'hasCredential':{'@type':'EducationalOccupationalCredential','credentialCategory':'degree','name':'Doctorate of Dental Medicine','recognizedBy':{'@type':'CollegeOrUniversity','name':'University of Florida'}},
 'memberOf':{'@type':'Organization','name':'Clay County Dental Society','description':'Past president'}}]

# ================= PATIENTS =================
patients=phero('Patient information','Everything you need <em class="a">before you arrive.</em>','Help speed up your visit: print your forms at home, pay securely online and book an early appointment that fits your day.',
 f'<div class="frame tall" data-r="zoom">{pic("team-seated","The McAlpin Dental team ready to welcome patients",eager=True,attrs="style=\"object-position:45% 40%\"")}</div>','Patients')+f'''
<section class="sec"><div class="wrap grid2" style="align-items:start"><div data-r="left"><div class="kick">Patient forms</div><h2>Save time. <em class="a">Fill them out at home.</em></h2><p class="lead">Print the forms and fill them out at your leisure. When you come in, hand them to the receptionist when you sign in and there will be no need to fill out more paperwork.</p>
<div style="display:grid;gap:14px;margin-top:26px"><a class="dl" href="{FORM_NEW}" rel="noopener"><span class="pdf">PDF</span><span><b>New patient forms</b><span>Download, print and bring them to your first visit</span></span></a><a class="dl" href="{FORM_UPD}" rel="noopener"><span class="pdf">PDF</span><span><b>Existing patient forms</b><span>Medical update form for returning patients</span></span></a></div></div>
<div data-r="right"><div class="kick">How a visit comes together</div><h2>Four easy steps.</h2>
<div class="tl"><span class="bar" aria-hidden="true"></span>
<div class="st" data-n="1"><h3>Call or request a time</h3><p>Call {PHONE} or send a request with your preferred days and time of day. The team gets back to you to confirm.</p></div>
<div class="st" data-n="2"><h3>Print your forms</h3><p>New patients download the new patient forms; returning patients the medical update.</p></div>
<div class="st" data-n="3"><h3>Visit Suite 107</h3><p>1563 Kingsley Ave in Orange Park, between Park Ave. and Blanding Blvd., minutes from I-295.</p></div>
<div class="st" data-n="4"><h3>Pay your way</h3><p>Pay securely online, or use touchless payment in the office.</p></div>
</div></div></div></section>
<section class="sec" style="background:#EAF2EE"><div class="wrap grid2"><div data-r="left"><div class="cmp"><img src="assets/img/suite-107-lobby.webp" width="1170" height="1514" alt="Photo of the Suite 107 waiting area" loading="lazy"><img class="top" src="assets/img/suite-107-lobby-lines.webp" width="1170" height="1514" alt="Line drawing traced from the same waiting area photo" loading="lazy"><div class="h"><span class="k">⇆</span></div><span class="tg l">Sketch</span><span class="tg r">Photo</span><input type="range" min="0" max="100" value="50" aria-label="Drag to compare the line sketch and the photo of the waiting area"></div></div>
<div data-r="right"><div class="kick">Step inside</div><h2>Our <em class="a">new office</em> on Kingsley Ave.</h2><p class="lead">The practice’s new home is Suite 107 at 1563 Kingsley Ave. One Google reviewer put it simply:</p><p class="pull" style="font-size:clamp(22px,2.4vw,30px)">“It’s also brand new, super clean office space with brand new equipment.”</p><p>Drag the handle to reveal the waiting area. The sketch is traced from the same photo.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="kick" data-r>Good to know</div><h2 data-r>Payments, early hours <em class="a">&amp; safety.</em></h2><div class="grid3" style="margin-top:34px">
<article class="card" data-r data-tilt><div class="ic">{ic('card')}</div><h3>Secure online payments</h3><p>Pay your balance any time on the practice’s secure payment page. Touchless pay, including Apple Pay and contactless cards, is accepted in the office.</p><p style="margin-top:16px"><a class="btn blue" href="{PAY}" rel="noopener">{ic('card')}Make a payment</a></p></article>
<article class="card" data-r data-tilt><div class="ic">{ic('sun')}</div><h3>7 AM appointments</h3><p>Now offering 7 AM appointments. Please call to confirm current office hours and availability.</p><p style="margin-top:16px"><a class="btn pri" href="{TEL}">{ic('phone')}{PHONE}</a></p></article>
<article class="card" data-r data-tilt><div class="ic">{ic('shield')}</div><h3>Infection control</h3><p>Infection control has always been a top priority. The office follows recommendations from the American Dental Association (ADA), the CDC and OSHA, and stays current on new guidance.</p></article>
</div><div class="notice" style="margin-top:28px" data-r><span aria-hidden="true">ℹ️</span><span>Questions about insurance or the cost of a treatment? Call the office at <a href="{TEL}">{PHONE}</a>. The team can answer for your specific plan and visit.</span></div></div></section>
'''+ctaband('New to McAlpin Dental? <em class="a">Welcome.</em>','Book your first visit by phone or send an appointment request online.','WELCOME')

# ================= REVIEWS =================
mas=''.join(f'<figure data-r><blockquote>{e(t)}</blockquote><figcaption><span>{e(n)}<small>{a}</small></span>{stars(5,"lt")}<span class="src">Google</span></figcaption></figure>' for n,a,t in GREV)
mas+=''.join(f'<figure data-r><blockquote>{e(t)}</blockquote><figcaption><span>{e(n)}<small>Posted on their website</small></span><span class="src{" fb" if s=="Facebook" else ""}">{s}</span></figcaption></figure>' for n,s,t in OLDREV)
reviews=f'''<section class="phero"><div class="aur" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div><div class="giant" aria-hidden="true">Reviews</div>
<div class="wrap phero-g"><div><div class="crumbs"><a href="index.html">Home</a> / Reviews</div><div class="kick">What patients say</div><h1>{RATING} stars from <em class="a">{NREV} reviews.</em></h1><p class="lead">That’s the practice’s Google rating as of November 2026. On Facebook, 100% of 11 reviewers recommend McAlpin Dental Group.</p><div class="ctas" style="margin-top:26px"><a class="btn pri" href="{GMAPS}" rel="noopener">{ic('star')}See all on Google</a><a class="btn ghost" href="{FB}" rel="noopener">{ic('fb')}Facebook</a></div></div>
<div class="dial" data-r="zoom" style="justify-self:center"><svg viewBox="0 0 240 240" aria-hidden="true"><defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8FE0C6"/><stop offset="1" stop-color="#2354A4"/></linearGradient></defs><circle class="bg" cx="120" cy="120" r="110"/><circle class="fg" cx="120" cy="120" r="110"/></svg><div class="c"><div><b>{RATING}</b>{stars(5.0)}<br><span style="font-size:14px">{NREV} Google reviews</span></div></div></div></div></section>
<section class="sec"><div class="wrap"><div class="grid2" style="align-items:end;margin-bottom:34px"><div><div class="kick" data-r>What reviewers mention most</div><h2 data-r>Caring, comfortable, <em class="a">like family.</em></h2></div><p class="lead" data-r>Google groups review topics automatically. The most common: caring staff (44 reviews), comfortable atmosphere (22) and the hygienist (9).</p></div>
<div class="home-tiles" data-r><div><b>44</b><span>mention caring staff</span></div><div><b>22</b><span>a comfortable atmosphere</span></div><div><b>9</b><span>the hygienist</span></div><div><b>3</b><span>family-like treatment</span></div></div></div></section>
<section class="sec" style="background:#EAF2EE;padding-top:clamp(56px,7vw,90px)"><div class="wrap"><div class="kick" data-r>In their own words</div><h2 data-r>Every review, <em class="a">word for word.</em></h2><p class="lead" data-r>Recent Google reviews, plus testimonials the practice published on its original website (source shown on each).</p><div class="mas" style="margin-top:34px">{mas}</div></div></section>
'''+ctaband('Join the families who <em class="a">keep coming back.</em>','Call or request an appointment, and see why patients call it the McAlpin Dental difference.','THANKS')

# ================= CONTACT =================
def pills(name,opts,typ='checkbox'):
    return '<div class="pills">'+''.join(f'<label><input type="{typ}" name="{name}" value="{o}"><span>{o}</span></label>' for o in opts)+'</div>'
faq_html=''.join(f'<details data-r><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)
FAQ_LD=[{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}]
contact=phero('Contact &amp; directions','Find us on <em class="a">Kingsley Ave.</em>','Our new office is at 1563 Kingsley Ave, Suite 107, conveniently located between Park Ave. and Blanding Blvd., and only minutes from I-295.',
 f'<div class="frame tall" data-r="zoom">{pic("suite-107-lobby","Waiting area at Suite 107 with the suite door and an octagonal mirror",eager=True)}</div>','Contact',
 f'<div class="ctas" style="margin-top:26px"><a class="btn pri" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn ghost" href="{DIR}" rel="noopener">{ic("pin")}Directions</a></div>')+f'''
<section class="sec"><div class="wrap grid2" style="align-items:start">
<div data-r="left"><div class="kick">Reach the office</div><h2>We look forward to <em class="a">hearing from you.</em></h2>
<div class="info" style="margin-top:26px">
<a href="{TEL}"><span class="ico">{ic('phone')}</span><span><b>Phone</b><span>{PHONE}</span></span></a>
<a href="mailto:{EMAIL}"><span class="ico">{ic('mail')}</span><span><b>Email</b><span>{EMAIL}</span></span></a>
<a href="{DIR}" rel="noopener"><span class="ico">{ic('pin')}</span><span><b>Address</b><span>{ST}<br>{CITY}</span></span></a>
<div class="i"><span class="ico">{ic('clock')}</span><span><b>Hours</b><span>Please call to confirm current hours. Now offering 7 AM appointments.</span></span></div>
</div>
<p class="note">Convenient to the Orange Park community, including Eagle Harbor, Pace Island and Fleming Island.</p></div>
<div data-r="right"><div class="hs">{pic('kingsley-sign','The Kingsley on the Hill sign at 1563 Kingsley Ave with the McAlpin Dental panel; other tenant names blurred')}
<div class="pin" style="--x:36.5%;--y:44%"><button type="button" aria-describedby="p1" aria-label="Kingsley on the Hill"></button><span class="pl" id="p1" role="tooltip">Kingsley on the Hill · 1563 Kingsley Ave</span></div>
<div class="pin" style="--x:37%;--y:62.7%"><button type="button" aria-describedby="p2" aria-label="McAlpin Dental"></button><span class="pl" id="p2" role="tooltip">Look for McAlpin Dental · Suite 107</span></div></div>
<p class="note">Look for the Kingsley on the Hill sign on Kingsley Ave. Photo from the practice’s Google listing; other tenants blurred.</p></div>
</div></section>
<section class="sec" id="appointment" style="background:#EAF2EE;scroll-margin-top:90px"><div class="wrap grid2" style="align-items:start">
<div data-r="left"><div class="kick">Request an appointment</div><h2>Tell us when <em class="a">works for you.</em></h2><p class="lead">Share your preferred days and time of day, and the team will get back to you as soon as possible to confirm availability.</p>
<div class="notice" style="margin-top:20px"><span aria-hidden="true">✉️</span><span>Sending opens your email app with the details filled in, addressed to {EMAIL}. Prefer to talk? Call <a href="{TEL}">{PHONE}</a>.</span></div>
</div>
<form class="form" id="apptForm" data-r="right" novalidate>
<div class="row"><label>Name *<input name="name" required autocomplete="name"></label><label>Phone *<input name="phone" type="tel" required autocomplete="tel"></label></div>
<label>Email *<input name="email" type="email" required autocomplete="email"></label>
<fieldset><legend>Current patient?</legend>{pills('current',['Yes','No'],'radio')}</fieldset>
<fieldset><legend>Preferred days</legend>{pills('days',['Any day','Monday','Tuesday','Wednesday','Thursday','Friday'])}</fieldset>
<fieldset><legend>Preferred time of day</legend>{pills('time',['Any time','Morning','Noon','Afternoon'])}</fieldset>
<label>Whom may we thank for referring you?<input name="ref"></label>
<label>Message / comments<textarea name="msg" rows="4"></textarea></label>
<button class="btn pri xl" type="submit" style="width:100%">{ic('mail')}Send appointment request</button>
<p class="note">This demo form doesn’t store anything. It only opens a pre-filled email.</p></form></div></section>
<section class="sec" style="padding-top:clamp(56px,7vw,90px)"><div class="wrap"><iframe class="map" src="{MAPEMBED}" title="Map: McAlpin Dental Group, 1563 Kingsley Ave Suite 107, Orange Park FL" loading="lazy" referrerpolicy="no-referrer-when-downgrade" data-r></iframe></div></section>
<section class="sec faq" style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="kick" data-r>FAQ</div><h2 data-r>Common <em class="a">questions.</em></h2><div style="margin-top:28px">{faq_html}</div></div></section>
'''


PAGES=[
 ('index.html','McAlpin Dental Group | Family Dentist in Orange Park, FL','Calm, caring family dentistry from Dr. Ryan McAlpin in Orange Park, FL. 5.0 stars from 262 Google reviews. Cleanings, crowns, Invisalign, sedation and more. Call (904) 269-1048.',home,None,None,INTRO),
 ('services.html','Dental Services in Orange Park, FL | McAlpin Dental Group',f'All {NS} services at McAlpin Dental Group: cleanings, gum treatments, sedation, crowns, bridges, root canals, implants, veneers, whitening, Invisalign, laser therapy and TMJ Botox.',services,'Services',None,''),
 ('dr-ryan-mcalpin.html','Meet Dr. Ryan McAlpin | Orange Park Dentist | McAlpin Dental','Dr. Ryan McAlpin was born and raised in Orange Park, earned his Doctorate of Dental Medicine at the University of Florida in 2008 and is a past president of the Clay County Dental Society.',dr,'Dr. Ryan McAlpin',DR_LD,''),
 ('patients.html','Patient Forms, Payments & 7 AM Appointments | McAlpin Dental','Download new patient forms, pay your bill securely online and book a 7 AM appointment at McAlpin Dental Group in Orange Park, FL.',patients,'Patients',None,''),
 ('reviews.html','Reviews | 5.0 Stars from 262 Google Reviews | McAlpin Dental','Read what patients say about Dr. Ryan McAlpin and the McAlpin Dental Group team: 5.0 stars from 262 Google reviews, quoted word for word.',reviews,'Reviews',None,''),
 ('contact.html','Contact & Directions | McAlpin Dental Group, Orange Park FL','McAlpin Dental Group, 1563 Kingsley Ave, Suite 107, Orange Park, FL 32073. Call (904) 269-1048 or request an appointment online. Map, directions and FAQ.',contact,'Contact',FAQ_LD,''),
]
for fn,t,d,b,cr,ld,intro in PAGES:
    (OUT/fn).write_text(page(fn,t,d,b,cr,ld,intro))
# 404
p404=head('404.html','Page not found | McAlpin Dental Group','This page could not be found.')+'<body>'+navbar('')+f'''<main id="main"><section class="phero e404"><div class="aur" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div><div class="giant" aria-hidden="true">404</div><div class="wrap"><div class="kick" style="justify-content:center">Error 404</div><h1>This page <em class="a">wandered off.</em></h1><p class="lead" style="margin:0 auto 30px">The page you were looking for isn’t here. Let’s get you back on track.</p><div class="ctas" style="justify-content:center"><a class="btn pri" href="index.html">Back to home</a><a class="btn ghost" href="{TEL}">{ic('phone')}{PHONE}</a></div></div></section></main>'''+footer()
p404=p404.replace('<head>',f'<head><base href="{REPO}">',1)
(OUT/'404.html').write_text(p404)
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if p[0]=="index.html" else p[0]}</loc><lastmod>2026-11-29</lastmod></url>' for p in PAGES)+'</urlset>\n')
(OUT/'llms.txt').write_text(f'''# {NAME}
> Family dental practice (General · Cosmetic · Implant Dentistry) led by Dr. Ryan McAlpin in Orange Park, Florida. Rated 5.0 from {NREV} Google reviews (November 2026). The practice says it has served Orange Park and surrounding areas for over 30 years.

- Address: 1563 Kingsley Ave, Suite 107, Orange Park, FL 32073 (Kingsley on the Hill office park, between Park Ave. and Blanding Blvd., minutes from I-295)
- Phone: {PHONE}
- Email: {EMAIL}
- Hours: not published; call to confirm. The practice advertises 7 AM appointments.
- Patients: private patients and families; veterans through the Department of Veterans Affairs (VA)
- Payments: secure online payment ({PAY}); touchless pay (Apple Pay, contactless) in office
- Google Maps: {GMAPS}
- Facebook: {FB}

## Dr. Ryan McAlpin
- Born and raised in Orange Park, FL; Ridgeview High School (2000); Associate of Arts, University of North Florida; University of Florida (2008): bachelor's in Food Science and Human Nutrition and Doctorate of Dental Medicine.
- Began working in his father's dental practice at 16. Special focus on helping patients overcome dental fears and anxiety. Offers laser dentistry, Invisalign and oral sedation.
- Past president of the Clay County Dental Society.

## Services ({NS})
{chr(10).join('- '+s[1]+' ('+CATN[s[2]]+')' for s in SERV)}

## Pages
- [Home]({BASE}): overview, interactive service arch, reviews
- [Services]({BASE}services.html): all services by category
- [Dr. Ryan McAlpin]({BASE}dr-ryan-mcalpin.html): biography and education
- [Patients]({BASE}patients.html): forms, payments, 7 AM appointments, infection control
- [Reviews]({BASE}reviews.html): Google reviews and website testimonials, verbatim
- [Contact]({BASE}contact.html): phone, email, map, appointment request, FAQ
''')
(OUT/'.nojekyll').write_text('')
# copy generator into repo
SG=OUT/'sitegen'
if SG.exists(): shutil.rmtree(SG)
shutil.copytree(GEN,SG,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
print('built',len(PAGES)+1,'pages ->',OUT)
