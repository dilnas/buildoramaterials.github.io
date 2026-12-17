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


# ---- Fittings: one family submittal, catalogue page 3 ("uPVC electrical conduit accessories") ----
# The catalogue gives only the available nominal sizes, colours and standards for fittings: no dimensions.
FIT_FILE = "hotace-upvc-conduit-fittings-technical-submittal.pdf"
FIT_CODE = "HT-UPVC-FIT"
FIT_ANNEX_PAGE, FIT_ANNEX_TITLE = 3, "uPVC electrical conduit accessories (catalogue p. 3)"
FIT_STANDARDS = ["BS EN 61386-21", "BS 4607", "GS 33, OS 109 (as printed by the maker)"]
FIT_STANDARDS_ROW = "BS EN 61386-21, BS 4607, GS 33, OS 109"

FIT_NOTES = [
    "The catalogue lists only the nominal sizes of these fittings: it gives no dimensions, thread form, impact class "
    "or temperature rating. Confirm with the maker where the specification asks for them.",
    "Buildora lists the 20 mm and 25 mm thread adaptors as “Hotace Adaptor”: the maker makes both a male and a female "
    "thread adaptor in these sizes. State which on the order.",
    "Nominal sizes match the Hotace 20 mm and 25 mm uPVC heavy gauge conduit (separate Buildora submittal "
    "BMT-TS-HT-UPVC-HG). Join with solvent cement as recommended by the maker; Hotace solvent cement is listed on "
    "the same catalogue page.",
    "The catalogue page also shows junction boxes, bends, saddles, boxes, duct fittings and solvent cement: only the "
    "items in section 1 are submitted.",
]

FIT_COMPLIANCE = [
    "Standard: PVC conduit fittings of high impact rigid PVC to BS 4607, BS EN 60423 and BS EN 61386 (DEWA 2017 [p.39]; "
    "FEWA 2020 [p.45]); plastic conduit to BS 4607 (DoE EWR 2020 cl. 7.4.1 [p.54]). The maker states BS EN 61386-21 "
    "and BS 4607; BS EN 60423 is not stated: ask the maker where the specification lists it.",
    "Temperature: suitable for ambient up to 48 °C (Dubai) or 50 °C (Northern Emirates), no softening at 70 °C, "
    "non-hygroscopic and fire retardant (DEWA 2017 [p.39]; FEWA 2020 [p.45]). Not stated in the catalogue: confirm "
    "with the maker.",
    "Joints: conduit ends firmly secured with the adhesive the manufacturer recommends (DEWA 2017 [p.55]).",
    "Boxes: the circular lid closes a circular conduit box, which is not part of this submittal. Plastic boxes need "
    "copper or brass earth terminals (DEWA 2017 [p.39]; DoE EWR 2020 cl. 7.4.9 [p.54]).",
    "Fire risk: PVC conduit systems are not used surface-mounted in industrial areas or where there is a fire risk; "
    "use galvanised steel there (DEWA 2017 [p.56]; FEWA 2020 [p.48]; DoE EWR 2020 cl. 7.4.5 [p.54]).",
]

# (slug kept from the first listing, Buildora code, item, sizes listed by Buildora, sizes printed by the maker, photo)
_FIT = [
    ("hotace-coupler-20mm", "HT-CPL20", "uPVC conduit coupler", "20 mm", "19, 20, 25, 32, 38, 50", "I97"),
    ("hotace-adaptor-20mm", "HT-ADP20", "uPVC conduit thread adaptor, male or female", "20 mm",
     "male 19, 20, 25; female 19, 20, 25, 32, 38, 50", "I93 I95"),
    ("hotace-adaptor-25mm", "HT-ADP25", "uPVC conduit thread adaptor, male or female", "25 mm",
     "male 19, 20, 25; female 19, 20, 25, 32, 38, 50", "I93 I95"),
    ("hotace-round-lid-65mm", "HT-LID65", "uPVC circular lid for conduit boxes", "65 mm", "65, 85", "I109"),
]

FITTINGS = [{
    "ref": ref, "slug": slug, "nominal": size,
    "name": f"Hotace {size.replace(' ', '')} {item} (BS 4607 / BS EN 61386-21)",
    "short": f"{size} {item}",
    "specs": [("Manufacturer", f"{MAKER} (Hotace)"), ("Item", item[0].upper() + item[1:]), ("Nominal size", size),
              ("Sizes made", f"{made} mm"), ("Material", "uPVC"), ("Colours", "Black, White"),
              ("Dimensions", "not stated in the catalogue: confirm with the maker")],
    "standards": FIT_STANDARDS, "notes": FIT_NOTES, "compliance": FIT_COMPLIANCE,
    "photos": photos.split(),
    "applications": ["Concealed and surface uPVC conduit installations in villas, apartments and offices."],
} for slug, ref, item, size, made, photos in _FIT]


def fittings_family():
    rows = [("Manufacturer", f"{MAKER} (Hotace brand)"), ("Type", "uPVC electrical conduit fittings")]
    rows += [("Coupler", "20 mm (made in 19, 20, 25, 32, 38, 50 mm)"),
             ("Male thread adaptor", "20 mm, 25 mm (made in 19, 20, 25 mm)"),
             ("Female thread adaptor", "20 mm, 25 mm (made in 19, 20, 25, 32, 38, 50 mm)"),
             ("Circular lid", "65 mm (made in 65, 85 mm)"),
             ("Material", "uPVC"), ("Colours", "Black, White"),
             ("Dimensions", "not stated in the catalogue: confirm with the maker")]
    return {"specs": rows, "standards": FIT_STANDARDS, "notes": FIT_NOTES, "compliance": FIT_COMPLIANCE,
            "applications": FITTINGS[0]["applications"] + [
                "Joining 20 mm conduit lengths (coupler); connecting conduit to threaded box entries and accessories "
                "(thread adaptors); closing circular conduit boxes (lid)."]}


def fittings_path():
    return f"{SUBMITTAL_DIR}/{FIT_FILE}"


def hotace_fittings_enrichment():
    """Submittal link and data for the four existing fitting pages (names and images unchanged)."""
    return {it["slug"]: {
        "applications": fittings_family()["applications"], "notes": FIT_NOTES, "standards": FIT_STANDARDS,
        "submittal": "/" + fittings_path(),
        "submittal_docs": "page 3 of the Hotace uPVC electrical conduit catalogue",
    } for it in FITTINGS}


assert len({i["slug"] for i in FITTINGS}) == len(FITTINGS) == 4


# ---- Junction boxes: one family submittal, catalogue page 3; sizes only, no dimensions printed ----
BOX_FILE = "hotace-upvc-conduit-junction-boxes-technical-submittal.pdf"
BOX_CODE = "HT-UPVC-JB"
BOX_STANDARDS_ROW = FIT_STANDARDS_ROW

# (box type as printed by the maker, photo on catalogue page 3)
BOX_TYPES = [("Terminal one way junction box", "I119"), ("Two way angle junction box", "I117"),
             ("Two way straight junction box", "I115"), ("Tee three way junction box", "I113"),
             ("Intersection four way junction box", "I111"), ("U way junction box", "I107"),
             ("Y way junction box", "I105"), ("H way junction box", "I103"), ("Loop in box (back entry)", "I101")]

BOX_NOTES = [
    "The catalogue lists only the box types and the conduit entry sizes (19, 20 and 25 mm): it gives no box diameter, "
    "depth, fixing centres, thread or temperature rating. Confirm with the maker where the specification asks for them.",
    "Earth terminal: the catalogue does not say whether the boxes have a copper or brass earth terminal. The brass "
    "inserts visible in the maker's photos look like lid fixing points; the catalogue does not describe them. Confirm "
    "with the maker (see Site compliance).",
    "Lids: Hotace circular lid 65 mm or 85 mm (separate Buildora submittal BMT-TS-HT-UPVC-FIT covers the 65 mm lid); "
    "confirm which lid fits which box with the maker.",
    "Entry sizes match the Hotace 20 mm and 25 mm uPVC heavy gauge conduit (Buildora submittal BMT-TS-HT-UPVC-HG). "
    "Join with solvent cement as recommended by the maker.",
    "The catalogue page also shows other fittings, boxes and duct fittings: only the junction boxes in section 1 are "
    "submitted.",
]

BOX_COMPLIANCE = [
    "Standard: PVC conduit fittings of high impact rigid PVC to BS 4607, BS EN 60423 and BS EN 61386 (DEWA 2017 [p.39]; "
    "FEWA 2020 [p.45]); plastic conduit to BS 4607 (DoE EWR 2020 cl. 7.4.1 [p.54]). The maker states BS EN 61386-21 "
    "and BS 4607; BS EN 60423 is not stated: ask the maker where the specification lists it.",
    "Earth terminal: PVC conduit systems are provided with copper or brass terminals (DEWA 2017 [p.39]; FEWA 2020 "
    "[p.45]); plastic boxes for accessories have copper or brass earth terminals (DoE EWR 2020 cl. 7.4.9 [p.54]). Not "
    "stated in the catalogue: confirm with the maker or fit on site.",
    "Temperature: suitable for ambient up to 48 °C (Dubai) or 50 °C (Northern Emirates), no softening at 70 °C, "
    "non-hygroscopic and fire retardant (DEWA 2017 [p.39]; FEWA 2020 [p.45]). Not stated in the catalogue: confirm "
    "with the maker.",
    "Installation: boxes fixed to the structure independently of the conduit; conduit ends secured with the adhesive "
    "the manufacturer recommends (DEWA 2017 [p.55]). Concealed boxes with the lid flush with the finished surface "
    "(DEWA 2017 [p.56]); maximum two 90° bends between inspection or pulling points (DoE EWR 2020 cl. 7.4.13 [p.55]).",
    "Fire risk: PVC conduit systems are not used surface-mounted in industrial areas or where there is a fire risk; "
    "use galvanised steel there (DEWA 2017 [p.56]; FEWA 2020 [p.48]; DoE EWR 2020 cl. 7.4.5 [p.54]).",
]

BOXES = [{"ref": f"HT-JB-{k + 1}", "name": f"Hotace uPVC conduit {t[0].lower() + t[1:]}",
          "short": f"uPVC conduit {t[0].lower() + t[1:]}, 19, 20 and 25 mm entries", "specs": [("Entries", "19, 20, 25 mm")],
          "standards": FIT_STANDARDS, "compliance": BOX_COMPLIANCE} for k, (t, _) in enumerate(BOX_TYPES)]


def boxes_family():
    rows = [("Manufacturer", f"{MAKER} (Hotace brand)"), ("Type", "uPVC electrical conduit junction boxes")]
    rows += [(t.replace(" junction box", "").replace("Loop in box (back entry)", "Loop in box, back entry"),
              "19, 20, 25 mm") for t, _ in BOX_TYPES]
    rows += [("Material", "uPVC"), ("Colours", "Black, White"),
             ("Dimensions", "not stated in the catalogue: confirm with the maker")]
    return {"specs": rows, "standards": FIT_STANDARDS, "notes": BOX_NOTES, "compliance": BOX_COMPLIANCE,
            "applications": ["Junction, pull and outlet points in concealed and surface uPVC conduit installations in "
                             "villas, apartments and offices.",
                             "Loop in box (back entry) for ceiling points fed from conduit in the slab."]}


def boxes_path():
    return f"{SUBMITTAL_DIR}/{BOX_FILE}"


assert len(BOX_TYPES) == 9


BOX_SLUG = "hotace-upvc-conduit-junction-boxes"


def hotace_boxes_products():
    """One product page for the nine junction box types (price on request)."""
    f = boxes_family()
    return [{
        "slug": BOX_SLUG,
        "wa_name": "Hotace uPVC Conduit Junction Boxes",
        "category": "cable-management",
        "image": f"{BOX_SLUG}.webp",
        "name": "Hotace uPVC Conduit Junction Boxes, 19/20/25 mm (BS 4607 / BS EN 61386-21)",
        "detail": "Nine junction box types for 19, 20 and 25 mm uPVC conduit, black or white",
        "price": 0,
        "unit": "Nos",
        "brands": [BRAND],
        "description": (f"uPVC electrical conduit junction boxes made by {MAKER} under the Hotace brand to BS 4607 and "
                        "BS EN 61386-21: terminal one way, two way angle, two way straight, tee three way, intersection "
                        "four way, U way, Y way and H way junction boxes and the loop in box (back entry), each with "
                        "19, 20 or 25 mm conduit entries, in black or white."),
        "sizes": [f"{k}: {v}" for k, v in f["specs"]],
        "seo_title": "Hotace uPVC Conduit Junction Boxes BS 4607 | Buildora",
    }]


def hotace_boxes_enrichment():
    f = boxes_family()
    return {BOX_SLUG: {
        "applications": f["applications"], "notes": BOX_NOTES, "standards": FIT_STANDARDS,
        "submittal": "/" + boxes_path(),
        "submittal_docs": "page 3 of the Hotace uPVC electrical conduit catalogue",
    }}
