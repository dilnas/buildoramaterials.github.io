"""
Legrand wiring accessories with a downloadable technical submittal.

Source: a private Buildora project submittal (08 Dec 2026) and the
original Legrand datasheets in its annex. Every value below is taken from that
document. The public submittals made by build-submittals.py carry no project,
client or quantity details: those stay in the original project file.

products_data.py appends these to PRODUCTS; product_enrichment.py adds their
standards, applications and submittal download.
"""

SUBMITTAL_DIR = "assets/submittals"

# Finishes listed on every Mallia Senses datasheet (front colour codes).
MALLIA_FINISHES = ("Matt White (MW), Matt Grey (MG), Matt Black (MB), Dark Silver (DS), "
                   "Champagne (CH), Dark Bronze (DB), Brushed Aluminium (BA), "
                   "Brushed Black (BB), Brushed Champagne (BC)")
MALLIA_COMMON = [
    ("Frame", "Steel"),
    ("Fixing", "Supplied with M3.5 screws for flush or surface-mounted BS boxes"),
    ("Self-extinguishing", "850 °C / 30 s for parts holding live parts; 650 °C / 30 s for other insulating parts"),
    ("Other finishes in the range", MALLIA_FINISHES),
]
BS_SOCKET_SP_COMPLIANCE = [  # checked against the DEWA, DBC, DoE and FEWA texts
    "Switching: Dubai and Northern Emirates require double-pole switched BS 1363 sockets (DEWA 2017 [p.42]; Dubai Building "
    "Code G.4.13.2, Fig. G.11 [p.438]; FEWA 2020 [p.55]). This single-pole socket suits Abu Dhabi (DoE EWR 2020 cl. 7.1.1 "
    "[p.51]: BS 1363 with switch). For Dubai and Northern Emirates submit the double-pole version.",
    "Shutters and two earth terminals: as required for BS 1363 sockets and dual ECCs (DEWA 2017 [p.42], [p.52]).",
    "Protection: socket circuits on a 30 mA RCD/RCCB (DEWA 2017 [p.69]; DoE EWR 2020; FEWA 2020).",
    "Mounting (Dubai): general-purpose sockets 45 cm above finished floor, kitchen 25 cm above the worktop; none within 2 m "
    "of a sink tap and none in bathrooms (DEWA 2017 cl. 7.4.3 [p.64]).",
]
PLEXO_COMMON = [
    ("Box and support", "Reinforced PP"),
    ("Mechanism", "PC"),
    ("Terminals", "Automatic (tool-free), 1.5 to 2.5 mm², 1 or 2 conductors, strip 12 mm"),
    ("Durability", "UV-resistant, halogen-free, salt spray resistance 7 days (168 h)"),
    ("Temperature", "Use -10 to +40 °C; storage -25 to +60 °C"),
    ("Frequency", "50 Hz"),
]
MALLIA_TEMP = ("Temperature", "Operating -5 to +50 °C; storage -10 to +70 °C")

# (annex id, title, first page, last page) in the source PDF, 1-based.
ANNEX = {
    "A1": ("Legrand datasheet F03220EN-00, Mallia Senses 16AX switches", 16, 17),
    "A2": ("Legrand datasheet F03222EN-00, Mallia Senses 20AX DP switches", 18, 18),
    "A3": ("Legrand datasheet F03224EN-00, Mallia Senses 45A DP switches", 19, 19),
    "A4": ("Legrand datasheet F03251EN-00, Mallia Senses BS 13A sockets", 20, 21),
    "A5": ("Legrand datasheet F03233EN-00, Mallia Senses multistandard sockets with USB", 22, 23),
    "A6": ("Legrand datasheet F03234EN-00, Mallia Senses shaver supply unit", 24, 24),
    "A7": ("Legrand datasheet F03235EN-00, Mallia Senses fused connection units", 25, 25),
    "A8": ("Legrand datasheet F03236EN-00, Mallia Senses cable outlets", 26, 26),
    "A9": ("Legrand datasheet F03239EN-00, Mallia Senses data outlets", 27, 27),
    "A10": ("Legrand datasheet F03415EN-00, Plexo IP55 lighting controls", 28, 29),
    "A11": ("Legrand datasheet F03978EN-00, Plexo IP55 BS socket with switch", 30, 30),
    "B1": ("Legrand F01020EN-02, screed floor system (extract)", 31, 35),
    "B2": ("Legrand F01367EN-05, pop-up floor system (extract)", 36, 39),
    "C1-43": ("Legrand Mallia Senses catalogue, page 43 (extract)", 40, 40),
    "C1-56": ("Legrand Mallia Senses catalogue, page 56 (extract)", 43, 43),
    "C1-57": ("Legrand Mallia Senses catalogue, page 57 (extract)", 44, 44),
    "D1": ("CB test certificate FR_719315 with annex (LCIE)", 45, 48),
    "D2": ("Product Environmental Profile LGRP-01346, switches", 49, 52),
    "D3": ("Product Environmental Profile LGRP-01204, BS sockets", 53, 56),
    "D4": ("Product Environmental Profile LGRP-01205, floor box system", 57, 63),
}

ITEMS = [
    {
        "ref": "281125CH", "photo": "p06_1",
        "slug": "legrand-mallia-senses-1-gang-usb-c-socket-281125ch",
        "name": "Legrand Mallia Senses 1-Gang Multistandard Socket with USB-C, Champagne (281125CH)",
        "short": "1-gang multistandard switched socket with USB Type-C charger",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "16A multistandard switched socket with USB Type-C 5V 3A (15W), 86 x 86 mm",
        "intro": "A 1-gang switched socket from Legrand's Mallia Senses range with a built-in USB Type-C charger, in champagne. "
                 "The multistandard socket accepts BS and other plug types, and the USB-C port charges phones, tablets, watches and power banks without an adaptor.",
        "specs": [
            ("Legrand reference", "281125CH"),
            ("Socket rating", "16A 250V~ / 15A 127V~ (also 2.5, 5, 6, 10, 13A at 250V~)"),
            ("USB output", "Type-C, 5V 3.0A, 15W"),
            ("USB input", "100-240V~, 50-60 Hz; standby consumption 0.075 W; efficiency level VI"),
            ("Switching", "Single-pole switched"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC plate and rocker, PP base, steel frame"),
            ("Terminals", "Screw, 3 x 2.5 / 3 x 4 / 2 x 6 mm², strip 12 mm"),
            ("Temperature", "Operating -5 to +35 °C; storage -20 to +70 °C"),
        ] + MALLIA_COMMON,
        "standards": ["Legrand declares conformity with installation and manufacturing standards (datasheet F03233EN-00)"],
        "notes": [
            "Multistandard socket, not a BS 1363 socket. For general-purpose outlets use the BS 13A double-pole sockets 281116CH (1-gang) or 281117CH (2-gang).",
            "Single-pole switched. Check against the project specification where double-pole switching is required.",
            "Fast-charge USB Power Delivery version 281125ACH (18W) is available on request (Mallia Senses catalogue page 56).",
        ],
        "applications": ["Bedside, desk and kitchen-counter positions where devices are charged from the wall.",
                         "Villas, apartments, hotel rooms and offices using the Mallia Senses range."],
        "annex": ["A5", "C1-56"],
    },
    {
        "ref": "281123CH", "photo": "p06_0",
        "slug": "legrand-mallia-senses-2-gang-usb-a-c-socket-281123ch",
        "name": "Legrand Mallia Senses 2-Gang Multistandard Socket with USB A+C, Champagne (281123CH)",
        "short": "2-gang multistandard switched sockets with USB Type-A and Type-C charger",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "Twin 16A multistandard switched sockets with USB A+C 5V 3A (15W shared), 146 x 86 mm",
        "intro": "A 2-gang switched socket from Legrand's Mallia Senses range with a USB Type-A and a Type-C charging port, in champagne. "
                 "Both multistandard sockets accept BS and other plug types.",
        "specs": [
            ("Legrand reference", "281123CH"),
            ("Socket rating", "16A 250V~ / 15A 127V~ per socket"),
            ("USB output", "Type-A + Type-C, 5V 3.0A, 15W shared between both ports"),
            ("USB input", "220-240V~, 50-60 Hz; standby consumption 0.075 W; efficiency level VI"),
            ("Switching", "Single-pole switched"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "146 x 86 mm"),
            ("Material", "PC plate and rocker, PP base, steel frame"),
            ("Terminals", "Screw, 3 x 2.5 / 3 x 4 / 2 x 6 mm², strip 12 mm"),
            ("Temperature", "Operating -5 to +35 °C; storage -20 to +70 °C"),
        ] + MALLIA_COMMON,
        "standards": ["Legrand declares conformity with installation and manufacturing standards (datasheet F03233EN-00)"],
        "notes": [
            "Multistandard sockets, not BS 1363. Use the double-pole 281117CH where a BS twin socket is specified.",
            "USB output is 15W shared across the A and C ports. A 27W Power Delivery version, 281138CH, is available on request.",
        ],
        "applications": ["Living rooms, studies and kitchens where two appliances and a device charge from one plate."],
        "annex": ["A5", "C1-56"],
    },
    {
        "ref": "281111CH", "photo": "p07_1",
        "slug": "legrand-mallia-senses-1-gang-13a-switched-socket-281111ch",
        "name": "Legrand Mallia Senses 1-Gang 13A Switched Socket, Champagne (281111CH)",
        "short": "1-gang BS 13A switched socket outlet, shuttered",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "BS 1363 13A single-pole switched socket with safety shutters, 86 x 86 mm",
        "intro": "A 1-gang 13A BS socket outlet from Legrand's Mallia Senses range, single-pole switched with safety shutters, in champagne. "
                 "It accepts BS 1363 fused plugs and is covered by CB test certificate FR_719315.",
        "specs": [
            ("Legrand reference", "281111CH"),
            ("Rating", "13A 250V~"),
            ("Switching", "Single-pole switched; safety shutters"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm; for 35 mm deep BS boxes"),
            ("Material", "PC plate and rocker, PP base, steel frame"),
            ("Terminals", "Screw, 3 x 2.5 / 3 x 4 / 2 x 6 mm², strip 12 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 1363-2", "SS 145-2", "MS 589-2", "CB test certificate FR_719315 (LCIE)"],
        "notes": [
            "Single-pole switched. The double-pole version in the same range and finish is 281116CH.",
            "CB certificate FR_719315 lists the single-pole references only.",
        ],
        "applications": ["General-purpose BS socket outlets in villas, apartments and offices."],
        "annex": ["A4", "D1", "D3"],
    },
    {
        "ref": "281113CH", "photo": "p07_0",
        "slug": "legrand-mallia-senses-2-gang-13a-switched-socket-281113ch",
        "name": "Legrand Mallia Senses 2-Gang 13A Switched Socket, Champagne (281113CH)",
        "short": "2-gang BS 13A switched socket outlet, shuttered",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "BS 1363 twin 13A single-pole switched socket with safety shutters, 146 x 86 mm",
        "intro": "A 2-gang 13A BS socket outlet from Legrand's Mallia Senses range, single-pole switched with safety shutters, in champagne. "
                 "It accepts BS 1363 fused plugs and has two earth terminals.",
        "specs": [
            ("Legrand reference", "281113CH"),
            ("Rating", "13A 250V~"),
            ("Switching", "Single-pole switched; safety shutters; 2 earth terminals"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "146 x 86 mm; for 35 mm deep BS boxes"),
            ("Material", "PC plate and rocker, PP base, steel frame"),
            ("Terminals", "Screw, 3 x 2.5 / 3 x 4 / 2 x 6 mm², strip 12 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 1363-2", "SS 145-2", "MS 589-2", "CB test certificate FR_719315 (LCIE)"],
        "notes": [
            "Single-pole switched. The double-pole version in the same range and finish is 281117CH (Legrand datasheet "
            "F03251EN-00, same dimensions).",
        ],
        "compliance": BS_SOCKET_SP_COMPLIANCE,
        "applications": ["Twin socket positions in living areas, kitchens and offices."],
        "annex": ["A4", "D1"],
    },
    {
        "ref": "281116CH", "photo": None,  # no photo in the source: image is Legrand's datasheet drawing (F03251EN-00)
        "slug": "legrand-mallia-senses-1-gang-13a-double-pole-switched-socket-281116ch",
        "name": "Legrand Mallia Senses 1-Gang 13A Double-Pole Switched Socket, Champagne (281116CH)",
        "short": "1-gang BS 13A double-pole switched socket outlet",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "BS 1363 13A double-pole switched socket, 86 x 86 mm",
        "intro": "A 1-gang 13A BS socket outlet from Legrand's Mallia Senses range, double-pole switched, in champagne. "
                 "It accepts BS 1363 fused plugs and is the double-pole version of 281111CH.",
        "specs": [
            ("Legrand reference", "281116CH"),
            ("Rating", "13A 250V~"),
            ("Switching", "Double-pole switched"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm (datasheet dimensions C 30.9, D 21.1 mm); for 35 mm deep BS boxes"),
            ("Material", "PC rocker, PP base, steel frame"),
            ("Terminals", "Screw, 3 x 2.5 / 3 x 4 / 2 x 6 mm², strip 12 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 1363-2", "SS 145-2", "MS 589-2"],
        "notes": [
            "Double-pole switched version of 281111CH, same plate size. The version with LED indicator is 281118CH, available on request.",
            "The datasheet does not state two earth terminals for this reference. Where two ECCs are run, confirm the earth terminals with Legrand.",
        ],
        "compliance": [
            "Switching: double-pole switched BS 1363 socket, as required in Dubai and Northern Emirates (DEWA 2017 [p.42]; Dubai "
            "Building Code G.4.13.2, Fig. G.11 [p.438]; FEWA 2020 [p.55]) and accepted in Abu Dhabi (DoE EWR 2020 cl. 7.1.1 [p.51]).",
            "Two earth terminals are needed where dual ECCs are used (DEWA 2017 [p.52]): not stated for this reference.",
            "Protection: socket circuits on a 30 mA RCD/RCCB (DEWA 2017 [p.69]; DoE EWR 2020; FEWA 2020 [p.55]).",
            "Mounting (Dubai): general-purpose sockets 45 cm above finished floor, kitchen 25 cm above the worktop; none within 2 m "
            "of a sink tap and none in bathrooms (DEWA 2017 cl. 7.4.3 [p.64]).",
        ],
        "applications": ["Single socket positions in bedrooms, offices and corridors on Dubai and Northern Emirates projects."],
        "annex": ["A4"],
    },
    {
        "ref": "281117CH", "photo": None,  # no photo in the source: image is Legrand's datasheet drawing (F03251EN-00)
        "slug": "legrand-mallia-senses-2-gang-13a-double-pole-switched-socket-281117ch",
        "name": "Legrand Mallia Senses 2-Gang 13A Double-Pole Switched Socket, Champagne (281117CH)",
        "short": "2-gang BS 13A double-pole switched socket outlet",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "BS 1363 twin 13A double-pole switched socket, 146 x 86 mm",
        "intro": "A 2-gang 13A BS socket outlet from Legrand's Mallia Senses range, double-pole switched, in champagne. "
                 "It accepts BS 1363 fused plugs and is the double-pole version of 281113CH.",
        "specs": [
            ("Legrand reference", "281117CH"),
            ("Rating", "13A 250V~"),
            ("Switching", "Double-pole switched"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "146 x 86 mm (datasheet dimensions C 30.4, D 20.4 mm); for 35 mm deep BS boxes"),
            ("Material", "PC rocker, PP base, steel frame"),
            ("Terminals", "Screw, 3 x 2.5 / 3 x 4 / 2 x 6 mm², strip 12 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 1363-2", "SS 145-2", "MS 589-2"],
        "notes": [
            "Double-pole switched version of 281113CH, same plate size. The version with LED indicator is 281119CH, available on request.",
            "The datasheet states two earth terminals for 281113CH only. Where two ECCs are run, confirm the earth terminals with Legrand.",
        ],
        "compliance": [
            "Switching: double-pole switched BS 1363 socket, as required in Dubai and Northern Emirates (DEWA 2017 [p.42]; Dubai "
            "Building Code G.4.13.2, Fig. G.11 [p.438]; FEWA 2020 [p.55]) and accepted in Abu Dhabi (DoE EWR 2020 cl. 7.1.1 [p.51]).",
            "Two earth terminals are needed where dual ECCs are used (DEWA 2017 [p.52]): not stated for this reference.",
            "Protection: socket circuits on a 30 mA RCD/RCCB (DEWA 2017 [p.69]; DoE EWR 2020; FEWA 2020 [p.55]).",
            "Mounting (Dubai): general-purpose sockets 45 cm above finished floor, kitchen 25 cm above the worktop; none within 2 m "
            "of a sink tap and none in bathrooms (DEWA 2017 cl. 7.4.3 [p.64]).",
        ],
        "applications": ["Twin socket positions in living areas, kitchens and offices on Dubai and Northern Emirates projects."],
        "annex": ["A4"],
    },
    {
        "ref": "281061CH", "photo": "p08_0",
        "slug": "legrand-mallia-senses-20ax-double-pole-switch-281061ch",
        "name": "Legrand Mallia Senses 20AX Double-Pole Switch with Indicator, Champagne (281061CH)",
        "short": "1-gang 20AX double-pole switch with red indicator",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "20AX 250V~ double-pole switch with red indicator, 86 x 86 mm",
        "intro": "A 1-gang 20AX double-pole switch with a red indicator from Legrand's Mallia Senses range, in champagne, "
                 "for isolating appliance circuits.",
        "specs": [
            ("Legrand reference", "281061CH"),
            ("Rating", "20AX 250V~, double-pole"),
            ("Indicator", "Red indicator"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm; minimum box depth 35 mm"),
            ("Material", "PC rocker and base, PP base cover, steel frame"),
            ("Terminals", "Screw, 3 x 1 / 3 x 1.5 / 2 x 2.5 / 1 x 4 mm², strip 8 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS EN 60669-1", "MS/IEC 60669-1", "SS 227"],
        "notes": ["Double-pole switching for appliance isolation."],
        "applications": ["Isolation of water heaters, dishwashers, washing machines and other fixed appliances."],
        "annex": ["A2"],
    },
    {
        "ref": "281071CH", "photo": "p08_2",
        "slug": "legrand-mallia-senses-45a-double-pole-switch-281071ch",
        "name": "Legrand Mallia Senses 45A Double-Pole Switch with Indicator, Champagne (281071CH)",
        "short": "1-gang 45A double-pole switch with indicator",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "45A 250V~ double-pole switch with red indicator, 86 x 86 mm",
        "intro": "A 1-gang 45A double-pole switch with a red indicator from Legrand's Mallia Senses range, in champagne. "
                 "Legrand designs it to control fixed appliances such as cookers, ovens, showers and air-conditioning units.",
        "specs": [
            ("Legrand reference", "281071CH"),
            ("Rating", "45A 250V~, double-pole"),
            ("Indicator", "Red indicator"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC rocker and base, steel frame"),
            ("Terminals", "Screw, 2 x 6 / 1 x 10 mm², strip 22 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS EN 60669-1", "MS/IEC 60669-1", "BS 4177"],
        "notes": ["Circuit design, cable sizing and protection are by the electrical designer or contractor."],
        "applications": ["Cooker, oven, shower and air-conditioning unit control."],
        "annex": ["A3"],
    },
    {
        "ref": "689651", "photo": None,  # image is a clean redraw of Legrand's pictogram (source is 544 px and blurred)
        "slug": "legrand-screed-floor-box-stainless-steel-lid-trim-689651",
        "name": "Legrand Screed Floor Box Stainless-Steel Lid and Trim for Tiled Floors (689651)",
        "short": "Screed floor box, stainless-steel lid and trim for tiled floor",
        "range": "Legrand floor systems", "finish": "Stainless steel",
        "detail": "Stainless-steel lid and trim for 8-15 mm tile or marble, 264 x 264 mm, 3-row screed floor box",
        "intro": "The stainless-steel lid and trim for Legrand's screed floor box system, made for 8 to 15 mm tile or marble floors. "
                 "Built up with a backbox and inserts, it gives a flush floor outlet for twin sockets and data.",
        "specs": [
            ("Legrand reference", "689651"),
            ("Part", "Lid and trim, stainless steel"),
            ("Floor finish", "Tile or marble, 8 to 15 mm"),
            ("Size", "264 x 264 mm"),
            ("Box", "3 rows; twin socket + dual data per assembly"),
            ("Associated parts", "Backbox 089604 and mechanism support plates; power and data inserts"),
        ],
        "standards": ["Product Environmental Profile LGRP-01205 (floor box system)"],
        "notes": [
            "689651 is the lid and trim only. A complete floor box also needs backbox 089604, mechanism support plates and the power and data inserts.",
            "Buildora prepares the full part list for approval before order.",
        ],
        "applications": ["Open-plan living rooms, majlis, offices and showrooms with power or data in the middle of a tiled floor."],
        "annex": ["B1", "D4"],
    },
    {
        "ref": "054022", "photo": "p09_1",
        "slug": "legrand-pop-up-floor-box-2x3-modules-stainless-054022",
        "name": "Legrand Pop-Up Floor Box, 2 x 3 Modules, Brushed Stainless Steel (054022)",
        "short": "Pop-up floor box, 2 x 3 modules, brushed stainless steel",
        "range": "Legrand floor systems", "finish": "Brushed stainless steel",
        "detail": "Pop-up floor box, 2 x 3 modules, brushed stainless steel, for twin socket",
        "intro": "A Legrand pop-up floor box with 2 x 3 modules in a brushed stainless-steel finish. "
                 "The outlet lifts out when needed and sits flush with the floor when closed.",
        "specs": [
            ("Legrand reference", "054022"),
            ("Type", "Pop-up floor box"),
            ("Capacity", "2 x 3 modules"),
            ("Finish", "Brushed stainless steel"),
            ("Supply", "Supplied to be equipped"),
            ("Associated parts", "Installation kit / backbox and socket mechanisms"),
        ],
        "standards": [],
        "notes": [
            "Supplied to be equipped. The installation kit, backbox and socket mechanisms are ordered separately on one assembly schedule.",
            "Pop-up type. Where a recessed-type cover is specified, use a screed floor box such as 689651.",
        ],
        "applications": ["Meeting rooms, offices and living areas where power is needed away from walls."],
        "annex": ["B2"],
    },
    {
        "ref": "281001CH", "photo": "p09_2",
        "slug": "legrand-mallia-senses-1-gang-2-way-switch-281001ch",
        "name": "Legrand Mallia Senses 1-Gang 2-Way Switch 16AX, Champagne (281001CH)",
        "short": "1-gang 2-way switch, 16AX",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "16AX 250V~ 1-gang 2-way light switch, 86 x 86 mm",
        "intro": "A 1-gang 2-way 16AX light switch from Legrand's Mallia Senses range, in champagne, "
                 "for general lighting control from one or two positions.",
        "specs": [
            ("Legrand reference", "281001CH"),
            ("Rating", "16AX 250V~"),
            ("Type", "1-gang, 2-way"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC rocker and base, PP base cover, steel frame"),
            ("Terminals", "Screw"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS EN 60669-1", "MS/IEC 60669-1"],
        "notes": ["BS 3676 has been withdrawn and replaced by BS EN 60669-1, which this switch is declared to."],
        "applications": ["Room and corridor lighting, including 2-way switching at stairs and doors."],
        "annex": ["A1", "C1-43", "D2"],
    },
    {
        "ref": "281003CH", "photo": "p09_0",
        "slug": "legrand-mallia-senses-2-gang-2-way-switch-281003ch",
        "name": "Legrand Mallia Senses 2-Gang 2-Way Switch 16AX, Champagne (281003CH)",
        "short": "2-gang 2-way switch, 16AX",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "16AX 250V~ 2-gang 2-way light switch, 86 x 86 mm",
        "intro": "A 2-gang 2-way 16AX light switch from Legrand's Mallia Senses range, in champagne, "
                 "controlling two lighting circuits from one plate.",
        "specs": [
            ("Legrand reference", "281003CH"),
            ("Rating", "16AX 250V~"),
            ("Type", "2-gang, 2-way"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC rocker and base, PP base cover, steel frame"),
            ("Terminals", "Screw"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS EN 60669-1", "MS/IEC 60669-1"],
        "notes": ["BS 3676 has been withdrawn and replaced by BS EN 60669-1, which this switch is declared to."],
        "applications": ["Rooms with two lighting circuits, such as main and cove lighting."],
        "annex": ["A1", "D2"],
    },
    {
        "ref": "281142CH", "photo": "p10_0",
        "slug": "legrand-mallia-senses-13a-switched-fused-spur-led-281142ch",
        "name": "Legrand Mallia Senses 13A Switched Fused Connection Unit with LED, Champagne (281142CH)",
        "short": "13A switched fused connection unit with red LED",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "13A switched fused spur with cord outlet and LED power indicator, 86 x 86 mm",
        "intro": "A 13A switched fused connection unit (fused spur) with cord outlet and LED power indicator from Legrand's Mallia Senses range, "
                 "in champagne, for overload protection of fixed appliances.",
        "specs": [
            ("Legrand reference", "281142CH"),
            ("Rating", "13A 250V~"),
            ("Type", "Switched, fused, cord outlet, LED power indicator"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC plate, rocker and base, steel frame"),
            ("Terminals", "Screw, 4 x 1.5 / 2 x 1.5 / 1 x 4 / 1 x 6 mm², strip 12 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 1363-4"],
        "notes": ["BS 1363-4 is the product standard for fused connection units."],
        "applications": ["Fused supply to extractor fans, kitchen appliances and other fixed equipment."],
        "annex": ["A7", "C1-57"],
    },
    {
        "ref": "281147CH", "photo": "p10_2",
        "slug": "legrand-mallia-senses-20a-cable-outlet-281147ch",
        "name": "Legrand Mallia Senses 20A Cable Outlet, Champagne (281147CH)",
        "short": "20A cable outlet",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "20A 250V~ cable outlet plate, 86 x 86 mm, 37 mm overall depth",
        "intro": "A 20A cable outlet from Legrand's Mallia Senses range, in champagne, "
                 "for connecting free-standing appliances to the fixed wiring.",
        "specs": [
            ("Legrand reference", "281147CH"),
            ("Rating", "20A 250V~"),
            ("Protection", "IP20 / IK04"),
            ("Size", "86 x 86 mm; 37 mm overall depth"),
            ("Material", "PC plate and base, steel frame"),
            ("Terminals", "Screw, 3 x 1 / 3 x 1.5 / 2 x 2.5 / 1 x 4 mm², strip 12 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 5733"],
        "notes": ["Cable outlet only, not a fused spur."],
        "applications": ["Final connection of water heaters, hoods and other appliances wired directly."],
        "annex": ["A8"],
    },
    {
        "ref": "281148CH", "photo": "p10_1",
        "slug": "legrand-mallia-senses-45a-cable-outlet-281148ch",
        "name": "Legrand Mallia Senses 45A Cable Outlet, Champagne (281148CH)",
        "short": "45A cable outlet",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "45A 250V~ cable outlet plate, 86 x 86 mm, 42.9 mm overall depth",
        "intro": "A 45A cable outlet from Legrand's Mallia Senses range, in champagne, "
                 "for connecting high-load appliances such as cookers to the fixed wiring.",
        "specs": [
            ("Legrand reference", "281148CH"),
            ("Rating", "45A 250V~"),
            ("Protection", "IP20 / IK04"),
            ("Size", "86 x 86 mm; 42.9 mm overall depth"),
            ("Material", "PC plate and base, steel frame"),
            ("Terminals", "Screw, 2 x 6 / 1 x 10 mm², strip 17 mm"),
            MALLIA_TEMP,
        ] + MALLIA_COMMON,
        "standards": ["BS 5733"],
        "notes": ["Cable outlet only, not a fused spur. Circuit details by the electrical designer."],
        "applications": ["Cooker and other high-load appliance connections, usually paired with a 45A DP switch."],
        "annex": ["A8"],
    },
    {
        "ref": "069711L", "photo": "p11_2",
        "slug": "legrand-plexo-ip55-1-gang-2-way-switch-grey-069711l",
        "name": "Legrand Plexo IP55 Weatherproof 1-Gang 2-Way Switch, Grey (069711L)",
        "short": "Weatherproof 1-gang 2-way switch, IP55, surface-mounted",
        "range": "Plexo", "finish": "Grey",
        "detail": "IP55 / IK08 surface-mounted 10AX 2-way switch, 84.5 x 82 x 61 mm",
        "intro": "A surface-mounted weatherproof 1-gang 2-way switch from Legrand's Plexo range, rated IP55 and IK08, in grey. "
                 "Legrand designs Plexo for outdoor areas and technical rooms such as terraces, gardens, garages and car parks.",
        "specs": [
            ("Legrand reference", "069711L"),
            ("Rating", "10AX 250V~; up to 100 W of LED or compact fluorescent lamps"),
            ("Type", "1-gang, 2-way, surface-mounted"),
            ("Protection", "IP55 / IK08"),
            ("Size", "84.5 x 82 x 61 mm"),
            ("Material", "ABS front plate and rocker; PP + SEBS gland and cover"),
        ] + PLEXO_COMMON,
        "standards": ["Legrand declares conformity with installation and manufacturing standards (datasheet F03415EN-00)"],
        "notes": [
            "Rated 10AX. Check against the project specification where 16A switches are required.",
            "Product marking and standard declaration can be confirmed with Legrand on request.",
        ],
        "applications": ["Terraces, gardens, roofs, car parks, plant rooms and wash areas."],
        "annex": ["A10"],
    },
    {
        "ref": "069750L", "photo": "p11_0",
        "slug": "legrand-plexo-ip55-13a-socket-with-switch-grey-069750l",
        "name": "Legrand Plexo IP55 Weatherproof 13A BS Socket with 2-Way Switch, Grey (069750L)",
        "short": "Weatherproof BS 13A socket outlet with separate 2-way switch, IP55",
        "range": "Plexo", "finish": "Grey",
        "detail": "IP55 / IK08 BS 13A socket plus 10AX 2-way switch in one 2-gang unit, 84.5 x 155.5 mm",
        "intro": "A weatherproof 2-gang unit from Legrand's Plexo range that combines a BS 13A socket outlet and a separate 2-way light switch, "
                 "rated IP55 and IK08, in grey, with a protective flap over the socket.",
        "specs": [
            ("Legrand reference", "069750L"),
            ("Rating", "Socket 13A 250V~; switch 10AX, up to 100 W LED"),
            ("Configuration", "One BS socket outlet + one 2-way switch, horizontal 2-gang"),
            ("Socket switching", "None on the socket: 2P+E outlet; the 2-way switch is a lighting control (datasheet F03978EN-00)"),
            ("Protection", "IP55 / IK08"),
            ("Size", "84.5 x 155.5 x 63.55 mm"),
            ("Material", "ABS front plate, flap and rocker; PP + SEBS gland and cover"),
        ] + PLEXO_COMMON,
        "standards": ["Legrand declares conformity with installation and manufacturing standards (datasheet F03978EN-00)"],
        "notes": [
            "The socket itself is unswitched; the 2-way switch is a separate lighting control, not socket isolation.",
            "Product marking and standard declaration can be confirmed with Legrand on request.",
        ],
        "applications": ["Outdoor sockets on terraces and gardens, garages, workshops and roof plant areas."],
        "annex": ["A11"],
    },
    {
        "ref": "281135CH", "photo": "p11_1",
        "slug": "legrand-mallia-senses-shaver-socket-230v-120v-281135ch",
        "name": "Legrand Mallia Senses Dual-Voltage Shaver Socket 230V/120V, Champagne (281135CH)",
        "short": "Shaver supply socket, dual voltage 230V / 120V",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "Shaver supply unit, 230V / 120V outputs, 20VA max, IP24, 86 x 150 mm",
        "intro": "A dual-voltage shaver supply socket from Legrand's Mallia Senses range, in champagne. "
                 "It supplies electric shavers needing 230V or 120V, up to 20VA, and accepts BS, Euro, US, Australian and Chinese plugs.",
        "specs": [
            ("Legrand reference", "281135CH"),
            ("Output", "230V / 120V, 20VA maximum, 50/60 Hz, isolating transformer"),
            ("Plugs accepted", "BS, Euro, US, Australian and Chinese"),
            ("Protection", "IP24 / IK04"),
            ("Plate size", "86 x 150 mm; box depth more than 45 mm"),
            ("Material", "PC plate, frame and base"),
            ("Terminals", "Screw, 2 x 1.5 / 2 x 2.5 mm², strip 12 mm"),
            MALLIA_TEMP,
            ("Fixing", "Supplied with M3.5 screws for flush or surface-mounted BS boxes"),
            ("Other finishes in the range", MALLIA_FINISHES),
        ],
        "standards": ["BS EN 61558-2-5"],
        "notes": [
            "For shavers only, not a general-purpose socket.",
            "Needs a back box deeper than 45 mm. Bathroom zoning is by the electrical contractor.",
        ],
        "applications": ["Bathrooms and hotel en-suites."],
        "annex": ["A6"],
    },
    {
        "ref": "281165CH", "photo": "p12_1",
        "slug": "legrand-mallia-senses-double-data-outlet-cat6-281165ch",
        "name": "Legrand Mallia Senses Double Data Outlet RJ45 CAT6 UTP, Champagne (281165CH)",
        "short": "Double data outlet, RJ45 CAT6 UTP",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "2 x RJ45 CAT6 UTP data outlet with shutters, 86 x 86 mm",
        "intro": "A double RJ45 CAT6 UTP data outlet with shutters from Legrand's Mallia Senses range, in champagne, "
                 "matching the switches and sockets on the same wall.",
        "specs": [
            ("Legrand reference", "281165CH"),
            ("Type", "2 x RJ45 CAT6 UTP, with shutters"),
            ("Connections", "IDC, accepts 0.4 to 0.8 mm solid copper (22 to 28 AWG)"),
            ("Contacts", "Gold-plated on nickel, 0.8 µm minimum gold"),
            ("Electrical", "Breakdown voltage 1000V; contact resistance 20 mΩ max"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC plate, steel frame"),
            MALLIA_TEMP,
            ("Fixing", "Supplied with M3.5 screws for flush or surface-mounted BS boxes"),
            ("Other finishes in the range", MALLIA_FINISHES),
        ],
        "standards": [],
        "notes": ["Outlet hardware only. Cabling, termination and testing are by others."],
        "applications": ["Wired network points for TVs, desks, access points and home offices."],
        "annex": ["A9"],
    },
    {
        "ref": "281162CH", "photo": "p12_0",
        "slug": "legrand-mallia-senses-single-data-outlet-cat6-281162ch",
        "name": "Legrand Mallia Senses Single Data Outlet RJ45 CAT6 UTP, Champagne (281162CH)",
        "short": "Single data outlet, RJ45 CAT6 UTP",
        "range": "Mallia Senses", "finish": "Champagne",
        "detail": "1 x RJ45 CAT6 UTP data outlet with shutter, 86 x 86 mm",
        "intro": "A single RJ45 CAT6 UTP data outlet with shutter from Legrand's Mallia Senses range, in champagne.",
        "specs": [
            ("Legrand reference", "281162CH"),
            ("Type", "1 x RJ45 CAT6 UTP, with shutter"),
            ("Connections", "IDC, accepts 0.4 to 0.8 mm solid copper (22 to 28 AWG)"),
            ("Contacts", "Gold-plated on nickel, 0.8 µm minimum gold"),
            ("Electrical", "Breakdown voltage 1000V; contact resistance 20 mΩ max"),
            ("Protection", "IP20 / IK04"),
            ("Plate size", "86 x 86 mm"),
            ("Material", "PC plate, steel frame"),
            MALLIA_TEMP,
            ("Fixing", "Supplied with M3.5 screws for flush or surface-mounted BS boxes"),
            ("Other finishes in the range", MALLIA_FINISHES),
        ],
        "standards": [],
        "notes": ["Outlet hardware only. Cabling, termination and testing are by others."],
        "applications": ["Single network points in bedrooms, offices and behind TVs."],
        "annex": ["A9"],
    },
]


def submittal_path(item):
    return f"{SUBMITTAL_DIR}/legrand-{item['ref'].lower()}-technical-submittal.pdf"


SEO_TITLES = {
    "281125CH": "Legrand 281125CH 1-Gang Socket with USB-C Charger",
    "281123CH": "Legrand 281123CH 2-Gang Socket with USB A+C",
    "281111CH": "Legrand 281111CH 1-Gang 13A Switched Socket",
    "281113CH": "Legrand 281113CH 2-Gang 13A Switched Socket",
    "281116CH": "Legrand 281116CH 1-Gang 13A Double-Pole Socket",
    "281117CH": "Legrand 281117CH 2-Gang 13A Double-Pole Socket",
    "281061CH": "Legrand 281061CH 20AX Double-Pole Switch",
    "281071CH": "Legrand 281071CH 45A Double-Pole Switch",
    "689651": "Legrand 689651 Floor Box Stainless Lid & Trim",
    "054022": "Legrand 054022 Pop-Up Floor Box 2x3 Modules",
    "281001CH": "Legrand 281001CH 1-Gang 2-Way Switch 16AX",
    "281003CH": "Legrand 281003CH 2-Gang 2-Way Switch 16AX",
    "281142CH": "Legrand 281142CH 13A Switched Fused Spur, LED",
    "281147CH": "Legrand 281147CH 20A Cable Outlet, Champagne",
    "281148CH": "Legrand 281148CH 45A Cable Outlet, Champagne",
    "069711L": "Legrand Plexo 069711L IP55 2-Way Switch",
    "069750L": "Legrand Plexo 069750L IP55 13A Socket + Switch",
    "281135CH": "Legrand 281135CH Shaver Socket 230V/120V",
    "281165CH": "Legrand 281165CH Double Data Outlet CAT6",
    "281162CH": "Legrand 281162CH Single Data Outlet CAT6",
}


def seo_title(it):
    t = f"{SEO_TITLES[it['ref']]} | Buildora"
    assert len(t) <= 60, t
    return t


def legrand_products():
    """Product dicts in the products_data.py shape."""
    out = []
    for it in ITEMS:
        out.append({
            "slug": it["slug"],
            "wa_name": it["name"],
            "category": "switch",
            "image": f"legrand-{it['ref'].lower()}.webp",
            "name": it["name"],
            "detail": it["detail"],
            "brands": ["Legrand"],
            "description": it["intro"],
            "sizes": [f"{k}: {v}" for k, v in it["specs"]],
            "ref": it["ref"],
            "seo_title": seo_title(it),
        })
    return out


def legrand_enrichment():
    """Entries in the product_enrichment.py shape."""
    out = {}
    for it in ITEMS:
        limits = [c for c in it["compliance"] if c.startswith(("Socket type:", "Switching:", "Outdoor (Dubai):"))]
        if it["range"].startswith("Plexo"):
            limits.append("Temperature: the maker states use up to +40 °C. UAE design air temperature is 48 to 50 °C: confirm outdoor use with Legrand.")
        e = {"applications": it["applications"], "notes": it["notes"] + limits, "submittal": "/" + submittal_path(it)}
        if it["standards"]:
            e["standards"] = it["standards"]
        out[it["slug"]] = e
    return out


assert len({i["ref"] for i in ITEMS}) == len(ITEMS) == 20
assert all(set(i["annex"]) <= set(ANNEX) for i in ITEMS)


# Site compliance box per item (compliance audit 11 Dec 2026).
_RCD = "Protection: socket circuits on a 30 mA RCD/RCCB (DEWA 2017 [p.69]; DoE EWR 2020; FEWA 2020 [p.55])."
_BS1363_ONLY = ("Socket type: DEWA 2017 [p.42], Dubai Building Code G.4.13.2 [p.438], DoE EWR 2020 cl. 7.1.1 [p.51] and "
                "FEWA 2020 [p.55] require BS 1363 sockets in domestic and commercial installations. This multistandard socket "
                "does not meet that: submit it only where the authority and consultant accept it in writing; otherwise use a "
                "BS 1363 13A socket.")
_DP_APPLIANCE = ("Appliances 20 A and above: double-pole switch with indicator (DEWA 2017 [p.42]); water heaters: double-pole "
                 "switch with neon indicator (FEWA 2020 cl. 10.5 [p.56]); double-pole isolation for fixed appliances (DoE EWR 2020).")
_SWITCH = ("Switches to BS EN 60669, minimum 5 A; for discharge lighting at least twice the steady circuit current "
           "(DEWA 2017 sec. 4 [p.41]).")
_NO_RULE = "No specific clause in the DEWA, DoE or FEWA wiring regulations for this item; follow the project specification."
_DUBAI_IP65 = ("Outdoor (Dubai): DEWA 2017 sec. 9 [p.68] asks IP 65 for wiring installations installed outdoor. This item is "
               "IP55: confirm with DEWA or the consultant, or use an IP65 enclosure.")
COMPLIANCE = {
    "281125CH": [_BS1363_ONLY, "Switching: single-pole; Dubai and Northern Emirates require double-pole (DEWA 2017 [p.42]; "
                 "FEWA 2020 [p.55]).", _RCD],
    "281123CH": [_BS1363_ONLY, "Switching: single-pole; Dubai and Northern Emirates require double-pole (DEWA 2017 [p.42]; "
                 "FEWA 2020 [p.55]).", _RCD],
    "281111CH": [BS_SOCKET_SP_COMPLIANCE[0],
                 "Shutters: fitted. Two earth terminals for dual ECCs (DEWA 2017 [p.42], [p.52]): the datasheet states them for "
                 "281113CH only; confirm with Legrand.", *BS_SOCKET_SP_COMPLIANCE[2:]],
    "281061CH": [_DP_APPLIANCE + " This switch is double-pole with indicator.", _SWITCH],
    "281071CH": [_DP_APPLIANCE + " This switch is double-pole with indicator.", _SWITCH],
    "281001CH": [_SWITCH + " This switch is declared to BS EN 60669-1."],
    "281003CH": [_SWITCH + " This switch is declared to BS EN 60669-1."],
    "281142CH": ["Connection units to BS 1363 (DEWA 2017 App. 1; DBC G.4.13.2 [p.438]); this unit is to BS 1363-4. Switched "
                 "fused outlets may replace sockets for fixed appliances (DoE EWR 2020 cl. 7.1.15 [p.52]).", _RCD],
    "281147CH": ["Fixed appliances 20 A and above: control by a double-pole switch with indicator next to this outlet "
                 "(DEWA 2017 [p.42]; FEWA 2020 cl. 10.5 [p.56])."],
    "281148CH": ["Fixed appliances 20 A and above: control by a double-pole switch with indicator next to this outlet "
                 "(DEWA 2017 [p.42]; FEWA 2020 cl. 10.5 [p.56])."],
    "069711L": ["Outdoor: weatherproof switches (DEWA 2017 sec. 4 [p.41]).", _DUBAI_IP65, _SWITCH],
    "069750L": ["Switching: the socket has no switch of its own. DEWA 2017 [p.42], DoE EWR 2020 cl. 7.1.1 [p.51] and FEWA "
                "2020 [p.55] require switched BS 1363 sockets (double-pole in Dubai and Northern Emirates), so this is not "
                "compliant as a general-purpose socket: submit a switched weatherproof socket.",
                "Outdoor: FEWA 2020 [p.55] asks weather protected IP55 sockets with a 30 mA RCD; DoE G7(c) [p.217] weather "
                "protected.", _DUBAI_IP65],
    "281135CH": ["Shaver supply units to BS EN 61558-2-5 (DEWA 2017 [p.42]; DoE EWR 2020 [p.152]; FEWA 2020 [p.55]); this "
                 "unit is declared to BS EN 61558-2-5. No other socket outlets in bathrooms (DEWA 2017 cl. 7.4.3 [p.64])."],
    "689651": [_NO_RULE, "Power outlets fitted in the box follow the 13A socket rules: BS 1363, switched, double-pole in Dubai "
               "and Northern Emirates (DEWA 2017 [p.42]; FEWA 2020 [p.55]).", _RCD],
    "054022": [_NO_RULE, "Power outlets fitted in the box follow the 13A socket rules: BS 1363, switched, double-pole in Dubai "
               "and Northern Emirates (DEWA 2017 [p.42]; FEWA 2020 [p.55]).", _RCD],
    "281165CH": [_NO_RULE],
    "281162CH": [_NO_RULE],
}
for _it in ITEMS:
    if _it["ref"] in ("281111CH", "281113CH", "281123CH", "281125CH", "281142CH"):
        _it["rev"] = "01"                                   # 22 Dec 2026: double-pole alternatives, earth terminals, applications
    _it.setdefault("compliance", COMPLIANCE.get(_it["ref"], []))
assert all(_it["compliance"] for _it in ITEMS), "every Legrand item needs a Site compliance box"
