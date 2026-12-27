"""
Brand pages: <slug>-uae.html, one per logo on brands.html, and the links on the logos.

A page lists the brand's products that are open to Google, with the submittal PDFs. A brand with one product gets
no page: its logo opens that product. A page is open to Google only when INDEX_MIN of its products are the brand's
own and have a submittal; the smaller pages are noindex and stay out of the sitemap.

Usage: python3 brand_pages.py      (after generate-product-pages.py, it reads the submittal links there)
"""
import functools
import html
import importlib.util
import json
import re
from pathlib import Path
from urllib.parse import quote

from products_data import PRODUCTS
from site_seo import SAME_BRAND, SITE_URL, in_sitemap

ROOT = Path(__file__).parent
INDEX_MIN = 4
OWN_PAGE = {"Ducab": "/ducab-cables-uae.html", "RAK Ceramics": "/rak-ceramics-products-dubai.html"}   # written by hand
# logo name -> brand name in products_data, where they differ
KEY = {"Wavin": "hepworth", "British General (BG)": "bg", "CMP Products": "cmp", "ELE International": "ele",
       "Elsewedy Electric": "elsewedy", "Mueller Streamline": "mueller"}
NAME = {"Wavin": "Wavin Hepworth", "British General (BG)": "BG", "Alfanar": "alfanar"}
# logo name -> (what the products are, for the title; what the list holds; how the range is split)
TEXT = {
    "ABB": ("Circuit Breakers and Switchgear", "MCBs, MCCBs, switch-disconnectors, distribution boards and busway",
            "S 200 and S 300 P miniature circuit breakers are for final circuits, SACE Tmax XT moulded case breakers for feeders up to 250 A. The S800PV types are made for solar DC circuits, and WavePro-II is copper busway from 400 to 6300 A."),
    "Schneider Electric": ("Products", "MCBs, relays, energy meters, UPS, enclosures, drives and switches",
            "Acti9 is the DIN rail range for distribution boards. The iEM and PowerLogic meters measure energy, with Modbus on several types. Altivar drives control motors, and the APC Smart-UPS types run from 750 to 3000 VA."),
    "Hager": ("Switchgear and Wiring Devices", "MCBs, RCCBs, RCBOs, MCCBs, distribution boards, switches and sockets",
            "The h3 breakers go from 16 to 1600 A. Dream, Muse and Inspire are the indoor switch and socket ranges, and the weatherproof switches and sockets are IP55 or IP66."),
    "Alfanar": ("Wiring Devices and Cables", "switches, sockets, steel boxes, enclosures, single core wire and fire cable",
            "Alf, Masa, Mira and Banan are four switch and socket designs. The cables are PVC single core wire and fire resistant cable to BS 7846 F2."),
    "Legrand": ("Wiring Devices and UPS", "Mallia Senses switches and sockets, floor boxes, Plexo IP55 and Keor UPS",
            "Mallia Senses is the indoor switch and socket range. Plexo is the IP55 weatherproof range. The list also has a pop-up floor box, a steel lid for the screed floor box, and Keor UPS from 1 kVA."),
    "Philips": ("LED Lighting", "LED panels, downlights, battens, floodlights, highbays and street lights",
            "The list covers indoor ranges such as CoreLine, Ledinaire, SmartBright and GreenSpace, and outdoor ranges such as ClearFlood, Tango and Luma. Check the ambient temperature limit on the product page before you choose an outdoor light."),
    "Bosch": ("Power Tools and Accessories", "angle grinders, hammers, drills, jigsaws, drill bits and cutting discs",
            "The GWS types are angle grinders, GSB impact drills, GSH demolition hammers and GST jigsaws. The accessories are SDS plus-3 drill bits, jigsaw blades and metal cutting discs."),
    "Makita": ("Power Tools", "demolition hammers, rotary hammers, heat guns, grinders and saws",
            "HM0871C and HM1203C are SDS-MAX demolition hammers and HM0810T takes a 17 mm hex shank. HR2630T is an SDS-PLUS rotary hammer for 26 mm holes."),
    "Jotun": ("Paints and Coatings", "Penguard primer, Jota topcoat, Jotashield Tex and Fenomastic paint",
            "Fenomastic Pure Colours is for interior walls and Jotashield Tex is a texture paint for exterior walls. Penguard Express is an epoxy primer sold in 20 litre packs."),
    "Ahuja": ("PA Systems", "amplifiers, microphones, mic stands, horn, ceiling and wall speakers",
            "The PA horn speakers are IP66 and go outdoors. The ceiling and wall speakers are for indoor announcements, and the wall types work on a 100 V line."),
    "Elsewedy Electric": ("Cables", "PVC and XLPE power cables, solar, coaxial, LAN and telephone cables",
            "The 0.6/1 kV power cables come unarmoured, or armoured with steel wire, steel tape or, for single core cable, aluminium. The telecom list has RG coaxial types and Cat5e, Cat6 and Cat6A LAN cable."),
    "fischer": ("Anchors and Fixings", "bolt anchors, wedge anchors, injection mortars, wall plugs and frame fixings",
            "FXA, FWA and EA-N are metal anchors. FIS VS Plus, FIS P Plus and FIS EB II are injection mortars for threaded rods. The nylon plugs and HM fixings are for lighter loads and drywall."),
    "Frater": ("LED and Emergency Lights", "LED downlights, panels, battens, floodlights and emergency lights",
            "FL37 is the marine grade floodlight. EL06 is an exit sign and EL10 a twin spot emergency light, both with battery."),
    "Furse": ("Earthing and Lightning Protection", "earth rods, copper tape, clamps, air terminals, earth bars and earth points",
            "Air terminals and tape carry the lightning current down, and rods, plates and lattice mats take it to earth. Test clamps and earth bars give a point to measure the earth resistance. ESP 240T1L protects the 240 V supply from surges."),
    "Hilti": ("Anchors and Firestop", "HST3 expansion anchors, HIT-RE 500 V4 mortar and CP 606 firestop sealant",
            "HST3 is a mechanical anchor for cracked concrete in M8 to M24. HIT-RE 500 V4 is an injection mortar for threaded rods and rebar. CP 606 is a firestop sealant."),
    "Himel": ("Electrical Products", "MCBs, RCCBs, RCBOs, contactors, fuses, transformers and pilot lights",
            "HDB3w, HDB3VR and HDB3LE are the DIN rail breakers and residual current devices. HDC3 contactors go from 6 to 630 A, and HIPS is the industrial plug and socket range."),
    "MESC": ("Building Wires", "PVC single core wires from 1.5 to 400 mm², rated 450/750 V",
            "The coloured single core wires are listed one by one in 2.5 and 4 mm². The H07V page has the full range of sizes."),
    "NAFFCO": ("Fire Safety Equipment", "CO2 and dry powder extinguishers, fire hose reels and fire blankets",
            "CO2 extinguishers are listed in 2 and 5 kg and dry powder in 4 and 6 kg. The hose reels are 19 or 25 mm with 30 m of hose."),
    "National Paints": ("Emulsion and Primers", "matt emulsion, PVA primers, red oxide primer and rust remover",
            "The PVA primers and sealer go on masonry before the emulsion. Red oxide primer and rust remover are for steel."),
    "Oman Cables": ("Products", "PVC and LSZH single core wires, BS 5467 armoured cable and solar cable",
            "H07V is the PVC wire and H07Z the low smoke type. The armoured cable to BS 5467 comes with 1 to 5 cores, and PRYSUN H1Z2Z2-K is the solar DC cable."),
    "Omron": ("Sensors and Relays", "proximity and photoelectric sensors, safety relays and monitoring relays",
            "The E2 types are inductive proximity sensors and the E3 types photoelectric sensors. G7SA and G9SA are for safety circuits. K8AK and K8DT relays watch phase, voltage, current or temperature."),
    "Pepperl+Fuchs": ("Sensors and Barriers", "inductive and capacitive sensors, isolated barriers and signal converters",
            "The NBB and NBN types are inductive sensors, the CBN and CCB types capacitive. The KFD2, KCD2 and HiC modules are isolated barriers and converters for signals from hazardous areas."),
    "R. STAHL": ("Explosion-Protected Equipment", "Ex lights, control stations, switches, junction boxes and cable glands",
            "Check the zone in the product data before you choose a type. The 6000 series are lights, the 8000 series are switches, control stations, terminal boxes and glands for hazardous areas."),
    "RR Kabel": ("Wires and Cables", "PVC and LSZH single core wires, flexible cable and armoured cable",
            "The PVC wire is H07V and the low smoke wire H07Z. H05VV-F is the flexible cable with 2 to 5 cores, and the armoured cable is to BS 5467 with 1 to 5 cores."),
    "Siemens": ("Miniature Circuit Breakers", "5SL, 5SY, 5SP4 and 5SX miniature circuit breakers for AC and DC",
            "5SY is made in ratings from 6 to 25 kA. 5SP4 covers 80 to 125 A, and 5SY5 and 5SX5 work on AC and DC."),
    "Sika": ("Sealants and Waterproofing", "Sikaflex sealant, Sikalastic, MonoTop and SikaTop waterproofing",
            "Sikaflex-11 FC+ seals joints and bonds parts. The other three are cement based waterproofing coatings: MonoTop-109 is one-part, Sikalastic-152 is the flexible type."),
    "Uken": ("Hand Tools", "shovels, wrecking bars, saw blades, wire strippers, gurumalas and gloves",
            "These are site hand tools and consumables. Give the type and size with your enquiry."),
    "Weidmüller": ("Terminal Blocks", "WDU and WPE terminal blocks, wire end ferrules and DIN rail",
            "WDU types are feed-through terminals, listed up to 120 mm². WPE is the earth terminal and WSI the fuse terminal. End plates and TS 35 rail complete the row."),
    "WISKA": ("Cable Glands", "stainless steel cable glands and locknuts in M25 and M63",
            "ESSKV is the cable gland and ESMU the locknut that fits it, both in stainless steel. Order them in the same thread size."),
    "Zemper": ("Emergency Lighting", "LED emergency lights, exit signs and recessed emergency downlights",
            "Alya is IP42, and Diana is IP66 with IK10 impact protection. Spazio is recessed in a 60 mm cut-out. Exitalya is the exit sign. All are listed with 3 hours of battery time."),
    "Cellpack": ("Cable Accessories", "heat shrink tube, cable joints and PVC insulation tape",
            "SMHA4 is a heat shrink joint for 4-core armoured cable. SR1F, SR2 and SRH2 are heat shrink tubes, and No. 128 is PVC tape."),
}


def slug_of(logo):
    return re.sub(r"[^a-z0-9]+", "-", NAME.get(logo, logo).lower().replace("ü", "u")).strip("-") + "-uae"


def pdf_of(slug):
    m = re.search(r'href="\.\.(/assets/submittals/[^"]+\.pdf)" download', (ROOT / "products" / f"{slug}.html").read_text(encoding="utf-8"))
    return m and m[1]


def category_links(cat_slug):
    """[(brand, page)] of the pages open to Google that list a product of this category, for the category page."""
    out = [(NAME.get(b, b), OWN_PAGE.get(b) or f"/{slug_of(b)}.html") for b in logos()
           if (b in OWN_PAGE or is_open(brand_products(b))) and any(p["category"] == cat_slug for p in brand_products(b))]
    if cat_slug == "plumbing":
        out += [("Cosmoplast", "/cosmoplast-pipes-uae.html"), ("RAKtherm", "/raktherm-pex-pipes-dubai.html"), ("PEX pipes", "/pex-pipes-dubai.html")]
    return sorted(out, key=lambda x: x[0].lower())


@functools.cache
def brand_products(logo):
    key = KEY.get(logo, logo.lower())
    found = []
    for p in PRODUCTS:
        brands = {SAME_BRAND.get(b.strip().lower(), b.strip().lower()) for b in p["brands"]}
        if key in brands and in_sitemap(p):
            own = len(brands) == 1   # the PDF of a shared range can be of another brand
            found.append({**p, "own": own, "pdf": own and pdf_of(p["slug"])})
    return sorted(found, key=lambda p: not p["own"])   # stable: the shared ranges go last


def logos():
    return [html.unescape(a) for a in re.findall(r'brand-logos/[^"]+" alt="([^"]+)"', (ROOT / "brands.html").read_text(encoding="utf-8"))]


def is_open(items):
    return sum(bool(p["own"] and p["pdf"]) for p in items) >= INDEX_MIN


def open_pages():
    """Paths for the sitemap."""
    return [f"/{slug_of(x)}.html" for x in logos() if x not in OWN_PAGE and is_open(brand_products(x))]


def config(logo, items, esc):
    name, n, pdfs = NAME.get(logo, logo), len(items), sum(bool(p["pdf"]) for p in items)
    slug, shared, index = slug_of(logo), any(not p["own"] for p in items), is_open(items)
    assert not index or logo in TEXT, f"{logo} now has enough products for Google: add its text to TEXT in brand_pages.py"
    kind, covers, note = TEXT.get(logo, ("Products", "", ""))
    h1 = f"{name} {kind} in the UAE"
    title = next(t for t in (f"{h1} | Buildora Materials", f"{h1} | Buildora", f"{name} {kind} UAE | Buildora") if len(t) <= 60)
    if index:
        description = next((d for d in (
            f"{name} {covers}. {pdfs} technical submittals to download. Ask Buildora in Ajman for a quote.",
            f"{name} {covers}. {pdfs} technical submittals to download. Quotes from Buildora, Ajman.",
            f"{name} {covers}. {pdfs} technical submittals. Quotes from Buildora, Ajman.",
            f"{name} {covers}. {pdfs} technical submittals to download. Ask Buildora in Ajman for a quote and UAE delivery.",
        ) if 115 <= len(d) <= 155), None)
        assert description, f"{logo}: description does not fit 115 to 155 characters"
    else:
        description = f"{name} products that Buildora Materials supplies from Ajman to projects across the UAE."
    submittals = f"{pdfs} of the {n} products have" if 0 < pdfs < n else "Each one has" if pdfs else ""
    groups = {}
    for p in items:
        groups.setdefault(p["category"], []).append(p)
    tables = ""
    for cat, rows in groups.items():
        head = re.search(r"<h1[^>]*>(.*?)</h1>", (ROOT / "categories" / f"{cat}.html").read_text(encoding="utf-8"), re.S)[1].split(" supplier in")[0].strip()
        tables += (f'<h2>{head}</h2><div class="spec-table-wrap"><table class="spec-table"><thead><tr><th>Product</th><th>Main data</th>'
                   "<th>Technical submittal</th></tr></thead><tbody>" + "".join(
                       f'<tr><td><a href="/products/{esc(p["slug"])}.html">{esc(p["name"])}</a>{"" if p["own"] else " *"}</td>'
                       f'<td>{"" if p["detail"].startswith("General construction") else esc(p["detail"])}</td>'
                       + (f'<td><a href="{esc(p["pdf"])}" download>PDF</a></td></tr>' if p["pdf"] else "<td>Ask us</td></tr>") for p in rows)
                   + "</tbody></table></div>")
    item_list = {"@context": "https://schema.org", "@type": "ItemList", "name": h1, "numberOfItems": n, "itemListElement": [
        {"@type": "ListItem", "position": i, "name": p["name"], "url": f"{SITE_URL}/products/{p['slug']}.html"} for i, p in enumerate(items, 1)]}
    img = re.search(r'<img src="(assets/images/brand-logos/[^"]+)" alt="' + re.escape(esc(logo)) + r'"[^>]*?width="(\d+)" height="(\d+)"',
                    (ROOT / "brands.html").read_text(encoding="utf-8"))
    q2 = f"Do you have technical submittals for {name} products?"
    a2 = (f"Yes, each of the {n} products on this page has a PDF to download. " if pdfs == n else f"Yes, {pdfs} of the {n} products on this page have a PDF to download. " if pdfs else "Not on this page yet. ") + "Ask us if you need one for another type."
    q1, a1 = f"How do I get a quote for {name} products?", (f"Send the {name} type or size and the quantity by WhatsApp, email or the contact form. "
                                                             "Buildora replies with a quotation.")
    return {
        "slug": slug, "title": title, "description": description, "h1": h1,
        "robots": None if index else "noindex, follow",
        "subhead": esc(f"{n} {name} products" + (", each with a technical submittal to download" if pdfs == n else f", {pdfs} with a technical submittal to download" if pdfs else "")
                       + ". Buildora Materials supplies them from Ajman to projects across the UAE."),
        "wa_text": quote(f"Hello Buildora, I would like a quote for {name} products"),
        "body": f"""
<div class="lp-section">
  <div class="container">
    <img src="/{img[1]}" alt="{esc(name)} logo" width="{img[2]}" height="{img[3]}" style="max-width:180px;max-height:64px;width:auto;height:auto;margin-bottom:24px">
    <h2>Overview</h2>
    <p>{esc(f"This page lists {name} {covers}. " if covers else f"This page lists the {name} products on our website. ")}{f"{submittals} a technical submittal PDF that you can send for consultant approval." if submittals else ""}</p>
    {f"<p>{esc(note)}</p>" if note else ""}
    {f"<p>* We supply this range in more than one brand. Write {esc(name)} in your enquiry.</p>" if shared else ""}
    {tables}
    <p>See also <a href="/brands.html">all brands</a> and <a href="/technical-submittals/">all technical submittals</a>.</p>
  </div>
</div>
<script type="application/ld+json">
{json.dumps(item_list, ensure_ascii=False)}
</script>""",
        "faq": [((q1, esc(a1)), a1), ((q2, esc(a2)), a2)],
    }


def main():
    spec = importlib.util.spec_from_file_location("landing", ROOT / "generate-landing-pages.py")
    landing = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(landing)
    links, opened = dict(OWN_PAGE), 0
    for logo in logos():
        if logo in OWN_PAGE:
            continue
        items = brand_products(logo)
        if len(items) == 1:
            links[logo] = f"/products/{items[0]['slug']}.html"
        elif items:
            links[logo] = f"/{slug_of(logo)}.html"
            opened += is_open(items)
            (ROOT / f"{slug_of(logo)}.html").write_text(landing.site_search.add(landing.render_page(config(logo, items, landing.esc))), encoding="utf-8")

    def link(m):
        inner = re.sub(r"</?a\b[^>]*>", "", m[2])
        to = links.get(html.unescape(re.search(r'alt="([^"]+)"', inner)[1]))
        return m[1] + (f'<a href="{to}">{inner}</a>' if to else inner) + "</div>"
    page = ROOT / "brands.html"
    page.write_text(re.sub(r'(<div class="brand-badge"[^>]*>)(.*?)</div>', link, page.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"brand pages: {len(set(links.values()))} linked logos, {opened} pages open to Google")


if __name__ == "__main__":
    main()
