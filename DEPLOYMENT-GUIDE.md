# Buildora Materials: deploy guide

Updated 17 December 2026. Site: https://buildoramaterials.com (Buildora Materials Trading LLC,
CWS-1V-228162, 26th Floor, Amber Gem Tower, Ajman, UAE).

Detailed rules live in the private repo `buildora-submittal-references/standard/`:
`SEO-STANDARD.md`, `PRODUCT-PAGE-STANDARD.md`, `CABLE-PAGE-STANDARD.md`, `SUBMITTAL-STANDARD.md`.

## Hosting

- GitHub Pages serves the branch named `(root)`, not `main`. Publish with `git push origin 'HEAD:(root)'` (quote it).
- Custom domain `buildoramaterials.com` (see `CNAME`), behind Cloudflare. Canonical host is the HTTPS apex;
  www and http redirect to it. Cloudflare bot settings must not block Googlebot.
- Jekyll runs (no `.nojekyll`), so folders starting with `_` (e.g. `_drafts/`) are not published.

## Release steps

1. Change the data files or generators, never `products/*.html` by hand.
2. Regenerate: `generate-product-pages.py`, `generate-category-pages.py`, `generate-submittals-page.py` as needed,
   then `generate-sitemap.py` (it sets `lastmod` per file from git).
3. `git status`: only the expected files change. Stage those files only (never `git add -A`).
4. Show the owner; push only after a clear yes. Then check the live files.
5. Log the release in `buildora-submittal-references/logs/UPDATE-LOG.md`.

## Search Console and Business Profile

- Sitemap: `https://buildoramaterials.com/sitemap.xml` (indexable pages only). Resubmit after big changes.
- Google Business Profile must match the site's name, Ajman address and phone. Reviews only from real customers.
- No GA4 or verification tag is added until the owner sends one.

## Product pages and sitemap (SEO rules)

Product pages and `sitemap.xml` are generated — edit the sources, not the output:

```
python3 generate-product-pages.py   # rebuilds products/*.html from products_data.py
python3 generate-sitemap.py         # rebuilds sitemap.xml (index) and one sitemap-<category>.xml each; commit all: git add sitemap*.xml
```

`site_seo.py` holds the shared rules:

- **Canonical host:** `https://buildoramaterials.com` (matches `CNAME`). In Cloudflare, add a
  301 redirect from `www.buildoramaterials.com/*` to `https://buildoramaterials.com/$1`.
- **Address:** Amber Gem Tower, Ajman (`ADDRESS_SHORT`, `ADDRESS_FULL`, `MAPS_URL`).
- **Brands:** generic "type" pages (no specific model) no longer show a rotated brand; they show
  makers named in their own spec line, or "Multiple brands — confirmed on your quotation".
- **Indexing:** generic pages stay live and linked but carry `noindex, follow` and are left out of
  the sitemap. Set `NOINDEX_GENERIC = False` and rerun both scripts to index them again. When you
  turn a generic page into a real SKU (add the brand to its name), it is indexed automatically.
