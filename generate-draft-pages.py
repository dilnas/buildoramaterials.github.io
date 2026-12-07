"""
Buildora Materials — unpublished draft pages (SEO Phase 5).

Writes 4 emirate pages, 6 brand pages and fuller drafts of about, why-us,
contact and brands into _drafts/. Jekyll skips folders that start with "_",
so GitHub Pages does not serve them; they are also not in the sitemap or the
navigation. Each draft carries visible [TODO: ...] markers for facts the repo
does not hold. Do not move a draft out of _drafts/ until every TODO is gone.

Facts used: products_data.py and what the live site already states. No brand
page claims dealer, distributor or authorised status.

Usage:
  python3 generate-draft-pages.py
"""
import importlib.util
import re
from pathlib import Path

from products_data import PRODUCTS, CATEGORIES
from site_seo import display_brands, is_indexed

ROOT = Path(__file__).parent
OUT = ROOT / "_drafts"

_spec = importlib.util.spec_from_file_location("glp", ROOT / "generate-landing-pages.py")
glp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(glp)
esc, todo, spec_table, faq_block, related_grid = glp.esc, glp.todo, glp.spec_table, glp.faq_block, glp.related_grid

EMIRATES = {
    "ajman": ("Ajman", "Our office is in Ajman: CWS-1V-228162, 26th Floor, Amber Gem Tower."),
    "sharjah": ("Sharjah", "We supply Sharjah from our Ajman base."),
    "dubai": ("Dubai", "We supply Dubai from our Ajman base."),
    "abu-dhabi": ("Abu Dhabi", "We supply Abu Dhabi from our Ajman base."),
}
BRANDS = ["Ducab", "Schneider", "ABB", "Hager", "MK", "Furse"]


def plain(html_text):
    return re.sub(r"<[^>]+>", "", html_text).replace("&amp;", "&")


def faq(items):
    return [((q, a), plain(a)) for q, a in items]


def emirate_cfg(slug, name, line):
    cats = [c["title"] for c in CATEGORIES.values()][:6]
    body = f"""
<div class="lp-section">
  <div class="container">
    <h2>Building and electrical materials for {esc(name)} projects</h2>
    <p>{esc(line)} Buildora Materials supplies contractors, MEP firms and developers across the UAE, including {esc(name)}. {todo("confirm the areas of " + name + " you deliver to, and any areas you do not")}</p>

    <h2>What we supply</h2>
    <p>The range covers 21 categories, including {esc(", ".join(cats))}. Each category page lists its products with sizes and brands.</p>
    <p><a href="/categories/electrical.html">Electrical</a> &middot; <a href="/categories/cables.html">Cables</a> &middot; <a href="/categories/plumbing.html">Plumbing</a> &middot; <a href="/categories/cable-management.html">Cable management</a></p>

    <h2>Delivery and lead time</h2>
    <p>{todo("standard delivery lead time to " + name)} {todo("minimum order value or quantity, if any")} {todo("whether site pickup from Ajman is offered")}</p>

    <h2>Projects</h2>
    <p>{todo("real projects or client types supplied in " + name + ", with permission to name them")}</p>
  </div>
</div>"""
    q = [
        (f"Does Buildora Materials deliver to {name}?", f"Buildora Materials supplies contractors and developers across Ajman, Sharjah, Dubai, Abu Dhabi and the wider UAE. {todo('delivery lead time to ' + name)}"),
        ("How do I request a quotation?", "Send the item list, sizes and quantities through the contact page or the quotation button on each product page."),
    ]
    return {
        "slug": f"building-materials-supplier-{slug}",
        "title": f"Building Materials Supplier {name} | Buildora",
        "description": f"Building and electrical materials for {name} projects from Buildora Materials, Ajman. 21 categories. Request a quote.",
        "h1": f"Building and electrical materials supplier for {name}",
        "subhead": f"Buildora Materials supplies contractors, MEP firms and developers in {name} from Ajman.",
        "wa_text": f"Hello%20Buildora%2C%20I%20need%20a%20quote%20for%20materials%20in%20{name.replace(' ', '%20')}",
        "body": body,
        "faq": faq(q),
    }


def brand_cfg(brand):
    items = [p for p in PRODUCTS if brand in display_brands(p) and is_indexed(p)]
    rows = [(p["name"], "<br>".join(esc(s) for s in p["sizes"] if not s.startswith("Brand")) or "—") for p in items]
    links = "".join(f'<li><a href="/products/{p["slug"]}.html">{esc(p["name"])}</a></li>' for p in items)
    cats = sorted({CATEGORIES[p["category"]]["title"] for p in items})
    body = f"""
<div class="lp-section">
  <div class="container">
    <h2>{esc(brand)} products on our site</h2>
    <p>Buildora Materials lists {len(items)} products that name {esc(brand)}, in {esc(", ".join(cats))}. {todo("confirm the commercial relationship with " + brand + " in one line: supplier, stockist or authorised distributor. State authorised status only if " + brand + " has confirmed it in writing")}</p>

    <h2>Specifications from our catalogue</h2>
    {spec_table(rows)}

    <h2>Applications</h2>
    <p>{todo("applications and typical project types for the " + brand + " range, from the manufacturer catalogue")}</p>

    <h2>Standards and approvals</h2>
    <p>{todo("real standards and approvals for the " + brand + " products you supply, with the certificate or datasheet as the source. Leave out anything unconfirmed")}</p>

    <h2>Product pages</h2>
    <ul class="lp-list">{links}</ul>

    <h2>Delivery and lead time</h2>
    <p>{todo("lead time for " + brand + " items and whether they are held in stock in Ajman")}</p>
  </div>
</div>"""
    q = [
        (f"Which {brand} products does Buildora Materials list?", f"The catalogue lists {len(items)} products naming {brand}: " + ", ".join(p["name"] for p in items) + "."),
        ("How do I get a quotation?", "Use the quotation button on the product page, or send the item list and quantities through the contact page."),
    ]
    return {
        "slug": f"{brand.lower()}-products-uae",
        "title": f"{brand} Products in the UAE | Buildora",
        "description": f"{brand} products listed by Buildora Materials, Ajman: sizes, ratings and quotation requests for UAE projects.",
        "h1": f"{brand} products in the UAE",
        "subhead": f"{brand} items in the Buildora Materials catalogue, with specifications and a quotation request.",
        "wa_text": f"Hello%20Buildora%2C%20I%20would%20like%20a%20quote%20for%20{brand}%20products",
        "body": body,
        "faq": faq(q),
    }


ADDITIONS = {
    "about": ["company background: year established and founders or team (no invented history)",
              "Trade Licence number and issuing authority",
              "number of staff and the roles customers deal with",
              "named projects or client types supplied, with permission to use them"],
    "why-us": ["evidence for each reason: lead times, stock held in Ajman, delivery area, order sizes served",
               "customer quotes with name, company and permission",
               "returns, warranty and aftersales terms"],
    "contact": ["office opening days and hours",
                "response time for quotations by email and WhatsApp",
                "who answers the sales, support and procurement mailboxes",
                "whether customers can visit the Amber Gem Tower office"],
    "brands": ["for each brand: the real relationship (supplier, stockist or authorised distributor)",
               "which of the 22 or more brands shown are confirmed in writing",
               "basis for the '50+ brands' claim, or a corrected number"],
}


def fuller(name, needs):
    src = (ROOT / f"{name}.html").read_text(encoding="utf-8")
    items = "".join(f"<li>{todo(n)}</li>" for n in needs)
    block = (f'<section style="padding:48px 24px;max-width:960px;margin:0 auto;"><h2>Draft additions</h2>'
             f'<ul style="margin-top:12px;padding-left:20px;">{items}</ul></section>\n')
    i = src.index("<footer")
    return src[:i] + block + src[i:]


def main():
    OUT.mkdir(exist_ok=True)
    cfgs = [emirate_cfg(s, n, l) for s, (n, l) in EMIRATES.items()] + [brand_cfg(b) for b in BRANDS]
    for cfg in cfgs:
        (OUT / f"{cfg['slug']}.html").write_text(glp.render_page(cfg), encoding="utf-8")
        print(f"_drafts/{cfg['slug']}.html")
    for name, needs in ADDITIONS.items():
        (OUT / f"{name}-fuller.html").write_text(fuller(name, needs), encoding="utf-8")
        print(f"_drafts/{name}-fuller.html")


if __name__ == "__main__":
    main()
