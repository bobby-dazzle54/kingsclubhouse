#!/usr/bin/env python3
"""King's Clubhouse · event landing pages (SEO pages)

Builds one static page per event type at the repo root (served by GitHub Pages at /<slug>).
The homepage (index.html) is NOT touched by this script; it only borrows the logo symbol from it.

Add or edit a page: change the PAGES list below, then run from the repo root:

    python3 _build/pages.py

Every fact on these pages comes from the homepage copy (spaces, FAQ, events deck). Don't add
prices, capacities or claims here that aren't on the homepage.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://kingsclubhouse.co.uk"
V = "20261218"
MAPS_DIR = "https://www.google.com/maps/dir/?api=1&destination=KCS+Old+Boys+RFC%2C+Arthur+Road%2C+Motspur+Park%2C+New+Malden+KT3+6LX"
MAPS_EMBED = "https://www.google.com/maps?q=KCS+Old+Boys+RFC%2C+Arthur+Road%2C+Motspur+Park%2C+New+Malden+KT3+6LX&output=embed"

PHOTO_ALT = {
    "clubroom": "The clubhouse function room with round tables, sofas and the honours board",
    "bar": "The clubhouse bar with round tables",
    "pitches": "Pitches stretching out from the balcony at sunrise",
    "marqueeparty": "Guests dancing to a live band in a marquee",
    "marqueedinner": "Guests at round tables at a summer dinner in a marquee",
    "funday": "Inflatables on the grass for a family fun day",
    "fundaycard": "Inflatable on the grass for a family day",
    "hero1": "The clubhouse in full swing on a summer evening",
    "hero3": "Sunrise over the pitches from the clubhouse",
    "seating": "Seating inside the clubhouse",
    "interior": "Inside the clubhouse",
}

# The venue, described once and reused in every page's structured data (and on the homepage).
VENUE = {
    "@type": ["EventVenue", "LocalBusiness"],
    "@id": SITE + "/#venue",
    "name": "King's Clubhouse",
    "url": SITE + "/",
    "image": [SITE + "/photos/og.jpg"],
    "email": "info@kingsclubhouse.co.uk",
    "description": "Party and function room hire in Motspur Park, New Malden: a licensed bar and clubhouse, balcony, outdoor kitchen and braai, and open grounds at KCS Old Boys RFC.",
    "priceRange": "From £250",
    "maximumAttendeeCapacity": 200,
    "address": {"@type": "PostalAddress", "streetAddress": "Arthur Road, Motspur Park", "addressLocality": "New Malden", "addressRegion": "Greater London", "postalCode": "KT3 6LX", "addressCountry": "GB"},
    "hasMap": MAPS_DIR,
    "areaServed": ["New Malden", "Motspur Park", "Worcester Park", "Raynes Park", "Wimbledon", "Kingston upon Thames", "Morden", "Surbiton"],
    "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                       ["Licensed bar", "Balcony overlooking the grounds", "Outdoor kitchen and braai", "On-site parking for around 100 cars", "Bring your own caterer", "Dogs welcome on a lead"]],
}

# Answers reused across pages: wording taken from the homepage FAQ.
A_COST = "Hire starts from £250. Your quote depends on the space, the day and what you're planning. A bar minimum spend can replace the hire fee. Ask us for a quote."
A_FOOD = "Yes. Bring your own caterer or cook in our outdoor kitchen. If you bring an external caterer, you're responsible for them, including their food hygiene rating and insurance."
A_DRINKS = "The bar is run by the club, so drinks are bought at the bar. Ask us about minimum-spend packages and pre-ordered drinks for toasts."
A_ACCESS = "Partly. The grounds, outdoor kitchen, marquee area and an accessible toilet are step-free. The bar and balcony are upstairs and there is no lift. Tell us your guests' needs and we'll plan the event around them."
A_PARK = "Yes, on site for around 100 cars. Motspur Park station is a 5-minute walk."
A_FINISH = "All events finish by 11pm."
A_MUSIC = "Yes. We've hosted bands on an outdoor stage and DJs on the balcony."
A_DECOR = "Yes. Tell us your plans and we'll let you know what works in the space."
A_BOUNCY = "Yes. We work with a bouncy castle company we know and trust, and we can put you in touch. If you bring your own entertainers, you're responsible for them and their insurance."
A_KIDS = "Yes, we're a family venue. Children must be supervised by an adult from your party throughout."
A_CAPACITY = "The clubhouse holds 200 standing or 100 seated, and the balcony takes 100. From May to August we can host a marquee on the grounds for up to 150 seated guests."

PAGES = [
    {
        "slug": "wakes-celebrations-of-life",
        "nav": "Wakes & celebrations of life",
        "event": "other",
        "title": "Wake Venue Hire, New Malden | King's Clubhouse",
        "desc": "Hire the clubhouse and bar in Motspur Park, New Malden for a wake, funeral reception or celebration of life. Bring your own caterer. Parking for 100 cars.",
        "eyebrow": "Wake venue hire · Motspur Park, New Malden",
        "h1": "Wakes &amp; <em>celebrations of life.</em>",
        "lead": "A clubhouse with a staffed bar, a balcony over the grounds and parking on site, for wakes, funeral receptions and celebrations of life.",
        "hero": "clubroom",
        "h2": "Somewhere to gather after the service.",
        "intro": [
            "Hire the clubhouse and bar for a wake, funeral reception or celebration of life. Set the room up the way the family wants it: big round tables for a sit-down meal, or six-foot trestles for a buffet.",
            "Tell us the date and rough numbers and we'll come back to you with availability and a quote.",
        ],
        "cards": [
            ("clubroom", "Room for everyone.", "The clubhouse holds 200 standing or 100 seated, with a balcony for 100 looking out over the grounds."),
            ("seating", "Your own food.", "Bring your own caterer or a family buffet. We have big round tables and six-foot trestles."),
            ("bar", "A staffed bar.", "Our licensed bar is fully staffed, and club staff are on site throughout."),
        ],
        "trust": ["Bring your own caterer", "Parking for around 100 cars", "5-minute walk from Motspur Park station", "Club staff on site throughout"],
        "facts": [
            ("Capacity", "200 standing or 100 seated in the clubhouse; the balcony takes 100."),
            ("Food", "Bring your own caterer or a buffet. Round tables and six-foot trestles are here to use."),
            ("Drinks", "Licensed, fully staffed bar. A bar minimum spend can replace the hire fee."),
            ("Getting here", "Parking on site for around 100 cars. Motspur Park station is a 5-minute walk."),
            ("Access", "The bar and balcony are upstairs and there is no lift. The grounds and an accessible toilet are step-free. Tell us your guests' needs."),
            ("Nearby", "North East Surrey Crematorium in Morden, Kingston Crematorium and Putney Vale Crematorium are each a short drive away."),
        ],
        "faq": [
            ("Can we hold a wake or funeral reception at King's Clubhouse?", "Yes. You can hire the clubhouse and bar for a wake, funeral reception or celebration of life. Tell us the date and rough numbers and we'll come back to you with availability and a quote."),
            ("How much does it cost to hire a venue for a wake?", A_COST),
            ("Can we bring our own food?", A_FOOD),
            ("Can we bring our own drinks?", A_DRINKS),
            ("Is the venue accessible?", A_ACCESS),
            ("Is there parking?", A_PARK),
            ("Can we decorate the room?", A_DECOR),
        ],
    },
    {
        "slug": "birthday-parties",
        "nav": "Birthday parties",
        "event": "birthday",
        "title": "Birthday Party Venue Hire, New Malden | King's Clubhouse",
        "desc": "Birthday party venue hire in Motspur Park, New Malden: a bar for 200, a balcony and room for a marquee. Bring your own caterer, band or DJ. From £250.",
        "eyebrow": "Birthday party venue hire · Motspur Park, New Malden",
        "h1": "Big birthdays, <em>done properly.</em>",
        "lead": "A bar for 200, a balcony over the grounds and room for a marquee and a stage. We've celebrated 30ths, 40ths, 50ths, 60ths and a 70th with a brass band.",
        "hero": "marqueeparty",
        "h2": "Use the clubhouse and bar, or go big.",
        "intro": [
            "Hire the clubhouse and bar for a 30th, 40th, 50th, 60th or 70th birthday party, or take the grounds as well and add a marquee and a stage from May to August.",
            "Bring your own caterer or fire up our braai pits, book a band or a DJ, and shape the night your way. All events finish by 11pm.",
        ],
        "cards": [
            ("clubroom", "The clubhouse and bar.", "200 standing or 100 seated, with a licensed bar and a balcony for 100 opening off it."),
            ("marqueedinner", "A marquee on the grounds.", "Up to 150 seated guests from May to August, with stages and bands outside."),
            ("bar", "Your caterer, your music.", "Bring your own caterer and entertainment. We've hosted bands on an outdoor stage and DJs on the balcony."),
        ],
        "trust": ["Bring your own caterer", "Bands and DJs welcome", "Parking for around 100 cars", "Events finish by 11pm"],
        "facts": [
            ("Capacity", "200 standing or 100 seated in the clubhouse; 150 seated in a marquee, May to August."),
            ("Price", "Hire starts from £250. A bar minimum spend can replace the hire fee."),
            ("Food", "Bring your own caterer, or cook in our outdoor kitchen: a gas grill and two braai pits."),
            ("Music", "Bands on an outdoor stage, DJs on the balcony. Events finish by 11pm."),
            ("Getting here", "Parking for around 100 cars. Motspur Park station is a 5-minute walk."),
            ("Access", "The bar and balcony are upstairs and there is no lift. The grounds are step-free."),
        ],
        "faq": [
            ("How much does it cost to hire a venue for a birthday party?", A_COST),
            ("How many guests can you take?", A_CAPACITY),
            ("Can we bring our own food?", A_FOOD),
            ("Can we bring our own drinks?", A_DRINKS),
            ("Can we have a band or a DJ?", A_MUSIC),
            ("What time do parties finish?", A_FINISH),
            ("Can we decorate?", A_DECOR),
            ("Is there parking?", A_PARK),
        ],
    },
    {
        "slug": "kids-parties",
        "nav": "Kids' parties",
        "event": "kids",
        "title": "Kids' Party Venue Hire, New Malden | King's Clubhouse",
        "desc": "Kids' party venue in Motspur Park, New Malden: space to run, a clubhouse for cake and a bar for the grown-ups. Bouncy castles welcome. From £250.",
        "eyebrow": "Kids' party venue hire · Motspur Park, New Malden",
        "h1": "Kids' parties with <em>room to run.</em>",
        "lead": "Space to run, pitches to play on, a clubhouse for cake and a braai for the grown-ups.",
        "hero": "funday",
        "h2": "A party venue with a whole lot of grass.",
        "intro": [
            "Bring an entertainer or a bouncy castle, or ask us about a rugby or touch session for the kids. It's ideal for school-holiday birthdays.",
            "Inside, the clubhouse has six-foot trestles for the party food and a licensed bar for the grown-ups. Bring your own caterer or your own picnic.",
        ],
        "cards": [
            ("pitches", "Space to run.", "Open grass for games, and the pitches by arrangement from May to August."),
            ("fundaycard", "Bouncy castles welcome.", "We work with a bouncy castle company we know and trust, and we can put you in touch."),
            ("hero1", "Something for the grown-ups.", "A licensed bar upstairs, and an outdoor kitchen with a gas grill and two braai pits."),
        ],
        "trust": ["Bouncy castles welcome", "Bring your own food", "Parking for around 100 cars", "Dogs welcome on a lead"],
        "facts": [
            ("Inside", "The clubhouse: 200 standing or 100 seated, with six-foot trestles for buffets and kids' parties."),
            ("Outside", "Open grass for games. The pitches are by arrangement, May to August."),
            ("Price", "Hire starts from £250. A bar minimum spend can replace the hire fee."),
            ("Food", "Bring your own caterer or cook in our outdoor kitchen."),
            ("Entertainment", "Bring an entertainer or a bouncy castle, or ask us about a rugby or touch session."),
            ("Getting here", "Parking for around 100 cars. Motspur Park station is a 5-minute walk."),
        ],
        "faq": [
            ("How much is it to hire the venue for a kids' party?", A_COST),
            ("Can we have a bouncy castle?", A_BOUNCY),
            ("Can we bring our own food?", A_FOOD),
            ("Are children welcome everywhere?", A_KIDS),
            ("Can the kids use the pitches?", "From May to August, by arrangement. We look after our pitches carefully, so get in touch early."),
            ("Is the venue accessible with prams?", A_ACCESS),
            ("Is there parking?", A_PARK),
        ],
    },
    {
        "slug": "christenings-baby-showers",
        "nav": "Christenings & baby showers",
        "event": "birthday",
        "title": "Christening & Baby Shower Venue, New Malden | King's Clubhouse",
        "desc": "Hire the clubhouse, bar and balcony in Motspur Park, New Malden for a christening party, baby shower or first birthday. Bring your own caterer. From £250.",
        "eyebrow": "Christening &amp; baby shower venue · Motspur Park, New Malden",
        "h1": "Christenings, baby showers <em>&amp; first birthdays.</em>",
        "lead": "A family venue with a clubhouse for the food, a bar for the toast and open grass for the little ones.",
        "hero": "hero1",
        "h2": "Bring the whole family back to ours.",
        "intro": [
            "Hire the clubhouse and bar for a christening party, baby shower, naming celebration or first birthday. Use our big round tables for a sit-down lunch or six-foot trestles for a buffet.",
            "Bring your own caterer or cook in our outdoor kitchen. Tell us the date and numbers and we'll come back to you with availability and a quote.",
        ],
        "cards": [
            ("clubroom", "A family venue.", "Children are welcome, supervised by an adult from your party throughout."),
            ("seating", "Your own caterer or a buffet.", "Big round tables for dinners, six-foot trestles for buffets, and a licensed bar."),
            ("pitches", "A balcony and open grass.", "The balcony takes 100 and looks out over the grounds, with open grass below."),
        ],
        "trust": ["Bring your own caterer", "Children welcome", "Parking for around 100 cars", "5-minute walk from Motspur Park station"],
        "facts": [
            ("Capacity", "200 standing or 100 seated in the clubhouse; the balcony takes 100."),
            ("Price", "Hire starts from £250. A bar minimum spend can replace the hire fee."),
            ("Food", "Bring your own caterer or cook in our outdoor kitchen."),
            ("Drinks", "Licensed, fully staffed bar. Ask us about pre-ordered drinks for toasts."),
            ("Getting here", "Parking for around 100 cars. Motspur Park station is a 5-minute walk."),
            ("Access", "The bar and balcony are upstairs and there is no lift. The grounds and an accessible toilet are step-free."),
        ],
        "faq": [
            ("How much does it cost to hire the venue for a christening or baby shower?", A_COST),
            ("Can we bring our own food?", A_FOOD),
            ("Can we bring our own drinks?", A_DRINKS),
            ("Are children welcome?", A_KIDS),
            ("Can we decorate?", A_DECOR),
            ("Is the venue accessible with prams?", A_ACCESS),
            ("Is there parking?", A_PARK),
        ],
    },
    {
        "slug": "celebrations",
        "nav": "Engagements & celebrations",
        "event": "birthday",
        "title": "Engagement Party Venue, New Malden | King's Clubhouse",
        "desc": "Engagement, anniversary and reunion party venue in Motspur Park, New Malden. A bar for 200, a balcony and marquee dinners for 150 in summer. From £250.",
        "eyebrow": "Engagement &amp; anniversary party venue · Motspur Park, New Malden",
        "h1": "Engagements, anniversaries <em>&amp; reunions.</em>",
        "lead": "Speeches on the balcony, dancing in the bar and, from May to August, dinner for 150 in a marquee on the grounds.",
        "hero": "marqueedinner",
        "h2": "Shape the day your way.",
        "intro": [
            "Hire the clubhouse and bar for an engagement party, anniversary, retirement do or reunion. Bring your own caterer or fire up our braai pits, and book a band or a DJ.",
            "We also host wedding celebrations and receptions, up to three a year. We're not licensed for ceremonies, so get in touch at least six months ahead.",
        ],
        "cards": [
            ("marqueeparty", "Bands and DJs.", "We've hosted bands on an outdoor stage and DJs on the balcony."),
            ("bar", "A proper bar.", "Our licensed bar keeps your guests looked after, with minimum-spend options that can cover your hire."),
            ("hero3", "A marquee on the grounds.", "Seating for up to 150 guests from May to August. We've held black-tie dinners out here."),
        ],
        "trust": ["Bring your own caterer", "Bands and DJs welcome", "Parking for around 100 cars", "Events finish by 11pm"],
        "facts": [
            ("Capacity", "200 standing or 100 seated in the clubhouse; 150 seated in a marquee, May to August."),
            ("Price", "Hire starts from £250. A bar minimum spend can replace the hire fee."),
            ("Food", "Bring your own caterer, or cook in our outdoor kitchen: a gas grill and two braai pits."),
            ("Music", "Bands on an outdoor stage, DJs on the balcony. Events finish by 11pm."),
            ("Weddings", "Celebrations and receptions only, up to three a year. Enquire at least six months ahead."),
            ("Getting here", "Parking for around 100 cars. Motspur Park station is a 5-minute walk."),
        ],
        "faq": [
            ("How much does it cost to hire the venue for an engagement or anniversary party?", A_COST),
            ("How many guests can you take?", A_CAPACITY),
            ("Can we bring our own food?", A_FOOD),
            ("Can we bring our own drinks?", A_DRINKS),
            ("Can we have a band or a DJ?", A_MUSIC),
            ("Do you host wedding receptions?", "Yes, wedding celebrations and receptions, but only up to three a year. We're not licensed for ceremonies, so the legal ceremony takes place elsewhere, such as a register office or church, and the party comes back to us. Contact us at least six months in advance."),
            ("What time do events finish?", A_FINISH),
            ("Is there parking?", A_PARK),
        ],
    },
]

MAIL_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3.8 7l8.2 6.2L20.2 7"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def plain(s):
    """Text for structured data: no tags, entities decoded."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def logo_symbol():
    src = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r'<svg width="0" height="0"[^>]*>.*?</svg>', src, re.S)
    if not m:
        raise SystemExit("Couldn't find the logo symbol in index.html")
    return m.group(0)


def jsonld(p):
    url = f"{SITE}/{p['slug']}"
    graph = [
        VENUE,
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": plain(p["title"]), "description": p["desc"],
         "inLanguage": "en-GB", "about": {"@id": SITE + "/#venue"}, "primaryImageOfPage": f"{SITE}/photos/{p['hero']}.webp"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "King's Clubhouse", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["nav"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def render(p, symbol):
    url = f"{SITE}/{p['slug']}"
    enq = f"/?event={p['event']}#enquire"
    others = [o for o in PAGES if o["slug"] != p["slug"]]
    cards = "".join(
        f'<div class="room"><div class="ph"><img src="/photos/{ph}.webp" alt="{esc(PHOTO_ALT[ph])}" loading="lazy" decoding="async"></div>'
        f'<div class="body"><h3>{esc(h)}</h3><p>{esc(t)}</p></div></div>' for ph, h, t in p["cards"])
    trust = "".join(f"<span>{esc(t)}</span>" for t in p["trust"])
    facts = "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in p["facts"])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    intro = "".join(f'<p class="lead">{esc(t)}</p>' for t in p["intro"])
    olinks = "".join(f'<a href="/{o["slug"]}">{esc(o["nav"])}</a>' for o in others)
    menu = '<a href="/#spaces">Spaces</a><a href="/#events">Events we host</a><a href="/#calendar">What\'s on</a><a href="/#faq">FAQ &amp; find us</a>'
    mmenu = menu.replace("<a ", '<a class="link" ')
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#FAFAF5">
<title>{esc(plain(p['title']))}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="King's Clubhouse">
<meta property="og:title" content="{esc(plain(p['title']))}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/photos/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css?v={V}">
<script type="application/ld+json">
{jsonld(p)}
</script>
</head>
<body class="subpage">
{symbol}
<header><div class="c"><nav>
  <a class="brand" href="/" aria-label="King's Clubhouse — home"><svg class="logo" viewBox="0 0 1338 523" role="img" aria-label="King's Clubhouse"><use href="#kings-logo"/></svg></a>
  <div class="menu">{menu}</div>
  <div class="navright">
    <a class="hmail" href="mailto:info@kingsclubhouse.co.uk" aria-label="Email info@kingsclubhouse.co.uk">{MAIL_SVG}<span>info@kingsclubhouse.co.uk</span></a>
    <a class="btn sage" href="{enq}">Enquire now</a>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
</nav></div></header>
<div class="mnav" id="mnav">
  {mmenu}
  <div class="mnav-cta">
    <a class="btn sage" href="{enq}">Enquire now</a>
    <a class="btn ghost" href="/">Back to the homepage</a>
  </div>
  <a class="mmail" href="mailto:info@kingsclubhouse.co.uk">{MAIL_SVG}info@kingsclubhouse.co.uk</a>
</div>

<main>
<section class="vhero sub" id="top">
  <div class="hero-slides"><div class="hero-slide"><img src="/photos/{p['hero']}.webp" alt="{esc(PHOTO_ALT[p['hero']])}" decoding="async" fetchpriority="high"></div></div>
  <div class="voverlay"></div>
  <div class="vinner">
    <h1><span class="eyebrow">{p['eyebrow']}</span>{p['h1']}</h1>
    <p class="vlead">{esc(p['lead'])}</p>
    <div class="vcta">
      <a class="btn sage" href="{enq}">Enquire now</a>
      <a class="btn vlight" href="/#spaces">See the spaces</a>
    </div>
    <p class="vmail">Or email us at <a href="mailto:info@kingsclubhouse.co.uk">info@kingsclubhouse.co.uk</a></p>
  </div>
</section>

<div class="welcome"><div class="c">
  <p class="crumbs"><a href="/">King's Clubhouse</a> <span aria-hidden="true">›</span> {esc(p['nav'])}</p>
  <div class="sechead wide">
    <h2>{esc(p['h2'])}</h2>
    {intro}
  </div>
  <div class="hl">{cards}</div>
  <div class="trust">{trust}</div>
</div></div>

<section class="factsec">
  <div class="c">
    <div class="sechead wide">
      <div class="eyebrow">Good to know</div>
      <h2>The details.</h2>
    </div>
    <dl class="facts glass">{facts}</dl>
    <p class="factcta"><a class="btn sage" href="{enq}">Ask for availability and a quote</a></p>
  </div>
</section>

<section id="faq">
  <div class="c">
  <div class="sechead left">
    <div class="eyebrow">FAQ &amp; find us</div>
    <h2>Questions, answered.</h2>
  </div>
  <div class="faqwrap">
    <div class="faq all">{faq}
    <p class="faqall"><a href="/#faq">See every question on the homepage</a></p></div>
    <div class="find glass">
      <h3>Find us</h3>
      <address>King's Clubhouse<br>KCS Old Boys RFC<br>Arthur Road, Motspur Park<br>New Malden KT3 6LX</address>
      <p class="fmail"><a href="mailto:info@kingsclubhouse.co.uk">info@kingsclubhouse.co.uk</a></p>
      <p>Motspur Park station is a 5-minute walk. Parking on site for around 100 cars.</p>
      <div class="map"><iframe title="Map: King's Clubhouse, Arthur Road, Motspur Park" src="{esc(MAPS_EMBED)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
      <div class="fbtns"><a class="btn ghost" href="mailto:info@kingsclubhouse.co.uk">Email us</a><a class="btn ghost" href="{esc(MAPS_DIR)}" target="_blank" rel="noopener">Get directions</a><a class="btn sage" href="{enq}">Enquire now</a></div>
    </div>
  </div>
</div></section>

<section class="alsosec">
  <div class="c">
    <div class="evlinks"><b>Also at King's Clubhouse</b>{olinks}<a href="/#events">Everything we host</a></div>
  </div>
</section>
</main>

<footer>
  <svg class="flogo" viewBox="0 0 1338 523" role="img" aria-label="King's Clubhouse"><use href="#kings-logo"/></svg>
  <p class="femail"><a href="mailto:info@kingsclubhouse.co.uk">info@kingsclubhouse.co.uk</a></p>
  <p class="fnav"><a href="/">Home</a>{"".join(f'<a href="/{o["slug"]}">{esc(o["nav"])}</a>' for o in PAGES)}</p>
  <p>© 2026 King's Clubhouse · KCS Old Boys RFC · Arthur Road, Motspur Park, New Malden KT3 6LX</p>
  <p class="fclub">King's Clubhouse is the home of <a href="https://www.pitchero.com/clubs/kcsoldboysrfc/" rel="noopener">KCS Old Boys RFC</a>. Every booking helps fund the development of the club's grounds. Events finish by 11pm.</p>
</footer>

<div class="ctabar">
  <a class="btn ghost" href="/#spaces">See the spaces</a>
  <a class="btn sage" href="{enq}">Enquire now</a>
</div>

<script src="/pages.js?v={V}"></script>
</body>
</html>
"""


def main():
    symbol = logo_symbol()
    for p in PAGES:
        (ROOT / f"{p['slug']}.html").write_text(render(p, symbol), encoding="utf-8")
        print("built", p["slug"] + ".html", "| title", len(plain(p["title"])), "chars | description", len(p["desc"]), "chars")
    urls = [("/", "1.0")] + [("/" + p["slug"], "0.8") for p in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n" for u, pr in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    print("built sitemap.xml with", len(urls), "URLs")


if __name__ == "__main__":
    main()
