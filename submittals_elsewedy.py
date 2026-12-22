"""
Elsewedy cables: 18 product pages with a downloadable technical submittal (17 copper low-voltage cable
families + H1Z2Z2-K solar cable) and 12 telecom cable pages without a submittal.

Sources (kept in ~/Desktop/submital/library/cables/Elsewedy/, never in this repo):
- "Power Cables - A Power To Rely On" catalogue, 170 pages (InDesign file 2 January 2024, PDF revised 27 July 2025).
  Size tables: elsewedy_tables.py (extract-elsewedy-tables.py).
- "PV Solar Cables" H1Z2Z2-K brochure, 2 pages (March 2026).
- "Telecom Cabling Solutions - Copper Cabling Solution", 10 pages (July 2024).
Every value is copied as printed. Core colours, conformity certificates and the factory of supply are not
stated in these documents, so the pages say nothing about them beyond a note.

build-elsewedy-submittal.py builds the PDFs; products_data.py and product_enrichment.py append these items.
"""
from elsewedy_tables import TABLES as T

SUBMITTAL_DIR = "assets/submittals"
BRAND = "Elsewedy"
MAKER, MAKER_SHORT, DOC_CODE = "Elsewedy Electric", "Elsewedy", "EL"     # build-catalogue-submittal.py
KEY_MISSING = "aluminium or other cable types"
CARE_GUIDE = "drum handling and laying guide"
CATALOGUE = "catalogue.pdf"           # build-elsewedy-submittal.py maps these keys to the source files
SOLAR = "solar.pdf"
EDITION = {CATALOGUE: "Elsewedy Electric “Power Cables · A Power To Rely On” catalogue, 170 pages (file dated "
                      "2 January 2024, revised 27 July 2025)",
           SOLAR: "Elsewedy Electric “PV Solar Cables · H1Z2Z2-K” brochure, 2 pages (March 2026)"}

SOURCES = {CATALOGUE: {"doc": "catalogue", "pages": 170, "kicker": "power cables",
                       "key_split": (158, "Drum handling guide")},   # the handling guide numbers its own Tables 1-3
           SOLAR: {"doc": "brochure", "pages": 2, "kicker": "PV solar cables"}}

# Annexes: (source, title, first page, last page). Catalogue PDF page = printed page.
ANNEX = {
    "G1": (CATALOGUE, "Power cable selection and standards", 8, 8),
    "G2": (CATALOGUE, "Definitions, voltage designation, conductor resistance and current rating basis", 15, 18),
    "G3": (CATALOGUE, "Properties of metals, rating factors, spacing and short-circuit temperatures", 19, 23),
    "G4": (CATALOGUE, "Short-circuit current, copper conductors", 24, 24),
    "V1": (CATALOGUE, "Voltage drop, single core 0.6/1 kV cables", 26, 26),
    "V2": (CATALOGUE, "Voltage drop, multicore 0.6/1 kV cables", 27, 27),
    "C1": (CATALOGUE, "Low voltage cables: construction and single core armouring", 60, 60),
    "H1": (CATALOGUE, "Drum handling, storage and laying of cables", 158, 161),
    "H2": (CATALOGUE, "Laying of single core cables", 162, 162),
    "S1": (SOLAR, "H1Z2Z2-K solar cable: construction, standards, properties and size table", 1, 2),
}
STAMP_TITLE = {"G1": "Cable selection and standards", "G2": "Definitions and rating basis", "G3": "Rating factors",
               "G4": "Short-circuit current", "V1": "Voltage drop, single core", "V2": "Voltage drop, multicore",
               "C1": "LV cable construction", "H1": "Drum handling and laying", "H2": "Laying single core cables",
               "S1": "H1Z2Z2-K solar cable"}

COPPER = ("Conductor", "Soft annealed stranded copper; round (RM) or sector shaped (SM) as listed in the size table")
COPPER_1C = ("Conductor", "Soft annealed stranded copper, circular")
PVC = ("Insulation", "PVC compound rated 70 °C")
XLPE = ("Insulation", "XLPE compound rated 90 °C")
BEDDING = ("Bedding", "Extruded PVC layer (catalogue p. 60)")
SWA = ("Armour", "Galvanised steel wires applied helically; to be earthed, with a separate ECC per circuit")
STA = ("Armour", "Double layer of steel tapes applied helically with a gap; to be earthed, with a separate ECC per circuit")
ATA = ("Armour", "Aluminium tape, non-magnetic, for single core AC circuits; to be earthed, with a separate ECC")
AWA = ("Armour", "Aluminium wires, non-magnetic, for single core AC circuits; to be earthed, with a separate ECC")
SHEATH = ("Oversheath", "PVC compound")
TEMP_PVC = ("Max. conductor temperature", "70 °C (PVC)")
TEMP_XLPE = ("Max. conductor temperature", "90 °C (XLPE)")
RATING = ("Rating conditions", "Air 30 °C (shaded), ground 20 °C, soil 1.0 K.m/W (100 K.cm/W), depth 0.5 m; "
                               "ampacities to IEC 60287 (catalogue p. 18)")
VOLT = ("Rated voltage", "0.6/1 (1.2) kV")
COLOURS_NOTE = ("Core colours are not printed in the catalogue. State them on the order: UAE fixed wiring uses red, "
                "yellow, blue phases, black neutral and green/yellow earth.")
SIZES_NOTE = "RM = round stranded, SM = sector stranded conductor (catalogue key)."
DATA_NOTE = "Catalogue values are approximate and subject to manufacturing tolerance."

COMMON = ["G1", "G2", "G3", "G4", "C1"]

H_1C = ["Elsewedy code", "Size mm²", "DC Ω/km 20 °C", "AC Ω/km", "Ground flat A", "Ground trefoil A", "Duct A",
        "Air flat sep. A", "Air flat touch. A", "Air trefoil A", "Overall dia. mm", "Weight kg/km"]
H_MC = ["Elsewedy code", "Cores", "Size mm²", "DC Ω/km 20 °C", "AC Ω/km", "In ground A", "In duct A", "In air A",
        "Overall dia. mm", "Weight kg/km"]


def _size(r):
    s = r["size"] + (f" {r['shape']}" if r["shape"] else "")
    return s + (f" / {r['neutral']} {r['n_shape']}".rstrip() if r["neutral"] else "")


def _t1c(fam):
    return (H_1C, [[r["code"], _size(r), r["dc"], r["ac"], r["g_flat"], r["g_tre"], r["duct"], r["a_flat_sep"],
                    r["a_flat_touch"], r["a_tre"], r["od"], r["wt"]] for r in T[fam]])


def _tmc(fam, cores=None):
    rows = [r for r in T[fam] if cores is None or r["cores"] == cores]
    head = H_MC if cores is None else [h for h in H_MC if h != "Cores"]
    return (head, [[r["code"]] + ([r["cores"]] if cores is None else []) +
                   [_size(r), r["dc"], r["ac"], r["ground"], r["duct"], r["air"], r["od"], r["wt"]] for r in rows])


def _range(fam, cores=None):
    rows = [r for r in T[fam] if cores is None or r["cores"] == cores]
    return f"{rows[0]['size']} to {rows[-1]['size']} mm²" if not cores or "reduced" not in cores else \
        f"{rows[0]['size']}/{rows[0]['neutral']} to {rows[-1]['size']}/{rows[-1]['neutral']} mm²"


def _single(code, slug, ins, armour, page, std, seo):
    """0.6/1 kV single core family (unarmoured, ATA or AWA)."""
    fam = f"1C-{ins}-{armour or 'PVC'}"
    arm = {"ATA": ATA, "AWA": AWA}.get(armour)
    constr = f"Cu/{ins}/{armour}/PVC" if armour else f"Cu/{ins}/PVC"
    name_arm = " Armoured" if armour else " Unarmoured"
    return {
        "code": code, "slug": slug, "family": fam, "source": CATALOGUE,
        "name": f"Elsewedy 0.6/1kV Single Core {constr}{name_arm} Copper Cable ({std})",
        "seo": seo, "short": f"0.6/1kV single core {constr} copper cable",
        "construction": constr, "voltage": "0.6/1 (1.2) kV", "cores": "1", "range": _range(fam),
        "detail": f"0.6/1kV, 1 core {constr}, {_range(fam)}, {std}",
        "intro": (f"Single core copper power cable with {ins} insulation"
                  + {"ATA": ", aluminium tape armour", "AWA": ", aluminium wire armour"}.get(armour, "")
                  + f" and a PVC oversheath, rated 0.6/1 (1.2) kV and made by Elsewedy to {std}. Sizes from "
                  f"{_range(fam)}, from the Elsewedy power cables catalogue."),
        "specs": [VOLT, ("Cores", "1"), ("Sizes", _range(fam)), COPPER_1C, PVC if ins == "PVC" else XLPE]
                 + ([BEDDING, arm] if arm else []) + [SHEATH, TEMP_PVC if ins == "PVC" else TEMP_XLPE, RATING],
        "standards": [std + " (as printed in the catalogue)"],
        "notes": [COLOURS_NOTE, DATA_NOTE]
                 + (["Armour is non-magnetic (aluminium), as needed for single core AC circuits (catalogue p. 60)."] if arm else []),
        "applications": (["Outdoor and indoor installations in damp and wet locations where mechanical damage is expected "
                          "(catalogue)."] if arm else
                         ["Outdoor and indoor installations in damp and wet locations; power distribution in networks, "
                          "industrial plants and power stations (catalogue)."])
                        + ["Single core feeders, laid in trefoil or flat formation."],
        "annex": COMMON + ["V1", f"T:{page}", "H1", "H2"],
        "table": _t1c(fam), "draw": {"ATA": "1c-ata", "AWA": "1c-awa"}.get(armour, "1c-sheathed"), "gallery": (page, 60),
    }


def _multi(code, slug, ins, armour, pages, std, seo, cores=None):
    """0.6/1 kV multicore family; cores=None: one page for 2, 3, 4 and 4 core reduced neutral."""
    fam = f"MC-{ins}-{armour or 'PVC'}"
    arm = {"STA": STA, "SWA": SWA}.get(armour)
    constr = f"Cu/{ins}/{armour}/PVC" if armour else f"Cu/{ins}/PVC"
    label = {None: "2, 3 and 4 Core", "2": "2 Core", "3": "3 Core", "4": "4 Core",
             "4 (reduced neutral)": "4 Core Reduced Neutral"}[cores]
    name_arm = " Armoured" if armour else " Unarmoured"
    rng = _range(fam, cores)
    core_txt = {None: "2, 3, 4 or 4 (reduced neutral)", "4 (reduced neutral)": "3 phase + 1 reduced neutral"}.get(cores, cores)
    return {
        "code": code, "slug": slug, "family": fam, "source": CATALOGUE,
        "name": f"Elsewedy 0.6/1kV {label} {constr}{name_arm} Copper Cable ({std})",
        "seo": seo, "short": f"0.6/1kV {label.lower()} {constr} copper cable",
        "construction": constr, "voltage": "0.6/1 (1.2) kV", "cores": core_txt, "range": rng,
        "detail": f"0.6/1kV, {label.lower()} {constr}, {rng}, {std}",
        "intro": (f"{label.lower()} copper power cable with {ins} insulation"
                  + {"STA": ", steel tape armour", "SWA": ", galvanised steel wire armour"}.get(armour, "")
                  + f" and a PVC oversheath, rated 0.6/1 (1.2) kV and made by Elsewedy to {std}. Sizes {rng}, "
                  "from the Elsewedy power cables catalogue."),
        "specs": [VOLT, ("Cores", core_txt), ("Sizes", rng), COPPER, PVC if ins == "PVC" else XLPE]
                 + ([BEDDING, arm] if arm else []) + [SHEATH, TEMP_PVC if ins == "PVC" else TEMP_XLPE, RATING],
        "standards": [std + " (as printed in the catalogue)"],
        "notes": [COLOURS_NOTE, SIZES_NOTE, DATA_NOTE]
                 + (["Use a reduced neutral only where the neutral current is known to be lower than the phase current; "
                     "harmonic loads can need a full-size neutral."] if cores and "reduced" in cores else [])
                 + (["The catalogue page also lists the other core counts of this construction; this submittal covers the "
                     f"{label.lower()} rows."] if cores else []),
        "applications": (["Outdoor installations in damp and wet locations where mechanical damage is expected (catalogue)."]
                         if arm else ["Outdoor and indoor installations in damp and wet locations (catalogue)."])
                        + (["Sub-mains to SMDBs and DBs, pump, chiller and plant feeders."] if cores != "2" else
                           ["Single-phase sub-mains and equipment feeders."]),
        "annex": COMMON + ["V2"] + [f"T:{p}" for p in pages] + ["H1"],
        "table": _tmc(fam, cores),
        "draw": {None: "mc-sta" if armour == "STA" else "mc-swa" if armour == "SWA" else "mc-unarmoured",
                 "2": "2c-swa", "3": "3c-swa", "4": "4c-swa", "4 (reduced neutral)": "4crn-swa"}[cores],
        "gallery": (pages[0], pages[-1] if len(pages) > 1 else 60),
    }


def _wire(code, slug, fam, page, name, seo, short, extra_specs, std, apps):
    return {
        "code": code, "slug": slug, "family": fam, "source": CATALOGUE, "name": name, "seo": seo, "short": short,
        "construction": "Cu/PVC", "voltage": "450/750 V", "cores": "1", "range": _range(fam),
        "detail": f"450/750V, 1 core PVC insulated copper, {_range(fam)}, {std}",
        "intro": (f"Single core {short.split('single core ')[1]} rated 450/750 V, made by Elsewedy to {std}. "
                  f"Sizes from {_range(fam)}, from the Elsewedy power cables catalogue."),
        "specs": [("Rated voltage", "450/750 V"), ("Cores", "1"), ("Sizes", _range(fam))] + extra_specs
                 + [("Insulation", "PVC compound rated 70 °C or 90 °C")],
        "standards": [std + " (as printed in the catalogue)"],
        "notes": ["Insulation colour is not printed in the catalogue; state it on the order (UAE: red, yellow, blue, "
                  "black, green/yellow).", DATA_NOTE,
                  "Dubai: the Dubai Building Code (G.4.7.1) asks for LSF insulated cable for fixed wiring; PVC insulated "
                  "cable needs DEWA approval."],
        "applications": apps,
        "annex": ["G1", "G2", "G3", "G4", "C1", f"T:{page}", "H1"],
        "table": None, "draw": "wire", "gallery": (page, 60),
    }


def _wire_table(fam):
    if fam == "WIRE":
        return (["Elsewedy code", "Size mm²", "DC Ω/km 20 °C", "AC Ω/km 70 °C", "In free air A", "In pipes A",
                 "Overall dia. mm", "Weight kg/km"],
                [[r["code"], _size(r), r["dc"], r["ac"], r["air"], r["pipe"], r["od"], r["wt"]] for r in T[fam]])
    return (["Elsewedy code", "Size mm²", "Max. wire dia. mm", "DC Ω/km 20 °C", "AC Ω/km 70 °C", "In free air A",
             "In pipes A", "Overall dia. mm", "Weight kg/km"],
            [[r["code"], _size(r), r["wire_dia"], r["dc"], r["ac"], r["air"], r["pipe"], r["od"], r["wt"]] for r in T[fam]])


SOLAR_TABLE = (["Size mm²", "Insulation mm", "Jacket mm", "Approx. dia. mm", "Approx. weight kg/km", "DC Ω/km",
                "Free in air A", "On a surface A", "Two loaded cables A"],
               [r.split() for r in """1.5 0.7 0.8 4.5 35 13.7 30 29 24
2.5 0.7 0.8 5.0 45 8.21 41 39 33
4 0.7 0.8 5.5 62 5.09 55 52 44
6 0.7 0.8 6.1 82 3.39 70 67 57
10 0.7 0.8 7.0 123 1.95 98 93 79
16 0.7 0.9 8.2 185 1.24 132 125 107
25 0.9 1.0 12.5 290 0.795 176 167 142
35 0.9 1.1 14.0 392 0.565 218 207 176
50 1.0 1.2 16.3 548 0.393 276 262 221
70 1.1 1.2 18.7 752 0.277 347 330 278
95 1.1 1.3 20.8 957 0.210 416 395 333
120 1.2 1.3 22.8 1205 0.164 488 464 390
150 1.4 1.4 25.5 1544 0.132 566 538 453
185 1.6 1.6 28.5 1862 0.108 644 612 515
240 1.7 1.7 32.1 2436 0.0817 775 736 620""".split("\n")])

ITEMS = [
    _wire("WIRE-PVC", "elsewedy-450-750v-single-core-pvc-copper-wire", "WIRE", 61,
          "Elsewedy 450/750V Single Core PVC Insulated Copper Wire (IEC 60227, BS EN 50525-2-31)",
          "Elsewedy 450/750V Single Core PVC Wire", "450/750V single core PVC insulated copper wire",
          [("Conductor", "Soft annealed stranded copper; 1.5 to 6 mm² round solid (RE) or round stranded (RM), "
                         "10 mm² and above round stranded")],
          "IEC 60227 and BS EN 50525-2-31",
          ["Indoor fixed installations in dry locations, in conduit or on steel support brackets (catalogue).",
           "Final circuit wiring for lighting and power in conduit and trunking."]),
    _wire("WIRE-FLEX", "elsewedy-450-750v-single-core-flexible-pvc-copper-wire", "FLEX", 62,
          "Elsewedy 450/750V Single Core Flexible PVC Insulated Copper Wire (IEC 60227, BS EN 50525-2-31)",
          "Elsewedy 450/750V Flexible PVC Wire", "450/750V single core flexible PVC insulated copper wire",
          [("Conductor", "Soft annealed fine copper wires, bunched (flexible); maximum wire diameter in the size table")],
          "IEC 60227 or BS EN 50525-2-31",
          ["Indoor fixed installations in dry locations where flexibility is needed (catalogue).",
           "Panel wiring and connections to electrical apparatus (catalogue)."]),
    _single("1C-PVC-PVC", "elsewedy-0-6-1kv-single-core-cu-pvc-pvc-cable", "PVC", None, 63, "IEC 60502",
            "Elsewedy 0.6/1kV 1 Core Cu/PVC/PVC Cable"),
    _single("1C-PVC-ATA", "elsewedy-0-6-1kv-single-core-cu-pvc-ata-pvc-armoured-cable", "PVC", "ATA", 66, "IEC 60502",
            "Elsewedy 1 Core Cu/PVC/ATA/PVC Cable"),
    _single("1C-PVC-AWA", "elsewedy-0-6-1kv-single-core-cu-pvc-awa-pvc-armoured-cable", "PVC", "AWA", 68,
            "IEC 60502 or BS 6346", "Elsewedy 1 Core Cu/PVC/AWA/PVC Cable"),
    _multi("MC-PVC-PVC", "elsewedy-0-6-1kv-multicore-cu-pvc-pvc-cable", "PVC", None, [70, 71], "IEC 60502",
           "Elsewedy 0.6/1kV Multicore Cu/PVC/PVC Cable"),
    _multi("MC-PVC-STA", "elsewedy-0-6-1kv-multicore-cu-pvc-sta-pvc-armoured-cable", "PVC", "STA", [74, 75], "IEC 60502",
           "Elsewedy Multicore Cu/PVC/STA/PVC Cable"),
    _multi("MC-PVC-SWA", "elsewedy-0-6-1kv-multicore-cu-pvc-swa-pvc-armoured-cable", "PVC", "SWA", [78, 79],
           "IEC 60502 or BS 6346", "Elsewedy Multicore Cu/PVC/SWA/PVC Cable"),
    _single("1C-XLPE-PVC", "elsewedy-0-6-1kv-single-core-cu-xlpe-pvc-cable", "XLPE", None, 82, "IEC 60502 or BS 7889",
            "Elsewedy 0.6/1kV 1 Core Cu/XLPE/PVC Cable"),
    _single("1C-XLPE-ATA", "elsewedy-0-6-1kv-single-core-cu-xlpe-ata-pvc-armoured-cable", "XLPE", "ATA", 84, "IEC 60502",
            "Elsewedy 1 Core Cu/XLPE/ATA/PVC Cable"),
    _single("1C-XLPE-AWA", "elsewedy-0-6-1kv-single-core-cu-xlpe-awa-pvc-armoured-cable", "XLPE", "AWA", 86,
            "IEC 60502 or BS 5467", "Elsewedy 1 Core Cu/XLPE/AWA/PVC Cable"),
    _multi("MC-XLPE-PVC", "elsewedy-0-6-1kv-multicore-cu-xlpe-pvc-cable", "XLPE", None, [88, 89], "IEC 60502",
           "Elsewedy 0.6/1kV Multicore Cu/XLPE/PVC Cable"),
    _multi("MC-XLPE-STA", "elsewedy-0-6-1kv-multicore-cu-xlpe-sta-pvc-armoured-cable", "XLPE", "STA", [92, 93], "IEC 60502",
           "Elsewedy Multicore Cu/XLPE/STA/PVC Cable"),
    _multi("2C-XLPE-SWA", "elsewedy-0-6-1kv-2-core-cu-xlpe-swa-pvc-armoured-cable", "XLPE", "SWA", [96],
           "IEC 60502 or BS 5467", "Elsewedy 2 Core XLPE/SWA/PVC Armoured Cable", cores="2"),
    _multi("3C-XLPE-SWA", "elsewedy-0-6-1kv-3-core-cu-xlpe-swa-pvc-armoured-cable", "XLPE", "SWA", [96],
           "IEC 60502 or BS 5467", "Elsewedy 3 Core XLPE/SWA/PVC Armoured Cable", cores="3"),
    _multi("4C-XLPE-SWA", "elsewedy-0-6-1kv-4-core-cu-xlpe-swa-pvc-armoured-cable", "XLPE", "SWA", [97],
           "IEC 60502 or BS 5467", "Elsewedy 4 Core XLPE/SWA/PVC Armoured Cable", cores="4"),
    _multi("4CRN-XLPE-SWA", "elsewedy-0-6-1kv-4-core-reduced-neutral-cu-xlpe-swa-pvc-armoured-cable", "XLPE", "SWA", [97],
           "IEC 60502 or BS 5467", "Elsewedy 4C Reduced Neutral XLPE/SWA Cable", cores="4 (reduced neutral)"),
    {
        "code": "H1Z2Z2-K", "slug": "elsewedy-h1z2z2-k-solar-pv-cable", "family": "SOLAR", "source": SOLAR,
        "name": "Elsewedy H1Z2Z2-K Solar PV Cable (BS EN 50618)", "seo": "Elsewedy H1Z2Z2-K Solar PV Cable",
        "short": "H1Z2Z2-K single core solar PV cable", "construction": "Tinned Cu class 5 / XLPO / XLPO",
        "voltage": "AC 1 kV, DC 1.5 kV", "cores": "1", "range": "1.5 to 240 mm²",
        "detail": "H1Z2Z2-K, DC 1.5 kV, tinned copper, LSZH XLPO, 1.5mm² to 240mm², BS EN 50618",
        "intro": ("Single core flexible solar cable with a tinned copper conductor, low smoke halogen-free cross-linked "
                  "polyolefin (XLPO) insulation and a UV and ozone resistant XLPO sheath, made by Elsewedy to BS EN 50618. "
                  "For connecting PV modules, junction boxes and inverters, in sizes from 1.5 mm² to 240 mm²."),
        "specs": [("Rated voltage", "AC 1 kV (max. 1.2 kV); DC 1.5 kV (max. 1.8 kV)"), ("Cores", "1"),
                  ("Sizes", "1.5 to 240 mm²"), ("Conductor", "Flexible tinned copper, IEC 60228 class 5"),
                  ("Insulation", "Low smoke, halogen-free, flame retardant cross-linked polyolefin (XLPO)"),
                  ("Sheath", "Low smoke, halogen-free, flame retardant, UV and ozone resistant XLPO"),
                  ("Colours", "As per customer's request"),
                  ("Operating temperature", "-40 °C to +90 °C; conductor up to +120 °C for max. 20,000 hours"),
                  ("Short circuit temperature", "+250 °C (max. 5 s)"), ("Installation temperature", "-25 °C to +60 °C"),
                  ("Packing", "500 m and 1000 m spools; other lengths on request"),
                  ("Rating conditions", "Ambient 60 °C; factors 70 °C 0.92, 80 °C 0.84, 90 °C 0.75 (brochure)")],
        "standards": ["BS EN 50618", "BS EN 60228", "IEC 60332-1-2", "IEC 60754", "IEC 61034", "EN 60216",
                      "TÜV 2 PFG 1169/08.2007"],
        "notes": [DATA_NOTE.replace("Catalogue", "Brochure")],
        "applications": ["Connecting PV modules and panels, junction boxes and inverters on the DC side (brochure).",
                         "Fixed and free-hanging installation indoors and outdoors, in conduit or trunking (brochure)."],
        "annex": ["S1"], "table": SOLAR_TABLE, "draw": "1c-sheathed", "gallery": (1, 2),
    },
]
COMPLIANCE = [  # same authority texts as the Ducab submittals (REFERENCES.md)
    "Ratings are at catalogue conditions (air 30 °C, ground 20 °C, 1.0 K.m/W, depth 0.5 m); derate with the catalogue "
    "factors to: Dubai 48 °C air, 40 °C ground, 2.0 K.m/W (DEWA 2017 cl. 1.3); Abu Dhabi 50 °C air, 35 °C ground "
    "(DoE EWR 2020); Northern Emirates 48 °C air, 35 °C ground (FEWA 2020).",
    "Voltage drop: Dubai 4 % (DEWA cl. 4.2.3); Abu Dhabi 4 % in the installation (DoE EWR cl. 7.5.10); Northern "
    "Emirates 20 V to the end of a final circuit (FEWA).",
    "Earthing: earth the armour, and run a separate earth continuity conductor for each circuit (DEWA 2017 section 7; "
    "FEWA cl. 13.3).",
    "Core colours are not printed in the catalogue. UAE fixed wiring uses red, yellow, blue phases and black neutral "
    "(DEWA App. 6, DBC Table G.7, DoE App. A8, FEWA App. 8): state them on the order.",
    "Dubai: DBC G.4.7.1 [p.428] lists LSF/XLPE copper cable to BS 5467, BS 6004, BS 6724, BS 7211 and others for fixed "
    "wiring; PVC insulated cable needs DEWA approval.",
]
COMPLIANCE_1C = ["Single core AC: no steel armour (DEWA 2017 [p.38]); lay in trefoil, non-ferrous gland plates, "
                 "armour earthed (DEWA 2017 section 7 [p.60])."]
COMPLIANCE_SOLAR = ["Ratings are at 60 °C ambient; apply the brochure factors (70 °C 0.92, 80 °C 0.84, 90 °C 0.75) "
                    "for hotter locations such as roofs.",
                    "DC string sizing, protection and earthing per the project PV design and the authority's PV rules."]
_NO_ARMOUR = {
    COMPLIANCE[2]: "Earthing: this cable has no armour; run a separate earth continuity conductor for each circuit (DEWA 2017 "
                   "section 7; FEWA cl. 13.3).",
    COMPLIANCE_1C[0]: "Single core AC: lay in trefoil, with non-ferrous gland plates (DEWA 2017 section 7 [p.60]).",
}
for _it in ITEMS:
    if _it["table"] is None:
        _it["table"] = _wire_table(_it["family"])
    _solar = _it["source"] == SOLAR
    _it["compliance"] = COMPLIANCE_SOLAR if _solar else COMPLIANCE + (
        COMPLIANCE_1C if _it["cores"] == "1" and _it["voltage"] != "450/750 V" else [])
    if not _solar and not any(a in _it["construction"] for a in ("ATA", "AWA", "STA", "SWA")):
        _it["compliance"] = [_NO_ARMOUR.get(c, c) for c in _it["compliance"]]
        _it["rev"] = "01"                                   # 22 Dec 2026: armour wording removed
    _it["table_note"] = ("Values from the Elsewedy H1Z2Z2-K brochure as printed; current ratings at 60 °C ambient."
                         if _solar else
                         "Values from the Elsewedy catalogue as printed; diameters and weights are approximate. Current "
                         "ratings for one circuit at air 30 °C, ground 20 °C, soil 1.0 K.m/W, depth 0.5 m; apply the rating "
                         "factors in the annex for other conditions. RM = round, SM = sector, RE = round solid conductor.")
    _it["table_title"] = "size, resistance, current rating, diameter and weight table"
    _it["gallery"] = tuple((_it["source"], g) for g in _it["gallery"])

# Telecom pages without a submittal (source: telecom copper cabling brochure).
_COAX = {"RG-58": ("0.9 mm solid copper", "Thin, flexible, short distances"),
         "RG-59": ("0.59 mm solid copper", "Thin, flexible, short distances"),
         "RG-6": ("1.0 mm solid copper", "Thin, flexible, easy routing, moderate distances"),
         "RG-8": ("2.22 mm stranded copper", "Thick, robust, low signal loss, long distances"),
         "RG-11": ("1.63 mm solid copper", "Lowest signal loss, very long distances, less flexible"),
         "RG-213": ("2.25 mm solid copper", "Thick, robust, low signal loss, long distances"),
         "C-80": ("1.0 mm solid copper", "Moderate durability, moderate distances"),
         "CF-160": ("1.0 mm solid copper", "Higher durability, moderate distances; 75 Ohm foamed PE")}
_LAN = {"Cat5e": ("0-100 MHz", "1000BASE-T", "1,000 Mbit/s"), "Cat6": ("0-250 MHz", "1000BASE-TX", "1,000 Mbit/s"),
        "Cat6A": ("0-500 MHz", "10GBASE-T", "10,000 Mbit/s")}
TELECOM = [{
    "slug": f"elsewedy-{t.lower()}-coaxial-cable", "name": f"Elsewedy {t} Coaxial Cable", "draw": "coax",
    "detail": f"{t} coaxial cable, {c} centre conductor",
    "intro": f"{t} coaxial cable made by Elsewedy Telecom Cables, with a {c} centre conductor. {f}.",
    "specs": [("Centre conductor", c), ("Features", f), ("Jacket", "PVC or LSZH"),
              ("Braid", "Bare or tinned copper, or aluminium, with different coverage percentages")],
    "applications": ["CCTV, satellite and CATV, antenna and RF connections (range applications, telecom brochure)."],
} for t, (c, f) in _COAX.items()] + [{
    "slug": f"elsewedy-{t.lower()}-lan-cable", "name": f"Elsewedy {t} LAN Cable", "draw": "utp",
    "detail": f"{t} twisted pair LAN cable, {fr}, {app}",
    "intro": f"{t} twisted pair LAN cable made by Elsewedy Telecom Cables, for {app} data links up to {bw} over 100 m.",
    "specs": [("Frequency range", fr), ("Application", app), ("Bandwidth", bw), ("Distance", "328 ft (100 m)"),
              ("Connector", "RJ45"), ("Conductor", "Solid copper, 23 to 24 AWG"), ("Insulation", "Solid or foamed PE"),
              ("Shielding", "Unshielded or shielded: U/UTP, U/FTP, F/UTP, S/UTP, SF/UTP, F/FTP, S/FTP, SF/FTP"),
              ("Sheath", "PE, PVC or LSHF")],
    "applications": ["Data links in local area networks: offices, homes and data centres (telecom brochure)."],
} for t, (fr, app, bw) in _LAN.items()] + [{
    "slug": "elsewedy-category-3-telephone-cable", "name": "Elsewedy Category 3 Telephone Cable", "draw": "utp",
    "detail": "Category 3 telephone cable for voice frequencies, IEC-189",
    "intro": "Category 3 telephone cable made by Elsewedy Telecom Cables, for voice frequencies, indoor and outdoor.",
    "specs": [("Application", "Voice frequencies (Category 3)"), ("Standards", "IEC-189 and TC-113 (as printed)")],
    "applications": ["Indoor and outdoor installation and interconnection of telephone, telegraph and electronic "
                     "equipment (telecom brochure)."],
}]
TELECOM_NOTE = ("Specifications from the Elsewedy telecom copper cabling brochure. Pair count, shielding, jacket colour "
                "and length are confirmed per order.")


def image_name(item):
    return f"{item['slug']}.webp"


def submittal_path(item):
    return f"{SUBMITTAL_DIR}/{item['slug']}-technical-submittal.pdf"


def seo_title(it):
    t = f"{it['seo']} | Buildora"
    assert len(t) <= 60, t
    return t


def elsewedy_products():
    """Product dicts in the products_data.py shape."""
    out = [{
        "slug": it["slug"], "wa_name": it["name"], "category": "cables", "image": image_name(it), "name": it["name"],
        "detail": it["detail"], "brands": [BRAND], "description": it["intro"],
        "sizes": [f"{k}: {v}" for k, v in it["specs"]], "spec_table": True, "seo_title": seo_title(it),
    } for it in ITEMS]
    out += [{
        "slug": t["slug"], "wa_name": t["name"], "category": "cables", "image": image_name(t), "name": t["name"],
        "detail": t["detail"], "brands": [BRAND], "description": t["intro"],
        "sizes": [f"{k}: {v}" for k, v in t["specs"]], "spec_table": True,
    } for t in TELECOM]
    return out


def elsewedy_enrichment():
    """Entries in the product_enrichment.py shape."""
    e = {it["slug"]: {
        "applications": it["applications"], "notes": it["notes"], "standards": it["standards"],
        "submittal": "/" + submittal_path(it),
        "submittal_docs": "the Elsewedy catalogue pages for this cable",
        "size_table": it["table"],
        "size_table_note": ("Copper conductors. Values from the Elsewedy catalogue as printed; ratings for one circuit "
                            "under the stated rating conditions. Weights and diameters are approximate.")
                           if it["source"] == CATALOGUE else
                           "Values from the Elsewedy H1Z2Z2-K brochure as printed; ratings at 60 °C ambient.",
    } for it in ITEMS}
    e.update({t["slug"]: {"applications": t["applications"], "notes": [TELECOM_NOTE]} for t in TELECOM})
    wire = "elsewedy-450-750v-single-core-pvc-copper-wire"
    e[wire]["see_also"] = [(s, "Stocked size with price per roll") for s in STOCKED_WIRES]
    return e


STOCKED_WIRES = ["elsewedy-s-core-cable-2-5mm", "elsewedy-s-core-cable-4mm"]   # older priced item pages (products_data.py)


def stocked_wire_links():
    """Enrichment for the older priced pages: link to the range page with the size table and submittal."""
    return {s: {"see_also": [("elsewedy-450-750v-single-core-pvc-copper-wire",
                               "Elsewedy data, size table and technical submittal for this wire range")]}
            for s in STOCKED_WIRES}


assert len(ITEMS) == 18 and len(TELECOM) == 12
assert len({i["slug"] for i in ITEMS + TELECOM}) == 30 and len({i["code"] for i in ITEMS}) == 18
assert all(len(i["table"][1]) >= 12 and all(len(r) == len(i["table"][0]) for r in i["table"][1]) for i in ITEMS), \
    [(i["code"], len(i["table"][1])) for i in ITEMS]
assert all(set(a for a in i["annex"] if not a.startswith("T:")) <= set(ANNEX) for i in ITEMS)
