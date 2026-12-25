"""
Buildora Materials — Product Detail Page Generator

Reads products_data.py and renders products/<slug>.html for all 462
products from one shared template (header/nav/footer copied from
products.html, adjusted for the products/ subdirectory).

Also pre-seeds gallery placeholder images (Phase A): copies each
product's main image to assets/images/products/extra/<slug>-2.webp and
-3.webp so every gallery has 3 working images before real Pexels photos
are downloaded by download-extra-product-images.py (Phase B).

Usage:
  python3 generate-product-pages.py
"""
import csv
import hashlib
import html
import json
import re
import shutil
from pathlib import Path

from PIL import Image

import approvals
from products_data import PRODUCTS, CATEGORIES
from product_enrichment import ENRICHMENT
from seo_top_pages import SEO_TOP_PAGES
from product_options import OPTIONS, PHOTOS, TYPES, product_options, quote_unit
import site_search
from site_seo import (
    SITE_URL, ADDRESS_SHORT, MAPS_URL, GEO_REGION,
    brand_status, display_brands, clean_description, clean_sizes, is_indexed, is_range_page,
    canonical_slug, in_sitemap,
)

ROOT = Path(__file__).parent
OUT_DIR = ROOT / "products"
IMG_DIR = ROOT / "assets" / "images" / "products"
EXTRA_DIR = IMG_DIR / "extra"
with open(ROOT / "item_list.csv", encoding="utf-8", newline="") as _f:   # product page slug -> submittal PDF
    LIBRARY_PDF = {r["page"]: r["submittal"] for r in csv.DictReader(_f) if r["page"] and r["submittal"]}
WA_NUMBER = "971501018048"
BRAND_ON_REQUEST = "Multiple brands — confirmed on your quotation"

# Product slugs with a matching blog guide — cross-linked from the product
# page so the posts aren't orphaned (nothing else on the site links to them).
BLOG_GUIDE_BY_SLUG = {
    "cable-trays-ladders": ("/blog/cable-trays-ladders.html", "Cable Trays & Ladders: Sizing, Finish and Selection Guide"),
    "steel-support-systems": ("/blog/steel-support-systems.html", "Steel Cable Tray Support Systems for UAE Construction and MEP Projects"),
    "pvc-conduit-trunking-systems": ("/blog/pvc-conduit-trunking-systems.html", "PVC Conduit & Trunking Systems in the UAE: Sizing, Specs and Where to Use Them"),
    "cable-ties-pulling-springs": ("/blog/cable-ties-pulling-springs.html", "Cable Ties & Pulling Springs for UAE Cable Installation Crews"),
    "floor-distribution-systems": ("/blog/floor-distribution-systems.html", "Underfloor Cable Distribution Boxes for Raised Access Floors in the UAE"),
    "pex-pipes": ("/raktherm-pex-pipes-dubai.html", "RAKtherm PEX Pipes in Dubai"),
    "rak-pex-pipe-16mm-white": ("/pex-pipes-dubai.html", "PEX Pipes in Dubai & UAE"),
    "cosmoplast-pex-pipe-16mm-white": ("/pex-pipes-dubai.html", "PEX Pipes in Dubai & UAE"),
    "sanitary-fittings-ware": ("/rak-ceramics-products-dubai.html", "RAK Ceramics Products in Dubai"),
    "ceramics-tiles": ("/rak-ceramics-products-dubai.html", "RAK Ceramics Products in Dubai"),
    "upvc-pipes-fittings": ("/cosmoplast-pipes-uae.html", "Cosmoplast Pipes in the UAE"),
    "hdpe-pipes-fittings": ("/cosmoplast-pipes-uae.html", "Cosmoplast Pipes in the UAE"),
    "pvc-white-pipes": ("/cosmoplast-pipes-uae.html", "Cosmoplast Pipes in the UAE"),
}

# ---------------------------------------------------------------------------
# Sanity checks — fail loudly before writing anything
# ---------------------------------------------------------------------------
assert len(PRODUCTS) == 2153, f"Expected 2153 products, found {len(PRODUCTS)}"
slugs = [p["slug"] for p in PRODUCTS]
assert len(slugs) == len(set(slugs)), "Duplicate slugs found"
for p in PRODUCTS:
    assert p["category"] in CATEGORIES, f"Unknown category '{p['category']}' on {p['slug']}"
    assert (IMG_DIR / p["image"]).exists(), f"Missing image {p['image']} for {p['slug']}"

OUT_DIR.mkdir(exist_ok=True)
EXTRA_DIR.mkdir(parents=True, exist_ok=True)

_IMG_SIZE_CACHE = {}


def img_size(rel_path):
    """(width, height) of an image under ROOT, cached -- avoids re-decoding
    the same product photo hundreds of times across related-product cards."""
    if rel_path not in _IMG_SIZE_CACHE:
        _IMG_SIZE_CACHE[rel_path] = Image.open(ROOT / rel_path).size
    return _IMG_SIZE_CACHE[rel_path]


def esc(text):
    return html.escape(str(text), quote=True)


def related_products(product, n=4):
    # Rotate through the category's indexable pages, so every indexed product
    # gets about n inbound links instead of the first 4 getting them all.
    cat = [p for p in PRODUCTS if p["category"] == product["category"]]
    pool = [p for p in cat if in_sitemap(p) and p["slug"] != product["slug"]]
    if not pool:
        return [p for p in cat if p["slug"] != product["slug"]][:n]
    start = cat.index(product) % len(pool)
    return (pool[start:] + pool[:start])[:n]


# ---------------------------------------------------------------------------
# Shared CSS (copied from products.html: reset, logo, buttons, top-bar,
# nav, mobile-menu, container, page-header/breadcrumb, item-card grid for
# related products, footer, responsive) plus new product-detail styles.
# ---------------------------------------------------------------------------
STYLE = """
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html { scroll-behavior: smooth; }
    body { font-family: 'Inter', sans-serif; font-size: 16px; color: #333; line-height: 1.6; overflow-x: hidden; }
    a { text-decoration: none; color: inherit; }
    ul { list-style: none; }
    img { max-width: 100%; display: block; }
    button { cursor: pointer; border: none; background: none; font-family: inherit; }

    .skip-link { position: absolute; left: -9999px; top: 0; background: #fff; color: #1A5C50; padding: 10px 16px; z-index: 1000; font-weight: 700; }
    .skip-link:focus { left: 8px; top: 8px; }
    :root {
      --green: #1A5C50; --green-dark: #134840; --green-light: #1e6b5d;
      --orange: #F5A020; --orange-dark: #D4880F;
      --white: #ffffff; --grey-bg: #F5F6F7; --grey-light: #e8e8e8; --grey-text: #666;
      --border: #e0e0e0;
      --shadow-sm: 0 2px 8px rgba(0,0,0,0.08); --shadow-md: 0 4px 20px rgba(0,0,0,0.12);
      --nav-h: 68px; --topbar-h: 40px;
    }

    .logo { display: flex; flex-direction: column; align-items: flex-start; gap: 1px; line-height: 1; }
    .logo-top { display: flex; align-items: center; gap: 4px; font-family: 'Barlow Condensed', sans-serif; font-size: 28px; font-weight: 800; letter-spacing: 0.02em; line-height: 1; }
    .logo-top .logo-text { color: var(--white); }
    .logo-top .logo-text.green { color: var(--green); }
    .logo-bottom { font-family: 'Barlow Condensed', sans-serif; font-size: 12px; font-weight: 400; letter-spacing: 0.35em; color: var(--white); text-transform: uppercase; margin-top: 1px; padding-left: 2px; }
    .logo-bottom.green { color: var(--green); }

    .btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; font-family: 'Barlow Condensed', sans-serif; font-size: 16px; font-weight: 700; letter-spacing: 0.04em; border-radius: 4px; padding: 12px 28px; min-height: 48px; transition: all 0.22s ease; white-space: nowrap; }
    .btn-orange { background: var(--orange); color: #1C2321; }
    .btn-orange:hover { background: var(--orange-dark); transform: translateY(-1px); box-shadow: 0 4px 14px rgba(245,160,32,0.35); }
    .btn-green-outline { background: transparent; color: var(--green); border: 2px solid var(--green); }
    .btn-green-outline:hover { background: var(--green); color: var(--white); transform: translateY(-1px); }
    .btn-white-outline { background: transparent; color: var(--white); border: 2px solid var(--white); }
    .btn-white-outline:hover { background: var(--white); color: var(--green); }

    #top-bar { background: var(--green); color: var(--white); height: var(--topbar-h); display: flex; align-items: center; font-size: 12.5px; font-weight: 500; position: relative; z-index: 100; }
    #top-bar .container { display: flex; align-items: center; justify-content: space-between; width: 100%; gap: 16px; }
    .topbar-left { display: flex; align-items: center; gap: 20px; flex-wrap: wrap; }
    .topbar-left a { color: var(--white); display: flex; align-items: center; gap: 6px; opacity: 0.92; transition: opacity 0.18s; }
    .topbar-left a:hover { opacity: 1; }
    .topbar-left .sep { width: 1px; height: 14px; background: rgba(255,255,255,0.3); }
    .topbar-left svg { width: 13px; height: 13px; fill: currentColor; flex-shrink: 0; }
    .topbar-right { display: flex; align-items: center; gap: 14px; }
    .topbar-right a { color: var(--white); opacity: 0.85; transition: opacity 0.18s; display: flex; align-items: center; }
    .topbar-right a:hover { opacity: 1; }
    .topbar-right svg { width: 16px; height: 16px; fill: currentColor; }

    #main-nav { position: sticky; top: 0; z-index: 999; background: var(--white); border-bottom: 1px solid var(--border); height: var(--nav-h); display: flex; align-items: center; transition: box-shadow 0.25s ease; }
    #main-nav.scrolled { box-shadow: 0 2px 16px rgba(0,0,0,0.1); }
    #main-nav .container { display: flex; align-items: center; justify-content: space-between; width: 100%; gap: 24px; }
    .nav-logo { flex-shrink: 0; }
    .nav-links { display: flex; align-items: center; gap: 4px; flex: 1; justify-content: center; }
    .nav-links a { font-family: 'Barlow Condensed', sans-serif; font-size: 15px; font-weight: 600; letter-spacing: 0.04em; color: #222; padding: 8px 14px; border-radius: 4px; transition: color 0.18s, background 0.18s; text-transform: uppercase; }
    .nav-links a:hover, .nav-links a.active { color: var(--green); background: rgba(26,92,80,0.06); }
    .nav-actions { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }
    .nav-actions .btn { font-size: 13px; padding: 9px 18px; min-height: 40px; }

    .hamburger { display: none; flex-direction: column; justify-content: center; align-items: center; gap: 5px; width: 44px; height: 44px; border-radius: 4px; background: transparent; border: 1.5px solid var(--border); cursor: pointer; }
    .hamburger span { display: block; width: 22px; height: 2px; background: #333; border-radius: 2px; transition: all 0.25s ease; }
    .hamburger.open span:nth-child(1) { transform: rotate(45deg) translate(5px, 5px); }
    .hamburger.open span:nth-child(2) { opacity: 0; transform: scaleX(0); }
    .hamburger.open span:nth-child(3) { transform: rotate(-45deg) translate(5px, -5px); }

    .mobile-menu { display: none; position: fixed; top: calc(var(--topbar-h) + var(--nav-h)); left: 0; right: 0; bottom: 0; background: var(--white); z-index: 998; flex-direction: column; padding: 24px 20px; overflow-y: auto; border-top: 1px solid var(--border); }
    .mobile-menu.open { display: flex; }
    .mobile-menu a { font-family: 'Barlow Condensed', sans-serif; font-size: 22px; font-weight: 700; letter-spacing: 0.04em; color: #222; padding: 14px 0; border-bottom: 1px solid var(--border); text-transform: uppercase; }
    .mobile-menu a:hover { color: var(--green); }
    .mobile-menu .mobile-btns { display: flex; flex-direction: column; gap: 12px; margin-top: 28px; }
    .mobile-menu .mobile-btns .btn { width: 100%; justify-content: center; font-size: 16px; }

    .container { max-width: 1240px; margin: 0 auto; padding: 0 24px; }

    .page-header { background: var(--grey-bg); padding: 64px 0 40px; border-bottom: 1px solid var(--border); }
    .breadcrumb { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; font-family: 'Barlow Condensed', sans-serif; font-size: 13px; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: var(--grey-text); margin-bottom: 20px; }
    .breadcrumb a { color: var(--green); transition: opacity 0.18s; }
    .breadcrumb a:hover { opacity: 0.75; }
    .breadcrumb .sep { color: var(--border); }
    .page-h1 { font-family: 'Barlow Condensed', sans-serif; font-size: clamp(32px, 5.5vw, 56px); font-weight: 800; line-height: 1.05; color: var(--green); margin-bottom: 14px; }
    .page-sub { font-size: 16px; color: var(--grey-text); max-width: 640px; line-height: 1.65; }

    .pd-section { padding: 48px 0; }
    .pd-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 48px; align-items: start; }
    .pd-gallery { position: sticky; top: calc(var(--nav-h) + 24px); }
    .pd-spec { width: 100%; border-collapse: collapse; font-size: 14px; }
    .pd-spec th, .pd-spec td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid #e8e8e8; line-height: 1.45; }
    .pd-spec th { width: 38%; color: var(--green); font-weight: 600; background: #f6f8f7; }
    .pd-spec td { color: #444; }
    .pd-grid > * { min-width: 0; } /* wide size tables scroll inside their column instead of widening it */
    .pd-table-wrap { overflow-x: auto; margin: 8px 0; }
    .pd-size { border-collapse: collapse; font-size: 13px; min-width: 100%; }
    .pd-size th, .pd-size td { padding: 6px 8px; border: 1px solid #e8e8e8; text-align: center; white-space: nowrap; }
    .pd-size th { color: var(--green); background: #f6f8f7; font-weight: 600; }
    .pd-main-img-wrap { border: 1px solid var(--border); border-radius: 8px; overflow: hidden; background: var(--grey-bg); }
    .pd-main-img { width: 100%; height: 420px; object-fit: cover; display: block; }
    .pd-thumbs { display: flex; gap: 10px; margin-top: 12px; }
    .pd-thumb-btn { padding: 0; border: 0; background: none; cursor: pointer; line-height: 0; border-radius: 6px; }
    .pd-thumb { width: 80px; height: 80px; object-fit: cover; border-radius: 6px; border: 2px solid var(--border); cursor: pointer; opacity: 0.75; transition: opacity 0.18s, border-color 0.18s; }
    .pd-thumb:hover { opacity: 1; }
    .pd-thumb.active { opacity: 1; border-color: var(--green); }
    .pd-h2 { font-family: 'Barlow Condensed', sans-serif; font-size: 20px; font-weight: 800; color: var(--green); text-transform: uppercase; letter-spacing: 0.04em; margin: 28px 0 12px; }
    .pd-h2:first-child { margin-top: 0; }
    .pd-desc { font-size: 16px; line-height: 1.75; color: #444; }
    .pd-brands { display: flex; flex-wrap: wrap; gap: 8px; }
    .pd-brand { font-family: 'Barlow Condensed', sans-serif; font-size: 13px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--green); border: 1px solid var(--green); padding: 6px 14px; border-radius: 100px; background: rgba(26,92,80,0.06); }
    .pd-sizes { display: flex; flex-direction: column; gap: 8px; }
    .pd-sizes li { font-size: 14.5px; color: #444; padding-left: 22px; position: relative; line-height: 1.5; }
    .pd-sizes li::before { content: '✓'; position: absolute; left: 0; color: var(--orange); font-weight: 700; }
    .pd-cta { margin-top: 28px; }

    .related-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0; background: #fff; border-top: 1px solid #e8e8e8; border-left: 1px solid #e8e8e8; }
    .item-card { background: var(--white); padding: 0; overflow: hidden; position: relative; cursor: pointer; border-right: 1px solid #e8e8e8; border-bottom: 1px solid #e8e8e8; border-left: 3px solid transparent; transition: background 0.18s, border-left-color 0.18s; display: block; }
    .item-card:hover { background: rgba(26,92,80,0.05); border-left-color: var(--orange); }
    .item-img { width: 100%; height: 140px; object-fit: cover; display: block; transition: transform 0.3s; }
    .item-card:hover .item-img { transform: scale(1.04); }
    .item-body { padding: 1.2rem; }
    .item-name { font-family: 'Barlow Condensed', sans-serif; font-size: 0.9rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--green); margin-bottom: 6px; line-height: 1.3; }
    .item-detail { font-family: 'Inter', sans-serif; font-size: 0.82rem; color: var(--grey-text); line-height: 1.5; margin-bottom: 8px; }
    .item-brand { font-family: 'Barlow Condensed', sans-serif; font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--grey-text); border: 1px solid var(--border); padding: 3px 7px; border-radius: 3px; display: inline-block; background: var(--white); }

    .pd-back { margin-top: 8px; }

    .footer-grid { max-width: 1240px; margin: 0 auto; padding: 64px 24px 40px; display: grid; grid-template-columns: 1.4fr 1fr 1fr; gap: 48px; }
    .footer-brand p { color: rgba(255,255,255,0.72); font-size: 14px; line-height: 1.7; margin: 14px 0 20px; max-width: 340px; }
    .footer-social { display: flex; gap: 10px; }
    .footer-social a { width: 36px; height: 36px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.25); display: flex; align-items: center; justify-content: center; transition: all 0.2s; }
    .footer-social a:hover { background: var(--orange); border-color: var(--orange); transform: translateY(-2px); }
    .footer-social svg { width: 16px; height: 16px; fill: var(--white); }
    .footer-col-title { font-family: 'Barlow Condensed', sans-serif; font-size: 16px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--white); margin-bottom: 18px; }
    .footer-links { display: flex; flex-direction: column; gap: 10px; }
    .footer-links a { color: rgba(255,255,255,0.72); font-size: 14px; transition: color 0.18s, padding-left 0.18s; }
    .footer-links a:hover { color: var(--white); padding-left: 4px; }
    .footer-contact-list { display: flex; flex-direction: column; gap: 12px; list-style: none; }
    .footer-contact-list li { display: flex; align-items: flex-start; gap: 10px; font-size: 14px; color: rgba(255,255,255,0.72); }
    .footer-contact-list a { color: rgba(255,255,255,0.72); transition: color 0.18s; }
    .footer-contact-list a:hover { color: var(--white); }
    .footer-bottom { border-top: 1px solid rgba(255,255,255,0.12); padding: 20px 0; }
    .footer-bottom-inner { max-width: 1240px; margin: 0 auto; padding: 0 24px; display: flex; align-items: center; justify-content: space-between; gap: 20px; }
    .footer-bottom p { color: rgba(255,255,255,0.72); font-size: 13px; }
    .footer-bottom-links { display: flex; gap: 20px; }
    .footer-bottom-links a { color: rgba(255,255,255,0.72); font-size: 13px; transition: color 0.18s; }
    .footer-bottom-links a:hover { color: var(--white); }
    #footer { background: var(--green-dark); }

    @media (min-width: 993px) and (max-width: 1340px) { .nav-actions .btn-green-outline { display: none; } .nav-links a { padding: 8px 5px; } }
    @media (max-width: 992px) {
      .nav-links, .nav-actions { display: none; }
      .hamburger { display: flex; }
      .pd-grid { grid-template-columns: 1fr; }
      .pd-gallery { position: static; }
      .related-grid { grid-template-columns: repeat(2, 1fr); }
      .footer-grid { grid-template-columns: 1fr 1fr; gap: 40px; padding-bottom: 0; }
      .footer-brand { grid-column: 1 / -1; }
    }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation: none !important; transition: none !important; }
      html { scroll-behavior: auto; }
    }
    @media (max-width: 640px) {
      .topbar-left .sep { display: none; }
      .topbar-left a span { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
      .pd-main-img { height: 280px; }
      .pd-thumb { width: 64px; height: 64px; }
      .related-grid { grid-template-columns: repeat(2, 1fr); }
    }
    @media (max-width: 480px) {
      .related-grid { grid-template-columns: 1fr; }
      .footer-grid { grid-template-columns: 1fr; gap: 32px; }
      .footer-bottom-inner { flex-direction: column; text-align: center; }
      .footer-bottom-links { justify-content: center; }
    }
"""


def whole_phrases(name, detail, tails):
    """Meta description of up to 155 characters made of whole phrases of the detail line, never cut inside one.
    Picks the phrases that say the most that the name does not say."""
    text = re.sub(r"\s*\((?:article|item|order) no\.? [^)]*\)", "", detail, flags=re.I)
    # split at , ; : but not inside a number list ("2, 3, 4 core") or inside brackets
    parts = [x.strip() for x in re.split(r"(?<!\d)[,;:]\s+(?![^(]*\))|(?<=[A-Za-z²)]\d)[,;:]\s+(?![^(]*\))|(?<=\d)[;:]\s+(?![^(]*\))|(?<=\d), (?=[A-Z][A-Za-z])(?![^(]*\))", text) if x.strip()]
    # "M8, M12, M18 and M30" or "AW1 (..), AW2 (..) and AW3 (..)" is one list: keep it whole or leave it out
    code = re.compile(r"[A-Z][A-Za-z0-9-]*\d")
    for n in range(len(parts) - 1, 0, -1):
        if code.match(parts[n]) and code.match(parts[n - 1]) and re.search(r" (?:and|or) [A-Z][A-Za-z0-9-]*\d", parts[n]):
            parts[n - 1:n + 1] = [f"{parts[n - 1]}, {parts[n]}"]
    parts = parts[:9]
    words = lambda t: set(re.findall(r"[a-z0-9./²]+", t.lower()))
    best = (-1, 0, "")
    for nm in dict.fromkeys((name, re.sub(r"\s*\([^)]*\)$", "", name))):
        for pick in range(1, 2 ** len(parts)):
            chosen = [x for n, x in enumerate(parts) if pick >> n & 1]
            lead = f"{nm}: {', '.join(chosen)}."
            if len(lead + tails[-1]) > 155:
                continue
            new = words(" ".join(chosen)) - words(nm)
            score = sum(2 if re.search(r"\d", w) else 1 for w in new) + (nm == name)
            best = max(best, (score, -len(lead), lead))
    lead = best[2] or f"{name}."
    return lead + next((t for t in tails if len(lead + t) <= 155), tails[-1])


# In the page, not in cart.js or product.css: a cached old file must never leave the box unstyled or without its button.
OPTIONS_STYLE = """<style>
.pd-options{margin:26px 0 0;padding:20px;border:1px solid #cfd8d4;border-top:4px solid var(--green);border-radius:8px;background:#f6f8f7}
.pd-options .pd-h2{margin-top:0}
.pd-options-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.pd-field{display:flex;flex-direction:column;gap:6px;min-width:0;margin:0;padding:0;border:0;font-size:14px;font-weight:600;color:#1C2321}
.pd-field legend{padding:0;margin-bottom:6px}
.pd-field.wide{grid-column:1/-1}
.pd-picks{display:flex;flex-wrap:wrap;gap:8px}
.pd-pick{position:relative;cursor:pointer}
.pd-pick[hidden]{display:none}
.pd-pick input{position:absolute;opacity:0;width:100%;height:100%;margin:0;cursor:pointer}
.pd-pick span{display:flex;align-items:center;gap:8px;min-height:44px;min-width:44px;box-sizing:border-box;justify-content:center;padding:6px 14px;border:1px solid #8a9490;border-radius:4px;background:#fff;font-size:16px;font-weight:400}
.pd-pick i{width:18px;height:18px;border:1px solid #8a9490;border-radius:50%}
.pd-pick input:checked+span{border-color:var(--green);background:var(--green);color:#fff;font-weight:600}
.pd-pick input:focus-visible+span{outline:3px solid var(--orange);outline-offset:2px}
.pd-options select,.pd-options input[type=number]{box-sizing:border-box;width:100%;height:46px;padding:0 10px;border:1px solid #8a9490;border-radius:4px;background:#fff;color:#1C2321;font:inherit;font-size:16px;font-weight:400}
.pd-options input[type=number]{width:84px;text-align:right;appearance:textfield;-moz-appearance:textfield}
.pd-options input[type=number]::-webkit-inner-spin-button,.pd-options input[type=number]::-webkit-outer-spin-button{-webkit-appearance:none;margin:0}
.pd-options-btns{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin-top:18px}
.pd-options .btn{width:100%;padding-left:8px;padding-right:8px;white-space:normal}
.pd-options-type{margin:14px 0 0;font-size:15px;color:#1C2321}
.pd-options-note{margin:10px 0 0;padding:10px 12px;border-left:4px solid var(--orange);background:#fff3dc;font-size:15px;line-height:1.45;color:#1C2321}
.pd-options-note:empty{display:none}
.pd-options[data-only-qty]{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 16px}
.pd-options[data-only-qty] .pd-h2{margin:0}
.pd-options[data-only-qty] .pd-qty{flex-direction:row;align-items:center;gap:10px}
.pd-options[data-only-qty] .pd-options-grid{display:block;margin-left:auto}
@media(max-width:480px){.pd-options-grid{grid-template-columns:minmax(0,1fr)}}
.pd-options[data-only-qty] .pd-options-btns{flex:1 1 100%;margin-top:0}
.pd-docs{margin-top:28px}
</style>"""

OPTIONS_SCRIPT = """<script>
function pickedOption(f) { return f.value || f.querySelector('input:checked').value; }
/* Only types the maker lists: each dropdown shows what exists for the choices before it. */
function fitOptions(box) {
  var types = JSON.parse(box.getAttribute('data-types') || 'null'), key = '', changed = [];
  if (!types) return;
  [].forEach.call(box.querySelectorAll('[data-option]'), function (f) {
    var picks = [].slice.call(f.querySelectorAll('input')), now = pickedOption(f);
    f.all = f.all || (picks.length ? picks : [].slice.call(f.options)).map(function (o) { return o.value; });
    f.first = f.first || now;
    var made = f.all.filter(function (c, i) { return Object.keys(types).some(function (k) { return (k + '.').indexOf(key + i + '.') === 0; }); });
    var keep = [now, f.first, made[0]].filter(function (c) { return made.indexOf(c) > -1; })[0];
    if (keep !== now) changed.push('Not available: ' + now + ' with these choices. ' + f.getAttribute('data-option') + ' changed to ' + keep + '.');
    if (picks.length) {
      picks.forEach(function (o) { o.parentNode.hidden = made.indexOf(o.value) < 0; o.checked = o.value === keep; });
    } else {
      f.textContent = '';
      made.forEach(function (c) { f.add(new Option(c, c)); });
      f.value = keep;
    }
    key += f.all.indexOf(keep) + '.';
  });
  box.querySelector('.pd-options-type b').textContent = types[key.slice(0, -1)];
  box.querySelector('.pd-options-note').textContent = changed.join(' ');
}
function quoteOptions(btn, toList) {
  var box = btn.closest('.pd-options'), name = box.getAttribute('data-name');
  var picked = [].map.call(box.querySelectorAll('[data-option]'), function (f) { return f.getAttribute('data-option') + ': ' + pickedOption(f); });
  var type = box.querySelector('.pd-options-type');
  if (type) picked.push(type.textContent);
  var qty = Math.min(99999, Math.max(1, Math.round(Number(box.querySelector('input[type=number]').value)) || 1));
  var unit = box.getAttribute('data-unit');
  if (toList) addToCart(name + (picked.length ? ' (' + picked.join(', ') + ')' : ''), '', qty, unit);
  else openWA([name].concat(picked, 'Quantity: ' + qty + (unit ? ' ' + unit : '')).join('\\n'));
}
</script>"""


COLOURS = {"black": "#111", "white": "#fff", "red": "#c62828", "yellow": "#fdd835", "blue": "#1565c0", "green": "#2e7d32", "orange": "#ef6c00",
           "silver": "#c0c0c0", "grey": "#808080", "light grey": "#d3d3d3", "green/yellow": "linear-gradient(90deg,#2e7d32 50%,#fdd835 50%)"}


PHOTO_SCRIPT = """<script>
/* The main picture follows the choice; a choice without its own photo shows the first picture again. */
function showPhoto(box) {
  var photos = JSON.parse(box.getAttribute('data-photos')), img = document.getElementById('mainImg');
  box.mainPhoto = box.mainPhoto || img.getAttribute('src');
  var src = box.mainPhoto;
  [].forEach.call(box.querySelectorAll('[data-option]'), function (f) {
    src = photos[f.getAttribute('data-option') + '|' + pickedOption(f)] || src;
  });
  img.setAttribute('src', src);
  [].forEach.call(document.querySelectorAll('.pd-thumb'), function (t) { t.classList.toggle('active', t.getAttribute('src') === src); });
}
(function (box) {
  box.addEventListener('change', function (e) { if (e.target.type !== 'number') showPhoto(box); });
  showPhoto(box);
})(document.querySelector('.pd-options'));
</script>"""


def options_html(name, options, unit, types, brand, photos):
    """The quote box: choices (product_options.py), quantity, WhatsApp and quote list buttons."""
    fields = []      # (html, needs the full width)
    for n, (label, choices, first) in enumerate(options):
        if len(choices) <= 5:                    # a few choices: buttons to tap; more: a dropdown
            picks = "".join(
                f'<label class="pd-pick"><input type="radio" name="pd-option-{n}" value="{esc(c)}"{" checked" if c == first else ""}><span>'
                + (f'<i style="background:{COLOURS[c.lower()]}"></i>' if label == "Colour" and c.lower() in COLOURS else "")
                + f"{esc(c)}</span></label>" for c in choices)
            fields.append((f'<fieldset class="pd-field" data-option="{esc(label)}"><legend>{esc(label)}</legend><div class="pd-picks">{picks}</div></fieldset>',
                           sum(len(c) + 5 for c in choices) > 22))
        else:
            fields.append((f'<label class="pd-field">{esc(label)}<select data-option="{esc(label)}">'
                           + "".join(f'<option{" selected" if c == first else ""}>{esc(c)}</option>' for c in choices) + "</select></label>",
                           max(map(len, choices)) > 24))
    fields.append((f'<label class="pd-field pd-qty">Quantity{f' ({unit})' if unit else ''}<input type="number" min="1" step="1" value="1" max="99999" inputmode="numeric" oninput="this.value=this.value.slice(0,5)"></label>', False))
    grid, alone = "", True                       # a half-width field with no partner beside it gets the full width
    for n, (field, wide) in enumerate(fields):
        if not wide and alone:
            wide = n + 1 == len(fields) or fields[n + 1][1]
            alone = wide
        else:
            alone = True
        grid += field.replace('class="pd-field', 'class="pd-field wide', 1) if wide else field
    codes = {".".join(str(choices.index(c)) for c, (_, choices, _) in zip(combo, options)): code for combo, code in types.items()}
    data = f' data-types="{esc(json.dumps(codes, separators=(",", ":")))}" onchange="fitOptions(this)"' if codes else ""
    type_html = f'<p class="pd-options-type" aria-live="polite">{esc(brand)} type: <b>{esc(types[tuple(first for *_, first in options)])}</b></p><p class="pd-options-note" role="status"></p>' if codes else ""
    for (label, choice), path in photos.items():
        if not (ROOT / path).exists() or not any(label == l and choice in cs for l, cs, _ in options):
            raise SystemExit(f"PHOTOS: {name}: {label} / {choice}: no such file or choice ({path})")
    photo_json = json.dumps({f"{l}|{c}": f"../{path}" for (l, c), path in photos.items()})
    photo_data = f' data-photos="{esc(photo_json)}"' if photos else ""
    return (f'{OPTIONS_STYLE}\n        <div class="pd-options" data-name="{esc(html.unescape(name))}" data-unit="{unit}"{data}{photo_data}{"" if options else " data-only-qty"}>'
            f'<h2 class="pd-h2">{"Choose Your Options" if options else "Request a Quote"}</h2>'
            f'<div class="pd-options-grid">{grid}</div>{type_html}'
            f'<div class="pd-options-btns"><button type="button" class="btn btn-orange" onclick="quoteOptions(this)">Request a Quote via WhatsApp</button>'
            f'<button type="button" class="btn btn-green-outline" onclick="quoteOptions(this, true)">+ Add to Quote List</button></div></div>\n        {OPTIONS_SCRIPT}'
            + ("\n        <script>fitOptions(document.querySelector('.pd-options'));</script>" if codes else "")
            + (f"\n        {PHOTO_SCRIPT}" if photos else ""))


def render(product):
    cat = CATEGORIES[product["category"]]
    name = product["name"]
    slug = product["slug"]
    wa_name = product["wa_name"]
    # inside a JavaScript string in an HTML attribute; the data holds some names already HTML-escaped
    wa_js = html.escape(html.unescape(wa_name).replace("\\", "\\\\").replace("'", "\\'"), quote=True)
    status = brand_status(product)
    brands = display_brands(product)
    description = clean_description(product)
    sizes = clean_sizes(product)
    main_img = f"assets/images/products/{product['image']}"
    # Creative Commons photos must credit title, author, source and licence on the page.
    credit = product.get("image_credit")
    # Inline style so pages without a credit stay byte-identical (no shared CSS change).
    credit_html = (
        f'\n        <p class="pd-img-credit" style="font-size:12px;color:#666;margin:8px 0 0;line-height:1.4">'
        f'Main photo: <a href="{esc(credit["source"])}" rel="noopener nofollow" target="_blank" style="color:inherit">'
        f'&ldquo;{esc(credit["title"])}&rdquo;</a> by {esc(credit["author"])}, licensed '
        f'<a href="{esc(credit["license_url"])}" rel="noopener nofollow license" target="_blank" style="color:inherit">{esc(credit["license"])}</a>. '
        f'{esc(credit.get("note", ""))}</p>'
        if credit else ""
    )
    drawn = product["image"].startswith("draw-")
    if drawn:
        credit_html = ('\n        <p class="pd-img-credit" style="font-size:12px;color:#666;margin:8px 0 0;line-height:1.4">'
                       'Drawing of the product type, not a photo. Ask us for a photo or datasheet.</p>')
    og_img_w, og_img_h = img_size(main_img)
    # A branded 1200x630 share card, when one exists, replaces the product photo in og/twitter tags.
    og_card = f"assets/images/og/{slug}.jpg"
    if (ROOT / og_card).exists():
        og_img, og_w, og_h = og_card, 1200, 630
    else:
        og_img, og_w, og_h = main_img, og_img_w, og_img_h
    extra1 = f"assets/images/products/extra/{slug}-2.webp"
    extra2 = f"assets/images/products/extra/{slug}-3.webp"
    # Only photos that differ: main() seeds missing extra photos as copies of the main one.
    gallery = []
    for g in (main_img,) if drawn else (main_img, extra1, extra2):
        if (ROOT / g).exists() and all((ROOT / g).read_bytes() != (ROOT / k).read_bytes() for k in gallery):
            gallery.append(g)
    thumbs_html = ""
    if len(gallery) > 1:
        show = ("var i=this.firstElementChild;document.getElementById('mainImg').src=i.src;"
                "document.querySelectorAll('.pd-thumb').forEach(t=>t.classList.toggle('active',t===i));")
        thumbs = []
        for n, g in enumerate(gallery, 1):
            w, h = img_size(g)
            thumbs.append(f'          <button type="button" class="pd-thumb-btn" aria-label="Show photo {n} of {len(gallery)}" onclick="{show}">'
                          f'<img class="pd-thumb{" active" if n == 1 else ""}" src="../{g}" alt="" width="{w}" height="{h}" loading="lazy"></button>\n')
        thumbs_html = '<div class="pd-thumbs">\n' + "".join(thumbs) + "        </div>"
    page_url = f"{SITE_URL}/products/{slug}.html"

    # "<Product> – <Type> Supplier UAE | Buildora", max 60 chars. Falls back to
    # shorter forms; never ends in an ellipsis.
    # A maker-data title in the product data wins over the hand-written one.
    top_title, top_desc = SEO_TOP_PAGES.get(slug, ("", "")) if not product.get("seo_title") else ("", "")
    for title_raw in (
        *([top_title] if top_title else []),
        *([product["seo_title"]] if product.get("seo_title") else []),
        f"{name} – {cat['title']} Supplier UAE | Buildora",
        f"{name} Supplier UAE | Buildora",
        f"{name} | Buildora",
    ):
        if len(title_raw) <= 60:
            break
    else:
        title_raw = f"{name[:60 - len(' | Buildora')].rsplit(' ', 1)[0].rstrip(' ,&-')} | Buildora"
    title = esc(title_raw)

    detail = product["detail"].strip().rstrip(".")
    lead = detail if name.lower() in detail.lower() else f"{name}: {detail}"
    brand_clause = f" Brands: {', '.join(brands)}." if brands else ""
    # Meta description 150-155 chars, unique per page (the lead names the product).
    # Only wording already on the site is used to reach the length.
    full_desc = ""
    bodies = (f"{lead}.{brand_clause}", f"{lead}.")
    tails = (
        " Request a quote from Buildora Materials, Ajman, with UAE delivery.",
        " Request a quote from Buildora Materials, Ajman.",
        " Quote from Buildora Materials, Ajman.",
        " Quote from Buildora, Ajman.",
    )
    mids = ("", f" {cat['title']} supplier in Ajman, UAE.", f" {cat['title']} for UAE contractors.")
    options = [b + m + t for b in bodies for m in mids for t in tails]
    fit = [o for o in options if 150 <= len(o) <= 155]
    under = [o for o in options if len(o) < 150]
    if fit:
        full_desc = fit[0]
    elif under:
        full_desc = max(under, key=len)
    else:  # lead alone is too long: keep only whole phrases that fit
        full_desc = whole_phrases(name, detail, tails)
    meta_desc = esc(top_desc or full_desc)
    robots = ("index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"
              if is_indexed(product) else "noindex, follow")

    # A price of 0 in the data means "not known", not "free": treat it as no price
    # so the page shows no AED 0 and the schema gets no offers with price 0.
    price = None if is_range_page(product) else (product.get("price") or None)
    unit = product.get("unit")

    # Every page gets Product markup. Offers are added only when a real single
    # price exists; range pages and unpriced pages carry none.
    json_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": name,
        "description": description,
        "image": [f"{SITE_URL}/{g}" for g in gallery],
        "category": cat["title"],
        "url": page_url,
    }
    if brands and status != "generic":
        # Google's Product structured data wants exactly one brand, not a list
        # (an array reads as "Duplicate field 'brand'"). The page still shows
        # every brand chip; schema gets the first.
        json_ld["brand"] = {"@type": "Brand", "name": brands[0]}
    if product.get("ref"):
        json_ld["sku"] = json_ld["mpn"] = product["ref"]
    if price is not None:
        json_ld["offers"] = {
            "@type": "Offer",
            "priceCurrency": "AED",
            "price": price,
            "url": page_url,
        }
    product_ld_script = (
        f"<script type=\"application/ld+json\">\n  {json.dumps(json_ld, indent=2)}\n  </script>\n  "
        if json_ld is not None else ""
    )
    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": f"{SITE_URL}/products.html"},
            {"@type": "ListItem", "position": 3, "name": cat["title"], "item": f"{SITE_URL}/categories/{product['category']}.html"},
            {"@type": "ListItem", "position": 4, "name": name, "item": page_url},
        ],
    }

    if brands:
        brands_html = "".join(f'<span class="pd-brand">{esc(b)}</span>' for b in brands)
        if status == "generic":
            brands_html += '<span class="pd-brand">Other brands on request</span>'
    else:
        brands_html = f'<span class="pd-brand">{esc(BRAND_ON_REQUEST)}</span>'
    # A new address for every new cart.js: the quote box needs the version it was made with, not a cached old one.
    quote_box = in_sitemap(product)   # every page open to Google has the owner's layout (PRODUCT-PAGE-STANDARD 2.1)
    cart_v = "?v=" + hashlib.sha256((ROOT / "js/cart.js").read_bytes()).hexdigest()[:8] if quote_box else ""
    brands = [b for b in brands if b != "General"] if quote_box else brands
    if quote_box and brands and any(b.lower() not in f"{name} {sizes}".lower() for b in brands):   # this layout has no Available Brands section
        sizes = [f"Brand{'s' if len(brands) > 1 else ''}: {', '.join(brands)}", *sizes]
    sizes_html = "".join(f"<li>{esc(s)}</li>" for s in sizes)
    # Datasheet-sourced products: every line is "Label: value", so show a spec table.
    spec_html = ('<table class="pd-spec">' + "".join(
        f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in (x.split(": ", 1) for x in sizes)) + "</table>"
        if product.get("ref") or product.get("spec_table") else f'<ul class="pd-sizes">{sizes_html}</ul>')
    extra = ENRICHMENT.get(slug, {})
    if slug in LIBRARY_PDF and not extra.get("submittal"):
        extra = {**extra, "submittal": f"/assets/submittals/{LIBRARY_PDF[slug]}", "submittal_docs": "the manufacturer's own pages"}
    cert = approvals.certificate(slug)
    if cert:                                      # the owner's place for proof: the Specifications section
        cert = f"{esc(cert)}. Other types and sizes are not covered."
        spec_html = (spec_html.removesuffix("</table>") + f"<tr><th>Certificate</th><td>{cert}</td></tr></table>" if spec_html.endswith("</table>")
                     else spec_html.removesuffix("</ul>") + f"<li>Certificate: {cert}</li></ul>")
    enrich_html = ""
    if extra.get("size_table"):
        head, rows = extra["size_table"]
        enrich_html += ('<h2 class="pd-h2">Sizes and Ratings</h2><div class="pd-table-wrap"><table class="pd-size"><thead><tr>'
                        + "".join(f"<th>{esc(h)}</th>" for h in head) + "</tr></thead><tbody>"
                        + "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
                        + f'</tbody></table></div><p class="pd-desc">{esc(extra.get("size_table_note", ""))}</p>')
    if extra.get("applications"):
        enrich_html += ('<h2 class="pd-h2">Applications</h2><ul class="pd-sizes">'
                        + "".join(f"<li>{esc(a)}</li>" for a in extra["applications"]) + "</ul>")
    if extra.get("standards"):
        enrich_html += ('<h2 class="pd-h2">Standards</h2><ul class="pd-sizes">'
                        + "".join(f"<li>{esc(a)}</li>" for a in extra["standards"]) + "</ul>")
    if extra.get("notes"):
        enrich_html += ('<h2 class="pd-h2">Technical Notes</h2><ul class="pd-sizes">'
                        + "".join(f"<li>{esc(a)}</li>" for a in extra["notes"]) + "</ul>")
    if extra.get("hub"):                          # (href, text): the brand hub page (SEO-STANDARD 2.5)
        enrich_html += f'<p class="pd-desc"><a href="{esc(extra["hub"][0])}">{esc(extra["hub"][1])}</a></p>'
    if extra.get("see_also"):                     # [(slug, why)]: links between stocked items and their range page
        names = {p["slug"]: p["name"] for p in PRODUCTS}
        enrich_html += ('<h2 class="pd-h2">See Also</h2><ul class="pd-sizes">'
                        + "".join(f'<li>{esc(why)}: <a href="{esc(s)}.html">{esc(names[s])}</a></li>' for s, why in extra["see_also"])
                        + "</ul>")
    if extra.get("datasheet"):
        enrich_html += f'<p class="pd-desc"><a href="{esc(extra["datasheet"])}">Download the datasheet (PDF)</a></p>'
    submittal_html = ""
    if extra.get("submittal"):
        # the PDF covers one maker: on a page with several, its listing would seem to cover the others
        proof = [] if len(product.get("brands") or []) > 1 and "This PDF covers" in extra.get("submittal_docs", "") else approvals.cell(Path(extra["submittal"]).name)
        if proof:
            text = ("<br>".join(esc(x) + "." for x in proof)
                    + "<br><small>Checked 24 December 2026. A maker on a list is not an approval of the product: "
                      "the project engineer and the authority decide.</small>")
            if spec_html.endswith("</table>"):
                spec_html = spec_html.removesuffix("</table>") + f"<tr><th>UAE listing</th><td>{text}</td></tr></table>"
            else:
                spec_html = spec_html.removesuffix("</ul>") + f"<li>UAE listing: {text}</li></ul>"
        sub_file = ROOT / extra["submittal"].lstrip("/")
        assert sub_file.exists(), f"Missing submittal {sub_file} for {slug}"
        sub_mb = sub_file.stat().st_size / 1e6
        enrich_html += ('<h2 class="pd-h2">Technical Submittal</h2>'
                        '<p class="pd-desc">Ready-to-submit document for consultant approval: product data, standards, '
                        f'technical notes, approval stamp boxes and {extra.get("submittal_docs", "the original Legrand datasheets")}'
                        f'{" and certificates" if extra.get("standards") and any("certificate" in x.lower() for x in extra["standards"]) else ""}. '
                        'See all <a href="../technical-submittals/">technical submittals</a>.</p>')
        submittal_html = (f'\n          <a class="btn btn-green-outline" href="..{esc(extra["submittal"])}" download '
                          f'style="margin-top:12px">Download Technical Submittal (PDF, {sub_mb:.1f} MB)</a>')

    related_html = ""
    for r in related_products(product):
        r_brands = display_brands(r)
        # Cards on other pages carry no credit line, so CC-licensed photos stay on their own page only.
        r_img = f"assets/images/products/{r.get('card_image', r['image'])}"
        r_w, r_h = img_size(r_img)
        related_html += f"""
        <a class="item-card" href="{esc(r['slug'])}.html">
          <img class="item-img" src="../{esc(r_img)}" alt="{esc(r['name'])}" loading="lazy" width="{r_w}" height="{r_h}">
          <div class="item-body">
            <div class="item-name">{esc(r['name'])}</div>
            <div class="item-detail">{esc(r['detail'])}</div>
            <span class="item-brand">{esc(' · '.join(r_brands) if r_brands else 'Brand on request')}</span>
          </div>
        </a>"""

    if quote_box:   # the WhatsApp button is in the box; without .pd-cta, cart.js adds no second quote list button
        choice_html = options_html(wa_name, product_options(slug, sizes, ENRICHMENT.get(slug, {})), quote_unit(product, slug in ENRICHMENT), TYPES.get(slug, {}), brands[0] if brands else "", PHOTOS.get(slug, {}))
        cta_html = f'<div class="pd-docs">{submittal_html}\n        </div>' if submittal_html else ''
    else:
        choice_html = f'''<h2 class="pd-h2">Available Brands</h2>
        <div class="pd-brands">{brands_html}</div>'''
        cta_html = f'''<div class="pd-cta">
          <button class="btn btn-orange" onclick="openWA('{wa_js}')">Request a Quote via WhatsApp</button>{submittal_html}
        </div>'''

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{title}</title>
  <meta name="description" content="{meta_desc}"/>
  <meta name="robots" content="{robots}"/>
  <meta name="author" content="Buildora Materials Trading LLC"/>
  <meta name="geo.region" content="{GEO_REGION}"/>
  <meta name="geo.placename" content="{ADDRESS_SHORT}"/>
  <link rel="icon" href="/favicon.ico" sizes="any"/>
  <link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml"/>
  <link rel="apple-touch-icon" href="/assets/images/apple-touch-icon.png"/>
  <link rel="canonical" href="{SITE_URL}/products/{canonical_slug(product)}.html"/>

  <meta property="og:title" content="{esc(name)} | Buildora Materials"/>
  <meta property="og:description" content="{meta_desc}"/>
  <meta property="og:url" content="{page_url}"/>
  <meta property="og:type" content="product"/>
  <meta property="og:site_name" content="Buildora Materials"/>
  <meta property="og:locale" content="en_AE"/>
  <meta property="og:image" content="{SITE_URL}/{og_img}"/>
  <meta property="og:image:width" content="{og_w}"/>
  <meta property="og:image:height" content="{og_h}"/>
  <meta property="og:image:alt" content="{esc(name)} — Buildora Materials"/>

  <meta name="twitter:card" content="summary_large_image"/>
  <meta name="twitter:title" content="{esc(name)} | Buildora Materials"/>
  <meta name="twitter:description" content="{meta_desc}"/>
  <meta name="twitter:image" content="{SITE_URL}/{og_img}"/>

  {product_ld_script}<script type="application/ld+json">
  {json.dumps(breadcrumb_ld, indent=2)}
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,400;0,600;0,700;0,800;1,700;1,800&family=Inter:wght@300;400;500;600;700&display=swap" onload="this.onload=null;this.rel='stylesheet'"/><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,400;0,600;0,700;0,800;1,700;1,800&family=Inter:wght@300;400;500;600;700&display=swap"/></noscript>

  <style>{STYLE}</style>

  <script type="text/javascript">
    (function(c,l,a,r,i,t,y){{
        c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};
        var go=function(){{t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}};
        var idle=function(){{c.requestIdleCallback?c.requestIdleCallback(go,{{timeout:3000}}):setTimeout(go,1500)}};
        l.readyState==="complete"?idle():c.addEventListener("load",idle);
    }})(window, document, "clarity", "script", "y3p3wafwv8");
  </script>
</head>
<body>
<a href="#main-content" class="skip-link">Skip to main content</a>
<header>
<!-- TOP BAR -->
<div id="top-bar">
  <div class="container">
    <div class="topbar-left">
      <a href="{MAPS_URL}" target="_blank" rel="noopener">
        <svg viewBox="0 0 16 16"><path d="M8 1a5 5 0 0 1 5 5c0 3.5-5 9-5 9S3 9.5 3 6a5 5 0 0 1 5-5zm0 3a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/></svg>
        <span>{ADDRESS_SHORT}</span>
      </a>
      <div class="sep"></div>
      <a href="tel:+971501018048">
        <svg viewBox="0 0 16 16"><path d="M3.6 1.6a1.2 1.2 0 0 0-1.7 0L1 2.5C.3 3.2 0 4.1 0 5.1c0 2.1 1.2 4.6 3.2 6.6S8.8 15 11 15c1 0 2-.3 2.7-1l.8-.9a1.2 1.2 0 0 0 0-1.7l-2-2a1.2 1.2 0 0 0-1.7 0l-.6.6a5.6 5.6 0 0 1-3.2-3.2l.6-.6a1.2 1.2 0 0 0 0-1.7z"/></svg>
        <span>+971 50 101 8048</span>
      </a>
      <div class="sep"></div>
      <a href="mailto:info@buildoramaterials.com">
        <svg viewBox="0 0 16 16"><path d="M2 3h12a1 1 0 0 1 1 1v8a1 1 0 0 1-1 1H2a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm0 1.5V4l6 4 6-4v.5L8 8.5z"/></svg>
        <span>info@buildoramaterials.com</span>
      </a>
    </div>
    <div class="topbar-right">
      <a href="https://facebook.com/buildoramaterials" target="_blank" rel="noopener" aria-label="Facebook">
        <svg viewBox="0 0 24 24"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
      </a>
      <a href="https://instagram.com/buildoramaterials" target="_blank" rel="noopener" aria-label="Instagram">
        <img src="../assets/images/instagram.svg" alt="Instagram" width="16" height="16" style="display:block;border-radius:3px;">
      </a>
      <a href="https://linkedin.com/company/buildoramaterials" target="_blank" rel="noopener" aria-label="LinkedIn">
        <svg viewBox="0 0 24 24"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/></svg>
      </a>
      <a href="https://wa.me/971501018048" target="_blank" rel="noopener" aria-label="WhatsApp">
        <svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg>
      </a>
    </div>
  </div>
</div>

<!-- NAV -->
<nav id="main-nav" role="navigation" aria-label="Main navigation">
  <div class="container">
    <a href="/" class="nav-logo" aria-label="Buildora Materials home">
      <img src="../assets/images/buildora-logo.svg" alt="Buildora Materials" width="248" height="48" style="display:block;">
    </a>
    <div class="nav-links" role="menubar">
      <a href="/" role="menuitem">Home</a>
      <a href="../about.html" role="menuitem">About</a>
      <a href="../products.html" class="active" role="menuitem">Products</a>
      <a href="../brands.html" role="menuitem">Brands</a>
      <a href="../why-us.html" role="menuitem">Why Us</a>
      <a href="../contact.html" role="menuitem">Contact</a>
    </div>
    <div class="nav-actions">
      <a href="/technical-submittals/" class="btn btn-green-outline">Technical Submittals</a>
      <a href="../contact.html" class="btn btn-orange">Get a Quote</a>
    </div>
    <button class="hamburger" id="hamburger-btn" aria-label="Toggle menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</nav>
</header>

<!-- MOBILE MENU -->
<div class="mobile-menu" id="mobile-menu" role="dialog" aria-label="Mobile navigation">
  <a href="/">Home</a>
  <a href="../about.html">About</a>
  <a href="../products.html">Products</a>
  <a href="../brands.html">Brands</a>
  <a href="../why-us.html">Why Us</a>
  <a href="../contact.html">Contact</a>
  <div class="mobile-btns">
    <a href="/technical-submittals/" class="btn btn-green-outline">Technical Submittals</a>
    <a href="../contact.html" class="btn btn-orange">Get a Quote</a>
  </div>
</div>

<main id="main-content">
<!-- PAGE HEADER -->
<div class="page-header">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/">Home</a>
      <span class="sep" aria-hidden="true">/</span>
      <a href="../products.html">Products</a>
      <span class="sep" aria-hidden="true">/</span>
      <a href="../categories/{esc(product['category'])}.html">{esc(cat['title'])}</a>
      <span class="sep" aria-hidden="true">/</span>
      <span>{esc(name)}</span>
    </nav>
    <h1 class="page-h1">{esc(name)}</h1>
    <p class="page-sub">{esc(product['detail'])}</p>
  </div>
</div>

<!-- PRODUCT DETAIL -->
<div class="pd-section">
  <div class="container">
    <div class="pd-grid">

      <div class="pd-gallery">
        <div class="pd-main-img-wrap">
          <img class="pd-main-img" id="mainImg" src="../{main_img}" alt="{esc(name)}" width="{og_img_w}" height="{og_img_h}">
        </div>
        {thumbs_html}{credit_html}
      </div>

      <div class="pd-info">
        {f'<div class="pd-price">AED {price}{f" / {esc(unit)}" if unit else ""}</div>' if price is not None else ('<div class="pd-price">Price on request</div>' if is_range_page(product) else '')}

        <h2 class="pd-h2">Description</h2>
        <p class="pd-desc">{esc(description)}</p>
        <p class="pd-desc">See all products in <a href="../categories/{esc(product['category'])}.html">{esc(cat['title'])}</a>.</p>
        {f'<p class="pd-desc"><a href="{BLOG_GUIDE_BY_SLUG[slug][0]}">Read our guide: {esc(BLOG_GUIDE_BY_SLUG[slug][1])} &rarr;</a></p>' if slug in BLOG_GUIDE_BY_SLUG else ''}

        {choice_html}

        <h2 class="pd-h2">Available Sizes / Specifications</h2>
        {spec_html}
        {enrich_html}

        {cta_html}
      </div>

    </div>
  </div>
</div>

<!-- RELATED PRODUCTS -->
<div class="pd-section" style="padding-top:0;">
  <div class="container">
    <h2 class="pd-h2">Related Products</h2>
    <div class="related-grid">{related_html}
    </div>
    <div class="pd-back">
      <a href="../categories/{esc(product['category'])}.html" class="btn btn-green-outline">← Back to {esc(cat['title'])}</a>
    </div>
  </div>
</div>

</main>

<!-- FOOTER -->
<footer id="footer" aria-label="Site footer">
  <div class="footer-grid">
    <div class="footer-brand">
      <a href="/" aria-label="Buildora Materials home">
        <img src="../assets/images/buildora-logo-light.svg" alt="Buildora Materials" width="248" height="48" loading="lazy" style="display:block;">
      </a>
      <p>Your B2B building materials supplier in Ajman, delivering across the UAE. 21 product categories. 50+ global brands. One partner for every phase of your project.</p>
      <div class="footer-social">
        <a href="https://facebook.com/buildoramaterials" target="_blank" rel="noopener" aria-label="Facebook">
          <svg viewBox="0 0 24 24"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
        </a>
        <a href="https://instagram.com/buildoramaterials" target="_blank" rel="noopener" aria-label="Instagram">
          <img src="../assets/images/instagram.svg" alt="Instagram" width="16" height="16" style="display:block;border-radius:3px;">
        </a>
        <a href="https://linkedin.com/company/buildoramaterials" target="_blank" rel="noopener" aria-label="LinkedIn">
          <svg viewBox="0 0 24 24"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/></svg>
        </a>
        <a href="https://wa.me/971501018048" target="_blank" rel="noopener" aria-label="WhatsApp">
          <svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413z"/></svg>
        </a>
      </div>
    </div>
    <div class="footer-col">
      <div class="footer-col-title">Quick Links</div>
      <nav class="footer-links" aria-label="Footer navigation">
        <a href="/">Home</a>
        <a href="../about.html">About Us</a>
        <a href="../products.html">Products</a>
        <a href="../brands.html">Our Brands</a>
        <a href="../why-us.html">Why Buildora</a>
        <a href="../contact.html">Contact Us</a>
        <a href="/technical-submittals/">Technical Submittals</a>
      </nav>
    </div>
    <div class="footer-col">
      <div class="footer-col-title">Contact</div>
      <ul class="footer-contact-list">
        <li><span>📍</span><span>{ADDRESS_SHORT}</span></li>
        <li><span>📞</span><a href="tel:+971501018048">+971 50 101 8048</a></li>
        <li><span>✉</span><a href="mailto:info@buildoramaterials.com">info@buildoramaterials.com</a></li>
        <li><span>🌐</span><a href="https://buildoramaterials.com/" target="_blank" rel="noopener">buildoramaterials.com</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="footer-bottom-inner">
      <p>&copy; 2026 Buildora Materials Trading. All rights reserved.</p>
      <div class="footer-bottom-links">
        <a href="../privacy.html">Privacy Policy</a>
        <a href="../sitemap.xml">Sitemap</a>
      </div>
    </div>
  </div>
</footer>

<script>
(function () {{
  'use strict';

  var hamburger = document.getElementById('hamburger-btn');
  var mobileMenu = document.getElementById('mobile-menu');
  var menuOpen = false;

  function openMob() {{
    menuOpen = true;
    hamburger.classList.add('open');
    mobileMenu.classList.add('open');
    hamburger.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  }}
  function closeMob() {{
    menuOpen = false;
    hamburger.classList.remove('open');
    mobileMenu.classList.remove('open');
    hamburger.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  }}
  hamburger.addEventListener('click', function () {{
    if (menuOpen) {{ closeMob(); }} else {{ openMob(); }}
  }});
  mobileMenu.querySelectorAll('a').forEach(function (link) {{
    link.addEventListener('click', function () {{ if (menuOpen) closeMob(); }});
  }});
  document.addEventListener('click', function (e) {{
    if (menuOpen && !mobileMenu.contains(e.target) && !hamburger.contains(e.target)) {{ closeMob(); }}
  }});

  var nav = document.getElementById('main-nav');
  window.addEventListener('scroll', function () {{
    nav.classList.toggle('scrolled', window.scrollY > 10);
  }}, {{ passive: true }});

  window.openWA = function (productName) {{
    var clean = productName.replace(/&amp;/g, '&');
    var msg = encodeURIComponent('Hello Buildora, I would like to request a quote for: ' + clean);
    window.open('https://wa.me/{WA_NUMBER}?text=' + msg, '_blank', 'noopener');
  }};

}})();
</script>
<script src="/js/cart.js{cart_v}"></script>
</body>
</html>
"""


def check_seo(pages):
    """Every page open to Google has its own title and description, inside the length limits of SEO-STANDARD.md 2.3."""
    seen = {}
    for slug, page in pages:
        title = html.unescape(re.search(r"<title>(.*?)</title>", page, re.S)[1])
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', page)[1])
        assert len(title) <= 60 and 110 <= len(desc) <= 155, f"{slug}: title {len(title)}, description {len(desc)} characters"
        for text in (title, desc):
            assert text not in seen, f"{slug} has the same title or description as {seen[text]}: {text}"
            seen[text] = slug


def main():
    indexed = []
    for product in PRODUCTS:
        src = IMG_DIR / product["image"]
        for suffix in () if product["image"].startswith("draw-") else ("2", "3"):
            dst = EXTRA_DIR / f"{product['slug']}-{suffix}.webp"
            if not dst.exists():
                shutil.copy(src, dst)

        html_out = render(product)
        (OUT_DIR / f"{product['slug']}.html").write_text(site_search.add(html_out), encoding="utf-8")
        if is_indexed(product):
            indexed.append((product["slug"], html_out))
    check_seo(indexed)

    print(f"Generated {len(PRODUCTS)} product pages in {OUT_DIR}/")
    print(f"Seeded {len(PRODUCTS) * 2} placeholder gallery images in {EXTRA_DIR}/")


if __name__ == "__main__":
    main()
