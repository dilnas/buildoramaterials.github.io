"""
Builds technical-submittals/index.html: a library of the downloadable
technical submittals made by build-submittals.py.

Usage (after build-submittals.py and generate-product-pages.py):
  python3 generate-submittals-page.py
"""
import csv
import importlib.util
import json
import re
from pathlib import Path

import pypdf

from site_seo import SITE_URL, BRANDS_SHOWN
from submittals_data import ITEMS, submittal_path
import submittals_ducab as ducab
import submittals_mk as mk
import submittals_elsewedy as ew
import submittals_ducab_more as dm
import submittals_hotace as ht
from products_data import CATEGORIES
from submittals_library import LIBRARY
import approvals

ROOT = Path(__file__).parent
OUT = ROOT / "technical-submittals" / "index.html"

_spec = importlib.util.spec_from_file_location("gcp", ROOT / "generate-category-pages.py")
gcp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gcp)
esc, STYLE, HUB_CSS = gcp.esc, gcp.STYLE, gcp.HUB_CSS

URL = f"{SITE_URL}/technical-submittals/"
TITLE = "Legrand, MK, Ducab & Elsewedy Submittals UAE | Buildora"
META = ("Technical submittals to download for Legrand and MK accessories, Ducab and Elsewedy cables and Hotace "
        "conduit: data, standards, sizes and maker pages.")
FAQ = [
    ("What is in each technical submittal?",
     "A cover with blank project fields and contractor and consultant review boxes, the product data table, standards and approvals, "
     "technical notes, typical applications, scope of supply, warranty and care, followed by the manufacturer's documents: "
     "the Legrand datasheets, CB test certificate and Product Environmental Profile where available, or the Ducab catalogue "
     "pages with dimensions, current ratings, rating factors and gland sizes. Cable submittals also carry a copper size table."),
    ("Can Buildora prepare a submittal for my project?",
     "Yes. Send the item list and the consultant's specification. Buildora prepares a project submittal with your project details, "
     "quantities, a specification compliance statement and any deviations declared for the consultant's decision."),
    ("Are the manufacturer documents changed?",
     "No. Legrand documents are reproduced unchanged except for a Buildora page stamp in the top and bottom margins. "
     "Ducab catalogue pages keep all their data; page stamps are added, and the footer bar and former partner marks are removed. MK brochure pages are reproduced unchanged, one brochure page per "
     "sheet, with the brochure's own page number trimmed. For the other brands, page 3 of each submittal lists what was added or trimmed."),
]


def write_numbers(submittals):
    """Writes the numbers of submittals, categories, brands and products in the hand-written pages.
    products is the length of the full product list (all-products.html), rounded down to a hundred."""
    brands, cats = BRANDS_SHOWN, len(CATEGORIES)
    with open(ROOT / "item_list.csv", encoding="utf-8", newline="") as f:
        products = f"{(sum(1 for _ in csv.DictReader(f)) - 1) // 100 * 100:,}"
    stat = r'(<div class="stat-number">)\d+(?:<span>\+</span>)?(</div>\s*<div class="stat-label">%s</div>)'
    stats = [(stat % "Technical Submittals(?: to Download)?", rf"\g<1>{submittals}\g<2>"),
             (stat % "Product Categories", rf"\g<1>{cats}\g<2>"),
             (stat % "Brands", rf"\g<1>{brands}<span>+</span>\g<2>"),
             (r'(<span class="accent">)\d+(\+</span><br>Brands)', rf"\g<1>{brands}\g<2>")]
    text_rules = [(r"\b\d+( (?:product )?categories)", rf"{cats}\g<1>"),
                  (r"\b\d+(\+ brands)", rf"{brands}\g<1>"),
                  (r"([Mm]ore than )\d+( brands)", rf"\g<1>{brands}\g<2>")]
    product_rules = [(stat.replace(r"\d+", r"[\d,]+") % "Products Listed", rf"\g<1>{products}<span>+</span>\g<2>"),
                     (r"\b[\d,]+(\+ (?:building material )?products)", rf"{products}\g<1>")]
    for f in sorted(ROOT.glob("*.html")) + [ROOT / "llms.txt"]:
        if f.name == "all-products.html":   # generated, it takes the footer of a product page
            continue
        is_home = f.name == "index.html"
        old = text = f.read_text(encoding="utf-8")
        for pattern, new in stats + text_rules:
            text, k = re.subn(pattern, new, text)
            assert k or not is_home, f"not found in index.html: {pattern}"
        for pattern, new in product_rules:
            text = re.sub(pattern, new, text)
        if text != old:
            f.write_text(text, encoding="utf-8")


def main():
    rows = []
    for it in ITEMS:
        f = ROOT / submittal_path(it)
        assert f.exists(), f"run build-submittals.py first: {f} missing"
        n = len(pypdf.PdfReader(f).pages)
        std = ", ".join(s for s in it["standards"] if not s.startswith("Legrand declares")) or "See datasheet"
        rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>{esc(it["ref"])}</td><td>{esc(it["range"])}</td><td>{esc(std)}</td>'
            f'<td style="white-space:nowrap"><a href="../{submittal_path(it)}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')
    cable_rows = []
    for it in ducab.ITEMS:
        f = ROOT / ducab.submittal_path(it)
        assert f.exists(), f"run build-ducab-submittals.py first: {f} missing"
        n = len(pypdf.PdfReader(f).pages)
        std = ", ".join(s.split(" (")[0] for s in it["standards"][:2])
        cable_rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>{esc(it["construction"])}</td><td>{esc(it["range"])}</td><td>{esc(std)}</td>'
            f'<td style="white-space:nowrap"><a href="../{ducab.submittal_path(it)}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')

    mk_rows = []
    for it in mk.ITEMS:
        f = ROOT / mk.submittal_path(it)
        assert f.exists(), f"run build-mk-submittal.py first: {f} missing"
        n = len(pypdf.PdfReader(f).pages)
        mk_rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>{esc(it["ref"])}</td><td>MK Essentials</td><td>{esc(", ".join(it["standards"]))}</td>'
            f'<td style="white-space:nowrap"><a href="../{mk.submittal_path(it)}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')

    dm_rows = []
    for it in dm.ITEMS:
        f = ROOT / dm.submittal_path(it)
        assert f.exists(), f"run build-catalogue-submittal.py submittals_ducab_more first: {f} missing"
        n = len(pypdf.PdfReader(f).pages)
        dm_rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>{esc(it["construction"])}</td><td>{esc(it["range"])}</td><td>{esc(it["standards"][0])}</td>'
            f'<td style="white-space:nowrap"><a href="../{dm.submittal_path(it)}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')

    ew_rows = []
    for it in ew.ITEMS:
        f = ROOT / ew.submittal_path(it)
        assert f.exists(), f"run build-elsewedy-submittal.py first: {f} missing"
        n = len(pypdf.PdfReader(f).pages)
        std = ", ".join(x.replace(" (as printed in the catalogue)", "") for x in it["standards"][:2])
        ew_rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>{esc(it["construction"])}</td><td>{esc(it["range"])}</td><td>{esc(std)}</td>'
            f'<td style="white-space:nowrap"><a href="../{ew.submittal_path(it)}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')

    ht_rows = []
    for it in ht.ITEMS:
        f = ROOT / ht.submittal_path(it)
        assert f.exists(), f"run build-hotace-submittal.py first: {f} missing"
        n = len(pypdf.PdfReader(f).pages)
        ht_rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>OD {esc(ht.SIZES[it["nominal"]][0])} – {esc(ht.SIZES[it["nominal"]][1])} mm, wall {esc(ht.SIZES[it["nominal"]][3])} mm</td>'
            f'<td>Black, White</td><td>BS 4607, BS EN 61386-21</td>'
            f'<td style="white-space:nowrap"><a href="../{ht.submittal_path(it)}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')
    f = ROOT / ht.fittings_path()
    assert f.exists(), f"run build-hotace-submittal.py first: {f} missing"
    n = len(pypdf.PdfReader(f).pages)
    f = ROOT / ht.boxes_path()
    assert f.exists(), f"run build-hotace-submittal.py first: {f} missing"
    nb = len(pypdf.PdfReader(f).pages)
    ht_rows.append(
        f'<tr><td><a href="../products/{ht.BOX_SLUG}.html">Junction boxes, nine types (terminal, angle, straight, tee, '
        f'four way, U, Y, H, loop in)</a></td><td>19, 20, 25 mm entries; box size not stated by the maker</td>'
        f'<td>Black, White</td><td>BS 4607, BS EN 61386-21</td>'
        f'<td style="white-space:nowrap"><a href="../{ht.boxes_path()}" download>PDF · {nb} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')
    for it in ht.FITTINGS:
        ht_rows.append(
            f'<tr><td><a href="../products/{it["slug"]}.html">{esc(it["short"][0].upper() + it["short"][1:])}</a></td>'
            f'<td>Dimensions not stated by the maker</td><td>Black, White</td><td>BS 4607, BS EN 61386-21</td>'
            f'<td style="white-space:nowrap"><a href="../{ht.fittings_path()}" download>PDF · {n} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')

    with open(ROOT / "item_list.csv", encoding="utf-8", newline="") as f:
        listed_items = [r for r in csv.DictReader(f) if r["submittal"]]
    lib = {}
    for it in LIBRARY:
        f = ROOT / "assets" / "submittals" / it["file"]
        assert f.exists(), f"{f} missing"
        uses = [r for r in listed_items if r["submittal"] == it["file"]]
        pages = {r["page"] for r in uses}
        name = esc(it["name"][0].upper() + it["name"][1:])
        if len(pages) == 1 and pages != {""}:
            name = f'<a href="../products/{pages.pop()}.html">{name}</a>'
        lib.setdefault(uses[0]["category"], []).append(
            f'<tr><td>{name}</td><td>{esc(it["brand"])}</td><td>{esc(it["sizes"])}</td><td>{esc(it["standards"])}</td>'
            f'<td style="white-space:nowrap"><a href="../assets/submittals/{it["file"]}" download>PDF · {len(pypdf.PdfReader(f).pages)} pp · {f.stat().st_size / 1e6:.1f} MB</a></td></tr>')
    lib_html = ['<section class="hub-sec"><div class="container">'
                f'<h2 class="pd-h2">Other brands: {esc(CATEGORIES[c]["title"])}</h2><div class="hub-table-wrap"><table class="hub-table"><thead><tr>'
                '<th>Product</th><th>Brand</th><th>Type / sizes</th><th>Standards</th><th>Download</th></tr></thead><tbody>'
                + "".join(lib[c]) + "</tbody></table></div></div></section>" for c in CATEGORIES if c in lib]

    parts = [
        '<section class="hub-sec"><div class="container"><p class="hub-lead">'
        "Buildora Materials supplies Legrand and MK wiring accessories, Ducab and Elsewedy cables and Hotace conduit from Ajman to contractors "
        "across the UAE. Submittals for more brands follow by category. Each product below has a ready-to-submit technical submittal: fill in the project details, add it "
        "to your material submittal and send it for consultant approval. Every file includes the manufacturer's own pages."
        '</p><p class="small">The column "UAE listing" shows what public lists and certificates said on 24 December 2026. An empty cell means we found none, or the product has a limit stated in its PDF. A maker on a list is not an approval '
        "of the product: the goods must come from the listed country or plant, and the project engineer and the authority decide. Ask us for the current ECAS, EQM or Civil Defence certificate before you submit."
        "</p></div></section>",
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">Ducab XLPE power cables (copper)</h2>'
        '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Cable</th><th>Construction</th><th>Sizes</th>'
        '<th>Standards</th><th>Download</th></tr></thead><tbody>' + "".join(cable_rows) + "</tbody></table></div></div></section>",
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">Ducab wiring, LSZH, flexible, control and instrumentation cables</h2>'
        '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Cable</th><th>Construction</th><th>Sizes</th>'
        '<th>Standard</th><th>Download</th></tr></thead><tbody>' + "".join(dm_rows) + "</tbody></table></div></div></section>",
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">Elsewedy power and solar cables (copper)</h2>'
        '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Cable</th><th>Construction</th><th>Sizes</th>'
        '<th>Standards</th><th>Download</th></tr></thead><tbody>' + "".join(ew_rows) + "</tbody></table></div></div></section>",
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">Legrand wiring accessories</h2>'
        '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Product</th><th>Legrand ref.</th><th>Range</th>'
        '<th>Standards</th><th>Download</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div></div></section>",
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">MK Essentials wiring accessories</h2>'
        '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Product</th><th>MK ref.</th><th>Range</th>'
        '<th>Standards</th><th>Download</th></tr></thead><tbody>' + "".join(mk_rows) + "</tbody></table></div></div></section>",
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">Hotace uPVC conduit (heavy gauge) and fittings</h2>'
        '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Conduit</th><th>Dimensions</th><th>Colours</th>'
        '<th>Standards</th><th>Download</th></tr></thead><tbody>' + "".join(ht_rows) + "</tbody></table></div>"
        '<p class="small">The two conduit sizes share one submittal file; the four fittings share another.</p></div></section>',
        *lib_html,
        '<section class="hub-sec"><div class="container"><h2 class="pd-h2">Questions</h2><div class="hub-faq">'
        + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in FAQ)
        + '<p>See all <a href="../categories/switch.html" style="color:#1A5C50;text-decoration:underline">switch sockets</a>, '
          '<a href="../categories/cables.html" style="color:#1A5C50;text-decoration:underline">cables</a>, '
          '<a href="../categories/cable-management.html" style="color:#1A5C50;text-decoration:underline">cable management</a>, '
          'or <a href="../contact.html" style="color:#1A5C50;text-decoration:underline">contact Buildora</a> for a project submittal.</p>'
        + "</div></div></section>",
    ]

    # one approval cell per row, before the download cell
    def approval(m):
        return f'<td>{"<br>".join(esc(x) + "." for x in approvals.cell(m[2]))}</td>{m[1]}'
    parts = [re.sub(r'(<td style="white-space:nowrap"><a href="\.\./assets/submittals/([^"]+)")', approval, x)
             .replace("<th>Download</th>", "<th>UAE listing</th><th>Download</th>") for x in parts]

    breadcrumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "Technical Submittals", "item": URL}]}
    listed = list(ducab.ITEMS) + list(dm.ITEMS) + list(ew.ITEMS) + list(ITEMS) + list(mk.ITEMS) + list(ht.ITEMS) + list(ht.FITTINGS) + [{'name': 'Hotace uPVC Conduit Junction Boxes', 'slug': ht.BOX_SLUG}]
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "Technical submittals", "url": URL,
                "numberOfItems": len(listed), "itemListElement": [
        {"@type": "ListItem", "position": i, "name": it["name"], "url": f"{SITE_URL}/products/{it['slug']}.html"}
        for i, it in enumerate(listed, 1)]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    ld = "\n  ".join(f'<script type="application/ld+json">\n  {json.dumps(x, indent=2, ensure_ascii=False)}\n  </script>'
                     for x in (breadcrumb, itemlist, faq_ld))

    fonts, clarity, top, bottom = gcp.chrome()
    og_img = f"{SITE_URL}/assets/images/hero-1.webp"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{esc(TITLE)}</title>
  <meta name="description" content="{esc(META)}"/>
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"/>
  <link rel="icon" href="/favicon.ico" sizes="any"/>
  <link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml"/>
  <link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png"/>
  <link rel="canonical" href="{URL}"/>
  <meta property="og:title" content="{esc(TITLE)}"/>
  <meta property="og:description" content="{esc(META)}"/>
  <meta property="og:url" content="{URL}"/>
  <meta property="og:type" content="website"/>
  <meta property="og:site_name" content="Buildora Materials"/>
  <meta property="og:locale" content="en_AE"/>
  <meta property="og:image" content="{og_img}"/>
  <meta name="twitter:card" content="summary_large_image"/>
  <meta name="twitter:title" content="{esc(TITLE)}"/>
  <meta name="twitter:description" content="{esc(META)}"/>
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
      <span>Technical Submittals</span>
    </nav>
    <h1 class="page-h1">Technical submittals: Legrand, MK, Ducab, Elsewedy and Hotace</h1>
  </div>
</div>
{"".join(parts)}
{bottom}"""
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    write_numbers(len(set(re.findall(r'submittals/([^"/]+\.pdf)"', page))))
    print(OUT.relative_to(ROOT), len(META), "char meta,", len(TITLE), "char title")


if __name__ == "__main__":
    main()
