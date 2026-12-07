# Owner actions

Everything outside the code, in priority order. Sections 1-10 need you or an outside system; sections 11-16 are data the code cannot invent.

## 1. Live pages show "[TODO: ...]" text (fix first)

These 4 published pages contain visible TODO notes: `pex-pipes-dubai.html`, `raktherm-pex-pipes-dubai.html`, `rak-ceramics-products-dubai.html`, `cosmoplast-pipes-uae.html` (9 notes in total, produced by `todo()` in `generate-landing-pages.py`). They are in the sitemap. I did not change them because they were outside the audit. Send the missing facts (roll lengths, oxygen-barrier ratings, lead times and minimum orders) or tell me to remove those lines.

## 2. Search Console

Verify the property, submit `sitemap.xml` (503 URLs now: 21 category hubs added), and delete the broken `/sitemap.xml)` entry if the menu allows it. After the push, request indexing for the homepage and `categories/cable-management.html`.

## 3. Google Business Profile

Confirm name, address (CWS-1V-228162, 26th Floor, Amber Gem Tower, Ajman), phone and website match the site. Ask real customers for reviews.

## 4. Directory listings

ReachUAE, Yellow Pages UAE and magicpin, with the identical name, address and phone. Use `~/Desktop/Buildora SEO plan/listing-text.md`.

## 5. Cloudflare redirect

Make the http, www and https variants reach the https apex (`https://buildoramaterials.com`) in one 301 hop. Also turn off JavaScript detections (Security, Settings, Bot traffic).

## 6. PageSpeed Insights

Run mobile and desktop on the homepage, a category hub and a product page. I could not measure Core Web Vitals here.

## 7. GA4 and Search Console tags

Send the GA4 measurement ID and the Search Console verification method if you want them added. I did not add either.

## 8. "50+ brands" claim

The site says "50+ brands" and "50+ Globally Certified Brands", but the brands section shows far fewer logos (your audit counted 22). Either list the real number or show more logos.

## 9. Arabic

Send an approved translation before I build Arabic pages or hreflang tags. None were added.

## 10. Marine supply section

Still your decision. I did not build it.

## 11. Facts missing from unpublished drafts

14 drafts in `_drafts/` carry `[TODO: ...]` markers: 4 emirate pages (Ajman, Sharjah, Dubai, Abu Dhabi), 6 brand pages (Ducab, Schneider, ABB, Hager, MK, Furse) and fuller about, why-us, contact and brands pages. Main gaps: delivery lead times and areas, the real relationship with each brand (supplier, stockist or authorised distributor, which I did not state anywhere), standards and approvals with a source, Trade Licence, opening hours, projects you may name, and the basis for the brand count. Move a draft out of `_drafts/` only when its last TODO is gone, then add it to the sitemap and navigation.

Items that need you or an outside system. Highest priority first. This file grows each phase.

## 12. Pricing: 90 family pages now show "Price on request"

The data holds one price per page and no per-variant prices, and those prices are round numbers (200, 500, 2000...). I removed the price from the page and the Product markup on 90 curated family pages. `upvc-pipes-fittings` keeps AED 23, because you confirmed it. To show a price again, send real prices per size or pole type, then use `AggregateOffer` with `lowPrice` and `highPrice`.

Slug and removed price (AED):

- modular-distribution-board-components : 500
- main-distribution-panel-board-circuit-breakers : 3000
- load-break-isolators : 1500
- control-components : 2000
- power-factor-capacitor-bank-components : 3000
- panel-board-accessories : 300
- cable-glands-lugs-connectors : 200
- cable-trays-ladders : 800
- steel-support-systems : 500
- pvc-conduit-trunking-systems : 500
- cable-ties-pulling-springs : 150
- cable-jointing-systems : 500
- steel-conduit-wiring-boxes : 300
- solar-cables : 1200
- co-axial-cables : 800
- single-core-wires : 800
- xlpe-insulated-cables : 2500
- fire-performance-cables : 2000
- multicore-industrial-cables : 3000
- rubber-welding-cables : 1000
- panel-switchboard-battery-cables : 1500
- data-fibre-optic-instrumentation-cables : 3000
- hdpe-pipes-fittings : 600
- pex-pipes : 500
- pvc-white-pipes : 400
- high-pressure-pipes : 800
- drainage-pipes-systems : 500
- switch-sockets-standard : 200
- metal-clad-switches : 300
- isolators : 800
- anti-fungal-anti-bacterial-paint : 350
- exterior-emulsion : 350
- interior-emulsion : 280
- fenomastic-paint : 400
- emulsion-paint : 280
- texture-paint : 350
- enamel-paint : 200
- primers-undercoats : 200
- wall-putty : 150
- impact-wrench : 800
- angle-grinders : 600
- power-tools-general : 1000
- tool-accessories : 200
- drills-hammer-drills : 800
- routers : 800
- chop-saws-miter-saws : 1200
- jig-saws : 600
- hilti-systems : 2000
- lightning-protection-systems : 2000
- earthing-systems : 1500
- furse-copper-tape : 500
- furse-air-terminals : 1000
- sanitary-fittings-ware : 800
- water-heaters : 2000
- sensor-taps : 1500
- mixer-taps-shower-sets : 1000
- ceramics-tiles : 500
- valves-fittings : 600
- safety-shoes : 400
- safety-harness : 500
- safety-helmets : 200
- ear-plugs-protectors : 50
- copper-coils-tubes : 2000
- pipe-insulation-aerofoam : 300
- hvac-controls : 2000
- hvac-accessories : 1000
- track-lights : 600
- panel-lights : 400
- down-lights : 300
- spot-lights : 400
- led-strips-profiles : 500
- linear-lights : 800
- water-pumps-centrifugal : 6000
- pressure-kit-pressure-sets : 3000
- transfer-pumps : 2000
- booster-pumps : 5000
- submersible-pumps : 5000
- steel-nails : 150
- nuts-bolts : 200
- anchor-bolts : 350
- wire-rope-clips-d-shackles : 300
- ladders : 1500
- wheelbarrow-platform-trolley : 800
- ms-tube-steel-sections : 1000
- polythene-sheets-tarpauline : 500
- thermocol-sheets : 300
- masking-tape : 80
- duct-tape : 100
- insulation-tape : 80
- spirit-level-manhole-cover : 300
The catalogue page `products.html` still shows these prices on its cards until Phase 3 replaces it with a category index.

## 13. Blog dates

3 posts have no visible or schema publish date: `cable-ties-pulling-springs`, `floor-distribution-systems`, `pvc-conduit-trunking-systems`. They are listed on `blog.html` without a date. Send the real dates if you want them shown.

## 14. Generic product lines (221 pages, 32 lines)

221 product pages share one of 32 template lines, such as "General construction hardware item" (21 pages) and "Hand or power tool" (18). The only facts in the repo for these items are their names, so I left the lines as they are. List: `_drafts/generic-product-lines.tsv` (slug, name, line, indexed or noindex). To replace a line, send the item's real size, material, standard or use.

The same pages say "stocked by Buildora Materials" and "Stocked for UAE contractors". I did not check that against actual stock.

## 15. Top-50 product enrichment

The template and one filled example (`cable-trays-ladders`, applications taken from the existing blog guide) are in `product_enrichment.py`. For the other 49, send applications, real standards and datasheet PDFs. A datasheet link renders only when the PDF exists in the repo.

## 16. Claims on existing pages to review

- The 5 blog guides say Buildora "stocks the full range" or "holds the full Yuvix range in stock". Confirm this is true.
- The homepage hero says "Since Day One in the UAE" and "50+ Globally Certified Brands", and the brands section shows far fewer logos (your audit counted 22; I did not count them). The brand guide asks to avoid unproven "since day one" claims.
