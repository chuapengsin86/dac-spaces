#!/usr/bin/env python3
"""Generate the DAC Spaces site (dac.com.sg) into ../site. Run: python3 tools/build.py"""
import html, json, os, sys, urllib.parse, datetime
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "site")
SITE = "https://dac.com.sg"
BRAND = "DAC Spaces"
LOGO = "/images/brand/dac-logo-800.png"  # yellow circle logo, also the default sharing image
EMAIL = "enquiry@dac.com.sg"
NAME = "PS Chua"
WA = "6587399468"
PHONE_DISPLAY = "8739 9468"

UNITS = [
    {
        "slug": "tanjong-pagar-plaza-shop",
        "area": "TP",
        "name": "Tanjong Pagar Plaza shopfront",
        "short": "Tanjong Pagar Plaza, shop",
        "kind": "Shop",
        "size": "302 sqft",
        "rent": 4113, "gst": True,
        "status": "Available now", "now": True,
        "location": "Tanjong Pagar Plaza, ground floor",
        "summary": "Refurbished half shopfront on the ground floor with a glass frontage, white walls, wood-look flooring and track lighting. Handed over empty, ready for viewing.",
        "facts": [
            ("Type", "Shop unit (HDB commercial)"),
            ("Floor area", "302 sqft, approximate"),
            ("Rent", "S$4,113 + GST a month"),
            ("Available", "Now, unit is vacant"),
            ("Handover", "Empty unit, ready for your own fit-out"),
            ("Condition", "Refurbished: white walls, wood-look flooring, track lighting"),
            ("Frontage", "Glass sliding front onto the walkway"),
            ("Last use", "Pancake takeaway"),
            ("Use", "Subject to HDB's approved trade for the unit"),
        ],
        "body": [
            "A half shopfront facing the walkway at Tanjong Pagar Plaza, with the CBD office crowd and the estate's residents passing every day.",
            "The unit has been refreshed with white walls, wood-look flooring, track lighting and a glass sliding frontage, with a rear area and back door. It is handed over empty, ready for your own fit-out.",
            "The previous tenant ran a pancake takeaway. Ask about the approved trade for the unit before you plan your fit-out.",
        ],
        "seo_title": "Tanjong Pagar Plaza shop for rent, 302 sqft, direct landlord",
        "video": {
            "id": "2sbl3O-3VJ4",
            "title": "Tanjong Pagar Plaza 302 sqft shop for rent: café virtual staging",
            "heading": "See it as a café",
            "caption": "The shop as it is today, empty and refurbished, then virtually staged as a café. The staging is for illustration only: the counter, coffee equipment, furniture, signs and menu are not included, and the use must be an HDB-approved trade for the unit.",
            "description": "A 302 sqft ground-floor shop at Tanjong Pagar Plaza, Singapore, for rent at S$4,113 + GST a month, available now and direct from the owner with no commission. The video shows the empty, refurbished shop, then an AI virtual staging of it as a café. Staging is for illustration only.",
            "upload_date": "2026-12-14",
            "duration": "PT10S",
            "thumb": "/images/videos/tanjong-pagar-plaza-shop-cafe.jpg",
        },
    },
    {
        "slug": "tanjong-pagar-plaza-office",
        "area": "TP",
        "name": "Tanjong Pagar Plaza office",
        "short": "Tanjong Pagar Plaza, office",
        "kind": "Office",
        "size": "302 sqft",
        "rent": 4994, "gst": True,
        "status": "Available within 1 month", "now": False,
        "location": "Tanjong Pagar Plaza",
        "summary": "Office unit with glass frontage and lighting installed. No built-in air-conditioning; the portable units in use now can be left for you.",
        "facts": [
            ("Type", "Office unit"),
            ("Floor area", "302 sqft, approximate"),
            ("Rent", "S$4,994 + GST a month"),
            ("Available", "Within 1 month"),
            ("Fit-out", "Glass frontage and lighting installed"),
            ("Air-conditioning", "None built in. The portable units in use now can be left for you if you want them; fixed air-con would be part of your own fit-out"),
            ("Viewing", "By appointment"),
        ],
        "body": [
            "A small office with the glass frontage and lighting already installed. There is no built-in air-conditioning: the unit is cooled by portable units at the moment, and these can be left behind for you if you want them. If you prefer fixed air-con, it would need to be installed as part of your fit-out, subject to the usual approvals.",
            "The first photos show the unit empty; the last two show it furnished as an office. Ask what is included at handover.",
            "You can take over the unit within a month. It is in use at the moment, so viewings are by appointment.",
        ],
        "seo_title": "Tanjong Pagar Plaza office for rent, 302 sqft fitted, direct landlord",
        "video": {
            "id": "4X22DGuGU3o",
            "title": "Tanjong Pagar Plaza 302 sqft unit for rent: hair salon virtual staging",
            "heading": "See it as a hair salon",
            "caption": "The unit as an office today, then virtually staged as a hair salon. The staging is for illustration only: salon furniture, wash basins, wall-mounted air-con and signage are not included, and the trade must be approved for the unit.",
            "description": "A 302 sqft unit at Tanjong Pagar Plaza, Singapore, for rent at S$4,994 + GST a month, direct from the owner with no commission. The video shows the unit as an office today, then an AI virtual staging of it as a hair salon. Staging is for illustration only.",
            "upload_date": "2026-12-14",
            "duration": "PT12S",
            "thumb": "/images/videos/tanjong-pagar-plaza-office-hair-salon.jpg",
        },
    },
    {
        "slug": "enterprise-hub-warehouse",
        "name": "Enterprise Hub B2 warehouse",
        "short": "Enterprise Hub, warehouse",
        "kind": "Warehouse",
        "size": "4,206 sqft",
        "rent": 7499, "gst": True,
        "status": "Available now", "now": True,
        "location": "48 Toh Guan Road East, #03-152",
        "summary": "B2 industrial unit with three levels of racking, a mezzanine, a furnished office and a 100A three-phase power supply.",
        "facts": [
            ("Type", "B2 industrial unit"),
            ("Floor area", "4,206 sqft, approximate"),
            ("Rent", "S$7,499 + GST a month"),
            ("Available", "Now"),
            ("Address", "48 Toh Guan Road East, #03-152, Enterprise Hub"),
            ("Power", "100A three-phase supply"),
            ("Fittings", "Three levels of racking, mezzanine, furnished office"),
        ],
        "body": [
            "A large B2 unit at Enterprise Hub in Jurong East, set up for storage and light industrial work, with racking already installed on three levels.",
            "The mezzanine and furnished office mean your admin team can sit with the stock. The 100A three-phase supply can run heavier machinery and equipment.",
        ],
        "seo_title": "Enterprise Hub B2 warehouse for rent, 4,206 sqft, direct landlord",
    },
    {
        "slug": "lakefront-residences",
        "name": "Lakefront Residences, 4 bedrooms",
        "short": "Lakefront Residences",
        "kind": "Home",
        "size": "1,936 sqft",
        "rent": 9449, "gst": False,
        "status": "Ask for date", "now": False,
        "location": "Lakefront Residences, Jurong",
        "summary": "Ground-floor 4-bedroom apartment with a large private enclosed space and a shaded cabana. Partly furnished, with curtains, fridge, TV and air-con included.",
        "facts": [
            ("Type", "Condominium apartment, ground floor"),
            ("Bedrooms", "4"),
            ("Floor area", "1,936 sqft"),
            ("Rent", "S$9,449 a month (no GST on residential)"),
            ("Available", "Ask for the date"),
            ("Outdoor space", "Large private enclosed space with a shaded cabana"),
            ("Layout", "Living room opens straight onto the terrace; open kitchen with island"),
            ("Flooring", "Tiles in living areas, wood flooring in bedrooms"),
            ("Furnishing", "Partly furnished: curtains, fridge, TV and air-conditioning included"),
        ],
        "body": [
            "A ground-floor family apartment with four bedrooms and its own large enclosed outdoor space, including a shaded cabana.",
            "The living room opens through full-height sliding doors onto the terrace, and the open kitchen has an island facing the living area. Bedrooms have wood flooring and curtains, and the master bathroom has a double vanity and glass shower.",
            "Good for families who want a garden-like space without a landed home.",
        ],
        "seo_title": "Lakefront Residences 4-bedroom ground floor, 1,936 sqft, for rent direct from owner",
    },
]

AREA_TP = {
    "title": "Around Tanjong Pagar Plaza",
    "intro": "The plaza sits in the middle of Tanjong Pagar, between the CBD offices and the Duxton and Bernam homes, so the walkway sees office workers, residents and hotel guests through the day.",
    "folder": "tanjong-pagar-area",
    "photos": [
        ("pinnacle-duxton", "Pinnacle@Duxton and Tanjong Pagar Community Club"),
        ("hdb-blocks", "HDB blocks nearby, with CBD towers behind"),
        ("100am", "100AM mall on Tanjong Pagar Road"),
        ("oasia-carlton", "Oasia Hotel Downtown and Carlton City Hotel"),
        ("movenpick", "Movenpick hotel and new office towers nearby"),
        ("one-bernam", "One Bernam condominium"),
        ("onze", "Onze @ Tanjong Pagar"),
        ("office-tower", "New office tower nearby"),
    ],
}

PHOTO_ALT = {
    "lakefront-residences": {
        "01-living-dining": "Lakefront Residences living and dining room with cove lighting and ceiling fan, opening to the private terrace",
        "02-living-to-terrace": "Sliding doors from the living room straight onto the private enclosed space",
        "03-kitchen-island": "Open kitchen island facing the living room",
        "04-kitchen": "Kitchen with full-height fridge and long counter",
        "05-bedroom-garden-view": "Bedroom with wood flooring and full-height windows to the garden",
        "06-bedroom": "Bedroom with wood flooring, cove lighting and curtains",
        "07-bedroom-tv": "Bedroom with wall-mounted TV and window",
        "08-master-bathroom": "Master bathroom with double vanity and glass shower",
        "09-bathroom": "Bathroom with glass shower and vanity",
        "10-private-terrace": "Large tiled private terrace along the unit",
        "11-cabana": "Shaded cabana on the terrace overlooking the condo garden",
        "12-garden-view": "View from the terrace over the landscaped condo grounds",
        "13-private-enclosed-space": "Private enclosed space with tiled terrace, shaded cabana and water feature",
    },
    "enterprise-hub-warehouse": {
        "1-racking": "Enterprise Hub B2 warehouse unit with three levels of racking, mesh walkways and stairs",
    },
    "tanjong-pagar-plaza-office": {
        "1-empty-length": "Tanjong Pagar Plaza office unit, empty, showing its full length with downlights and track lighting",
        "2-empty-from-door": "Empty office unit seen from the glass entrance, with wood-look flooring",
        "3-furnished-front": "The office unit furnished, seen through its glass frontage",
        "4-furnished-inside": "Inside the office unit when furnished, with workstations and a wall-mounted TV",
    },
    "tanjong-pagar-plaza-shop": {
        "1-glass-front": "Tanjong Pagar Plaza shop unit with glass sliding frontage onto the walkway",
        "2-rear-room-empty": "Empty rear area of the shop with wood-look flooring and back door",
        "3-inside-lighting": "Inside the shop: white walls, wood-look flooring, track lighting and wall light",
        "4-wall-light-cabinet": "Feature wall light and wall cabinet inside the shop",
    },
}

LEASE_TERMS = [
    ("Minimum lease", "1 year"),
    ("Deposit", "1 month's rent for each year of the lease"),
]

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..800&display=swap" rel="stylesheet">'

e = html.escape


def money(u):
    s = f"S${u['rent']:,}"
    return s + (" + GST" if u["gst"] else "")


def wa_link(u=None):
    if u:
        msg = (f"Hi, I'm interested in {u['name']} at {money(u)} a month, "
               f"which I saw on dac.com.sg. Is it still available? I plan to use it for: ")
    else:
        msg = f"Hi, I saw your properties on dac.com.sg and would like to ask about: "
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)


def mail_link(u=None):
    subj = f"Enquiry: {u['name']}" if u else "Enquiry from dac.com.sg"
    return f"mailto:{EMAIL}?subject=" + urllib.parse.quote(subj)


def photos(u):
    d = OUT / "images" / u["slug"]
    if not d.exists():
        return []
    return sorted(p.name for p in d.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))


def orient(u, p):
    try:
        from PIL import Image
        w, h = Image.open(OUT / "images" / u["slug"] / p).size
        return "portrait" if h > w else "landscape"
    except Exception:
        return "landscape"


def page(title, desc, path, body, og_image=None, ld=None):
    canon = SITE + path
    og = f'<meta property="og:image" content="{SITE}{og_image or LOGO}">'
    return f"""<!DOCTYPE html>
<html lang="en-SG">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
{og}
{ld_tag(ld)}
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONT}
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="/"><img src="/images/brand/dac-mark-96.png" alt="" width="40" height="40">{BRAND}</a>
  <a class="btn btn-wa" href="{wa_link()}">WhatsApp {PHONE_DISPLAY}</a>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <p>Properties listed are offered directly by their owners. {BRAND} is not a property agency, and no agent fees or commission are charged.</p>
  <p>Rents are monthly. Commercial and industrial rents exclude GST. Floor areas are approximate.</p>
  <p>Enquiries: WhatsApp or call <a href="tel:+65{WA[2:]}">{PHONE_DISPLAY}</a>, or email <a href="{mail_link()}">{EMAIL}</a>. <a href="/privacy/">Privacy</a></p>
</footer>
<nav class="dock" aria-label="Contact">
  <a class="btn btn-wa" href="{wa_link()}">WhatsApp</a>
  <a class="btn btn-call" href="tel:+65{WA[2:]}">Call {PHONE_DISPLAY}</a>
</nav>
</body>
</html>
"""


def ld_tag(ld):
    if not ld:
        return ""
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def unit_ld(u):
    return {
        "@context": "https://schema.org",
        "@type": "RealEstateListing",
        "name": u["name"],
        "description": u["summary"],
        "url": f"{SITE}/{u['slug']}/",
        "about": {"@type": "Place", "name": u["name"], "address": {"@type": "PostalAddress", "streetAddress": u["location"], "addressCountry": "SG"}},
        "offers": {
            "@type": "Offer",
            "businessFunction": "http://purl.org/goodrelations/v1#LeaseOut",
            "price": u["rent"],
            "priceCurrency": "SGD",
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": u["rent"], "priceCurrency": "SGD", "unitText": "MONTH", "valueAddedTaxIncluded": False if u["gst"] else True},
            "availability": "https://schema.org/InStock" if u["now"] else "https://schema.org/PreOrder",
            "seller": {"@type": "Organization", "name": BRAND, "logo": SITE + LOGO, "telephone": f"+{WA}", "email": EMAIL},
        },
    }


def video_ld(u):
    v = u["video"]
    return {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": v["title"],
        "description": v["description"],
        "thumbnailUrl": SITE + v["thumb"],
        "uploadDate": v["upload_date"],
        "duration": v["duration"],
        "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['id']}",
        "contentUrl": f"https://www.youtube.com/watch?v={v['id']}",
        "inLanguage": "en-SG",
        "contentLocation": {"@type": "Place", "name": "Tanjong Pagar Plaza", "address": {"@type": "PostalAddress", "addressLocality": "Singapore", "addressCountry": "SG"}},
    }


def video_section(u):
    v = u.get("video")
    if not v:
        return ""
    # Click-to-play: nothing loads from YouTube until the visitor presses play.
    return f"""<section class="video">
  <h2>{e(v['heading'])}</h2>
  <a class="video-play" href="https://www.youtube.com/watch?v={v['id']}" data-id="{v['id']}" aria-label="Play video: {e(v['title'])}">
    <img src="{v['thumb']}" alt="{e(v['title'])}" loading="lazy" width="1280" height="720">
    <span class="play-icon" aria-hidden="true"></span>
  </a>
  <p class="video-caption">{e(v['caption'])}</p>
</section>
<script>document.querySelectorAll('.video-play').forEach(function(a){{a.addEventListener('click',function(ev){{ev.preventDefault();var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.id+'?autoplay=1&rel=0';f.title=a.getAttribute('aria-label');f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.className='video-frame';a.replaceWith(f);}});}});</script>"""


def board_rows():
    rows = []
    for u in UNITS:
        cls = "row now" if u["now"] else "row"
        rows.append(f"""<li><a class="{cls}" href="/{u['slug']}/">
  <span class="r-name">{e(u['short'])}</span>
  <span class="r-size">{e(u['size'])}</span>
  <span class="r-rent">{e(money(u))}</span>
  <span class="r-status">{e(u['status'])}</span>
</a></li>""")
    return "\n".join(rows)


def build_home():
    cards = []
    for u in UNITS:
        ph = photos(u)
        img = (f'<img src="/images/{u["slug"]}/{ph[0]}" alt="{e(u["name"])}" loading="lazy">' if ph
               else f'<div class="ph" aria-hidden="true"><span>{e(u["kind"])}</span></div>')
        cards.append(f"""<article class="unit">
  <a class="unit-img" href="/{u['slug']}/" tabindex="-1">{img}</a>
  <div class="unit-text">
    <h3><a href="/{u['slug']}/">{e(u['name'])}</a></h3>
    <p class="unit-meta">{e(u['size'])}, {e(money(u))} a month. {e(u['status'])}.</p>
    <p>{e(u['summary'])}</p>
    <p class="unit-links"><a href="/{u['slug']}/">Details and photos</a> <a class="btn btn-wa small" href="{wa_link(u)}">Ask about this unit</a></p>
  </div>
</article>""")
    body = f"""<section class="hero">
  <div class="hero-text">
    <h1>Four spaces to lease in Singapore.</h1>
    <p class="tagline" aria-label="DAC: Direct from the owner. Available to view. Commission-free."><span><b>D</b>irect from the owner</span><span><b>A</b>vailable to view</span><span><b>C</b>ommission-free</span></p>
    <p class="lede">A shop and an office at Tanjong Pagar Plaza, a B2 warehouse at Enterprise Hub and a ground-floor home at Lakefront Residences.</p>
    <p><a class="btn btn-wa big" href="{wa_link()}">WhatsApp us</a></p>
  </div>
  <div class="board" role="region" aria-label="Units for lease">
    <p class="board-title">Units for lease</p>
    <ul>
{board_rows()}
    </ul>
  </div>
</section>
<section class="units" aria-label="Details">
{''.join(cards)}
</section>
<section class="how">
  <h2>How leasing works here</h2>
  <ol>
    <li><strong>Message on WhatsApp.</strong> Say which unit you want and what you plan to use it for.</li>
    <li><strong>View the unit.</strong> We arrange the viewing with you directly.</li>
    <li><strong>Agree the terms.</strong> Minimum lease is 1 year, with a deposit of 1 month's rent for each year of the lease.</li>
    <li><strong>Sign with the landlord.</strong> The tenancy agreement is signed with the owner of the unit, with no agent in between.</li>
  </ol>
</section>"""
    return page("Shops, office, warehouse and home for rent, direct from landlord | DAC Spaces",
                "Tanjong Pagar Plaza shop and office, Enterprise Hub B2 warehouse and Lakefront Residences 4-bedroom for rent directly from the landlord. No agent fees.",
                "/", body, ld={"@context": "https://schema.org", "@type": "ItemList", "name": "Spaces for lease, direct from the landlord", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": unit_ld(u)} for i, u in enumerate(UNITS)]})


def build_unit(u):
    ph = photos(u)
    if ph:
        gallery = '<div class="gallery">' + "".join(
            f'<img class="{orient(u, p)}" src="/images/{u["slug"]}/{p}" alt="{e(PHOTO_ALT.get(u["slug"], {}).get(p.rsplit(".", 1)[0], u["name"] + ", photo " + str(i + 1)))}" loading="{"eager" if i == 0 else "lazy"}">'
            for i, p in enumerate(ph)) + "</div>"
    else:
        gallery = f'<div class="gallery"><div class="ph big" aria-hidden="true"><span>{e(u["kind"])}</span><small>Photos coming soon</small></div></div>'
    facts = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{e(v)}</td></tr>" for k, v in list(u["facts"]) + LEASE_TERMS)
    paras = "".join(f"<p>{e(p)}</p>" for p in u["body"])
    area = ""
    if u.get("area") == "TP":
        a = AREA_TP
        figs = "".join(f'<figure><img src="/images/{a["folder"]}/{f}.jpg" alt="{e(c)}" loading="lazy" width="1200" height="1471"><figcaption>{e(c)}</figcaption></figure>' for f, c in a["photos"])
        area = f'<section class="area"><h2>{e(a["title"])}</h2><p>{e(a["intro"])}</p><div class="area-grid">{figs}</div></section>'
    others = "".join(f'<li><a href="/{o["slug"]}/">{e(o["name"])}</a>, {e(o["size"])}, {e(money(o))}</li>' for o in UNITS if o is not u)
    body = f"""<nav class="crumb"><a href="/">All units</a></nav>
<article class="detail">
  <header class="detail-head">
    <h1>{e(u['name'])}</h1>
    <p class="detail-sub">{e(u['location'])}</p>
    <p class="price">{e(money(u))} <span>a month</span></p>
  </header>
  {gallery}
  <div class="detail-body">
    <div class="detail-copy">
      {paras}
      <p class="cta-row"><a class="btn btn-wa big" href="{wa_link(u)}">Ask about this unit on WhatsApp</a> <a class="btn btn-mail" href="{mail_link(u)}">Email {EMAIL}</a></p>
    </div>
    <table class="facts"><tbody>{facts}</tbody></table>
  </div>
</article>
{video_section(u)}
{area}
<section class="others"><h2>Other units</h2><ul>{others}</ul></section>"""
    og = f"/images/{u['slug']}/{ph[0]}" if ph else None
    return page(f"{u['seo_title']} | DAC Spaces",
                f"{u['summary']} {money(u)} a month, leased directly by the landlord with no agent fees.",
                f"/{u['slug']}/", body, og, ld=[unit_ld(u), video_ld(u)] if u.get("video") else unit_ld(u))


def build_privacy():
    body = """<article class="prose">
<h1>Privacy</h1>
<p>This website does not use forms, cookies for tracking or advertising, or user accounts. When you contact us on WhatsApp, by phone or by email, we see your name, number or email address, and what you write. If you play a video on a unit page, it loads from YouTube in privacy-enhanced mode; nothing loads from YouTube until you press play.</p>
<p>We use these details only to answer your enquiry, arrange viewings and prepare a tenancy. We do not sell or share them for marketing.</p>
<p>To ask about or delete the details we hold, message us on WhatsApp at {PHONE_DISPLAY} or email {EMAIL}.</p>
</article>"""
    return page("Privacy | DAC Spaces", "How DAC Spaces handles your contact details.", "/privacy/", body)


def build_404():
    body = """<article class="prose"><h1>This page isn't here</h1><p>The unit may have been leased, or the link has changed. <a href="/">See all units for lease</a>.</p></article>"""
    return page("Page not found | DAC Spaces", "Page not found.", "/404", body)


def write(rel, text):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    write("index.html", build_home())
    for u in UNITS:
        write(f"{u['slug']}/index.html", build_unit(u))
        (OUT / "images" / u["slug"]).mkdir(parents=True, exist_ok=True)
    write("privacy/index.html", build_privacy())
    write("404.html", build_404())
    urls = ["/"] + [f"/{u['slug']}/" for u in UNITS] + ["/privacy/"]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n" for p in urls) + "</urlset>\n")
    lines = [f"# {BRAND}", "", "> Spaces for lease in Singapore, offered directly by their landlords. No agent fees or commission. " + f"Enquiries: WhatsApp +{WA}, or email {EMAIL}.", "", "## Units for lease", ""]
    for u in UNITS:
        lines.append(f"- [{u['name']}]({SITE}/{u['slug']}/): {u['size']}, {money(u)} a month, {u['status'].lower()}. {u['summary']}")
    lines += ["", "## Notes", "", "- Rents are monthly. Commercial and industrial rents exclude GST. Floor areas are approximate.", "- Minimum lease is 1 year. Deposit is 1 month's rent for each year of the lease.", f"- {BRAND} is not a property agency.", ""]
    write("llms.txt", "\n".join(lines))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    # Icons (favicon.ico, favicon-48.png, apple-touch-icon.png) and images/brand/ are static files in site/.
    print("built", OUT)


if __name__ == "__main__":
    main()
