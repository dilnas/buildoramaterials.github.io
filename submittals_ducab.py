"""
Ducab XLPE low-voltage power cables (copper conductors) with a downloadable
technical submittal: one product page and one submittal PDF per cable family.

Source: Ducab catalogue "XLPE Insulated Low Voltage Cables" (Ducab XLPE.indd,
2015), 44 pages. Every value here comes from that catalogue; the size tables
are in ducab_tables.py (extracted by extract-ducab-tables.py). Aluminium
conductor versions are in the catalogue but are not offered here.

build-ducab-submittals.py builds the PDFs and images; products_data.py and
product_enrichment.py append these families.
"""
from ducab_tables import TABLES

SUBMITTAL_DIR = "assets/submittals"
BRAND = "Ducab"

# Catalogue pages (PDF page numbers, 1-based; printed page = PDF page - 2).
ANNEX = {
    "G1": ("Ducab company profile, quality, environmental and safety certification", 3, 5),
    "G2": ("Product range, construction, core identification, armour and oversheath", 6, 8),
    "G3": ("Salient design features, installation, terminations, current rating basis and protective conductors", 9, 11),
    "G4": ("Voltage drop and rating factors", 12, 17),
    "G5": ("Installation spacing, short-circuit ratings of conductors", 18, 19),
    "G6": ("Short-circuit ratings of armour; conductor and armour resistance and reactance", 20, 21),
    "D1": ("Single core cables, 600/1000 V: dimensions and weights", 22, 22),
    "R1": ("Single core cables, 600/1000 V: current ratings and voltage drop", 23, 23),
    "D2": ("Two core cables, 600/1000 V: dimensions and weights", 24, 24),
    "R2": ("Two core cables, 600/1000 V: current ratings and voltage drop", 25, 25),
    "D3": ("Three core cables, 600/1000 V: dimensions and weights", 26, 26),
    "R3": ("Three core cables, 600/1000 V: current ratings and voltage drop", 27, 27),
    "D4": ("Four core cables, 600/1000 V: dimensions and weights", 28, 28),
    "R4": ("Four core cables, 600/1000 V: current ratings and voltage drop", 29, 29),
    "D5": ("Four core cables with reduced neutral, 600/1000 V: dimensions and weights", 30, 30),
    "R5": ("Four core cables with reduced neutral, 600/1000 V: current ratings and voltage drop", 31, 31),
    "V34": ("Three and four core armoured copper cables: current ratings and volt drops by load", 32, 33),
    "M33": ("1900/3300 V armoured cables: dimensions, weights and current ratings", 34, 34),
    "L1": ("Lead sheathed armoured cables, 600/1000 V: dimensions and weights", 35, 36),
    "L2": ("Lead sheathed armoured cables, 1900/3300 V: dimensions and weights", 36, 36),
    "LR": ("Lead sheathed armoured cables: resistance of lead sheath and armour", 37, 37),
    "PL": ("XLPE cable data for partial load, worked examples", 38, 39),
    "GL": ("Cable gland selection: thread sizes and gland kit references", 40, 42),
}

COPPER = ("Conductor", "Plain stranded compacted copper to IEC 60228")
INSUL = ("Insulation", "XLPE type GP8 to BS 7655-1.3, coloured with UV-resistant masterbatch")
TEMP = ("Conductor temperature", "90 °C continuous; 250 °C maximum under short circuit")
BEDDING = ("Bedding", "Extruded PVC type 9 to BS 7655")
SHEATH = ("Oversheath", "PVC type 9 to BS 7655; meets IEC 60332-1 (now IEC 60332-1-2) flame test")
GSW = ("Armour", "Galvanised round steel wire (GSW), to be earthed; not the only earth conductor: run a separate ECC per circuit")
AWA = ("Armour", "Aluminium wire (AWA), non-magnetic, for single core AC; to be earthed, plus a separate ECC")
OPTIONS = ("Options on request", "LSZH (Smokemaster) bedding and sheath, MDPE sheath, reduced flame propagation "
           "(RP / RPLHCL) PVC, anti-termite sheath, copper or aluminium tape screen")
BEND = ("Minimum bending radius", "6 x D (circular conductors), 8 x D (shaped conductors)")
BEND_1C = ("Minimum bending radius", "6 x D (single core conductors are circular)")
BEND_LEAD = ("Minimum bending radius", "12 x D (lead sheathed cables)")
RATING_BASIS = ("Rating conditions", "Air 30 °C, ground 15 °C, laying depth 0.5 m, soil thermal resistivity 1.2 K.m/W")
COLOURS = {
    "1": ("Red or black (as made); three-phase: mark phases red, yellow, blue, neutral black (DEWA App. 6) "
          "with sleeves or tape at terminations"),
    "2": "Red, black",
    "3": "Red, yellow, blue",
    "4": "Red, yellow, blue, black",
}
NEW_COLOURS = "BS 5467 harmonised colours (brown, black, grey, blue) on special request."

COMMON_ANNEX = ["G1", "G2", "G3", "G4", "G5"]
ARMOUR_ANNEX = ["G6"]


def _star(size):
    return size.replace("*", " (circular)") if "*" in size else size


def _by_size(rows):
    return {r["size"].rstrip("*"): r for r in rows}


def _power_table(dims, rat, armoured, cores=None):
    """Rows for a family size table: dims + ratings of the same sizes."""
    rmap = _by_size(rat)
    out = []
    for d in dims:
        key = d["size"].rstrip("*")
        if key not in rmap:
            continue
        r = rmap[key]
        size = _star(d["size"])
        if d.get("neutral"):
            size = f"{d['size']} / {_star(d['neutral'])}"
        od, wt = (d["arm_od"], d["arm_wt"]) if armoured else (d["un_od"], d["un_wt"])
        row = [size, d["ins"], od, wt, r["ground"], r["duct"], r["air"], r["mv_ground"], r["mv_duct"], r["mv_air"]]
        out.append(([cores] if cores else []) + row)
    return out


POWER_HEAD = ["Size mm²", "Insulation mm", "Overall dia. mm", "Weight kg/km", "In ground A", "In duct A", "In air A",
              "mV/A/m ground", "mV/A/m duct", "mV/A/m air"]


def _lead_table(groups):
    out = []
    for cores, rows in groups:
        for r in rows:
            out.append([cores, r["size"].rstrip("*"), r["lead"], r["over_lead"], r["wire"], r["od"], r["wt"]])
    return out


LEAD_HEAD = ["Cores", "Size mm²", "Lead sheath mm", "Dia. over lead mm", "Armour wire mm", "Overall dia. mm", "Weight kg/km"]


def _mv33_table(dims, rat):
    rmap = _by_size(rat)
    return [[_star(d["size"]), d["ins"], d["wire"], d["arm_od"], d["arm_wt"],
             rmap[d["size"].rstrip("*")]["ground"], rmap[d["size"].rstrip("*")]["duct"], rmap[d["size"].rstrip("*")]["air"]]
            for d in dims]


MV33_HEAD = ["Size mm²", "Insulation mm", "Armour wire mm", "Overall dia. mm", "Weight kg/km", "In ground A", "In duct A", "In air A"]

T = TABLES

ITEMS = [
    {
        "code": "1C-XLPE-PVC",
        "slug": "ducab-single-core-xlpe-pvc-unarmoured-copper-cable",
        "name": "Ducab 0.6/1kV Single Core XLPE/PVC Unarmoured Copper Cable (BS 7889)",
        "seo": "Ducab 1 Core XLPE/PVC Unarmoured Cable",
        "short": "0.6/1kV single core XLPE/PVC unarmoured copper cable",
        "construction": "Cu/XLPE/PVC",
        "voltage": "600/1000 V", "cores": "1", "range": "50 to 1000 mm²",
        "detail": "600/1000V, 1 core Cu/XLPE/PVC, 50mm² to 1000mm², BS 7889",
        "intro": "Single core copper power cable with XLPE insulation and a PVC oversheath, rated 600/1000 V and made by Ducab "
                 "in the UAE to BS 7889. Sizes run from 50 mm² to 1000 mm² for main feeders, transformer and generator "
                 "tails and switchboard interconnections.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "1"), ("Sizes", "50 to 1000 mm²"),
                  COPPER, INSUL, TEMP, SHEATH, ("Core colour", COLOURS["1"]), OPTIONS,
                  ("Installation", "Ratings for trefoil touching in ground, in ducts and spaced in air"), BEND_1C, RATING_BASIS],
        "standards": ["BS 7889 (single core unarmoured, 600/1000 V)", "IEC 60502-1", "IEC 60228 (conductors)",
                      "BS 7655 (insulation and sheath compounds)", "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["Unarmoured cables are not generally recommended for laying directly in the ground (Ducab catalogue).",
                  "Current ratings assume single circuits, thermally independent, conductor at 90 °C. Apply the catalogue "
                  "rating factors for other ambient, depth, soil or grouping conditions.",
                  NEW_COLOURS],
        "applications": ["Transformer, generator and main switchboard tails inside plant rooms and trenches.",
                         "Large feeders on cable ladder or tray inside buildings."],
        "annex": COMMON_ANNEX + ["D1", "R1"],
        "image": ("draw", None), "gallery": (22, 23),
        "table": (POWER_HEAD, _power_table(T["dims_1"], T["rat_1_un"], armoured=False)),
    },
    {
        "code": "1C-XLPE-AWA-PVC",
        "slug": "ducab-single-core-xlpe-awa-pvc-armoured-copper-cable",
        "name": "Ducab 0.6/1kV Single Core XLPE/AWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 1 Core XLPE/AWA/PVC Armoured Cable",
        "short": "0.6/1kV single core XLPE/AWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/AWA/PVC",
        "voltage": "600/1000 V", "cores": "1", "range": "50 to 1000 mm²",
        "detail": "600/1000V, 1 core Cu/XLPE/PVC/AWA/PVC, 50mm² to 1000mm², BS 5467",
        "intro": "Single core copper power cable with XLPE insulation, aluminium wire armour (AWA) and a PVC oversheath, "
                 "rated 600/1000 V and made by Ducab to BS 5467. The non-magnetic aluminium armour suits single core AC "
                 "circuits, and the cable can be laid direct in the ground, in ducts or in air.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "1"), ("Sizes", "50 to 1000 mm²"),
                  COPPER, INSUL, TEMP, BEDDING, AWA, SHEATH, ("Core colour", COLOURS["1"]), OPTIONS,
                  ("Installation", "Ratings for trefoil touching in ground, in ducts and spaced in air; armour bonded at both ends"),
                  BEND_1C, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)",
                      "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["Armour wire diameter for 50 to 120 mm² is 1.6 mm, larger than BS 5467 specifies (Ducab catalogue).",
                  "Single core AC cables must not pass through steel conduit or steel gland plates (heating effect). Use "
                  "aluminium glands with aluminium wire armour and an insulated gland adapter (Ducab catalogue).",
                  "Higher ratings are possible with single-point armour bonding; the induced sheath voltage must then be "
                  "checked (Ducab catalogue).",
                  NEW_COLOURS],
        "applications": ["Main LV feeders from transformers and generators, laid direct in ground, in ducts or on ladder.",
                         "Large switchboard and MDB incomers where a single core armoured cable is specified."],
        "cover_standards": "BS 5467 (50-120 mm²: armour wire larger than the BS 5467 minimum), IEC 60228",
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["D1", "R1", "GL"],
        "image": ("crop", 22), "gallery": (22, 23),
        "table": (POWER_HEAD, _power_table(T["dims_1"], T["rat_1_arm"], armoured=True)),
    },
    {
        "code": "2C-XLPE-SWA-PVC",
        "slug": "ducab-2-core-xlpe-swa-pvc-armoured-copper-cable",
        "name": "Ducab 0.6/1kV 2 Core XLPE/SWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 2 Core XLPE/SWA/PVC Armoured Cable",
        "short": "0.6/1kV 2 core XLPE/SWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/SWA/PVC",
        "voltage": "600/1000 V", "cores": "2", "range": "16 to 300 mm²",
        "detail": "600/1000V, 2 core Cu/XLPE/PVC/SWA/PVC, 16mm² to 300mm², BS 5467",
        "intro": "Two core copper power cable with XLPE insulation, galvanised steel wire armour (SWA) and a PVC oversheath, "
                 "rated 600/1000 V and made by Ducab to BS 5467. Sizes from 16 mm² to 300 mm² for "
                 "single-phase sub-mains and DC circuits, laid direct in the ground, in ducts or in air.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "2"), ("Sizes", "16 to 300 mm²"),
                  COPPER, INSUL, TEMP, BEDDING, GSW, SHEATH, ("Core colours", COLOURS["2"]), OPTIONS, BEND, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)",
                      "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["16 to 35 mm² have circular conductors; 50 mm² and above are sector shaped.", NEW_COLOURS],
        "applications": ["Single-phase sub-main feeders to villas, units, pumps and external lighting.",
                         "Cables laid direct in the ground, in ducts or clipped in air."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["D2", "R2", "GL"],
        "image": ("crop", 24), "gallery": (24, 25),
        "table": (POWER_HEAD, _power_table(T["dims_2"], T["rat_2_arm"], armoured=True)),
    },
    {
        "code": "3C-XLPE-SWA-PVC",
        "slug": "ducab-3-core-xlpe-swa-pvc-armoured-copper-cable",
        "name": "Ducab 0.6/1kV 3 Core XLPE/SWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 3 Core XLPE/SWA/PVC Armoured Cable",
        "short": "0.6/1kV 3 core XLPE/SWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/SWA/PVC",
        "voltage": "600/1000 V", "cores": "3", "range": "16 to 400 mm²",
        "detail": "600/1000V, 3 core Cu/XLPE/PVC/SWA/PVC, 16mm² to 400mm², BS 5467",
        "intro": "Three core copper power cable with XLPE insulation, galvanised steel wire armour (SWA) and a PVC "
                 "oversheath, rated 600/1000 V and made by Ducab to BS 5467. Sizes from 16 mm² to 400 mm² "
                 "for three-phase motor and plant feeders, laid direct in the ground, in ducts or in air.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "3"), ("Sizes", "16 to 400 mm²"),
                  COPPER, INSUL, TEMP, BEDDING, GSW, SHEATH, ("Core colours", COLOURS["3"]), OPTIONS, BEND, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)",
                      "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["16 mm² is circular; 25 and 35 mm² are made with circular or sector-shaped conductors; 50 mm² and above "
                  "are sector shaped.", "The catalogue's load-based volt-drop table for 3 and 4 core cables is included in "
                  "the submittal.", NEW_COLOURS],
        "applications": ["Three-phase motor, chiller, pump and plant feeders without a neutral.",
                         "Cables laid direct in the ground, in ducts or on cable tray and ladder."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["D3", "R3", "V34", "PL", "GL"],
        "image": ("crop", 26), "gallery": (26, 27),
        "table": (POWER_HEAD, _power_table(T["dims_3"], T["rat_3_arm"], armoured=True)),
    },
    {
        "code": "4C-XLPE-SWA-PVC",
        "slug": "ducab-4-core-xlpe-swa-pvc-armoured-copper-cable",
        "name": "Ducab 0.6/1kV 4 Core XLPE/SWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 4 Core XLPE/SWA/PVC Armoured Cable",
        "short": "0.6/1kV 4 core XLPE/SWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/SWA/PVC",
        "voltage": "600/1000 V", "cores": "4", "range": "16 to 400 mm²",
        "detail": "600/1000V, 4 core Cu/XLPE/PVC/SWA/PVC, 16mm² to 400mm², BS 5467",
        "intro": "Four core copper power cable with XLPE insulation, galvanised steel wire armour (SWA) and a PVC oversheath, "
                 "rated 600/1000 V and made by Ducab to BS 5467. Sizes from 16 mm² to 400 mm² for "
                 "three-phase and neutral sub-mains to distribution boards, laid direct in the ground, in ducts or in air.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "4"), ("Sizes", "16 to 400 mm²"),
                  COPPER, INSUL, TEMP, BEDDING, GSW, SHEATH, ("Core colours", COLOURS["4"]), OPTIONS, BEND, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)",
                      "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["16 mm² is circular; 25 mm² and above are sector shaped.",
                  "The catalogue's load-based volt-drop table for 3 and 4 core cables is included in the submittal.",
                  NEW_COLOURS],
        "applications": ["Three-phase and neutral sub-mains from the MDB to SMDBs and DBs.",
                         "Feeders to villas, buildings, pump rooms and external plant."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["D4", "R4", "V34", "PL", "GL"],
        "image": ("crop", 28), "gallery": (28, 29),
        "table": (POWER_HEAD, _power_table(T["dims_4"], T["rat_4_arm"], armoured=True)),
    },
    {
        "code": "4CRN-XLPE-SWA-PVC",
        "slug": "ducab-4-core-reduced-neutral-xlpe-swa-pvc-armoured-copper-cable",
        "name": "Ducab 0.6/1kV 4 Core Reduced Neutral XLPE/SWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 4C Reduced Neutral XLPE/SWA Cable",
        "short": "0.6/1kV 4 core reduced neutral XLPE/SWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/SWA/PVC",
        "voltage": "600/1000 V", "cores": "3 + reduced neutral", "range": "25/16 to 400/185 mm²",
        "detail": "600/1000V, 3 core + reduced neutral Cu/XLPE/SWA/PVC, 25/16mm² to 400/185mm²",
        "intro": "Four core copper power cable with three full-size phase cores and a reduced neutral, XLPE insulation, "
                 "galvanised steel wire armour (SWA) and a PVC oversheath, rated 600/1000 V and made by Ducab to BS 5467. "
                 "Sizes from 25/16 mm² to 400/185 mm² for large balanced three-phase feeders.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "3 phase + 1 reduced neutral"),
                  ("Sizes", "25/16 to 400/185 mm² (phase / neutral)"),
                  COPPER, INSUL, TEMP, BEDDING, GSW, SHEATH, ("Core colours", COLOURS["4"]), OPTIONS, BEND, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)",
                      "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["Use only where the neutral current is confirmed to be lower than the phase current. Harmonic loads "
                  "can need a full-size neutral.",
                  "Neutral sizes marked circular are circular; the others are sector shaped.", NEW_COLOURS],
        "applications": ["Large three-phase sub-mains and MDB feeders with balanced loads.",
                         "Cables laid direct in the ground, in ducts or on cable ladder."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["D5", "R5", "GL"],
        "image": ("crop", 30), "gallery": (30, 31),
        "table": (POWER_HEAD, _power_table(T["dims_4RN"], T["rat_4RN_arm"], armoured=True)),
    },
    {
        "code": "MC-XLPE-PVC",
        "slug": "ducab-multicore-xlpe-pvc-unarmoured-copper-cable",
        "name": "Ducab 0.6/1kV 2, 3 and 4 Core XLPE/PVC Unarmoured Copper Cable (IEC 60502-1)",
        "seo": "Ducab Multicore XLPE/PVC Unarmoured Cable",
        "short": "0.6/1kV 2, 3 and 4 core XLPE/PVC unarmoured copper cable",
        "construction": "Cu/XLPE/PVC",
        "voltage": "600/1000 V", "cores": "2, 3 or 4", "range": "16 to 400 mm²",
        "detail": "600/1000V, 2, 3 or 4 core Cu/XLPE/PVC, 16mm² to 400mm², IEC 60502-1",
        "intro": "Two, three and four core copper power cables with XLPE insulation and a PVC oversheath, without armour, "
                 "rated 600/1000 V and made by Ducab to IEC 60502-1. For sub-mains run on tray, ladder or in ducts inside "
                 "buildings where mechanical protection comes from the containment.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "2, 3 or 4"),
                  ("Sizes", "2 core 16 to 300 mm²; 3 and 4 core 16 to 400 mm²"),
                  COPPER, INSUL, TEMP, SHEATH,
                  ("Core colours", "2 core red, black; 3 core red, yellow, blue; 4 core red, yellow, blue, black"),
                  OPTIONS, BEND, RATING_BASIS],
        "standards": ["IEC 60502-1", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)",
                      "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
        "notes": ["Unarmoured cables are not generally recommended for laying directly in the ground (Ducab catalogue).",
                  "No armour, so a separate circuit protective conductor is needed.", NEW_COLOURS],
        "applications": ["Sub-mains and final circuits on cable tray, ladder or trunking inside buildings.",
                         "Runs in ducts where an armoured cable is not specified."],
        "annex": COMMON_ANNEX + ["D2", "R2", "D3", "R3", "D4", "R4"],
        "image": ("draw", None), "gallery": (24, 27),
        "table": (["Cores"] + POWER_HEAD,
                  _power_table(T["dims_2"], T["rat_2_un"], armoured=False, cores="2")
                  + _power_table(T["dims_3"], T["rat_3_un"], armoured=False, cores="3")
                  + _power_table(T["dims_4"], T["rat_4_un"], armoured=False, cores="4")),
    },
    {
        "code": "1C-33-XLPE-AWA-PVC",
        "slug": "ducab-3-3kv-single-core-xlpe-awa-pvc-armoured-copper-cable",
        "name": "Ducab 1.9/3.3kV Single Core XLPE/AWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 3.3kV 1 Core XLPE/AWA/PVC Cable",
        "short": "1.9/3.3kV single core XLPE/AWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/AWA/PVC",
        "voltage": "1900/3300 V", "cores": "1", "range": "50 to 1000 mm²",
        "detail": "1900/3300V, 1 core Cu/XLPE/PVC/AWA/PVC, 50mm² to 1000mm², BS 5467",
        "intro": "Single core copper power cable rated 1900/3300 V with XLPE insulation, aluminium wire armour (AWA) and a "
                 "PVC oversheath, made by Ducab to BS 5467. Sizes from 50 mm² to 1000 mm² for 3.3 kV "
                 "motor and plant supplies.",
        "specs": [("Rated voltage", "1900/3300 V"), ("Cores", "1"), ("Sizes", "50 to 1000 mm²"),
                  COPPER, INSUL, TEMP, BEDDING, AWA, SHEATH, OPTIONS, BEND_1C, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)"],
        "notes": ["Armour wire diameter for 50 to 95 mm² is larger than BS 5467 specifies (Ducab catalogue).",
                  "Single core AC cables must not pass through steel conduit or steel gland plates (heating effect). Use "
                  "aluminium glands with aluminium wire armour (Ducab catalogue)."],
        "applications": ["3.3 kV motor, pump and compressor supplies in industrial plants.",
                         "Laid direct in the ground in trefoil, in ducts or in air."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["M33", "GL"],
        "image": ("crop", 22), "gallery": (34, 22),
        "table": (MV33_HEAD, _mv33_table(T["dims33_1"], T["rat33_1"])),
    },
    {
        "code": "3C-33-XLPE-SWA-PVC",
        "slug": "ducab-3-3kv-3-core-xlpe-swa-pvc-armoured-copper-cable",
        "name": "Ducab 1.9/3.3kV 3 Core XLPE/SWA/PVC Armoured Copper Cable (BS 5467)",
        "seo": "Ducab 3.3kV 3 Core XLPE/SWA/PVC Cable",
        "short": "1.9/3.3kV 3 core XLPE/SWA/PVC armoured copper cable",
        "construction": "Cu/XLPE/PVC/SWA/PVC",
        "voltage": "1900/3300 V", "cores": "3", "range": "16 to 300 mm²",
        "detail": "1900/3300V, 3 core Cu/XLPE/PVC/SWA/PVC, 16mm² to 300mm², BS 5467",
        "intro": "Three core copper power cable rated 1900/3300 V with XLPE insulation, galvanised steel wire armour (SWA) and "
                 "a PVC oversheath, made by Ducab to BS 5467. Sizes from 16 mm² to 300 mm² for 3.3 kV "
                 "motor and plant feeders.",
        "specs": [("Rated voltage", "1900/3300 V"), ("Cores", "3"), ("Sizes", "16 to 300 mm²"),
                  COPPER, INSUL, TEMP, BEDDING, GSW, SHEATH, ("Core colours", COLOURS["3"]), OPTIONS, BEND, RATING_BASIS],
        "standards": ["BS 5467", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)"],
        "notes": ["16 to 35 mm² have circular conductors; 50 mm² and above are sector shaped."],
        "applications": ["3.3 kV motor, pump and compressor feeders in industrial plants.",
                         "Laid direct in the ground, in ducts or on cable ladder."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["M33", "GL"],
        "image": ("crop", 26), "gallery": (34, 26),
        "table": (MV33_HEAD, _mv33_table(T["dims33_3"], T["rat33_3"])),
    },
    {
        "code": "LC-XLPE-ARM-PVC",
        "slug": "ducab-lead-sheathed-armoured-xlpe-copper-cable-0-6-1kv",
        "name": "Ducab 0.6/1kV Lead Sheathed Armoured XLPE Copper Cable (BS 5467, EEMUA 133)",
        "seo": "Ducab 0.6/1kV Lead Sheathed Armoured Cable",
        "short": "0.6/1kV lead sheathed armoured XLPE copper cable",
        "construction": "Cu/XLPE/lead sheath/wire armour/oversheath",
        "voltage": "600/1000 V", "cores": "1, 2, 3 or 4", "range": "16 to 1000 mm²",
        "detail": "600/1000V, 1 to 4 core lead sheathed armoured XLPE, BS 5467 and EEMUA 133",
        "intro": "Lead sheathed, armoured copper power cables with XLPE insulation, rated 600/1000 V and made by Ducab to "
                 "BS 5467 and EEMUA 133, the specification for underground armoured cable protected against solvent "
                 "penetration and corrosive attack. Single core cables have aluminium wire armour; multicore cables have "
                 "steel wire armour.",
        "specs": [("Rated voltage", "600/1000 V"), ("Cores", "1, 2, 3 or 4"),
                  ("Sizes", "1 core 50 to 1000 mm²; 2 core 16 to 300 mm²; 3 and 4 core 16 to 400 mm²"),
                  COPPER, INSUL, TEMP, ("Lead sheath", "Extruded lead sheath; thickness per EEMUA 133 (see size table)"),
                  ("Armour", "Aluminium wire (single core) or galvanised steel wire (multicore); to be earthed, with a separate ECC per circuit"),
                  ("Oversheath", "To order: PVC type 9 standard; MDPE or LSZH on request"), BEND_LEAD],
        "standards": ["BS 5467", "EEMUA 133", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)"],
        "notes": ["Lead sheath thicknesses are nominal values from EEMUA 133. For 2 core cables, 50 mm² and above have "
                  "D-shaped conductors (Ducab catalogue).",
                  "Some sizes use 1.6 mm armour wire, a deviation from BS 5467 (Ducab catalogue).",
                  "The catalogue gives dimensions and lead sheath and armour resistance for these cables, not current "
                  "ratings. Ask Buildora for Ducab's rating data for the selected size."],
        "applications": ["Underground cables in oil, gas and petrochemical sites where soil may hold hydrocarbons or "
                         "solvents (the EEMUA 133 purpose)."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["L1", "LR", "GL"],
        "image": ("draw", None), "gallery": (35, 37),
        "table": (LEAD_HEAD, _lead_table([("1", T["lead1_1"]), ("2", T["lead1_2"]), ("3", T["lead1_3"]),
                                          ("4", T["lead1_4"])])),
    },
    {
        "code": "LC33-XLPE-SWA-PVC",
        "slug": "ducab-3-3kv-lead-sheathed-armoured-xlpe-copper-cable",
        "name": "Ducab 1.9/3.3kV 3 Core Lead Sheathed Armoured XLPE Copper Cable (BS 5467, EEMUA 133)",
        "seo": "Ducab 3.3kV Lead Sheathed Armoured Cable",
        "short": "1.9/3.3kV 3 core lead sheathed armoured XLPE copper cable",
        "construction": "Cu/XLPE/lead sheath/SWA/oversheath",
        "voltage": "1900/3300 V", "cores": "3", "range": "16 to 300 mm²",
        "detail": "1900/3300V, 3 core lead sheathed SWA XLPE, 16mm² to 300mm², EEMUA 133",
        "intro": "Three core lead sheathed, steel wire armoured copper power cable with XLPE insulation, rated 1900/3300 V "
                 "and made by Ducab to BS 5467 and EEMUA 133 for underground runs where solvent or hydrocarbon attack "
                 "is a risk. Sizes from 16 mm² to 300 mm².",
        "specs": [("Rated voltage", "1900/3300 V"), ("Cores", "3"), ("Sizes", "16 to 300 mm²"),
                  COPPER, INSUL, TEMP, ("Lead sheath", "Extruded lead sheath; thickness per EEMUA 133 (see size table)"),
                  ("Armour", "Galvanised steel wire; to be earthed, with a separate ECC per circuit"), ("Oversheath", "To order: PVC type 9 standard; MDPE or LSZH on request"),
                  ("Core colours", COLOURS["3"]), BEND_LEAD],
        "standards": ["BS 5467", "EEMUA 133", "IEC 60228 (conductors)", "BS 7655 (insulation and sheath compounds)"],
        "notes": ["Cable sizes 50 mm² and above have sector-shaped conductors (Ducab catalogue).",
                  "The catalogue gives dimensions and lead sheath and armour resistance for these cables, not current "
                  "ratings. Ask Buildora for Ducab's rating data for the selected size."],
        "applications": ["3.3 kV underground feeders in oil, gas and petrochemical sites (the EEMUA 133 purpose)."],
        "annex": COMMON_ANNEX + ARMOUR_ANNEX + ["L2", "LR", "GL"],
        "image": ("draw", None), "gallery": (36, 37),
        "table": (LEAD_HEAD, _lead_table([("3", T["lead33_3"])])),
    },
]


def submittal_path(item):
    return f"{SUBMITTAL_DIR}/ducab-{item['slug'].removeprefix('ducab-')}-technical-submittal.pdf"


def image_name(item):
    return f"{item['slug']}.webp"


def seo_title(it):
    t = f"{it['seo']} | Buildora"
    assert len(t) <= 60, t
    return t


def ducab_products():
    """Product dicts in the products_data.py shape."""
    return [{
        "slug": it["slug"],
        "wa_name": it["name"],
        "category": "cables",
        "image": image_name(it),
        "name": it["name"],
        "detail": it["detail"],
        "brands": [BRAND],
        "description": it["intro"],
        "sizes": [f"{k}: {v}" for k, v in it["specs"]],
        "spec_table": True,
        "seo_title": seo_title(it),
    } for it in ITEMS]


def ducab_enrichment():
    """Entries in the product_enrichment.py shape."""
    return {it["slug"]: {
        "applications": it["applications"], "notes": it["notes"], "standards": it["standards"],
        "submittal": "/" + submittal_path(it),
        "submittal_docs": "the Ducab catalogue pages for this cable",
        "size_table": it["table"],
        "size_table_note": "Copper conductors. Values from the Ducab XLPE catalogue; ratings for one circuit under the "
                           "stated rating conditions. Weights and diameters are approximate.",
        "hub": ("/ducab-cables-uae.html", "All Ducab cables and technical submittals"),
    } for it in ITEMS}


for _it in ITEMS:
    if "unarmoured" in _it["slug"] or "lead-sheathed" in _it["slug"]:
        _it["rev"] = "01"                                   # 22 Dec 2026: product drawing instead of a catalogue page; armour wording
assert len({i["slug"] for i in ITEMS}) == len({i["code"] for i in ITEMS}) == len(ITEMS) == 11
assert all(set(i["annex"]) <= set(ANNEX) for i in ITEMS)
assert all(len(i["table"][1]) >= 8 and all(len(r) == len(i["table"][0]) for r in i["table"][1]) for i in ITEMS)
