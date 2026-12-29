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
import os
import re
import sys
from pathlib import Path

import approvals
from brand_pages import category_links
from category_types import FRONT, PHOTOS, TYPES
from product_enrichment import ENRICHMENT
from products_data import PRODUCTS, CATEGORIES
from product_options import OPTIONS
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

# One tile per maker's wire: pages for one size and colour sit under the range page.
VARIANTS = [
    (r"rr-s-core-", "rr-s-core-2-5mm-red"), (r"mesc-s-core-", "mesc-s-core-cable-2-5mm-red"), (r"oman-s-core-", "oman-s-core-cable-2-5mm-red"),
    (r"nci-s-core-", "nci-s-core-wire-2-5mm-red-100yrd"), (r"riyadh-lsf-s-core-", "riyadh-lsf-s-core-4mm-red"),
    (r"elsewedy-s-core-", "elsewedy-450-750v-single-core-pvc-copper-wire"),
]
# Choices of the "Sort by" menu next to Recommended: {product slug: badge on its card}. A choice shows only when it has products.
# OFFERS: only offers the owner gave, e.g. "Offer: AED 95". DEWA: only with a DEWA approval document for that product; note the document.
OFFERS = {}
DEWA = {}
OTHER = "Other products"
MM2 = [0.5, 0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300, 400, 500, 630, 800, 1000]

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


TYPE_CSS = """
    .hub-types { display: grid; grid-template-columns: repeat(5, 1fr); gap: 20px 12px; list-style: none; margin-top: 16px; }
    .hub-types a { display: block; text-align: center; color: #222; text-decoration: none; font-size: 14.5px; font-weight: 600; line-height: 1.35; }
    .hub-types span { display: block; width: 104px; height: 104px; margin: 0 auto 8px; border: 1px solid #e3e8e6; border-radius: 50%; overflow: hidden; background: #fff; }
    .hub-types a:hover span { border-color: #1A5C50; }
    .hub-types img { display: block; width: 100%; height: 100%; object-fit: cover; }
    .hub-types img[src$=".svg"] { object-fit: contain; padding: 14px; }
    .hub-types small, .hub-sub { color: #595959; font-weight: 400; font-size: 13px; }
    .hub-cols { display: grid; grid-template-columns: 230px minmax(0, 1fr); gap: 28px; align-items: start; }
    .hub-filter { position: sticky; top: 16px; max-height: calc(100vh - 32px); overflow-y: auto; border: 1px solid #e3e8e6; border-radius: 6px; padding: 14px 16px; background: #fff; }
    .hub-filter[hidden], .hub-type[hidden], .hub-grid li[hidden], .hub-more[hidden] { display: none; }
    .hub-filter summary { font-size: 17px; font-weight: 700; cursor: pointer; }
    .hub-filter p { font-size: 14px; color: #444; margin: 8px 0; }
    .hub-filter fieldset { border: 0; border-top: 1px solid #e3e8e6; padding: 12px 0 4px; margin: 10px 0 0; }
    .hub-filter legend { float: left; width: 100%; font-size: 15px; font-weight: 700; margin-bottom: 6px; }
    .hub-filter fieldset div { clear: both; max-height: 230px; overflow-y: auto; }
    .hub-filter label { display: flex; align-items: center; gap: 9px; min-height: 30px; font-size: 14.5px; cursor: pointer; }
    .hub-filter input { width: 17px; height: 17px; accent-color: #1A5C50; }
    .hub-filter small { color: #595959; }
    .hub-filter button, .hub-more { min-height: 44px; padding: 8px 16px; font: inherit; font-weight: 600; color: #1A5C50; background: #fff; border: 1px solid #1A5C50; border-radius: 4px; cursor: pointer; }
    .hub-list { position: relative; }
    .hub-filter[hidden] + .hub-list { grid-column: 1 / -1; }
    .hub-list > :nth-child(1 of .hub-type:not([hidden])) { padding-top: 0; }
    .hub-sort { position: absolute; top: -8px; right: 0; z-index: 20; width: 340px; font-size: 14.5px; }
    .hub-sort[hidden] { display: none; }
    .hub-sort summary { display: flex; align-items: center; gap: 6px; min-height: 44px; padding: 8px 14px; list-style: none; cursor: pointer; background: #fff; border: 1px solid #8a9693; border-radius: 4px; }
    .hub-sort summary::-webkit-details-marker { display: none; }
    .hub-sort summary::after { content: ""; width: 8px; height: 8px; margin: -4px 2px 0 auto; border: solid #1A5C50; border-width: 0 2px 2px 0; transform: rotate(45deg); flex: none; }
    .hub-sort[open] summary::after { margin-top: 4px; transform: rotate(-135deg); }
    .hub-sort summary b { font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .hub-sort div { position: absolute; top: calc(100% + 4px); left: 0; right: 0; padding: 6px 0; background: #fff; border: 1px solid #d5dcda; border-radius: 4px; box-shadow: 0 6px 20px rgba(0,0,0,0.14); }
    .hub-sort label { display: flex; align-items: center; gap: 10px; min-height: 44px; padding: 6px 14px; cursor: pointer; }
    .hub-sort label:hover, .hub-sort label:has(:checked) { background: #eaf1ef; }
    .hub-sort label:has(:checked) { font-weight: 600; }
    .hub-sort label:has(:disabled) { color: #6b6b6b; background: none; cursor: default; }
    .hub-sort input { width: 17px; height: 17px; flex: none; accent-color: #1A5C50; }
    .hub-sort small { margin-left: auto; font-size: 13px; font-weight: 400; color: #595959; }
    .hub-list > .hub-sort + .hub-type .hub-tiles { margin-top: 18px; }
    .hub-type { padding-top: 36px; scroll-margin-top: 0; }
    .hub-type .pd-h2 { margin-bottom: 0; }
    .hub-more { margin-top: 14px; }
    .hub-grid.hub-tiles { grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); }
    .hub-tiles li { border: 1px solid #e3e8e6; border-radius: 6px; background: #fff; overflow: hidden; }
    .hub-tiles a { border: 0; border-radius: 0; height: auto; }
    .hub-tiles .hub-sub { padding: 0 12px 10px; }
    .hub-tiles a span + .hub-sub { margin-top: -4px; }
    .hub-tiles a .hub-mark { display: inline-block; margin: 0 0 10px 12px; padding: 3px 9px; border-radius: 3px; background: #1A5C50; color: #fff; font-size: 12.5px; }
    .hub-tiles details { border-top: 1px solid #e3e8e6; font-size: 14px; }
    .hub-tiles summary { padding: 12px; cursor: pointer; font-weight: 600; color: #333; }
    .hub-tiles details a { padding: 8px 12px; font-size: 14px; font-weight: 400; text-decoration: underline; }
    @media (max-width: 860px) {
      .hub-cols { grid-template-columns: minmax(0, 1fr); }
      .hub-filter { position: static; max-height: none; }
      .hub-filter label { min-height: 44px; }
    }
    @media (max-width: 640px) {
      .hub-sort { position: relative; top: 0; width: auto; margin-bottom: 18px; }
      .hub-types { grid-template-columns: repeat(3, 1fr); }
      .hub-grid.hub-tiles { grid-template-columns: 1fr 1fr; gap: 10px; }
    }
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


def mm2(p):
    """Conductor sizes a product covers, from its choices or its size lines. A range (1.5 to 630) counts every standard size in it."""
    if p["category"] != "cables":
        return []
    choices = " ; ".join(c for _, cs, _ in OPTIONS.get(p["slug"], []) for c in cs if "mm²" in c)
    text = choices or " ; ".join(s for s in p["sizes"] if "mm²" in s and re.match(r"Sizes:|Conductor size:|Specification:|Stranded|Solid|Flexible|Welding cable:|Rubber flexible|Panel wire:|Battery cable:", s))
    text = re.sub(r"(\d)/[\d.]+", r"\1", text.replace("mm²", ""))
    num, got = r"(\d+(?:\.\d+)?)", set()
    for part in re.split(r";", text):
        spans = re.findall(num + r"\s*(?:to|–)\s*" + num, part)
        top = re.search(r"up to " + num, part)
        if top and spans:                              # "1.5 to 4 (control), up to 300 (power)"
            spans.append((spans[0][0], top[1]))
        got |= {m for a, b in spans for m in MM2 if float(a) <= m <= float(b)}
        if not spans:                                  # a list or one size: "1.5, 2.5 and 4", "4 core, 50"
            got |= {float(n) for n in re.findall(num + r"(?!\s*(?:core|[\d.V]))", part) if float(n) in MM2}
    return sorted(got)


def photo_of(name, ps, items):
    """The product whose picture stands for a type: the chosen one, else the first with a picture of its own."""
    chosen = next((p for p in ps if p["slug"] in PHOTOS), None)
    used = [card_img(p) for p in items]
    return chosen or next((p for p in ps if used.count(card_img(p)) == 1), ps[0])


def groups(cat_slug, items):
    """[(type, photo product, [(product, its size and colour pages)])] in the order shown."""
    by_slug = {p["slug"]: p for p in items}
    under = {}
    for p in items:
        main = next((m for pat, m in VARIANTS if re.match(pat, p["slug"])), None)
        if main in by_slug and main != p["slug"]:
            under.setdefault(main, []).append(p)
    held = {p["slug"] for ps in under.values() for p in ps}
    out = {}
    for p in items:
        if p["slug"] in held:
            continue
        name = next((n for n, pat in TYPES.get(cat_slug, []) if re.search(pat, p["slug"])), OTHER)
        if name == OTHER:
            print(f"  {p['slug']}: no type in category_types.py, shown under {OTHER}")
        out.setdefault(name, []).append((p, under.get(p["slug"], [])))
    front = FRONT.get(cat_slug, [])
    order = sorted(out, key=lambda n: (n == OTHER, front.index(n) if n in front else len(front), -len(out[n])))
    return [(n, photo_of(n, [p for p, _ in out[n]], items), out[n]) for n in order]


def marks_of(p):
    """{sort choice: badge, or "" for no badge}. BASEC and the vendor list come from approvals.py, which holds the sources."""
    pdf = ENRICHMENT.get(p["slug"], {}).get("submittal")
    proof = approvals.cell(Path(pdf).name) if pdf else []
    out = {k: t[p["slug"]] for k, t in (("offer", OFFERS), ("dewa", DEWA)) if p["slug"] in t}
    if approvals.certificate(p["slug"]) or any(x.startswith("BASEC certificate") for x in proof):
        out["basec"] = "BASEC certificate"
    if any(x.startswith(approvals.DM) for x in proof):
        out["dm"] = ""                                 # the maker is listed, not the product: no badge
    return out


def tile(p, variants):
    src = card_img(p)
    w, h = gpp.img_size(src)
    sizes = sorted({m for q in [p, *variants] for m in mm2(q)})
    brands = list(dict.fromkeys(b for q in [p, *variants] for b in display_brands(q)))
    span = f"{sizes[0]:g} to {sizes[-1]:g} mm²" if len(sizes) > 1 else f"{sizes[0]:g} mm²" if sizes else ""
    sub = " · ".join(x for x in (", ".join(display_brands(p)), span) if x)
    more = (f'<details><summary>{len(variants)} single sizes and colours</summary>'
            + "".join(f'<a href="../products/{v["slug"]}.html">{esc(v["name"])}</a>' for v in variants) + "</details>") if variants else ""
    marks = marks_of(p)
    badges = "".join(f'<span class="hub-mark">{esc(b)}</span>' for b in marks.values() if b)
    return (f'<li data-marks="{" ".join(marks)}" data-brand="{esc("|".join(brands).lower())}" data-mm="{" ".join(f"{m:g}" for m in sizes)}"><a href="../products/{p["slug"]}.html">'
            f'<img src="../{src}" alt="" loading="lazy" decoding="async" width="{w}" height="{h}"><span>{esc(p["name"])}</span>'
            f'<span class="hub-sub">{esc(sub)}</span>{badges}</a>{more}</li>')


FILTER_JS = """<script>
(function () {
  var box = document.querySelector('.hub-filter'), out = box.querySelector('p');
  function ticked(name) { return [].map.call(box.querySelectorAll('[name=' + name + ']:checked'), function (i) { return i.value; }); }
  function any(want, has) { return !want.length || want.some(function (v) { return has.indexOf(v) > -1; }); }
  var types = [].slice.call(document.querySelectorAll('.hub-type')), open = {}, FIRST = 8;
  function show() {
    var brand = ticked('brand'), size = ticked('size'), cert = ticked('cert'), on = brand.length || size.length || cert.length, total = 0;
    types.forEach(function (t) {
      var n = 0, more = t.querySelector('.hub-more');
      [].forEach.call(t.querySelectorAll('.hub-grid > li'), function (li) {
        var ok = any(brand, li.dataset.brand.split('|')) && any(size, li.dataset.mm.split(' ')) && any(cert, li.dataset.marks.split(' '));
        if (ok) n++;
        li.hidden = !ok || (!on && !open[t.id] && n > FIRST);
      });
      total += n;
      t.hidden = !n;
      more.hidden = !!on || open[t.id] || n <= FIRST;
    });
    out.textContent = total ? total + (total === 1 ? ' product' : ' products') : 'No product matches. Change the filter.';
  }
  box.onchange = show;
  box.querySelector('button').onclick = function () { [].forEach.call(box.querySelectorAll(':checked'), function (i) { i.checked = false; }); show(); };
  /* Puts the products with the chosen mark (offer, dewa) first inside each type. */
  var sort = document.querySelector('.hub-sort'), first = new Map();
  [].forEach.call(document.querySelectorAll('.hub-type .hub-grid > li'), function (li, i) {
    first.set(li, i);
  });
  sort.onchange = function (e) {
    var mark = e.target.value;
    sort.querySelector('b').textContent = e.target.parentNode.querySelector('span').textContent;
    function rank(li) { return mark && li.dataset.marks.split(' ').indexOf(mark) > -1 ? 0 : 1; }
    types.forEach(function (t) {
      var ul = t.querySelector('.hub-grid');
      ul.append.apply(ul, [].slice.call(ul.children).sort(function (x, y) {
        return rank(x) - rank(y) || first.get(x) - first.get(y);
      }));
    });
    show();
  };
  sort.onclick = function (e) { if (e.detail && e.target.closest('label') && e.target.tagName !== 'INPUT') setTimeout(function () { sort.open = false; }); };
  document.addEventListener('click', function (e) { if (!sort.contains(e.target)) sort.open = false; });
  sort.onkeydown = function (e) { if (sort.open && (e.key === 'Escape' || e.key === 'Enter' && e.target.tagName === 'INPUT')) { e.preventDefault(); sort.open = false; sort.querySelector('summary').focus(); } };
  types.forEach(function (t) {
    t.querySelector('.hub-more').onclick = function () {
      open[t.id] = true; show();
      t.querySelectorAll('.hub-grid > li')[FIRST].querySelector('a').focus();
    };
  });
  box.open = matchMedia('(min-width: 861px)').matches;       // phones start with the filter closed
  box.hidden = !box.querySelector('input'); sort.hidden = sort.querySelectorAll('input').length < 2; show();
})();
</script>"""


def grouped_parts(cat_slug, items, brands):
    """Type pictures, brand and size filters, then the products under each type."""
    gs = groups(cat_slug, items)
    anchor = lambda n: re.sub(r"[^a-z]+", "-", n.lower()).strip("-")
    types = "".join(f'<li><a href="#{anchor(n)}"><span><img src="../{card_img(p)}" alt="" width="104" height="104"></span>{esc(n)}<br><small>{len(ts)} product{"s"[:len(ts) != 1]}</small></a></li>'
                    for n, p, ts in gs)
    tiles = [(set(b.lower() for q in [p, *vs] for b in display_brands(q)), {m for q in [p, *vs] for m in mm2(q)}) for _, _, ts in gs for p, vs in ts]
    box = lambda name, v, t, n: f'<label><input type="checkbox" name="{name}" value="{esc(v)}"><span>{esc(t)} <small>({n})</small></span></label>'
    by_brand = "".join(box("brand", b.lower(), b, sum(b.lower() in bs for bs, _ in tiles)) for b in sorted(brands, key=str.lower))
    by_size = "".join(box("size", f"{m:g}", f"{m:g} mm²", sum(m in ms for _, ms in tiles)) for m in sorted(set().union(*(ms for _, ms in tiles))))
    tally = [k for _, _, ts in gs for p, _ in ts for k in marks_of(p)]
    by_cert = "".join(box("cert", v, t, tally.count(v)) for v, t in (("basec", "BASEC"), ("dewa", "DEWA approved")) if v in tally)
    marks = '<label><input type="radio" name="sort" value="" checked><span>Recommended</span></label>'
    for value, label in (("offer", "Offers"), ("dewa", "DEWA approved"), ("basec", "BASEC certificate"), ("dm", "Dubai Municipality listed maker")):
        n = tally.count(value)
        if n or os.environ.get("SAMPLE") and value in ("offer", "dewa"):          # SAMPLE, local preview only: also shows the choices that have no products yet
            marks += (f'<label><input type="radio" name="sort" value="{value}"{"" if n else " disabled"}><span>{label}</span><small>{n or "none yet"}</small></label>')
    parts = [f'<section class="hub-sec"><div class="container"><h2 class="pd-h2">Choose a type</h2><ul class="hub-types">{types}</ul></div></section>',
             '<section class="hub-sec"><div class="container hub-cols"><details class="hub-filter" hidden><summary>Filter</summary><p role="status"></p><button type="button">Clear</button>'
             + (f'<fieldset><legend>Certificate</legend><div>{by_cert}</div></fieldset>' if by_cert else "")
             + f'<fieldset><legend>Brand</legend><div>{by_brand}</div></fieldset>'
             + (f'<fieldset><legend>Conductor size</legend><div>{by_size}</div></fieldset>' if by_size else "") + '</details><div class="hub-list">'
             f'<details class="hub-sort" hidden><summary>Sort by: <b>Recommended</b></summary><div role="radiogroup" aria-label="Sort by">{marks}</div></details>']
    for n, _, ts in gs:
        parts.append(f'<div class="hub-type" id="{anchor(n)}"><h2 class="pd-h2">{esc(n)}</h2><ul class="hub-grid hub-tiles">'
                     + "".join(tile(p, vs) for p, vs in ts) + f'</ul><button type="button" class="hub-more" hidden>Show all {len(ts)} products</button></div>')
    parts.append("</div></div></section>" + FILTER_JS)
    return parts


# Items sold from a range page whose title does not show their rating: they keep their own search result.
RANGE_ITEMS = {
    "ABB 20A Single Pole (1P) MCB, Type C Curve",
    "ABB MCB 16A SP",
    "ABB MCCB 63A 3P 25kA",
    "ABB MCCB 100A 3P 25kA",
    "ABB MCCB 250A 3P 36kA",
    "ABB Isolator 40A 3P Metal Body",
    "Hager 40A 4-Pole (4P) RCCB, 100mA Sensitivity",
    "Hager MCCB 200A 3P 40kA",
    "SPIT C620 Nails",
    "BICC Brass Cable Gland A2 50",
    "BICC Brass Cable Gland BW 75",
    "Barton Copex Pipe 25mm 30m",
    "DD 3-Way PVC Junction Box 25mm",
    "DD 4-Way PVC Junction Box 25mm",
    "DD Junction Box 20mm 2-Way",
    "DD Junction Box 20mm 3-Way",
    "DD Junction Box 20mm 4-Way",
    "DD PVC Junction Box 3-Way 20mm",
    "DD PVC Junction Box 4-Way 20mm",
    "DD PVC Coupler 25mm",
    "Gewiss Weatherproof 16A 3-Pin 220V Connector GW62026H",
    "Gewiss Weatherproof 16A 3-Pin 220V Plug GW60026H",
    "Legrand 2G Multistandard Switched Switched Socket USB A+C",
    "Top Cable Spin Rubber Cable 5C x 70 mm²",
    'Atlas UPVC Flange Adaptor 6"',
    'GF UPVC Elbow 6" Grey',
    'GF UPVC Pipe 6" 4 m',
    'Pegler Brass Gate Valve 1-1/2"',
    'Pegler Brass Gate Valve 2"',
    "Pegler DZR Double Regulating Valve 2",
    'Asmaco Masking Tape 2"',
    "Allen Marking Tape DEWA - Color Red 150mm x 2mm x 50m Per Roll",
    "Gulf O Flex Insulation 19mm Thickness 1/2",
    "Gulf O Flex Insulation 19mm Thickness 1/4",
    "Gulf O Flex Insulation 19mm Thickness 3/4",
    "Gulf O Flex Insulation 19mm Thickness 3/8",
    "Gulf O Flex Insulation 19mm Thickness 5/8",
    "NCI Armoured Cable 4C x 35 mm²",
    "NCI Armoured Cable 4C x 70 mm²",
    "Ducab Armoured Cable 4C x 25 mm²",
    "Ducab Armoured Cable 4C x 35 mm²",
    "Ducab Armoured Cable 4C x 70 mm²",
    "Ducab Armoured Cable 4C x 95 mm²",
    "RR Flexible Cable 3C x 2.5 mm²",
    "RR Flexible Cable 4C x 2.5 mm²",
    "RR Panel Wire 1.5 mm² Blue",
    "RR Panel Wire 10 mm²",
}

# Maker's photo of items without their own page. The MCCB is the Tmax XT6N 800, 1SDA100718R1.
ITEM_PHOTOS = {
    "ABB MCB 6A 2P 6kA SH202": "abb-sh202-c6.webp",
    "ABB MCCB 800A 3P": "abb-tmax-xt6n-800a-3p.webp",
    # Photos from the makers' own catalogues. Small sources stay at native size, for search cards only.
    "Hikoki Impact Drill 690W 18mm": "hikoki-dv18v-impact-drill.webp",
    'Hikoki Circular Saw 9" 2000W 235mm': "hikoki-c9u3-circular-saw.webp",
    'Hikoki Angle Grinder 4.5" 1400W Dead Man Switch 115mm': "hikoki-g12se3-angle-grinder.webp",
    'Hikoki Angle Grinder 9" 2200W Trigger Switch 230mm': "hikoki-g23swu2-angle-grinder.webp",
    "Makita Cordless Tighter 18V DF488D002": "makita-df488d.webp",
    "Uken Flicker Machine": "uken-flicker-machine.webp",
    "Uken PVC Float": "uken-pvc-float.webp",
    "Uken Padlock 40mm": "uken-padlock-double-lock.webp",
    "Uken U5001, Nitrile-Coated Safety Gloves": "uken-u5001-gloves.webp",
    "DD PVC Bend Heavy Duty 32mm DHB4": "decoduct-heavy-gauge-bend.webp",
    "DD PVC Adaptor 32mm": "decoduct-female-adaptor.webp",
    "DD PVC Adaptor 38mm": "decoduct-female-adaptor.webp",
    "DD PVC Adaptor 50mm": "decoduct-female-adaptor.webp",
    "DD PVC Flexible Pipe Black 32mm DPL4": "decoduct-pliable-conduit.webp",
    "DD PVC Flexible Pipe Black 38mm": "decoduct-pliable-conduit.webp",
    "DD PVC Flexible Pipe Black 50mm DPL6": "decoduct-pliable-conduit.webp",
    "DD White Lid Cover 3x3": "decoduct-square-lid.webp",
    # Clarke's photos from clarkehandtools.com, matched by part number or size.
    "Clarke Angle Grinder 2400W CLAG230B": "clarke-clag230b-angle-grinder.webp",
    "Clarke Angle Grinder 4.5 Inch 1000W CLAG900": "clarke-clag900-angle-grinder.webp",
    'Clarke Cable Cutter 8"': "clarke-cc8c-cable-cutter.webp",
    'Clarke Chisel Flat 12" with Guard': "clarke-cfg12c-flat-chisel-guard.webp",
    'Clarke Chisel Pointed 12" with Guard': "clarke-cpg12c-pointed-chisel-guard.webp",
    'Clarke Circular Saw 9" CL-CS-235': "clarke-cl-cs-235-circular-saw.webp",
    "Clarke Circular Saw Blade 9x60 Teeth CSB9x60CL": "clarke-csb9x60cl-saw-blade.webp",
    "Clarke Demolition Hammer 11kg 1500W CLDH11E": "clarke-cldh11e-demolition-hammer.webp",
    "Clarke Demolition Hammer 5kg 900W CLDH0810": "clarke-cldh0810-demolition-hammer.webp",
    "Clarke Hand Shovel Point": "clarke-hspc-pointed-shovel.webp",
    'Clarke Handsaw 16"': "clarke-hs16c-hand-saw.webp",
    "Clarke HCS Jigsaw Blade for Wood CL144D": "clarke-cl144d-jigsaw-blades.webp",
    "Clarke Hex Chisel Flat 17x400": "clarke-hex-chisel-flat.webp",
    "Clarke Hex Chisel Pointed 17x400": "clarke-hex-chisel-pointed.webp",
    "Clarke Jig Saw 600W CLJS600": "clarke-cljs600-jig-saw.webp",
    "Clarke Mason Hammer": "clarke-fmmhfc-mason-hammer.webp",
    'Clarke Mason Trowel 4"': "clarke-masonry-trowels.webp",
    'Clarke Mason Trowel 6"': "clarke-masonry-trowels.webp",
    'Clarke Metal Cutting Disc 4.5" x 3.0 x 22mm': "clarke-mcd4-5c-cutting-disc.webp",
    "Clarke Plastering Trowel Wooden Handle 280*120mm": "clarke-ptwhc-plastering-trowel.webp",
    'Clarke Pry Bar 36" x 16mm': "clarke-pry-bar.webp",
    "Clarke Scaffolding Spanner 21 x 23": "clarke-scaffolding-spanner-ratchet.webp",
    "Clarke Screwdriver Set 7 pc Fiber Handle": "clarke-sdsfhc-screwdriver-set.webp",
    "Clarke SDS Plus 4 Cutter Drill Bit 12mm x 210mm": "clarke-sds-plus-4-cutter-bits.webp",
    "Clarke SDS Plus 4 Cutter Drill Bit 14mm x 210mm": "clarke-sds-plus-4-cutter-bits.webp",
    "Clarke SDS Plus 4 Cutter Drill Bit 16mm x 210mm": "clarke-sds-plus-4-cutter-bits.webp",
    "Clarke Spirit Level 60cm": "clarke-aluminium-levels.webp",
    "Clarke Spirit Level 90cm": "clarke-aluminium-levels.webp",
    "Clarke VDE Cable Knife Straight 210mm": "clarke-vdeckc-cable-knife.webp",
    "Clarke VDE Tool Set 25 pcs Clarke": "clarke-vdets25c-tool-set.webp",
    'Concrete Hand Saw with Plastic Handle 26" Clarke': "clarke-chs26cl-concrete-saw.webp",
    'Hand Saw 18" Clarke': "clarke-hs18c-hand-saw.webp",
    "Ring Spanner 16x17mm Clarke": "clarke-ring-spanners.webp",
    "Ring Spanner 18x19mm Clarke": "clarke-ring-spanners.webp",
    "Ring Spanner 20x22mm Clarke": "clarke-ring-spanners.webp",
    # Decoduct's photos of the same part in 25 mm: only the size differs.
    "DD Conduit 20mm 1.2mm": "dd-conduit-25mm.webp",
    "DD Conduit 20mm 1.6mm": "dd-conduit-25mm.webp",
    "DD Conduit 50mm 2.5mm": "dd-conduit-25mm.webp",
    "DD Coupler 20mm": "dd-coupler-25mm.webp",
    "DD Coupler 50mm": "dd-coupler-25mm.webp",
    "DD PVC Conduit Pipe Heavy 20mm 1.8 DCV2": "dd-conduit-25mm.webp",
    "DD PVC Conduit Pipe Heavy 25mm 1.9 DCV3": "dd-conduit-25mm.webp",
    "DD PVC Conduit Pipe Heavy 32mm 2.5 DCV4": "dd-conduit-25mm.webp",
    "DD PVC Conduit Pipe Heavy 38mm 2.5mm DCV5": "dd-conduit-25mm.webp",
    "DD PVC Conduit Pipe Heavy 50mm 3.2 DCV6": "dd-conduit-25mm.webp",
    "DD PVC Coupler 20mm": "dd-coupler-25mm.webp",
    "DD PVC Coupler 32mm": "dd-coupler-25mm.webp",
    "DD PVC Coupler 38mm": "dd-coupler-25mm.webp",
    "DD PVC Coupler 50mm": "dd-coupler-25mm.webp",
    "DD Saddle Clip 20mm": "dd-saddle-clip-25mm.webp",
    # Cover photo of Ducab's PVC wiring cable catalogue: one picture with all five colours.
    "Ducab Single Core 1.5 mm² Blue": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 1.5 mm² Red": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 1.5 mm² Yellow": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 10 mm² Black": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 10 mm² Blue": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 10 mm² Red": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 10 mm² Yellow": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 10 mm² Yellow/Green": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 2.5 mm²": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 2.5 mm² Black": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 2.5 mm² Blue": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 2.5 mm² Red": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 2.5 mm² Yellow": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 2.5 mm² Yellow/Green": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 4 mm² Black": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 4 mm² Blue": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 4 mm² Red": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 4 mm² Yellow": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 4 mm² Yellow/Green": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 6 mm² Black": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 6 mm² Blue": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 6 mm² Red": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 6 mm² Yellow": "ducab-single-core-wiring-colours.webp",
    "Ducab Single Core 6 mm² Yellow/Green": "ducab-single-core-wiring-colours.webp",
}


def write_search_index():
    """assets/data/search-index.json for the products.html search box: [name, url, category, brands, image].
    Includes noindexed generic pages too: they are live for visitors, only kept out of Google."""
    rows = []
    for p in PRODUCTS:
        if canonical_slug(p) != p["slug"]:
            continue
        rows.append([p["name"], f"products/{p['slug']}.html", CATEGORIES[p["category"]]["title"],
                     ", ".join(display_brands(p)), card_img(p)])
    # Items without their own page (item_list.csv) open at their line in the full list, with a "Photo on request" tile.
    spec = importlib.util.spec_from_file_location("gap", ROOT / "generate-all-products.py")
    gap = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gap)
    by_slug = {p["slug"]: p for p in PRODUCTS}
    for r in gap.items():
        title = CATEGORIES[r["category"]]["title"]
        if not r["page"]:
            photo = ITEM_PHOTOS.get(r["name"])
            rows.append([r["name"], f"all-products.html#{gap.item_id(r['name'])}", title, "",
                         f"assets/images/products/{photo}" if photo else "assets/images/photo-on-request.svg?v=2"])
        elif r["name"] in RANGE_ITEMS:
            p = by_slug[r["page"]]
            rows.append([r["name"], f"products/{p['slug']}.html", title, ", ".join(display_brands(p)), card_img(p)])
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

    brands = []
    for p in items:
        for b in display_brands(p):
            if b.lower() not in [x.lower() for x in brands]:
                brands.append(b)

    url = f"{SITE_URL}/categories/{cat_slug}.html"
    title = f"{title_name} Supplier in Ajman, UAE | Buildora"
    how = "filter by brand and conductor size" if cat_slug == "cables" else "filter by brand"
    choose = f"Choose a type, or {how}." if brands else "Choose a type."
    intro = (f"Buildora Materials supplies {NOUN[cat_slug]} from Ajman to contractors across the UAE. "
             f"{choose} Each product page has the sizes and a quotation request.")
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

    parts = []
    parts.append(f'<section class="hub-sec"><div class="container"><p class="hub-lead">{esc(intro)}</p></div></section>')
    parts += grouped_parts(cat_slug, items, brands)
    if families:
        parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Product types and specifications</h2>'
                     '<div class="hub-table-wrap"><table class="hub-table"><thead><tr><th>Product</th><th>Brands</th><th>Specifications</th></tr></thead><tbody>'
                     + "".join(row_family(p) for p in families) + "</tbody></table></div></div></section>")
    links = category_links(cat_slug)
    if links:
        parts.append('<section class="hub-sec"><div class="container"><h2 class="pd-h2">Brand pages</h2><ul class="hub-guides">'
                     + "".join(f'<li><a href="..{u}">{esc(n)}</a></li>' for n, u in links) + "</ul></div></section>")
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

  {fonts}<style>{STYLE}{HUB_CSS}{TYPE_CSS}</style>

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
