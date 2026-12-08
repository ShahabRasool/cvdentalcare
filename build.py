"""Builds the static Canyon Vista Dental Care redesign (5 pages) from shared partials."""
import sys, pathlib, html

OUT = pathlib.Path(sys.argv[1])
LIVE = "https://cvdentalcare.com/wp-content/uploads/"
PHONE = "480-982-0782"
TEL = "tel:+14809820782"
ADDR1 = "110 South Idaho Road, Suite 260"
ADDR2 = "Apache Junction, AZ 85119"
SCHED = "https://yapiapp.io/v2/sched/ap/?guid=a9463f8f-048d-4dc3-8d5e-e444cf27f739"
MAPS = "https://www.google.com/maps/search/?api=1&query=Canyon+Vista+Dental+Care+110+S+Idaho+Rd+Ste+260+Apache+Junction+AZ+85119"
MAP_EMBED = "https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d13321.352195885827!2d-111.5464078!3d33.41443!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x872bb721ab087fc9%3A0xcda904348884df2d!2sCV%20Dental%20Care%20Canyon%20Vista!5e0!3m2!1sen!2sus!4v1727889899794!5m2!1sen!2sus"
SOCIAL = [
    ("Facebook", "https://www.facebook.com/cvdentalcare1"),
    ("YouTube", "https://www.youtube.com/user/cvdentalcare1"),
    ("X / Twitter", "https://twitter.com/CVDStaff"),
    ("Yelp", "https://www.yelp.com/search?find_desc=Canyon+Vista+Dental+Care&find_loc=Apache+Junction%2C+AZ"),
]
HOURS = [("Monday", "7am – 7pm"), ("Tuesday", "7am – 7pm"), ("Wednesday", "7am – 7pm"),
         ("Thursday", "7am – 4pm"), ("Friday", "7am – 4pm"), ("Saturday", "8am – 1pm"), ("Sunday", "Closed")]


def img(name, alt, cls="", live=None, w=None, h=None, eager=False):
    """Local asset first; falls back to the live URL(s) until download-assets.sh has run."""
    live = live or [LIVE + name]
    size = f' width="{w}" height="{h}"' if w else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    best = f"hd/{pathlib.Path(name).stem}.webp"  # enhanced copy, when there is one
    if (OUT / "assets/img" / best).exists():
        live, src = [f"assets/img/{name}"] + live, best
    else:
        src = name
    return (f'<img src="assets/img/{src}" data-live="{"|".join(live)}" onerror="cvFallback(this)" '
            f'alt="{html.escape(alt)}" class="{cls}"{size} {load} decoding="async">')


# ---------- icons (24px stroke) ----------
I = {
 "tooth": '<path d="M7 3C5 3 3 4.5 3 7.5c0 3 1.5 4.5 2 7 .5 2.6 1 6.5 2.5 6.5S9.5 18 10 16c.4-1.3 1-2 2-2s1.6.7 2 2c.5 2 1 5 2.5 5s2-3.9 2.5-6.5c.5-2.5 2-4 2-7C21 4.5 19 3 17 3c-2 0-3 1-5 1S9 3 7 3Z"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
 "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 "smile": '<circle cx="12" cy="12" r="9"/><path d="M8 14c1 1.5 2.4 2.2 4 2.2s3-.7 4-2.2M9 9.5h.01M15 9.5h.01"/>',
 "align": '<path d="M4 9c2.5-3 13.5-3 16 0M4 15c2.5 3 13.5 3 16 0"/><path d="M7 8.2v7.6M12 7.5v9M17 8.2v7.6"/>',
 "implant": '<path d="M8 3h8l-1 5H9L8 3Z"/><path d="M10 8v2h4V8M9.5 12h5M10 15h4M10.5 18h3M12 10v11"/>',
 "root": '<path d="M7 3C5 3 3 4.5 3 7.5c0 2.5 1.2 4 1.8 6M17 3c2 0 4 1.5 4 4.5 0 2.5-1.2 4-1.8 6M7 3c2 0 3 1 5 1s3-1 5-1"/><path d="M12 8v13M9 11l-1 9M15 11l1 9"/>',
 "gum": '<path d="M3 10c3 2 5 2 9 2s6 0 9-2"/><path d="M6 11.5V17c0 1.5 2 1.5 2 0v-4.5M11 12v6c0 1.5 2 1.5 2 0v-6M16 11.5V17c0 1.5 2 1.5 2 0v-5.5"/>',
 "calm": '<path d="M4 15c0-4.4 3.6-8 8-8s8 3.6 8 8"/><path d="M2 15h20M8 19h8"/><path d="M12 3v2"/>',
 "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/>',
 "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6L12 3Z"/><path d="m9 12 2 2 4-4"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "wallet": '<rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10h18M16 14.5h2"/>',
 "phone": '<path d="M5 4h3.5l1.8 4.4-2.3 1.4a11 11 0 0 0 6.2 6.2l1.4-2.3L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5A16.5 16.5 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4Z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "cal": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M8 3v4M16 3v4M3.5 10h17"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "xray": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M9 8c0 3 1 4 1 8M15 8c0 3-1 4-1 8M9 8c1 .7 2 .7 3 0 1 .7 2 .7 3 0"/>',
 "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.3 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10Z"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "close": '<path d="M6 6l12 12M18 6 6 18"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.8-4.4 4.3 1 6.1L12 17l-5.4 2.8 1-6.1-4.4-4.3 6.1-.8L12 3Z"/>',
}
def ic(n, cls="size-6"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
def stars(cls="size-4"):
    return '<span class="flex gap-0.5 text-sun" aria-label="5 out of 5 stars">' + "".join(
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{I["star"]}</svg>' for _ in range(5)) + "</span>"


# ---------- data ----------
SERVICES = [
 ("emergency", "Emergency Dentistry", "bolt", "Toothache, broken tooth or knocked-out filling? We work to see emergencies the same day.", ["Same-day visits", "Toothache relief", "Broken or cracked teeth"]),
 ("general", "General Dentistry", "tooth", "The everyday care that keeps smiles healthy for life, for every age in your family.", ["Cleanings & exams", "Fillings & crowns", "Dentures", "Nightguards & TMD therapy"]),
 ("cosmetic", "Cosmetic Dentistry", "spark", "Brighter, more even smiles with conservative treatments planned around your goals.", ["Teeth whitening", "Veneers & Lumineers", "Bonding"]),
 ("pediatric", "Pediatric Dentistry", "smile", "Gentle, upbeat visits that help kids feel at home in the dental chair.", ["First visits", "Cleanings & sealants", "Kid-friendly team"]),
 ("orthodontics", "Orthodontics", "align", "Straighter teeth with clear aligners or traditional braces for teens and adults.", ["ClearCorrect™", "Invisalign®", "Metal braces"]),
 ("oral-surgery", "Oral Surgery & Implants", "implant", "Implants, extractions and bone grafting handled in-house by our own doctors.", ["Dental implants", "Implant-supported arches", "Extractions & bone grafts"]),
 ("endodontics", "Endodontics", "root", "Root canal therapy that relieves pain and saves the natural tooth.", ["Root canal therapy", "Infection treatment"]),
 ("periodontics", "Periodontics", "gum", "Treating gum disease early protects your teeth and your overall health.", ["Gum disease treatment", "Scaling & root planing"]),
 ("sedation", "Sedation Dentistry", "calm", "Relaxed, comfortable care for anxious patients and longer procedures.", ["Conscious sedation", "IV sedation"]),
 ("sleep-apnea", "Sleep Apnea Therapy", "moon", "Custom oral appliances that help you breathe — and sleep — better.", ["Oral appliance therapy", "Snoring solutions"]),
]
DOCTORS = [
 ("bigler", "Dr. John A. Bigler", "DDS, FAGD", "Owner & mentor doctor",
  "Dr-Bigler.png", [LIVE + "Dr-Bigler.png", LIVE + "Dr-Bigler-300x227.png"],
  "An Arizona native, Dr. Bigler graduated from Arizona State University and earned his DDS at the University of Colorado. He has been with Canyon Vista since 2004 and is a Fellow of the Academy of General Dentistry.",
  ["ADA, AGD & Arizona Dental Association", "American Academy of Implant Dentistry", "American Orthodontic Society", "American Sleep & Breathing Academy", "Spear Faculty Club member & study-club leader", "Implant mentor dentist"],
  "Outside the office: time outdoors with his wife Michelle, their six children and two grandchildren."),
 ("kerle", "Dr. Arthur Kerle", "DDS", "General dentist",
  "dr-kerle-1.png", [LIVE + "dr-kerle-1.png", LIVE + "dr-kerle-1-300x227.png"],
  "Dr. Kerle turned a childhood dream into a long dental career. Originally from Northern Michigan, he moved to Arizona to be close to his grandkids.",
  ["Known for calm, clear explanations"],
  "Outside the office: sunrise nature photography (including the Salt River horses), biking, hiking, fly fishing, kite flying and the flute."),
 ("porter", "Dr. Collin Porter", "DMD", "Crowns, bridges, aesthetics & implants",
  "dr-porter.jpg", [LIVE + "dr-porter.jpg", LIVE + "dr-porter-300x224.jpg"],
  "Dr. Porter studied at Arizona State University and earned his DMD at Midwestern University. Inspired by his uncle, also a dentist, he focuses on crowns, bridges, aesthetics and implants.",
  ["Midwestern University, DMD", "Arizona State University"],
  "Outside the office: his wife Brooke, sons Ashton and Tate, Nash the golden retriever, Suns games, golf, pickleball and camping."),
 ("phillips", "Dr. Hayden Phillips", "DMD", "General dentist",
  "Dr-Phillips.png", [LIVE + "Dr-Phillips.png", LIVE + "Dr-Phillips-300x227.png"],
  "A Gilbert native, Dr. Phillips studied at BYU and earned his DMD at Midwestern University before returning to the Valley. Patients know him for a gentle, friendly chairside manner.",
  ["Midwestern University, DMD", "Brigham Young University"],
  "Outside the office: his wife Madison and son Brooks, golf, beaches, Diamondbacks games, travel and the gym."),
]
REVIEWS = [
 ("John Lewis", "Two crowns", "My jaw pain is gone!!"),
 ("Mark Kerns", "Implant-supported lower arch", "Dr Bigler and his team couldn't have been better."),
 ("Cherie Sauers", "Visit with Dr. Kerle", "They explained everything in a calm, assuring, professional manner!"),
 ("Susan Knapp", "Patient for nine years", "They explain all my options."),
 ("Cyndi Whitehead", "Lost filling while travelling", "Everyone was so nice and welcoming."),
 ("Lisa Gilbert", "Extraction & implant prep", "They fit you in fast!"),
 ("Mary Satterfield", "New patient", "Best dental visit of my life!"),
 ("Andre Dube", "Regular patient", "Great caring people who look out for your health!"),
 ("Linda Lunstroth", "Toothache visit", "Thank u for getting me in with my toothache."),
 ("Hikeinaz", "Visit with Dr. Porter", "Honest and fun staff!"),
 ("Jeff Webb", "Regular patient", "Can't recommend this dental group enough."),
 ("T S", "Cleaning & checkup", "The office was very quick and courteous."),
]
NAV = [("index.html", "Home"), ("about.html", "Meet us"), ("services.html", "Services"), ("reviews.html", "Reviews"), ("contact.html", "Contact")]


# ---------- shared parts ----------
def head(title, desc, page):
    return f'''<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://cvdentalcare.com/{'' if page == 'index.html' else page.replace('.html', '/')}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#06443f">
<link rel="icon" href="assets/img/cropped-canyon-vista-dental-care-favicon-270x270.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gabarito:wght@500;600;700;800&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<script>
  /* Local image first, then the live cvdentalcare.com copy (until download-assets.sh has been run). */
  function cvFallback(el){{const l=(el.dataset.live||'').split('|').filter(Boolean);const i=+(el.dataset.try||0);if(i<l.length){{el.dataset.try=i+1;el.src=l[i];}}else{{el.onerror=null;el.classList.add('opacity-0');}}}}
</script>
<link rel="stylesheet" href="assets/css/style.css">
{SCHEMA if page == "index.html" else ""}
</head>
<body class="no-js">
<a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[100] focus:rounded-full focus:bg-white focus:px-4 focus:py-2">Skip to content</a>
'''

SCHEMA = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Dentist","name":"Canyon Vista Dental Care","url":"https://cvdentalcare.com/",
"telephone":"+1-480-982-0782","image":"https://cvdentalcare.com/wp-content/uploads/canyon-vista-dental-care-office.jpg",
"address":{"@type":"PostalAddress","streetAddress":"110 South Idaho Road, Suite 260","addressLocality":"Apache Junction","addressRegion":"AZ","postalCode":"85119","addressCountry":"US"},
"geo":{"@type":"GeoCoordinates","latitude":33.41443,"longitude":-111.5464078},
"openingHoursSpecification":[
{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday"],"opens":"07:00","closes":"19:00"},
{"@type":"OpeningHoursSpecification","dayOfWeek":["Thursday","Friday"],"opens":"07:00","closes":"16:00"},
{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"08:00","closes":"13:00"}],
"sameAs":["https://www.facebook.com/cvdentalcare1","https://www.youtube.com/user/cvdentalcare1","https://twitter.com/CVDStaff"],
"employee":[{"@type":"Person","name":"John A. Bigler, DDS, FAGD"},{"@type":"Person","name":"Arthur Kerle, DDS"},{"@type":"Person","name":"Collin Porter, DMD"},{"@type":"Person","name":"Hayden Phillips, DMD"}]}
</script>'''


def logo(light=False):
    t1 = "text-white" if light else "text-sage-900"
    t2 = "text-sage-100" if light else "text-sage-500"
    return f'''<a href="index.html" class="flex items-center gap-3" aria-label="Canyon Vista Dental Care — home">
      <span class="grid size-12 shrink-0 place-items-center overflow-hidden rounded-2xl bg-white ring-1 ring-sage-700/10">{img("cropped-canyon-vista-dental-care-favicon-270x270.png", "", "size-11 object-contain", w=44, h=44, eager=True)}</span>
      <span class="leading-tight"><span class="block font-display text-lg font-bold {t1}">Canyon Vista</span><span class="block text-sm font-medium {t2}">Dental Care</span></span>
    </a>'''


def header(page):
    links = "".join(
        f'<a href="{h}" class="rounded-full px-4 py-2 text-[15px] font-medium transition hover:bg-sage-50 hover:text-sage-700 {"bg-sage-50 text-sage-700" if h == page else "text-ink/80"}"{" aria-current=page" if h == page else ""}>{t}</a>'
        for h, t in NAV)
    mlinks = "".join(
        f'<a href="{h}" class="flex min-h-12 items-center justify-between rounded-2xl px-4 text-lg font-medium {"bg-sage-50 text-sage-700" if h == page else ""}">{t}{ic("arrow", "size-5 text-sage-500")}</a>'
        for h, t in NAV)
    return f'''
<div class="bg-sage-900 text-sm text-sage-100">
  <div class="container-x flex min-h-10 flex-wrap items-center justify-between gap-x-6 gap-y-1 py-2">
    <a href="{MAPS}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 hover:text-white">{ic("pin", "size-4")} {ADDR1}, {ADDR2}</a>
    <div class="flex items-center gap-5">
      <span class="hidden items-center gap-2 sm:inline-flex">{ic("clock", "size-4")} <span data-today>Mon–Wed 7am–7pm · Sat 8am–1pm</span></span>
      <a href="{TEL}" class="inline-flex items-center gap-2 font-semibold text-white">{ic("phone", "size-4")} {PHONE}</a>
    </div>
  </div>
</div>
<header class="sticky top-0 z-50 border-b border-sage-700/10 bg-sand/85 backdrop-blur-lg" data-header>
  <div class="container-x flex h-20 items-center justify-between gap-6">
    {logo()}
    <nav class="hidden items-center gap-1 lg:flex" aria-label="Main">{links}</nav>
    <div class="flex items-center gap-2">
      <a href="{TEL}" class="btn-ghost hidden sm:inline-flex xl:hidden" aria-label="Call {PHONE}">{ic("phone", "size-5")}</a>
      <a href="{TEL}" class="btn-ghost hidden xl:inline-flex">{ic("phone", "size-5")} Call us</a>
      <a href="contact.html#book" class="btn-primary hidden sm:inline-flex">{ic("cal", "size-5")} Book a visit</a>
      <button type="button" class="btn-ghost size-12 px-0 lg:hidden" aria-controls="mnav" aria-expanded="false" aria-label="Open menu" data-menu-btn>{ic("menu")}</button>
    </div>
  </div>
  <div id="mnav" class="hidden border-t border-sage-700/10 bg-sand lg:hidden" data-menu>
    <nav class="container-x grid gap-1 py-4" aria-label="Mobile">{mlinks}
      <div class="mt-3 grid grid-cols-2 gap-3">
        <a href="{TEL}" class="btn-ghost">{ic("phone", "size-5")} Call</a>
        <a href="contact.html#book" class="btn-primary">{ic("cal", "size-5")} Book</a>
      </div>
    </nav>
  </div>
</header>
<main id="main">
'''


def footer():
    hours = "".join(f'<li class="flex justify-between gap-4 border-b border-white/10 py-2"><span>{d}</span><span class="whitespace-nowrap font-medium text-white">{t}</span></li>' for d, t in HOURS)
    svc = "".join(f'<li><a class="hover:text-white" href="services.html#{s[0]}">{s[1]}</a></li>' for s in SERVICES[:7])
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" class="rounded-full border border-white/20 px-4 py-2 text-sm hover:border-white hover:text-white">{n}</a>' for n, u in SOCIAL)
    return f'''</main>
<footer class="relative overflow-hidden bg-sage-900 text-sage-100">
  <div class="container-x relative grid gap-12 py-16 md:grid-cols-2 lg:grid-cols-[1.3fr_1fr_1fr_1.2fr]">
    <div class="space-y-5">
      {logo(light=True)}
      <p class="max-w-sm text-sage-100/80">Locally owned family dentistry, serving Apache Junction and the East Valley for more than 30 years.</p>
      <div class="flex flex-wrap gap-2">{soc}</div>
    </div>
    <div><h2 class="mb-4 text-lg font-semibold text-white">Services</h2><ul class="space-y-2 text-sage-100/80">{svc}<li><a class="font-semibold text-sun hover:text-white" href="services.html">All services →</a></li></ul></div>
    <div><h2 class="mb-4 text-lg font-semibold text-white">Visit us</h2>
      <address class="space-y-3 not-italic text-sage-100/80">
        <a class="block hover:text-white" href="{MAPS}" target="_blank" rel="noopener">{ADDR1}<br>{ADDR2}</a>
        <a class="block text-xl font-semibold text-white" href="{TEL}">{PHONE}</a>
        <a class="inline-flex items-center gap-2 font-semibold text-sun hover:text-white" href="{SCHED}" target="_blank" rel="noopener">Schedule online →</a>
      </address></div>
    <div><h2 class="mb-2 text-lg font-semibold text-white">Office hours</h2><ul class="text-sm">{hours}</ul></div>
  </div>
  <div class="relative border-t border-white/10">
    <div class="container-x flex flex-col gap-3 py-6 text-sm text-sage-100/70 sm:flex-row sm:items-center sm:justify-between">
      <p>© <span data-year>2026</span> Canyon Vista Dental Care. All rights reserved.</p>
      <p class="flex gap-5"><a href="https://cvdentalcare.com/privacy-policy/" class="hover:text-white">Privacy policy</a><a href="https://cvdentalcare.com/terms-and-conditions/" class="hover:text-white">Terms</a></p>
    </div>
  </div>
</footer>
<div class="sticky bottom-0 z-40 grid grid-cols-2 gap-2 border-t border-sage-700/15 bg-white p-3 sm:hidden"><a href="{TEL}" class="btn-ghost">{ic("phone", "size-5")} Call</a><a href="contact.html#book" class="btn-primary">{ic("cal", "size-5")} Book</a></div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''

# the "smile": a colour field whose bottom edge curves down like a grin
SMILE = '''<svg class="pointer-events-none absolute inset-x-0 -bottom-px h-10 w-full sm:h-20" viewBox="0 0 1440 100" preserveAspectRatio="none" aria-hidden="true"><path fill="#fff" d="M0 0Q720 190 1440 0V101H0Z"/></svg>'''


def page_hero(kicker, title, text, crumbs):
    pic, alt = {"Meet us": ("canyon-vista-dental-care-office.jpg", "Canyon Vista Dental Care office"), "Services": ("smiling-couple.jpg", "Smiling couple"),
                "Reviews": ("two-ladies-08.jpg", "Two smiling women"), "Contact": ("smiling-lady-14.jpg", "Smiling woman")}[crumbs]
    return f'''
<section class="relative overflow-hidden bg-sage-900 text-white">
  <div class="container-x relative grid items-center gap-10 pb-20 pt-10 sm:pb-32 lg:grid-cols-[1.25fr_1fr] lg:pt-14">
    <div class="page-copy">
      <nav aria-label="Breadcrumb" class="mb-5 text-sm text-sage-100"><a href="index.html" class="hover:text-white">Home</a> <span class="mx-2">/</span> <span aria-current="page">{crumbs}</span></nav>
      <h1 class="text-5xl font-bold leading-[1.02] sm:text-6xl">{title}</h1>
      <p class="mt-5 max-w-xl text-lg text-sage-100">{text}</p>
      <div class="mt-7 flex flex-wrap gap-3"><a href="contact.html#book" class="btn-primary">{ic("cal", "size-5")} Book appointment</a><a href="{TEL}" class="btn border border-white/40 hover:bg-white/10">{ic("phone", "size-5")} {PHONE}</a></div>
    </div>
    <div class="page-photo hidden aspect-[3/2] overflow-hidden rounded-b-[12rem] rounded-t-3xl lg:block">{img(pic, alt, "size-full object-cover object-[50%_25%]", w=640, h=427, eager=True)}</div>
  </div>
  {SMILE.replace("#fff", "#ecf7f5") if crumbs == "Contact" else SMILE}
</section>'''


def cta_band():
    return f'''
<section class="container-x py-20">
  <div class="reveal relative overflow-hidden rounded-[2rem] bg-coral px-6 py-12 text-white sm:px-12 lg:flex lg:items-center lg:justify-between lg:gap-10">
    <div aria-hidden="true" class="absolute -bottom-24 -right-10 size-72 rounded-full bg-sun/40 blur-2xl"></div>
    <div class="relative max-w-2xl">
      <h2 class="text-3xl font-bold leading-tight sm:text-4xl">Ready for your next visit?</h2>
      <p class="mt-3 text-lg text-white/90">New and returning patients welcome. Early mornings, evenings until 7pm and Saturday hours.</p>
    </div>
    <div class="relative mt-8 flex flex-wrap gap-3 lg:mt-0 lg:shrink-0">
      <a href="contact.html#book" class="btn bg-white text-coral-dark hover:bg-sand">{ic("cal", "size-5")} Book appointment</a>
      <a href="{TEL}" class="btn border border-white/50 text-white hover:bg-white/10">{ic("phone", "size-5")} {PHONE}</a>
    </div>
  </div>
</section>'''


def review_card(r, i):
    name, ctx, quote = r
    initials = "".join(p[0] for p in name.split()[:2]).upper()
    tones = ["bg-sage-100 text-sage-700", "bg-dune text-coral-dark", "bg-sun/25 text-sage-900"]
    return f'''<figure class="lift flex h-full flex-col justify-between gap-6 rounded-3xl bg-white p-7 shadow-sm ring-1 ring-sage-700/10">
        <div>{stars()}<blockquote class="mt-4 font-display text-xl font-semibold leading-snug text-sage-900">“{html.escape(quote)}”</blockquote></div>
        <figcaption class="flex items-center gap-3"><span class="grid size-11 place-items-center rounded-full font-semibold {tones[i % 3]}">{initials}</span>
          <span><span class="block font-semibold">{html.escape(name)}</span><span class="block text-sm text-muted">{ctx} · Google review</span></span></figcaption>
      </figure>'''


# ---------- pages ----------
def check():
    return '<svg class="mt-1 size-5 shrink-0 text-coral" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>'


def spotlight():
    """One large patient quote at a time; main.js drives the buttons."""
    figs = "".join(f'''<figure data-quote class="col-start-1 row-start-1 flex flex-col justify-between gap-8 transition-opacity duration-300 {"" if i == 0 else "invisible opacity-0"}">
          <blockquote class="text-balance font-display text-4xl font-bold leading-[1.08] sm:text-5xl lg:text-6xl">“{html.escape(q)}”</blockquote>
          <figcaption><span class="block text-lg font-semibold">{html.escape(n)}</span><span class="text-sage-100">{c}, Google review</span></figcaption></figure>''' for i, (n, c, q) in enumerate(REVIEWS[6:] + REVIEWS[:6]))
    return f'''<div class="flex flex-col justify-between gap-8 rounded-[2rem] bg-sage-900 p-7 text-white sm:p-10" data-spotlight>
      {stars("size-7")}
      <div class="grid flex-1" aria-live="polite">{figs}</div>
      <div class="flex items-center gap-3"><button type="button" class="btn size-12 border border-white/40 px-0 hover:bg-white/10" data-prev aria-label="Previous review"><span class="rotate-180">{ic("arrow", "size-5")}</span></button>
        <button type="button" class="btn-primary size-12 px-0" data-next aria-label="Next review">{ic("arrow", "size-5")}</button><span class="ml-2 text-sage-100" data-count>1 of {len(REVIEWS)}</span></div>
    </div>'''


def booking():
    """Three-step request: reason, day, details. Set data-endpoint to a form handler URL to make it send."""
    reasons = [("Checkup & cleaning", "cal")] + [(x[1], x[2]) for x in SERVICES]
    tiles = "".join(f'<label class="tile"><input type="radio" name="service" value="{html.escape(t)}" class="sr-only" {"checked" if i == 0 else ""}><span class="text-coral">{ic(k)}</span>{html.escape(t)}</label>' for i, (t, k) in enumerate(reasons))
    parts = "".join(f'<label class="tile justify-center"><input type="radio" name="part" value="{t}" class="sr-only" {"checked" if t == "Any time" else ""}>{t}</label>' for t in ["Any time", "Morning", "Afternoon", "Evening"])
    kinds = "".join(f'<label class="tile"><input type="radio" name="type" value="{v}" class="accent-sage-700" {"checked" if i == 0 else ""}>{v}</label>' for i, v in enumerate(["New patient", "Returning patient"]))
    prog = "".join(f"<li>{t}</li>" for t in ["Reason", "Day & time", "Your details"])
    return f'''
<section id="book" class="scroll-mt-20 bg-sage-50 py-16 sm:py-24">
  <div class="container-x">
    <h2 class="text-4xl font-bold leading-[1.05] text-sage-900 sm:text-6xl">Book your appointment</h2>
    <p class="mt-4 text-lg text-muted">Three quick steps, or call <a class="font-semibold text-coral-dark underline" href="{TEL}">{PHONE}</a> and we’ll do it for you.</p>
    <div id="book-card" class="mt-10 grid scroll-mt-28 overflow-hidden rounded-[2rem] bg-white ring-1 ring-sage-700/15 lg:grid-cols-[minmax(0,1fr)_340px]">
      <form class="flex flex-col p-5 sm:p-9" data-booking data-endpoint="" novalidate>
        <ol class="progress mb-8 grid grid-cols-3 gap-2 text-sm font-semibold sm:text-base" data-progress>{prog}</ol>
        <fieldset data-step><legend class="mb-5 font-display text-2xl font-bold">What can we help with?</legend><div class="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">{tiles}</div></fieldset>
        <fieldset data-step><legend class="mb-5 font-display text-2xl font-bold">Which day suits you?</legend>
          <div class="grid grid-cols-3 gap-3 sm:grid-cols-4 md:grid-cols-6" data-days></div>
          <p class="mb-3 mt-7 font-semibold">Time of day</p><div class="grid grid-cols-2 gap-3 sm:grid-cols-4">{parts}</div></fieldset>
        <fieldset data-step><legend class="mb-5 font-display text-2xl font-bold">How do we reach you?</legend>
          <div class="grid gap-5 sm:grid-cols-2">
            <label class="grid gap-2 font-semibold sm:col-span-2">Full name<input required name="name" autocomplete="name" class="field"></label>
            <label class="grid gap-2 font-semibold">Phone<input required name="phone" type="tel" minlength="7" autocomplete="tel" class="field"></label>
            <label class="grid gap-2 font-semibold">Email (optional)<input name="email" type="email" autocomplete="email" class="field"></label>
            <div class="grid gap-3 sm:col-span-2 sm:grid-cols-2">{kinds}</div>
            <label class="grid gap-2 font-semibold sm:col-span-2">Anything we should know? (optional)<textarea name="message" rows="3" class="field py-3"></textarea></label>
          </div></fieldset>
        <p class="mt-6 hidden rounded-xl bg-sun/25 p-4 text-sage-900" role="status" data-form-msg></p>
        <div class="mt-auto flex items-center justify-between gap-3 pt-8"><button type="button" class="btn-ghost" data-back hidden>Back</button><button type="button" class="btn-primary ml-auto" data-forward hidden>Continue {ic("arrow", "size-5")}</button><button class="btn-primary ml-auto" data-submit>{ic("cal", "size-5")} Request appointment</button></div>
      </form>
      <aside class="flex flex-col gap-7 bg-sage-900 p-7 text-white sm:p-9">
        <div><h3 class="text-2xl font-bold">Your visit</h3><dl class="mt-4 space-y-3 [&_dd]:text-lg [&_dd]:font-semibold [&_dt]:text-sm [&_dt]:text-sage-100"><div><dt>Reason</dt><dd data-sum="service">Checkup &amp; cleaning</dd></div><div><dt>Day</dt><dd data-sum="date">Not chosen yet</dd></div><div><dt>Time</dt><dd data-sum="part">Any time</dd></div></dl></div>
        <div class="border-t border-white/20 pt-6"><h3 class="text-lg font-bold">Good to know</h3><ul class="mt-2 space-y-2 text-sage-100"><li>Bring photo ID and your insurance card.</li><li>No insurance? Our plan starts under $1 a day.</li><li>Nervous? Ask us about sedation.</li></ul></div>
        <div class="mt-auto grid gap-3"><a href="{SCHED}" target="_blank" rel="noopener" class="btn bg-white text-sage-900 hover:bg-sage-50">See live openings</a><a href="{TEL}" class="btn border border-white/40 hover:bg-white/10">{ic("phone", "size-5")} {PHONE}</a></div>
      </aside>
    </div>
  </div>
</section>'''


def home():
    feats = [("mother-daughter-07.png", "Family safety comes first", "Strict sterilization and patient-safety standards in every room, for every visit."),
             ("smiling-lady-19.png", "Same-day emergency care", "In pain? Call us. We do our best to see dental emergencies the same day."),
             ("smiling-man-02.png", "Affordable coverage", "No insurance? Our in-office dental plan starts at less than $1 a day.")]
    feat_html = "".join(f'''<div class="feat flex items-center gap-5">{img(f, "", "size-24 shrink-0 rounded-full ring-4 ring-sun", w=96, h=96)}<div><h2 class="text-xl font-bold text-sage-900">{t}</h2><p class="mt-1 text-muted">{d}</p></div></div>''' for f, t, d in feats)
    photo = [("orthodontics", "smiling-couple.jpg", "Smiling couple outdoors", "Straighten with clear aligners", "ClearCorrect™ and Invisalign® straighten teeth without metal brackets. Prefer traditional braces? We offer those too."),
             ("cosmetic", "two-ladies-08.jpg", "Two women with bright smiles", "Whitening and veneers", "Refresh your smile with professional whitening, or reshape chipped and discolored teeth with veneers or Lumineers."),
             ("pediatric", "three-girls-01.jpg", "Three smiling girls holding flowers", "Happy visits for kids", "Gentle, upbeat visits that help children feel at home in the dental chair.")]
    photos = "".join(f'''<a href="services.html#{k}" class="group flex flex-col"><div class="photo-round aspect-[4/3] overflow-hidden rounded-b-[7rem] rounded-t-3xl bg-sage-100">{img(f, a, "size-full object-cover object-[50%_20%] transition duration-500 group-hover:scale-105", w=800, h=600)}</div>
        <h3 class="mt-6 text-2xl font-bold text-sage-900 group-hover:text-coral-dark">{t}</h3><p class="mt-2 text-muted">{d}</p></a>''' for k, f, a, t, d in photo)
    rest = [x for x in SERVICES if x[0] not in ("orthodontics", "cosmetic", "pediatric")]
    rows = "".join(f'''<a href="services.html#{x[0]}" class="row-link group flex items-center gap-4 border-b border-sage-700/20 py-5"><span class="text-coral">{ic(x[2], "size-8")}</span><span class="flex-1 font-display text-xl font-semibold text-sage-900 group-hover:text-coral-dark">{x[1]}</span>{ic("arrow", "size-5 text-coral transition group-hover:translate-x-1")}</a>''' for x in rest)
    rows += f'<a href="services.html" class="row-link flex items-center gap-4 border-b border-sage-700/20 py-5 font-display text-xl font-semibold text-coral-dark"><span class="flex-1">See all services</span>{ic("arrow", "size-5")}</a>'
    docs = "".join(f'''<a href="about.html#{d[0]}" class="group block"><div class="aspect-[4/5] overflow-hidden rounded-3xl bg-sage-100">{img(d[4], f"{d[1]}, {d[2]}", "size-full object-cover transition duration-500 group-hover:scale-105", live=d[5], w=600, h=750)}</div>
        <h3 class="mt-4 text-xl font-bold text-sage-900 group-hover:text-coral-dark">{d[1]}, {d[2]}</h3><p class="text-muted">{d[3]}</p></a>''' for d in DOCTORS)
    opts = "".join(f"<option>{html.escape(x[1])}</option>" for x in SERVICES)
    cards = "".join(review_card(r, i) for i, r in enumerate(REVIEWS[:4]))
    ticks = "".join(f'<li class="flex gap-3">{check()}{t}</li>' for t in ["Kids and families welcome", "Implants placed in-house", "Sedation for anxious patients", "Digital X-rays, up to 90% less radiation", "Early, late and Saturday hours", "In-office dental plan"])
    return head("Dentist in Apache Junction, AZ | Canyon Vista Dental Care",
                "Family, cosmetic, implant and emergency dentistry in Apache Junction, AZ. 4 dentists, Saturday hours, same-day emergencies and an in-office plan from under $1/day. Call 480-982-0782.",
                "index.html") + header("index.html") + f'''
<!-- HERO -->
<section class="relative overflow-hidden bg-sage-900 text-white">
  <div class="hero-photo h-72 sm:h-96 lg:absolute lg:inset-y-0 lg:right-0 lg:h-auto lg:w-[54%]">
    {img("smiling-lady-14.jpg", "Woman with a bright, healthy smile", "size-full object-cover object-[60%_25%] lg:[clip-path:ellipse(100%_120%_at_100%_35%)]", w=1600, h=1196, eager=True)}
  </div>
  <div class="container-x relative pb-28 pt-9 sm:pb-40 lg:flex lg:min-h-[680px] lg:items-center lg:pb-44 lg:pt-14">
    <div class="hero-copy lg:w-[47%]">
      <h1 class="text-[2.75rem] font-extrabold leading-none sm:text-6xl xl:text-7xl">Trusted &amp; affordable dental care</h1>
      <p class="mt-6 max-w-lg text-lg text-sage-100">Four dentists and one caring team, looking after Apache Junction families for more than 30 years. Early, evening and Saturday visits.</p>
      <div class="mt-8 flex flex-wrap gap-3"><a href="#book" class="btn-primary min-h-14 px-8 text-lg">{ic("cal", "size-5")} Book appointment</a><a href="{TEL}" class="btn min-h-14 border border-white/40 text-lg hover:bg-white/10">{ic("phone", "size-5")} {PHONE}</a></div>
      <a href="reviews.html" class="mt-8 inline-block">{stars("size-5")}<span class="mt-2 block text-lg font-semibold">“Best dental visit of my life!”</span><span class="text-sage-100">Mary Satterfield, Google review</span></a>
    </div>
  </div>
  {SMILE}
</section>

<!-- QUICK BOOKING -->
<div class="container-x relative z-10 -mt-20 sm:-mt-28">
  <form action="contact.html#book" method="get" class="hero-form grid items-end gap-4 rounded-3xl bg-white p-5 shadow-xl shadow-sage-900/15 ring-1 ring-sage-700/10 sm:grid-cols-2 sm:p-6 lg:grid-cols-[1.3fr_1fr_1fr_auto]">
    <label class="grid gap-2 font-semibold text-sage-900">I need help with<select name="service" class="field"><option>Checkup &amp; cleaning</option>{opts}</select></label>
    <label class="grid gap-2 font-semibold text-sage-900">Best time of day<select name="part" class="field"><option>Any time</option><option>Morning</option><option>Afternoon</option><option>Evening</option></select></label>
    <label class="grid gap-2 font-semibold text-sage-900">I am a<select name="type" class="field"><option>New patient</option><option>Returning patient</option></select></label>
    <button class="btn-primary min-h-13">Choose a day {ic("arrow", "size-5")}</button>
  </form>
</div>

<!-- WHY US -->
<section class="container-x grid gap-10 py-16 sm:py-20 lg:grid-cols-3">{feat_html}</section>

<!-- SERVICES -->
<section class="container-x pb-16 sm:pb-24">
  <h2 class="max-w-3xl text-4xl font-bold leading-[1.05] text-sage-900 sm:text-6xl">From cleanings to implants, all under one roof</h2>
  <div class="mt-10 grid gap-10 md:grid-cols-3 md:gap-7">{photos}</div>
  <div class="mt-12 grid border-t border-sage-700/20 sm:grid-cols-2 sm:gap-x-12">{rows}</div>
</section>

<!-- REVIEWS -->
<section class="bg-sage-50 py-16 sm:py-24" id="reviews">
  <div class="container-x">
    <div class="flex flex-wrap items-end justify-between gap-6"><h2 class="max-w-3xl text-4xl font-bold leading-[1.05] text-sage-900 sm:text-6xl">Why families keep coming back</h2>
      <a href="{MAPS}" target="_blank" rel="noopener" class="rounded-2xl bg-white p-4 ring-1 ring-sage-700/10">{img("leave-google-review-logo.png", "Leave us a review on Google", "h-auto w-40", w=725, h=294)}</a></div>
    <div class="mt-10 grid gap-5 lg:grid-cols-[1.1fr_1fr]">{spotlight()}<div class="grid gap-5 sm:grid-cols-2">{cards}</div></div>
    <a href="reviews.html" class="btn-ghost mt-8">Read all reviews {ic("arrow", "size-5")}</a>
  </div>
</section>

<!-- WELCOME -->
<section class="container-x grid items-center gap-12 py-16 sm:py-24 lg:grid-cols-2">
  <div class="aspect-[5/4] overflow-hidden rounded-b-[10rem] rounded-t-3xl bg-sage-100">{img("canyon-vista-dental-care-office.jpg", "Canyon Vista Dental Care office on South Idaho Road, Apache Junction", "size-full object-cover", w=1600, h=1070)}</div>
  <div>
    <h2 class="text-4xl font-bold leading-[1.05] text-sage-900 sm:text-5xl">Truly personal dental care for your whole family</h2>
    <p class="mt-5 text-lg text-muted">We’re a locally owned practice and a trusted part of the Apache Junction community, not just another dental office. Our dentists, licensed assistants and hygienists take time to listen, explain your options and plan care around your family’s needs and budget.</p>
    <ul class="mt-6 grid gap-3 sm:grid-cols-2">{ticks}</ul>
    <a href="about.html" class="btn-ghost mt-8">Meet our dentists {ic("arrow", "size-5")}</a>
  </div>
</section>

<!-- OFFER -->
<section class="bg-sun text-sage-900">
  <div class="container-x grid items-center gap-8 py-12 md:grid-cols-[auto_1fr_auto] md:gap-12">
    <p class="font-display text-8xl font-extrabold leading-none tabular-nums sm:text-9xl md:min-w-[2.2em]" data-countdown>$0</p>
    <div><h2 class="text-3xl font-bold sm:text-4xl">A whiter, healthier cleaning</h2><p class="mt-2 max-w-xl text-lg">For insured patients. Call for details and to check your coverage. No insurance? Our in-office plan starts at under $1 a day.</p></div>
    <a href="{TEL}" class="btn min-h-14 bg-sage-900 text-white hover:bg-sage-700">{ic("phone", "size-5")} Call {PHONE}</a>
  </div>
</section>

<!-- DOCTORS -->
<section class="container-x py-16 sm:py-24">
  <div class="flex flex-wrap items-end justify-between gap-6"><h2 class="text-4xl font-bold leading-[1.05] text-sage-900 sm:text-6xl">Meet your dentists</h2><a href="about.html" class="btn-ghost">Full bios {ic("arrow", "size-5")}</a></div>
  <div class="mt-10 grid grid-cols-2 gap-x-4 gap-y-8 sm:gap-x-7 lg:grid-cols-4">{docs}</div>
</section>

{booking()}

<!-- GUMS -->
<section class="container-x py-16 sm:py-20 lg:flex lg:items-center lg:justify-between lg:gap-16">
  <div class="max-w-3xl"><h2 class="text-4xl font-bold leading-[1.05] text-sage-900 sm:text-5xl">Your gums say a lot about your overall health</h2><p class="mt-5 text-lg text-muted">Research has linked gum disease to other health problems. Regular cleanings and early periodontal care protect your smile and the rest of you. When were you last in for a cleaning?</p></div>
  <a href="contact.html?service=Periodontics#book" class="btn-primary mt-8 shrink-0 lg:mt-0">Book a gum check {ic("arrow", "size-5")}</a>
</section>

{visit_block()}
''' + footer()


def visit_block():
    hours = "".join(f'<li class="flex justify-between gap-4 border-b border-sage-700/10 py-2.5" data-day="{i}"><span>{d}</span><span class="whitespace-nowrap font-semibold">{t}</span></li>' for i, (d, t) in enumerate(HOURS))
    return f'''
<section class="bg-sage-900 py-24 text-white" id="visit">
  <div class="container-x grid gap-10 lg:grid-cols-[1fr_1.15fr]">
    <div class="reveal">
      <p class="eyebrow !text-sun">Address, phone &amp; hours</p>
      <h2 class="mt-3 text-4xl font-bold leading-[1.08] sm:text-5xl">Visit us on South Idaho Road.</h2>
      <div class="mt-8 grid gap-4 sm:grid-cols-2">
        <a href="{MAPS}" target="_blank" rel="noopener" class="rounded-3xl bg-white/5 p-6 ring-1 ring-white/10 hover:bg-white/10"><span class="text-sun">{ic("pin")}</span><p class="mt-3 font-semibold">{ADDR1}</p><p class="text-sage-100">{ADDR2}</p><p class="mt-3 text-sm font-semibold text-sun">Get directions →</p></a>
        <a href="{TEL}" class="rounded-3xl bg-white/5 p-6 ring-1 ring-white/10 hover:bg-white/10"><span class="text-sun">{ic("phone")}</span><p class="mt-3 font-display text-2xl font-bold">{PHONE}</p><p class="text-sage-100">Talk to our front desk</p><p class="mt-3 text-sm font-semibold text-sun">Call now →</p></a>
      </div>
      <div class="mt-4 rounded-3xl bg-white p-6 text-ink"><h3 class="flex items-center gap-2 text-lg font-semibold">{ic("clock", "size-5 text-sage-500")} Office hours</h3><ul class="mt-2 text-[15px]">{hours}</ul></div>
    </div>
    <div class="reveal min-h-[420px] overflow-hidden rounded-[2rem] ring-1 ring-white/10">
      <iframe title="Map to Canyon Vista Dental Care" src="{MAP_EMBED}" class="size-full min-h-[420px] grayscale-[.2]" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>'''


def about():
    blocks = ""
    for n, (key, name, cred, role, f, live, bio, creds, life) in enumerate(DOCTORS):
        flip = "lg:order-2" if n % 2 else ""
        lis = "".join(f'<li class="rounded-full bg-sage-50 px-3 py-1.5 text-sm text-sage-700">{c}</li>' for c in creds)
        blocks += f'''
  <article id="{key}" class="grid scroll-mt-28 items-center gap-10 py-14 lg:grid-cols-[0.9fr_1.1fr] {"border-t border-sage-700/10" if n else ""}">
    <div class="reveal {flip}"><div class="aspect-[4/3] overflow-hidden rounded-[2rem] bg-dune">{img(f, f"{name}, {cred}", "size-full object-cover object-top", live=live, w=600, h=454)}</div></div>
    <div class="reveal">
      <p class="eyebrow">{role}</p>
      <h2 class="mt-2 text-4xl font-bold text-sage-900">{name}, <span class="text-sage-500">{cred}</span></h2>
      <p class="mt-4 text-lg text-muted">{bio}</p>
      <ul class="mt-5 flex flex-wrap gap-2">{lis}</ul>
      <p class="mt-5 flex gap-3 rounded-2xl bg-dune/70 p-4 text-[15px]"><span class="text-coral">{ic("heart", "size-5")}</span>{life}</p>
    </div>
  </article>'''
    return head("Meet Our Dentists | Canyon Vista Dental Care, Apache Junction",
                "Meet Dr. John A. Bigler, Dr. Arthur Kerle, Dr. Collin Porter and Dr. Hayden Phillips — the dentists and team at Canyon Vista Dental Care in Apache Junction, AZ.",
                "about.html") + header("about.html") + page_hero(
        "Meet us", "Four dentists. One caring, local team.",
        "Our doctors, licensed dental assistants and hygienists share one goal: respectful, honest care that treats every patient like family.", "Meet us") + f'''
<section class="container-x pt-6">{blocks}</section>
<section class="bg-white py-20">
  <div class="container-x grid items-center gap-10 lg:grid-cols-2">
    <div class="reveal"><p class="eyebrow">Our team</p><h2 class="mt-3 text-4xl font-bold leading-[1.08] text-sage-900">Licensed assistants &amp; hygienists who make you feel at home.</h2>
      <p class="mt-5 text-lg text-muted">From the front desk to the hygiene chair, our team is known for clear explanations, a calm manner and fitting patients in quickly when something hurts.</p></div>
    <div class="reveal aspect-[4/3] overflow-hidden rounded-[2rem] bg-dune">{img("canyon-vista-dental-care-office.jpg", "Canyon Vista Dental Care office", "size-full object-cover", w=640, h=480)}</div>
  </div>
</section>
{cta_band()}''' + footer()


def services():
    blocks = ""
    pics = {"orthodontics": "smiling-couple.jpg", "cosmetic": "smiling-lady-14.jpg", "pediatric": "three-girls-01.jpg", "general": "Dr-Phillips.png", "oral-surgery": "Dr-Bigler.png", "periodontics": "two-ladies-08.jpg"}
    for key, name, icon, desc, items in SERVICES:
        lis = "".join(f'<li class="flex items-center gap-3 rounded-2xl bg-sand px-4 py-3"><span class="size-2 rounded-full bg-coral"></span>{t}</li>' for t in items)
        pic = f'<div class="aspect-[4/3] overflow-hidden rounded-3xl bg-dune lg:aspect-auto lg:h-full">{img(pics[key], "", "size-full object-cover object-top", w=480, h=360)}</div>' if key in pics else \
              f'<div class="hidden place-items-center rounded-3xl bg-sage-700 text-sun lg:grid">{ic(icon, "size-24")}</div>'
        blocks += f'''
    <article id="{key}" class="reveal lift grid scroll-mt-28 gap-8 rounded-[2rem] bg-white p-6 ring-1 ring-sage-700/10 sm:p-8 lg:grid-cols-[1.25fr_1fr]">
      <div>
        <span class="grid size-14 place-items-center rounded-2xl bg-sage-50 text-sage-700">{ic(icon, "size-7")}</span>
        <h2 class="mt-5 text-3xl font-bold text-sage-900">{name}</h2>
        <p class="mt-3 text-lg text-muted">{desc}</p>
        <ul class="mt-6 grid gap-2 sm:grid-cols-2">{lis}</ul>
        <div class="mt-7 flex flex-wrap gap-3"><a href="contact.html?service={name.replace("&", "%26").replace(" ", "+")}#book" class="btn-primary">Book a consultation</a><a href="{TEL}" class="btn-ghost">{ic("phone", "size-5")} {PHONE}</a></div>
      </div>
      {pic}
    </article>'''
    chips = "".join(f'<a href="#{s[0]}" class="shrink-0 rounded-full bg-white px-4 py-2 text-sm font-medium ring-1 ring-sage-700/10 hover:ring-sage-500">{s[1]}</a>' for s in SERVICES)
    return head("Dental Services in Apache Junction, AZ | Canyon Vista Dental Care",
                "Emergency, general, cosmetic, pediatric, orthodontic, implant, root canal, gum, sedation and sleep apnea dentistry in Apache Junction, AZ.",
                "services.html") + header("services.html") + page_hero(
        "Dental services", "Complete care for every smile, under one roof.",
        "From preventive cleanings to dental implants and dentures — our dentists handle most treatments in-house, so you don’t have to be sent elsewhere.", "Services") + f'''
<nav class="sticky top-20 z-30 border-b border-sage-700/10 bg-sand/90 backdrop-blur" aria-label="Services"><div class="container-x flex gap-2 overflow-x-auto py-3 [scrollbar-width:none]">{chips}</div></nav>
<section class="container-x grid gap-6 py-14">{blocks}</section>
{cta_band()}''' + footer()


def reviews():
    cards = "".join(f'<div class="reveal">{review_card(r, i)}</div>' for i, r in enumerate(REVIEWS))
    return head("Patient Reviews | Canyon Vista Dental Care, Apache Junction",
                "Read what patients say about Canyon Vista Dental Care in Apache Junction, AZ — real Google reviews about our dentists and team.",
                "reviews.html") + header("reviews.html") + page_hero(
        "Patient testimonials", "Kind words from our patients.",
        "Real Google reviews from people we’ve had the privilege of caring for. Thank you for trusting us with your smiles.", "Reviews") + f'''
<section class="container-x pt-10">{spotlight()}</section>
<section class="container-x py-12"><div class="columns-1 gap-5 space-y-5 md:columns-2 lg:columns-3 [&>div]:break-inside-avoid">{cards}</div></section>
<section class="container-x pb-6">
  <div class="reveal flex flex-col items-start justify-between gap-6 rounded-[2rem] bg-white p-8 ring-1 ring-sage-700/10 sm:flex-row sm:items-center">
    <div><h2 class="text-2xl font-bold text-sage-900">Had a great visit?</h2><p class="mt-1 text-muted">Your review helps neighbours find a dentist they can trust.</p></div>
    <a href="{MAPS}" target="_blank" rel="noopener" class="btn-primary">{ic("star", "size-5")} Review us on Google</a>
  </div>
</section>
{cta_band()}''' + footer()


def contact():
    return head("Contact & Book an Appointment | Canyon Vista Dental Care",
                "Book an appointment at Canyon Vista Dental Care, 110 South Idaho Road, Suite 260, Apache Junction, AZ 85119. Call 480-982-0782. Open Mon–Sat.",
                "contact.html") + header("contact.html") + page_hero(
        "Contact us", "We’d love to see you.",
        "Call us, schedule online, or send a request and our front desk will reach out to confirm a time that suits you.", "Contact") + f'''
{booking()}
{visit_block()}''' + footer()


PAGES = {"index.html": home, "about.html": about, "services.html": services, "reviews.html": reviews, "contact.html": contact}
for name, fn in PAGES.items():
    (OUT / name).write_text(fn(), encoding="utf-8")

# asset manifest for the downloader
ASSETS = ["cropped-canyon-vista-dental-care-favicon-270x270.png", "mother-daughter-07.png", "smiling-lady-19.png", "smiling-man-02.png",
          "two-ladies-08.jpg", "smiling-couple.jpg", "three-girls-01.jpg", "smiling-lady-14.jpg", "canyon-vista-dental-care-office.jpg",
          "leave-google-review-logo.png"]
lines = [f"{a}|{LIVE}{a}" for a in ASSETS] + [f"{d[4]}|{'|'.join(d[5])}" for d in DOCTORS]
(OUT / "assets" / "img" / "assets.txt").write_text("\n".join(lines) + "\n")
print("built", list(PAGES))
