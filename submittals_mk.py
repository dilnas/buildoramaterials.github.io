"""
MK Essentials wiring accessories with a downloadable technical submittal.

Source: MK Electric "MK Essentials" brochure UKMK448-0525-ME (© 2025 Honeywell International Inc.),
product selector pages 12, 14, 16 and 19 and the features page 10. Kept outside the repo in
~/Desktop/submital/library/switch/MK/MK-Essentials-brochure.pdf. Every value below is printed there.
The brochure photos are 82 px, so the product images are line redraws (draw_mk_essentials.py in the
private references repo).

products_data.py appends these to PRODUCTS; product_enrichment.py adds their standards, notes,
applications and submittal download. Built by build-mk-submittal.py.
"""
from submittals_data import SUBMITTAL_DIR, _DP_APPLIANCE, _NO_RULE, _SWITCH

BRAND = "MK"
EDITION = "MK Electric “MK Essentials” brochure, ref. UKMK448-0525-ME (© 2025 Honeywell International Inc.)"
FINISHES = "Matte Black (MBK), Pearl (PRL), Charcoal (CHA), Titanium (TTA), Champagne (CHM)"

# Annex pages: (title, PDF page, half of the two-page spread: 0 left, 1 right, None single page, brochure page)
ANNEX = {
    "A-SK": ("Product selector: switched socket outlets, flush 13 A", 7, 0, 12),
    "A-SW": ("Product selector: wide rocker switches, flush 10 A and 20 A", 9, 0, 16),
    "A-HC": ("Product selector: connection units and high current DP switches", 8, 0, 14),
    "A-DV": ("Product selector: hotel pack, Euro and Grid Plus frontplates, data sockets", 10, 1, 19),
    "G-FT": ("Range features: clip-on surround, terminals, dual earth, finish", 6, 0, 10),
}
STAMP_TITLE = {"A-SK": "Switched socket outlets", "A-SW": "Wide rocker switches", "A-HC": "High current DP switches",
               "A-DV": "Frontplates and data sockets", "G-FT": "Range features"}

_COMMON = [
    ("Finish", "White (WHI), high gloss"),
    ("Material", "Moulded in polycarbonate"),
    ("Front", "Screwless, tool-free clip-on surround"),
    ("Terminals", "Captive and backed-out terminal screws; terminal markings moulded on the rear"),
]


def _switch(gangs, ref, price):
    word = {1: "1-Gang", 2: "2-Gang", 3: "3-Gang"}[gangs]
    return {
        "ref": ref, "price": price,
        "slug": f"mk-essential-{gangs}g-1w-switch-{ref[2:6]}-white",   # slug kept from the first listing (published URL)
        "name": f"MK Essentials {word} 2-Way Switch 10A, White ({ref})",
        "short": f"{word.lower()} single-pole 2-way wide rocker switch, 10 A",
        "detail": f"IEC 60669-1 10A {word.lower()} 2-way wide rocker switch, 86 x 86 mm",
        "seo": f"MK {ref} Essentials {word} 2-Way Switch 10A",
        "intro": (f"MK Essentials {word.lower()} single-pole two-way wide rocker switch, 10 A, in white. Two-way switching "
                  f"for lighting controlled from two places; it also works as a one-way switch. Screwless clip-on surround, "
                  f"86 x 86 mm plate for a 35 mm box."),
        "specs": [("Reference", ref), ("Range", "MK Essentials"),
                  ("Type", f"Wide rocker switch, {gangs} gang SP two-way"), ("Rating", "10 A (flush)"),
                  ("Dimensions", "86 x 86 mm"), ("Fixing centres", "60.3 mm"), ("Mounting box", "35 mm, 866ZICS6-C")]
                 + _COMMON + [("Metal front plate", "MVFP003*** (Matte Black, Brushed Stainless Steel, Brushed Brass), "
                               "supplied without the switch module"),
                              ("Other finishes", FINISHES)],
        "standards": ["IEC 60669-1:2017"],
        "notes": [f"Two-way switch. The one-way version is {ref.replace('WHI', 'W1WHI')}.",
                  "Rated voltage is not printed in the brochure for this switch; confirm with MK where the "
                  "specification asks for it."],
        "applications": ["Lighting in villas, apartments and offices, including staircases and corridors switched from two points."],
        "annex": ["A-SW", "G-FT"],
        "compliance": [_SWITCH + " This switch is declared by MK to IEC 60669-1:2017 (BS EN 60669-1 is the British "
                       "adoption); ask MK for the BS EN declaration if the consultant needs it."],
    }


_SOCKET_COMPLIANCE = [  # same authority clauses as the Legrand double-pole sockets (281116CH, 281117CH)
    "Switching: double-pole switched BS 1363 socket, as required in Dubai and Northern Emirates (DEWA 2017 [p.42]; Dubai "
    "Building Code G.4.13.2, Fig. G.11 [p.438]; FEWA 2020 [p.55]) and accepted in Abu Dhabi (DoE EWR 2020 cl. 7.1.1 [p.51]).",
    "Two earth terminals where dual ECCs are used (DEWA 2017 [p.52]): fitted, per MK's dual earth note.",
    "Protection: socket circuits on a 30 mA RCD/RCCB (DEWA 2017 [p.69]; DoE EWR 2020; FEWA 2020 [p.55]).",
    "Mounting (Dubai): general-purpose sockets 45 cm above finished floor, kitchen 25 cm above the worktop; none within 2 m "
    "of a sink tap and none in bathrooms (DEWA 2017 cl. 7.4.3 [p.64]).",
]


def _socket(gangs, ref, sp_ref, neon_ref):
    word = {1: "1-Gang", 2: "2-Gang"}[gangs]
    size, centres, box = (("86 x 86 mm", "60.3 mm", "35 mm, 1 gang 866ZICS6-C (for extra wiring space)") if gangs == 1 else
                          ("86 x 146 mm", "120.6 mm", "35 mm, 2 gang 886ZICS6-C (for extra wiring space)"))
    return {
        "ref": ref, "price": 0,
        "slug": f"mk-essentials-{gangs}-gang-13a-double-pole-switched-socket-{ref.lower()}",
        "name": f"MK Essentials {word} 13A Double-Pole Switched Socket, White ({ref})",
        "short": f"{word.lower()} 13 A double-pole switched socket with dual earth terminals",
        "detail": f"BS 1363-2 13A {word.lower()} double-pole switched socket, {size.replace(' mm', '')} mm",
        "seo": f"MK {ref} {word} 13A Double-Pole Socket",
        "intro": (f"MK Essentials {word.lower()} 13 A switched socket, double-pole, with dual earth terminals, in white. "
                  f"The double-pole version of {sp_ref}, for installations in Dubai and the Northern Emirates where "
                  f"sockets must switch both poles. {size} plate for a 35 mm box."),
        "specs": [("Reference", ref), ("Range", "MK Essentials"),
                  ("Type", f"{gangs} gang DP switched socket outlet with dual earth terminals"), ("Rating", "13 A (flush)"),
                  ("Switching", "Double-pole (DP)"),
                  ("Earth", "Dual earth terminals: two earth terminals for a double earth connection, as specified in BS 7671"),
                  ("Dimensions", size), ("Fixing centres", centres), ("Mounting box", box)]
                 + _COMMON + [("Metal front plate", f"MVFP00{gangs}*** (Matte Black, Brushed Stainless Steel, Brushed Brass), "
                               "supplied without the socket module"),
                              ("Other finishes", FINISHES)],
        "standards": ["BS 1363-2:2023", "SASO 2203:2018"],
        "notes": [f"Single-pole version: {sp_ref} (not compliant in Dubai and the Northern Emirates).",
                  f"The version with neon is {neon_ref}.",
                  "Rated voltage is not printed in the brochure for this socket; confirm with MK where the "
                  "specification asks for it."],
        "applications": ["General-purpose power points in villas, apartments, offices and shops across the UAE."],
        "annex": ["A-SK", "G-FT"],
        "compliance": _SOCKET_COMPLIANCE,
    }


ITEMS = [
    _switch(1, "MV4781WHI", 7),
    _switch(2, "MV4782WHI", 9),
    _switch(3, "MV4783WHI", 16),
    {
        "ref": "MV4787NWHI", "price": 0,
        "slug": "mk-essential-20a-1g-dp-switch-with-neon-mv4787-white",
        "name": "MK Essentials 1-Gang 20A Double-Pole Switch with Neon, White (MV4787NWHI)",
        "short": "1-gang 20 A double-pole wide rocker switch with neon",
        "detail": "IEC 60669-1 20A 1-gang double-pole switch with neon indicator, 86 x 86 mm",
        "seo": "MK MV4787NWHI 20A Double-Pole Switch with Neon",
        "intro": ("MK Essentials 1-gang 20 A double-pole wide rocker switch with neon indicator, in white. For fixed "
                  "appliances such as water heaters and air conditioning units. 86 x 86 mm plate for a 35 mm box."),
        "specs": [("Reference", "MV4787NWHI"), ("Range", "MK Essentials"),
                  ("Type", "1 gang 20A DP wide rocker switch with neon"), ("Rating", "20 A"),
                  ("Poles", "Double-pole"), ("Indicator", "Neon"),
                  ("Dimensions", "86 x 86 mm"), ("Fixing centres", "60.3 mm"), ("Mounting box", "35 mm, 866ZICS6-C")]
                 + _COMMON + [("Metal front plate", "MVFP003*** (Matte Black, Brushed Stainless Steel, Brushed Brass), "
                               "supplied without the switch module"),
                              ("Other finishes", FINISHES)],
        "standards": ["IEC 60669-1:2017"],
        "notes": ["MV4787WHI without the N is a different product (20 A single-pole two-way switch, no neon).",
                  "Rated voltage is not printed in the brochure for this switch; confirm with MK where the "
                  "specification asks for it."],
        "applications": ["Water heaters, split air conditioning units and other fixed appliances up to 20 A."],
        "annex": ["A-HC", "G-FT"],
        "compliance": [_DP_APPLIANCE + " This switch is double-pole with a neon indicator.",
                       _SWITCH + " This switch is declared by MK to IEC 60669-1:2017."],
    },
    {
        "ref": "MV428WHI", "price": 0,
        "slug": "mk-essential-1g-data-socket-mv428-white",
        "name": "MK Essentials Data Socket, White (MV428WHI)",
        "short": "data socket, single outlet",
        "detail": "Data socket, 86 x 86 mm plate for a 46 mm box",
        "seo": "MK MV428WHI Essentials Data Socket, White",
        "intro": ("MK Essentials data socket in white, with a single shuttered outlet as pictured by MK. 86 x 86 mm plate on "
                  "a 46 mm box, matching the MK Essentials switches and sockets."),
        "specs": [("Reference", "MV428WHI"), ("Range", "MK Essentials"), ("Type", "Data socket"),
                  ("Outlets", "1 (as pictured in the MK brochure)"),
                  ("Dimensions", "86 x 86 mm"), ("Fixing centres", "60.3 mm"), ("Mounting box", "46 mm, 877ZIC"),
                  ("Finish", "White (WHI), high gloss"),
                  ("Metal front plate", "MVFP001*** (Matte Black, Brushed Stainless Steel, Brushed Brass)"),
                  ("Other finishes", FINISHES)],
        "standards": ["IEC 1180", "EN 50173", "TIA 568", "EN41003"],
        "standards_note": "as printed in the MK brochure",
        "notes": ["The brochure does not state the cabling category (Cat 5e, Cat 6 or Cat 6A) or the connector type: "
                  "confirm with MK before submitting against a structured cabling specification.",
                  "Needs a 46 mm deep box (877ZIC), deeper than the 35 mm box used for the switches."],
        "applications": ["Single network points in offices, bedrooms and living rooms."],
        "annex": ["A-DV", "G-FT"],
        "compliance": [_NO_RULE],
    },
    _socket(1, "MV2757DPWHI", "MV2757WHI", "MV2657DPWHI"),
    _socket(2, "MV2747DPWHI", "MV2747WHI", "MV2647DPWHI"),
]


def submittal_path(item):
    return f"{SUBMITTAL_DIR}/mk-{item['ref'].lower()}-technical-submittal.pdf"


def image_name(item):
    return f"mk-{item['ref'].lower()}.webp"


def seo_title(it):
    t = f"{it['seo']} | Buildora"
    assert len(t) <= 60, t
    return t


def mk_products():
    """Product dicts in the products_data.py shape."""
    return [{
        "slug": it["slug"],
        "wa_name": it["name"],
        "category": "switch",
        "image": image_name(it),
        "name": it["name"],
        "detail": it["detail"],
        "price": it["price"],
        "unit": "Box",
        "brands": [BRAND],
        "description": it["intro"],
        "sizes": [f"{k}: {v}" for k, v in it["specs"]],
        "ref": it["ref"],
        "seo_title": seo_title(it),
    } for it in ITEMS]


def mk_enrichment():
    """Entries in the product_enrichment.py shape."""
    return {it["slug"]: {
        "applications": it["applications"], "notes": it["notes"], "standards": it["standards"],
        "submittal": "/" + submittal_path(it),
        "submittal_docs": "the MK Essentials brochure pages for this item",
    } for it in ITEMS}


assert len({i["ref"] for i in ITEMS}) == len({i["slug"] for i in ITEMS}) == len(ITEMS) == 7
assert all(set(i["annex"]) <= set(ANNEX) for i in ITEMS)
assert all(i["compliance"] for i in ITEMS), "every MK item needs a Site compliance box"
