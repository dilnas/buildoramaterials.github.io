"""
Hotace uPVC heavy gauge electrical conduit (20 mm and 25 mm) with a downloadable technical submittal.

Source: National Plastic Factory L.L.C (Hotace brand) catalogue "uPVC Electrical Conduit & Fittings for Cable
Management Systems", 4 pages, undated (PDF created 10 June 2021), page 1, table "uPVC electrical conduits",
heavy gauge columns. Kept outside the repo in
~/Desktop/submital/library/cable-management/Hotace/Hotace-conduit-Sentor-4page.pdf. Every value below is printed there.
Images are Buildora drawings (CONDUIT-PAGE-STANDARD in the private references repo: draw_conduit.py, draw_conduit_dims.py).

products_data.py appends these to PRODUCTS (they replace the two earlier generic Hotace conduit entries, same slugs);
product_enrichment.py adds their standards, notes, applications and submittal download. Built by build-hotace-submittal.py.
"""
from submittals_data import SUBMITTAL_DIR

BRAND = "Hotace"
MAKER = "National Plastic Factory L.L.C"
EDITION = ("National Plastic Factory L.L.C (Hotace) catalogue “uPVC Electrical Conduit & Fittings for Cable Management "
           "Systems”, 4 pages, undated (file created 10 June 2021)")
CODE = "HT-UPVC-HG"
SUBMITTAL_FILE = "hotace-upvc-heavy-gauge-conduit-technical-submittal.pdf"
ANNEX_PAGE, ANNEX_TITLE = 1, "uPVC electrical conduits, FRLS conduits and ducts (catalogue p. 1)"

STANDARDS = ["BS EN 61386-21", "BS 4607", "BS EN 50086 (withdrawn; replaced by the BS EN 61386 series)",
             "OS 109, GS 33, GSO IEC 61386-21 (Oman and GCC adoptions)"]
STANDARDS_ROW = "BS EN 61386-21, BS 4607, BS EN 50086 (withdrawn; now BS EN 61386), OS 109, GS 33, GSO IEC 61386-21"

# (nominal, outer diameter min - max, heavy gauge min. inner diameter, heavy gauge wall), catalogue p. 1
SIZES = {20: ("19.80", "20.00", "16.40", "1.80"), 25: ("24.80", "25.00", "21.20", "1.90")}

_NOTES = [
    "Values are from the heavy gauge columns of the maker's uPVC electrical conduit table. The same table lists light and "
    "medium gauge; those are not part of this submittal (Dubai and the Northern Emirates accept heavy gauge only).",
    "The catalogue does not state the length, operating temperature, impact class or UV resistance of this range: confirm "
    "with the maker where the specification asks for them.",
    "The catalogue gives no fire performance for this standard range. Where the specification asks for fire retardant, "
    "low smoke conduit, the maker's FRLS range is listed separately to BS EN 61386-21 in the same heavy gauge dimensions.",
    "BS EN 50086 is quoted by the maker; it was withdrawn and replaced by the BS EN 61386 series, which the maker also states.",
]

COMPLIANCE = [
    "Standard: rigid high impact PVC conduit to BS 4607, BS EN 60423 and BS EN 61386 (DEWA 2017 [p.39]; FEWA 2020 [p.45]); "
    "BS 4607 (DoE EWR 2020 cl. 7.4.1 [p.54]). The maker states BS 4607 and BS EN 61386-21; BS EN 60423 is not stated: "
    "ask the maker where the specification lists it.",
    "Gauge: only heavy gauge PVC (or galvanised steel) conduit is allowed (DEWA 2017 [p.55]; FEWA 2020 [p.46]). This "
    "submittal covers heavy gauge only.",
    "Temperature: suitable for ambient up to 48 °C (Dubai) or 50 °C (Northern Emirates), no softening at 70 °C, "
    "non-hygroscopic and fire retardant (DEWA 2017 [p.39]; FEWA 2020 [p.45]). Not stated in the catalogue: confirm with "
    "the maker.",
    "Fire risk: PVC conduit is not used surface-mounted in industrial areas or where there is a fire risk or higher than "
    "normal temperature; use galvanised steel conduit there (DEWA 2017 [p.56]; FEWA 2020 [p.48]; DoE EWR 2020 cl. 7.4.5 "
    "[p.54]).",
    "Installation: minimum internal bend radius 2.5 times the conduit diameter (DEWA 2017 [p.55]; FEWA 2020 [p.46]; DoE "
    "EWR 2020 cl. 7.4.11 [p.55]). Abu Dhabi: conduit in a wall, floor or ceiling at least 50 mm below the surface "
    "(DoE EWR 2020 cl. 7.4.6 [p.54]).",
]


def _item(nom, price, unit):
    od0, od1, idm, wall = SIZES[nom]
    return {
        "ref": f"HT-HG{nom}", "nominal": nom, "price": price, "unit": unit,
        "slug": f"hotace-conduit-hd-{nom}mm",                     # slug kept from the first listing (published URL)
        "name": f"Hotace {nom}mm uPVC Heavy Gauge Electrical Conduit (BS 4607 / BS EN 61386-21)",
        "short": f"{nom} mm uPVC heavy gauge electrical conduit",
        "detail": f"Heavy gauge uPVC conduit, OD {od0}-{od1} mm, wall {wall} mm, black or white",
        "seo": f"Hotace {nom}mm uPVC Heavy Gauge Conduit BS 4607",
        "intro": (f"Rigid uPVC electrical conduit, {nom} mm heavy gauge, made by {MAKER} under the Hotace brand to BS 4607 "
                  f"and BS EN 61386-21. Outer diameter {od0} to {od1} mm, minimum inner diameter {idm} mm, wall "
                  f"{wall} mm. Available in black and white, for concealed and surface wiring in buildings."),
        "specs": [("Manufacturer", f"{MAKER} (Hotace)"), ("Type", "uPVC electrical conduit, rigid"),
                  ("Gauge", "Heavy gauge"), ("Nominal size", f"{nom} mm"),
                  ("Outer diameter", f"{od0} – {od1} mm"), ("Min. inner diameter", f"{idm} mm"),
                  ("Wall thickness", f"{wall} mm"), ("Material", "uPVC"), ("Colours", "Black, White"),
                  ("Length", "not stated in the catalogue: confirm with the maker")],
        "standards": STANDARDS,
        "notes": _NOTES,
        "applications": ["Concealed wiring in walls, floors and slabs of villas, apartments and offices.",
                         "Surface wiring outside industrial and fire-risk areas, with saddles, couplers and adaptable boxes."],
        "compliance": COMPLIANCE,
    }


ITEMS = [_item(20, 4, "Length"), _item(25, 6, "Nos")]    # price and unit as on the earlier listing


def submittal_path(item=None):
    return f"{SUBMITTAL_DIR}/{SUBMITTAL_FILE}"


def image_name(item):
    return f"{item['slug']}.webp"


def seo_title(it):
    t = f"{it['seo']} | Buildora"
    assert len(t) <= 60, t
    return t


def family():
    """The one submittal for both sizes, in the cover_html item shape."""
    rows = [("Manufacturer", f"{MAKER} (Hotace brand)"), ("Type", "uPVC electrical conduit, rigid, heavy gauge"),
            ("Nominal sizes", "20 mm and 25 mm")]
    for nom, (od0, od1, idm, wall) in SIZES.items():
        rows.append((f"{nom} mm", f"OD {od0} – {od1} mm · min. ID {idm} mm · wall {wall} mm"))
    rows += [("Material", "uPVC"), ("Colours", "Black, White"),
             ("Length", "not stated in the catalogue: confirm with the maker")]
    return {"specs": rows, "standards": STANDARDS, "notes": _NOTES, "compliance": COMPLIANCE,
            "applications": ITEMS[0]["applications"]}


def hotace_products():
    """Product dicts in the products_data.py shape."""
    return [{
        "slug": it["slug"],
        "wa_name": it["name"],
        "category": "cable-management",
        "image": image_name(it),
        "name": it["name"],
        "detail": it["detail"],
        "price": it["price"],
        "unit": it["unit"],
        "brands": [BRAND],
        "description": it["intro"],
        "sizes": [f"{k}: {v}" for k, v in it["specs"]],   # no "ref": HT-HG.. is Buildora's code, not a maker part number
        "seo_title": seo_title(it),
    } for it in ITEMS]


def hotace_enrichment():
    """Entries in the product_enrichment.py shape."""
    return {it["slug"]: {
        "applications": it["applications"], "notes": it["notes"], "standards": it["standards"],
        "submittal": "/" + submittal_path(it),
        "submittal_docs": "page 1 of the Hotace uPVC electrical conduit catalogue",
    } for it in ITEMS}


assert len({i["ref"] for i in ITEMS}) == len({i["slug"] for i in ITEMS}) == len(ITEMS) == 2
