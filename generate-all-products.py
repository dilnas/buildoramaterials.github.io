"""
Builds all-products.html: the full item list by category, from item_list.csv (name, category, page).
Items with their own page link to it; the others only get an "Add to quote" button. No prices, no specifications.
generate-category-pages.py adds the items without a page to the search index (same anchors, see item_id).

Usage: python3 generate-all-products.py      (after generate-product-pages.py)
"""
import csv
import importlib.util
import json
import re
from pathlib import Path

from products_data import CATEGORIES, PRODUCTS
from site_seo import SITE_URL
from submittals_library import LIBRARY

ROOT = Path(__file__).parent
URL = f"{SITE_URL}/all-products.html"
TITLE = "Full Product List | Buildora Materials UAE"


def item_id(name):
    return "i-" + re.sub(r"[^a-z0-9]+", "-", name.lower().replace("²", "2")).strip("-")


def items():
    with open(ROOT / "item_list.csv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    slugs = {p["slug"] for p in PRODUCTS}
    ids = [item_id(r["name"]) for r in rows]
    assert len(ids) == len(set(ids)), "two items share an anchor: " + str({i for i in ids if ids.count(i) > 1})
    assert all(r["category"] in CATEGORIES and (not r["page"] or r["page"] in slugs) for r in rows), "bad category or page"
    pdfs = {x["file"] for x in LIBRARY}
    assert {r["submittal"] for r in rows} - {""} == pdfs, "item_list.csv and submittals_library.py list different submittals"
    return rows


CSS = """
    .al-jump { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
    .al-jump a { padding: 8px 12px; border: 1px solid #d9dfdd; border-radius: 6px; color: #1A5C50; font-size: 14.5px; text-decoration: none; }
    .al-list { list-style: none; margin-top: 12px; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 420px), 1fr)); column-gap: 32px; }
    .al-list li { display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 6px 0; border-bottom: 1px solid #e3e8e6; font-size: 15px; color: #333; scroll-margin-top: 140px; }
    .al-list li:target { background: #fff4e8; }
    .al-list li > :first-child { min-width: 0; overflow-wrap: anywhere; }
    .al-list a { color: #1A5C50; text-decoration: underline; }
    .al-list button { flex: none; min-height: 40px; padding: 6px 12px; border: 1px solid #1A5C50; border-radius: 6px; background: #fff; color: #1A5C50; font: 600 13.5px/1 inherit; font-family: inherit; cursor: pointer; }
    .al-list button:hover { background: #1A5C50; color: #fff; }
"""


def main():
    spec = importlib.util.spec_from_file_location("gcp", ROOT / "generate-category-pages.py")
    gcp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gcp)
    esc = gcp.esc
    rows = items()
    meta = (f"All {len(rows):,} items from Buildora Materials, Ajman: electrical, cables, conduit, plumbing, tools, safety and more. "
            "Add items to one quote list.")
    assert len(meta) <= 155, len(meta)
    groups = [(c, [r for r in rows if r["category"] == c]) for c in CATEGORIES]
    groups = [(c, g) for c, g in groups if g]

    def li(r):
        name = esc(r["name"])
        label = f'<a href="/products/{r["page"]}.html">{name}</a>' if r["page"] else f"<span>{name}</span>"
        if r["submittal"]:
            label = f'<span>{label} · <a href="/assets/submittals/{r["submittal"]}" download aria-label="Technical submittal PDF: {name}">Submittal PDF</a></span>'
        return (f'<li id="{item_id(r["name"])}">{label}<button type="button" data-item="{name}" '
                f'aria-label="Add {name} to quote list">Add to quote</button></li>')

    parts = ['<section class="hub-sec"><div class="container">'
             f'<p class="hub-lead">{len(rows):,} items by category. Tap "Add to quote" on each item you need, then send the list by WhatsApp '
             'or email. Availability, brand and specification are confirmed in the quotation. '
             'To search by name or size, use the <a href="/products.html" style="color:#1A5C50;text-decoration:underline">product search</a>.</p>'
             '<nav class="al-jump" aria-label="Categories">'
             + "".join(f'<a href="#{c}">{esc(CATEGORIES[c]["title"])} ({len(g)})</a>' for c, g in groups) + "</nav></div></section>"]
    for c, g in groups:
        parts.append(f'<section class="hub-sec" id="{c}" data-cat="{esc(CATEGORIES[c]["title"])}"><div class="container">'
                     f'<h2 class="pd-h2">{esc(CATEGORIES[c]["title"])}</h2><ul class="al-list">' + "".join(map(li, g)) + "</ul></div></section>")
    ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{SITE_URL}/products.html"},
        {"@type": "ListItem", "position": 3, "name": "Full product list", "item": URL}]}, indent=2)
    # chrome() is cut from a page in products/; this page sits at the root
    fonts, clarity, top, bottom = (x.replace('="../', '="/') for x in gcp.chrome())
    script = """<script>
document.getElementById('main-content').addEventListener('click', function (e) {
  var b = e.target.closest('button[data-item]');
  if (b) addToCart(b.dataset.item, b.closest('section').dataset.cat);
});
</script>
"""
    assert bottom.count("</body>") == 1
    (ROOT / "all-products.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{esc(TITLE)}</title>
  <meta name="description" content="{esc(meta)}"/>
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"/>
  <link rel="icon" href="/favicon.ico" sizes="any"/>
  <link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml"/>
  <link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png"/>
  <link rel="canonical" href="{URL}"/>
  <meta property="og:title" content="{esc(TITLE)}"/>
  <meta property="og:description" content="{esc(meta)}"/>
  <meta property="og:url" content="{URL}"/>
  <meta property="og:type" content="website"/>
  <meta property="og:site_name" content="Buildora Materials"/>
  <meta property="og:image" content="{SITE_URL}/assets/images/hero-1.webp"/>

  <script type="application/ld+json">
  {ld}
  </script>

  {fonts}<style>{gcp.STYLE}{gcp.HUB_CSS}{CSS}</style>

  {clarity}</head>
{top}<main id="main-content">
<div class="page-header">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/">Home</a>
      <span class="sep" aria-hidden="true">/</span>
      <a href="/products.html">Products</a>
      <span class="sep" aria-hidden="true">/</span>
      <span>Full product list</span>
    </nav>
    <h1 class="page-h1">Full product list</h1>
  </div>
</div>
{"".join(parts)}
{bottom.replace("</body>", script + "</body>")}""", encoding="utf-8")
    print(f"all-products.html: {len(rows)} items, {sum(bool(r['page']) for r in rows)} with their own page")


if __name__ == "__main__":
    main()
