"""
Buildora Materials — category hub page generator.

Builds categories/<slug>.html, one page per key in products_data.CATEGORIES.
Every sentence, size and brand on a hub comes from products_data.py (and the
blog guides listed in GUIDES below). Nothing here invents a fact.

Only indexed products are listed (same rule as the sitemap), so hubs never
link the noindexed generic pages.

Page chrome (top bar, nav, footer, scripts) is lifted from a generated product
page, so the hubs always match the product template.
shortcut: chrome is sliced out of products/pex-pipes.html with string markers,
upgrade to a shared include if the template markers change.

Usage:
  python3 generate-product-pages.py      # first: the chrome is read from a product page
  python3 generate-category-pages.py             # all categories
  python3 generate-category-pages.py cable-management   # one category
"""
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

from products_data import PRODUCTS, CATEGORIES
from site_seo import SITE_URL, brand_status, display_brands, is_indexed, canonical_slug

ROOT = Path(__file__).parent
OUT = ROOT / "categories"

_spec = importlib.util.spec_from_file_location("gpp", ROOT / "generate-product-pages.py")
gpp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gpp)
STYLE = gpp.STYLE
esc = gpp.esc

# Existing guides, linked from the hubs they belong to (title, url).
GUIDES = {
    "switch": [
        ("/technical-submittals/", "Legrand and Ducab Technical Submittals: free PDF downloads for consultant approval"),
    ],
    "cables": [
        ("/technical-submittals/", "Ducab XLPE Cable Technical Submittals: free PDF downloads for consultant approval"),
    ],
    "cable-management": [
        ("/blog/cable-trays-ladders.html", "Cable Trays & Ladders in UAE: Sizing, Finish and Selection Guide"),
        ("/blog/steel-support-systems.html", "Steel Cable Tray Support Systems for UAE Construction and MEP Projects"),
        ("/blog/pvc-conduit-trunking-systems.html", "PVC Conduit & Trunking Systems in the UAE: Sizing, Specs and Where to Use Them"),
        ("/blog/cable-ties-pulling-springs.html", "Cable Ties & Pulling Springs for UAE Cable Installation Crews"),
        ("/blog/floor-distribution-systems.html", "Underfloor Cable Distribution Boxes for Raised Access Floors in the UAE"),
    ],
}

# Written meta descriptions (120-155 characters) for categories without curated families,
# where the template has no product names to list. Name only products shown on the page.
META = {
    "adhesives": "Adhesives and sealants in Ajman, UAE: silicone sealant, PVC glue, steel adhesive, foam spray and applicator guns. Request a quote from Buildora Materials.",
    "audio": "PA system equipment in Ajman, UAE: Ahuja amplifier, microphones and stands, ceiling speakers and speaker cable. Request a quote from Buildora Materials.",
    "drywall": "Gypsum board, GI stud and track, furring channel, wall angle, joint compound and joint tape in Ajman, UAE. Request a quote from Buildora Materials.",
    "electrical": "Electrical supplier in Ajman, UAE: MCB, MCCB, relays, sensors, terminal blocks and explosion-protected equipment. Request a quote from Buildora Materials.",
    "site-equipment": "Site equipment in Ajman, UAE: plate and roller compactors, concrete vibrators, jack hammers, power floats, steel bending machines. Request a quote.",
    "timber": "Marine plywood 18 mm, plywood 9 mm and white wood 2x2 and 3x3 in 3.8 m lengths. Request a quote from Buildora Materials, Ajman, UAE.",
}

# How each category reads inside a sentence: "supplies ... from Ajman".
NOUN = {
    "adhesives": "adhesives and sealants", "audio": "audio and PA systems", "cable-management": "cable management products",
    "cables": "cables", "drywall": "drywall and gypsum materials", "earthing": "earthing and lightning protection materials",
    "electrical": "electrical materials", "formwork": "formwork and scaffolding materials", "hardware": "hardware",
    "hvac": "HVAC materials", "lighting": "lighting products", "painting": "paints and coatings", "plumbing": "plumbing materials",
    "pumps": "pumps", "safety": "safety equipment", "sanitary": "sanitary ware", "seals": "seals and O-rings",
    "site-equipment": "site equipment", "switch": "switches and sockets", "timber": "timber and plywood", "tools": "tools",
}

HUB_CSS = """
    .hub-sec { padding: 40px 0 0; }
    .hub-sec:last-of-type { padding-bottom: 56px; }
    .hub-lead { font-size: 16px; line-height: 1.75; color: #444; max-width: 820px; }
    .hub-brands { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
    .hub-table-wrap { overflow-x: auto; margin-top: 12px; }
    .hub-table { width: 100%; border-collapse: collapse; font-size: 14.5px; min-width: 520px; }
    .hub-table th { text-align: left; background: #f1f4f3; font-weight: 700; padding: 10px 12px; border-bottom: 2px solid #d9dfdd; }
    .hub-table td { padding: 10px 12px; border-bottom: 1px solid #e3e8e6; vertical-align: top; color: #333; }
    .hub-table a, .hub-links a, .hub-guides a { color: #1A5C50; text-decoration: underline; }
    .hub-links { columns: 2 280px; column-gap: 32px; list-style: none; margin-top: 12px; }
    .hub-links li, .hub-guides li { padding: 4px 0; font-size: 15px; break-inside: avoid; }
    .hub-guides { list-style: none; margin-top: 12px; }
    .hub-faq { margin-top: 12px; }
    .hub-faq h3 { font-size: 18px; font-weight: 700; color: #1A5C50; margin: 20px 0 6px; }
    .hub-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 16px; list-style: none; margin-top: 12px; }
    .hub-grid a { display: block; border: 1px solid #e3e8e6; border-radius: 6px; overflow: hidden; color: #1A5C50; text-decoration: none; font-size: 14.5px; font-weight: 600; line-height: 1.4; background: #fff; height: 100%; }
    .hub-grid a:hover { border-color: #1A5C50; }
    .hub-grid img { display: block; width: 100%; height: auto; aspect-ratio: 514 / 350; object-fit: contain; background: #fff; }
    .hub-grid span { display: block; padding: 10px 12px; }
    .hub-faq p { font-size: 15.5px; line-height: 1.7; color: #444; max-width: 820px; }
"""


def chrome():
    """(fonts block, clarity script, body-top, body-bottom) cut from a product page."""
    src = (ROOT / "products" / "pex-pipes.html").read_text(encoding="utf-8")
    fonts = src[src.index('<link rel="preconnect" href="https://fonts.googleapis.com"/>'):src.index("<style>")]
    clarity = src[src.index('<script type="text/javascript">'):src.index("</head>")]
    top = src[src.index("<body>"):src.index('<main id="main-content">')]
    bottom = src[src.index("</main>"):]
    return fonts, clarity, top, bottom


def indexed(cat_slug):
    return [p for p in PRODUCTS
            if p["category"] == cat_slug and is_indexed(p) and canonical_slug(p) == p["slug"]]


def spec_cell(p):
    lines = [s for s in p["sizes"] if not s.startswith("Brand")]
    return "<br>".join(esc(s) for s in lines)


def card_img(p):
    return f"assets/images/products/{p.get('card_image', p['image'])}"


def card(p):
    """Product tile with a lazy photo; width/height stop layout shift."""
    src = card_img(p)
    w, h = gpp.img_size(src)
    return (f'<li><a href="../products/{p["slug"]}.html"><img src="../{src}" alt="{esc(p["name"])}" '
            f'loading="lazy" decoding="async" width="{w}" height="{h}"><span>{esc(p["name"])}</span></a></li>')


def write_search_index():
    """assets/data/search-index.json for the products.html search box: [name, url, category, brands, image].
    Includes noindexed generic pages too: they are live for visitors, only kept out of Google."""
    rows = []
    for p in PRODUCTS:
        if canonical_slug(p) != p["slug"]:
            continue
        rows.append([p["name"], f"products/{p['slug']}.html", CATEGORIES[p["category"]]["title"],
                     ", ".join(display_brands(p)), card_img(p)])
    # Items without their own page (item_list.csv) open at their line in the full list; the logo stands in for a photo.
    spec = importlib.util.spec_from_file_location("gap", ROOT / "generate-all-products.py")
    gap = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gap)
    rows += [[r["name"], f"all-products.html#{gap.item_id(r['name'])}", CATEGORIES[r["category"]]["title"], "",
              "assets/images/buildora-logo.svg"] for r in gap.items() if not r["page"]]
    out = ROOT / "assets" / "data" / "search-index.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(rows)} products")


def render(cat_slug):
    cat = CATEGORIES[cat_slug]
    title_name = cat["title"]
    items = indexed(cat_slug)
    if not items:
        return None
    families = [p for p in items if brand_status(p) == "curated"]
    singles = [p for p in items if brand_status(p) != "curated"]

    brands = []
    for p in items:
        for b in display_brands(p):
            if b not in brands:
                brands.append(b)

    url = f"{SITE_URL}/categories/{cat_slug}.html"
    title = f"{title_name} Supplier in Ajman, UAE | Buildora"
    fam_names = ", ".join(p["name"] for p in families[:5])
    intro = (f"Buildora Materials supplies {NOUN[cat_slug]} from Ajman to contractors across the UAE. "
             f"This page lists {len(items)} items")
    intro += f", from {fam_names}" if fam_names else ""
    intro += ". Each links to its own page with sizes and a quotation request."
    meta_opts = []
    for k in (4, 3, 2, 1):
        fam = ", ".join(p["name"].lower() for p in families[:k])
        for tpl in (
            "{t} supplier in Ajman, UAE: {f}. {n} products with sizes and brands. Request a quote from Buildora Materials.",
            "{t} from Buildora Materials, Ajman: {f}. {n} products with sizes and brands. Request a quote.",
        ):
            meta_opts.append(tpl.format(t=title_name, f=fam, n=len(items)))
    meta_opts.append(f"{title_name} from Buildora Materials, Ajman: {len(items)} products with sizes and brands. Request a quote for UAE delivery.")
    meta = (META.get(cat_slug) or next((m for m in meta_opts if 150 <= len(m) <= 155), None)
            or max((m for m in meta_opts if len(m) <= 155), key=len))
    assert len(meta) <= 155, f"{cat_slug}: meta description is {len(meta)} characters"

    # FAQ: only what the product data says.
    faq = []
    for p in families[:3]:
        lines = [s for s in p["sizes"] if not s.startswith("Brand")]
        if lines:
            faq.append((f"What do you list for {p['name']}?",
                        "; ".join(lines) + f". Details are on the {p['name']} page."))
    faq.append(("How do I get a quotation?",
                f"Open the product page and use the quotation button, or send the item list through the contact page. Buildora Materials supplies {NOUN[cat_slug]} to Ajman, Sharjah, Dubai, Abu Dhabi and the wider UAE."))

    guides = GUIDES.get(cat_slug, [])

    def row_family(p):
        b = ", ".join(display_brands(p)) or "—"
        return (f'<tr><td><a href="../products/{p["slug"]}.html">{esc(p["name"])}</a></td>'
                f"<td>{esc(b)}</td><td>{spec_cell(p)}</td></tr>")

    def row_single(p):
        b = ", ".join(display_brands(p)) or "—"
        return f'<tr><td><a href="../products/{p["slug"]}.html">{esc(p["name"])}</a></td><td>{esc(b)}</td></tr>'

    parts = []
    parts.append(f'<section class="hub-sec"><div class="container"><p class="hub-lead">{esc(intro)}</p></div></section>')
    parts.append(f'<section class="hub-sec"><div class="container"><h2 class="pd-h2">All {esc(title_name.lower())} products</h2><ul class="hub-grid">'
                 + "".join(card(p) for p in items)
                 + "</ul></div></section>")
    if brands:
        chips = "".join(f'<span class="pd-brand">{esc(b)}</span>' for b in brands)
        parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Brands on these products</h2>'
                     f'<div class="hub-brands">{chips}</div></div></section>')
    if families:
        parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Product types and specifications</h2>'
                     '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Product</th><th>Brands</th><th>Specifications</th></tr></thead><tbody>'
                     + "".join(row_family(p) for p in families) + "</tbody></table></div></div></section>")
    if singles:
        parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Individual items and sizes</h2>'
                     '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Item</th><th>Brand</th></tr></thead><tbody>'
                     + "".join(row_single(p) for p in singles) + "</tbody></table></div></div></section>")
    if guides:
        parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Guides</h2><ul class="hub-guides">'
                     + "".join(f'<li><a href="..{u}">{esc(t)}</a></li>' for u, t in guides) + "</ul></div></section>")
    parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Questions</h2><div class="hub-faq">'
                 + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq) + "</div></div></section>")

    breadcrumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{SITE_URL}/products.html"},
        {"@type": "ListItem", "position": 3, "name": title_name, "item": url}]}
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": f"{title_name} products", "url": url,
                "numberOfItems": len(items), "itemListElement": [
        {"@type": "ListItem", "position": i, "name": p["name"], "url": f"{SITE_URL}/products/{p['slug']}.html"}
        for i, p in enumerate(items, 1)]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    ld = "\n  ".join(f'<script type="application/ld+json">\n  {json.dumps(x, indent=2, ensure_ascii=False)}\n  </script>'
                     for x in (breadcrumb, itemlist, faq_ld))

    fonts, clarity, top, bottom = chrome()
    og_img = f"{SITE_URL}/assets/images/hero-1.webp"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(meta)}"/>
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"/>
  <link rel="icon" href="/favicon.ico" sizes="any"/>
  <link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml"/>
  <link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png"/>
  <link rel="canonical" href="{url}"/>
  <meta property="og:title" content="{esc(title)}"/>
  <meta property="og:description" content="{esc(meta)}"/>
  <meta property="og:url" content="{url}"/>
  <meta property="og:type" content="website"/>
  <meta property="og:site_name" content="Buildora Materials"/>
  <meta property="og:locale" content="en_AE"/>
  <meta property="og:image" content="{og_img}"/>
  <meta property="og:image:width" content="1200"/>
  <meta property="og:image:height" content="630"/>
  <meta name="twitter:card" content="summary_large_image"/>
  <meta name="twitter:title" content="{esc(title)}"/>
  <meta name="twitter:description" content="{esc(meta)}"/>
  <meta name="twitter:image" content="{og_img}"/>

  {ld}

  {fonts}<style>{STYLE}{HUB_CSS}</style>

  {clarity}</head>
{top}<main id="main-content">
<div class="page-header">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/">Home</a>
      <span class="sep" aria-hidden="true">/</span>
      <a href="../products.html">Products</a>
      <span class="sep" aria-hidden="true">/</span>
      <span>{esc(title_name)}</span>
    </nav>
    <h1 class="page-h1">{esc(title_name)} supplier in Ajman, UAE</h1>
  </div>
</div>
{"".join(parts)}
{bottom}"""


def main():
    OUT.mkdir(exist_ok=True)
    only = sys.argv[1:] or list(CATEGORIES)
    for slug in only:
        page = render(slug)
        if page is None:
            print(f"skip {slug}: no indexed products")
            continue
        (OUT / f"{slug}.html").write_text(page, encoding="utf-8")
        print(f"categories/{slug}.html")
    write_search_index()


if __name__ == "__main__":
    main()
