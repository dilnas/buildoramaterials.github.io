"""
Buildora Materials — sitemap.xml generator

Lists the site pages, every blog post in blog/, every category hub in categories/, and every product page that is
indexed (see site_seo.in_sitemap). Product pages marked noindex stay live on
the site; they are just not submitted to search engines.

lastmod is the date of the last git commit that touched each page's file
(the product generator's output included). Files with no history, or run
outside git, fall back to today's date or the date given on the command line.

Usage:
  python3 generate-sitemap.py            # lastmod from git history
  python3 generate-sitemap.py 2026-10-27 # same lastmod for every URL
"""
import subprocess
import sys
from datetime import date
from pathlib import Path

from products_data import PRODUCTS
from site_seo import SITE_URL, in_sitemap

ROOT = Path(__file__).parent
FIXED_LASTMOD = sys.argv[1] if len(sys.argv) > 1 else None
TODAY = date.today().isoformat()


def lastmod_for(loc):
    """Date of the last commit that changed the file behind this URL path."""
    if FIXED_LASTMOD:
        return FIXED_LASTMOD
    path = "index.html" if loc == "/" else loc.lstrip("/")
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        out = ""
    return out or TODAY

PAGES = [
    ("/", "weekly", "1.0"),
    ("/products.html", "weekly", "0.9"),
    ("/all-products.html", "weekly", "0.7"),
    ("/about.html", "monthly", "0.8"),
    ("/contact.html", "monthly", "0.8"),
    ("/brands.html", "monthly", "0.7"),
    ("/why-us.html", "monthly", "0.7"),
    ("/blog.html", "weekly", "0.7"),
    ("/privacy.html", "yearly", "0.3"),
    ("/pex-pipes-dubai.html", "monthly", "0.7"),
    ("/raktherm-pex-pipes-dubai.html", "monthly", "0.7"),
    ("/rak-ceramics-products-dubai.html", "monthly", "0.7"),
    ("/cosmoplast-pipes-uae.html", "monthly", "0.7"),
    ("/ducab-cables-uae.html", "monthly", "0.7"),
    ("/technical-submittals/", "monthly", "0.7"),
]


def url(loc, changefreq, priority):
    return (f"  <url>\n    <loc>{SITE_URL}{loc}</loc>\n    <lastmod>{lastmod_for(loc)}</lastmod>\n"
            f"    <changefreq>{changefreq}</changefreq>\n    <priority>{priority}</priority>\n  </url>\n")


def main():
    entries = [url(*p) for p in PAGES]
    for post in sorted((ROOT / "blog").glob("*.html")):
        entries.append(url(f"/blog/{post.name}", "monthly", "0.7"))
    for hub in sorted((ROOT / "categories").glob("*.html")):
        entries.append(url(f"/categories/{hub.name}", "weekly", "0.8"))
    products = [p for p in PRODUCTS if in_sitemap(p)]
    for p in products:
        entries.append(url(f"/products/{p['slug']}.html", "monthly", "0.6"))

    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(entries) + "</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    print(f"sitemap.xml: {len(entries)} URLs ({len(products)} products, "
          f"{len(PRODUCTS) - len(products)} product pages live but not submitted)")


if __name__ == "__main__":
    main()
