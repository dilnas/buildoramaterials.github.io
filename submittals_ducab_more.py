"""
Ducab cables from five more catalogues: 30 product pages, each with a downloadable technical submittal.

Sources (kept in ~/Desktop/submital/library/cables/Ducab/, never in this repo):
- "PVC Insulated Wiring Cables", 11 pages (PDF 22 Dec 2009)                    -> 1 family  (6491X, BS 6004)
- "Smokemaster Low Smoke Zero Halogen (LSZH) Cables", 20 pages (PDF 15 Mar 2013) -> 7 families (BS 7211, BS 6724)
- "DuFlex Flexible Cables", 23 pages (PDF 23 Dec 2009)                           -> 8 families (H05V-K ... H05V2V2-F)
- "Instrumentation and Pilot Cables", 17 pages (PDF 20 Apr 2009)                 -> 6 families (BS 5308 Part 1)
- "Low Voltage Control & Auxiliary Cables", 12 pages (PDF 26 Jan 2009)          -> 8 families (BS 5467 / BS 6346 / IEC 60502-1)
Every value is copied as printed. Smokemaster, control/auxiliary and instrumentation tables come from
ducab_more_tables.py (extract-ducab-more-tables.py). The PVC wiring and DuFlex catalogues have no text layer:
their tables below were read from the page images at 170-300 dpi and checked a second time against the page.

build-catalogue-submittal.py builds the PDFs; products_data.py and product_enrichment.py append these items.
"""
from ducab_more_tables import TABLES as T

SUBMITTAL_DIR = "assets/submittals"
BRAND = "Ducab"
MAKER, MAKER_SHORT, DOC_CODE = "Ducab (Dubai Cable Company)", "Ducab", "DC"
PVC, SMOKE, DUFLEX, INST, CTL = "pvc.pdf", "smoke.pdf", "duflex.pdf", "inst.pdf", "ctl.pdf"
FOOT = 40      # points: the 2009 catalogues' footer bar (former partner mark "BICC", old page number)
# The word BICC printed on the DuFlex cable photos (and its reflection): {image size: (pages, [x0, y0, x1, y1 in pixels])}
_CORD = [(184, 74, 247, 100), (184, 130, 252, 166)]
BICC_ON_PHOTO = {(451, 120): ([8], [(216, 33, 281, 58)]), (430, 206): ([15], _CORD), (477, 190): ([19], _CORD), (477, 188): ([21], _CORD)}
SOURCES = {
    PVC: {"doc": "catalogue", "pages": 11, "kicker": "PVC insulated wiring cables", "redact_bottom": FOOT, "clip_bottom": FOOT},
    SMOKE: {"doc": "catalogue", "pages": 20, "kicker": "Smokemaster LSZH cables", "redact_words": ("BICC", [11, 12])},
    DUFLEX: {"doc": "catalogue", "pages": 23, "kicker": "DuFlex flexible cables", "redact_bottom": FOOT, "clip_bottom": FOOT,
             "mask_images": BICC_ON_PHOTO},
    INST: {"doc": "catalogue", "pages": 17, "kicker": "instrumentation cables", "redact_bottom": FOOT, "clip_bottom": FOOT},
    CTL: {"doc": "catalogue", "pages": 12, "kicker": "control and auxiliary cables", "redact_bottom": FOOT, "clip_bottom": FOOT},
}
EDITION = {
    PVC: "Ducab “PVC Insulated Wiring Cables” catalogue, 11 pages (undated; PDF 22 December 2009)",
    SMOKE: "Ducab “Smokemaster Low Smoke Zero Halogen (LSZH) Cables” catalogue, 20 pages (PDF 15 March 2013)",
    DUFLEX: "Ducab “DuFlex Flexible Cables” catalogue, 23 pages (undated; PDF 23 December 2009)",
    INST: "Ducab “Instrumentation and Pilot Cables” catalogue, 17 pages (undated; PDF 20 April 2009)",
    CTL: "Ducab “Low Voltage Control & Auxiliary Cables” catalogue, 12 pages (undated; PDF 26 January 2009)",
}
# Annex keys: <code>@<catalogue>; the part before @ is the annex code shown in the submittal.
ANNEX = {
    "C1@pvc": (PVC, "Product range and construction", 6, 6),
    "R1@pvc": (PVC, "Voltage drop, current ratings, thermal insulation and rating factors", 8, 9),
    "S1@pvc": (PVC, "Conductor resistance, short-circuit ratings and installation", 10, 10),
    "G1@sm": (SMOKE, "Performance standards: flame, smoke and acid gas tests", 7, 7),
    "G2@sm": (SMOKE, "Key features of Smokemaster wiring and armoured cables", 9, 9),
    "C1@sm": (SMOKE, "Armoured cables: construction, identification and installation", 12, 12),
    "G3@sm": (SMOKE, "Technical data: grouping factors and short-circuit ratings", 16, 17),
    "C1@df": (DUFLEX, "Introduction, harmonised code designation and core identification", 6, 7),
    "C1@in": (INST, "Specification, construction and applications", 6, 7),
    "C1@ct": (CTL, "Product range and construction", 6, 7),
    "R1@ct": (CTL, "Current ratings and rating factors", 10, 10),
    "S1@ct": (CTL, "Short-circuit ratings, installation and bending radius", 11, 11),
}
STAMP_TITLE = {"C1@pvc": "Range and construction", "R1@pvc": "Ratings and rating factors", "S1@pvc": "Resistance, short circuit",
               "G1@sm": "Performance standards", "G2@sm": "Key features", "C1@sm": "Armoured cable construction",
               "G3@sm": "Technical data", "C1@df": "Introduction and identification", "C1@in": "Specification and construction",
               "C1@ct": "Range and construction", "R1@ct": "Current ratings", "S1@ct": "Short circuit and installation"}

# ---------------------------------------------------------------- compliance lines (REFERENCES.md) and notes
RATING_UAE = ("Ratings are at 30 °C ambient (catalogue); derate for the site: Dubai 48 °C air, 40 °C ground (DEWA 2017 "
              "cl. 1.3); Abu Dhabi 50 °C air, 35 °C ground (DoE EWR 2020); Northern Emirates 48 °C air, 35 °C ground (FEWA 2020).")
VDROP = ("Voltage drop: Dubai 4 % (DEWA cl. 4.2.3); Abu Dhabi 4 % in the installation (DoE EWR cl. 7.5.10); Northern "
         "Emirates 20 V to the end of a final circuit (FEWA).")
EARTH = ("Earthing: earth the armour, and run a separate earth continuity conductor for each circuit (DEWA 2017 section 7; "
         "FEWA cl. 13.3).")
COLOURS_UAE = ("UAE fixed wiring colours: red, yellow, blue phases, black neutral, green/yellow earth (DEWA App. 6, DBC "
               "Table G.7, DoE App. A8, FEWA App. 8).")
DBC = ("Dubai: DBC G.4.7.1 [p.428] lists LSF/XLPE copper cable to BS 5467, BS 6004, BS 6724, BS 7211 and others for fixed "
       "wiring; PVC insulated cable needs DEWA approval.")
SINGLE_AC = ("Single core AC: no steel armour (DEWA 2017 [p.38]); this cable is aluminium wire armoured. Lay in trefoil, "
             "non-ferrous gland plates, armour earthed (DEWA 2017 section 7 [p.60]).")
OUTDATED = ("The catalogue cites the IEE Wiring Regulations 16th Edition; the current wiring regulations are BS 7671:2018+A4:2026.")
OLD_EDITION = "Catalogue edition {}: confirm current construction and data with Ducab before ordering."

# ---------------------------------------------------------------- hand-read tables (no text layer in the PDF)
PVC_6491X = [  # catalogue p. 7, Table 1: size, Ducab maximum diameter, approx. weight
    ("1.5*", "3.2", "21"), ("1.5", "3.3", "23"), ("2.5*", "3.9", "33"), ("2.5", "4.0", "35"), ("4", "4.6", "50"),
    ("6", "5.2", "70"), ("10", "6.7", "120"), ("16", "7.8", "180"), ("25", "9.7", "280"), ("35", "10.9", "370"),
    ("50", "12.8", "500"), ("70", "14.6", "700"), ("95", "17.1", "970"), ("120", "18.8", "1190"), ("150", "20.9", "1470"),
    ("185", "23.3", "1840"), ("240", "26.6", "2400"), ("300", "29.6", "3010"), ("400", "33.2", "3820"),
    ("500", "36.9", "4900"), ("630", "41.1", "6100")]
_H05 = [("0.5", "0.6", "2.1", "2.5", "39", "0.013", "9"), ("0.75", "0.6", "2.2", "2.7", "26", "0.011", "12"),
        ("1", "0.6", "2.4", "2.8", "19.5", "0.010", "15")]
_H07 = [("1.5", "0.7", "2.8", "3.4", "13.3", "0.0100", "21"), ("2.5", "0.8", "3.4", "4.1", "7.98", "0.0095", "35"),
        ("4", "0.8", "3.9", "4.8", "4.95", "0.0078", "49"), ("6", "0.8", "4.4", "5.3", "3.3", "0.0068", "68"),
        ("10", "1", "5.7", "6.8", "1.91", "0.0065", "114"), ("16", "1", "6.7", "8.1", "1.21", "0.0053", "170"),
        ("25", "1.2", "8.4", "10.2", "0.78", "0.0050", "265"), ("35", "1.2", "9.7", "11.7", "0.554", "0.0043", "376"),
        ("50", "1.4", "11.5", "13.9", "0.386", "0.0042", "538"), ("70", "1.4", "13.2", "16", "0.272", "0.0036", "743"),
        ("95", "1.6", "15.1", "18.2", "0.206", "0.0036", "981"), ("120", "1.6", "16.7", "20.2", "0.161", "0.0032", "1238"),
        ("150", "1.8", "18.6", "22.5", "0.129", "0.0032", "1600"), ("185", "2", "20.6", "24.9", "0.106", "0.0032", "2000"),
        ("240", "2.2", "23.5", "28.4", "0.0801", "0.0031", "2500")]
_H03VV = {"2": [("0.5", "0.5", "0.6", "4.6", "5.9", "39", "0.011", "37"), ("0.75", "0.5", "0.6", "4.9", "6.3", "26", "0.010", "46")],
          "3": [("0.5", "0.5", "0.6", "4.9", "6.3", "39", "0.0110", "44"), ("0.75", "0.5", "0.6", "5.2", "6.7", "26", "0.0100", "55")],
          "4": [("0.5", "0.5", "0.6", "5.4", "6.9", "39", "0.0110", "54"), ("0.75", "0.5", "0.6", "5.7", "7.3", "26", "0.0100", "69")]}
_H03V2V2 = {"2": [("0.5", "0.5", "0.6", "4.6", "5.9", "39", "0.011", "37"), ("0.75", "0.5", "0.6", "4.9", "6.3", "26", "0.01", "46")],
            "3": [("0.5", "0.5", "0.6", "4.9", "6.3", "39", "0.011", "44"), ("0.75", "0.5", "0.6", "5.2", "6.7", "26", "0.01", "55")],
            "4": [("0.5", "0.5", "0.6", "5.4", "6.9", "39", "0.011", "54"), ("0.75", "0.5", "0.6", "5.7", "7.3", "26", "0.01", "69")]}
_H05VV = {
    "2": [("0.5", "0.6", "0.8", "5.4", "6.8", "39", "0.0130", "50"), ("0.75", "0.6", "0.8", "5.7", "7.2", "26", "0.0110", "57"),
          ("1", "0.6", "0.8", "5.9", "7.5", "19.5", "0.0100", "65"), ("1.25", "0.7", "0.8", "6.3", "8", "14.73", "0.0100", "72"),
          ("1.5", "0.7", "0.8", "6.8", "8.6", "13.3", "0.0100", "88"), ("2.5", "0.8", "1", "8.4", "10.6", "7.98", "0.0095", "139"),
          ("4", "0.8", "1.1", "9.7", "12.1", "4.95", "0.0070", "185")],
    "3": [("0.75", "0.6", "0.8", "6", "7.6", "26", "0.0110", "70"), ("1", "0.6", "0.8", "6.3", "8", "19.5", "0.0100", "80"),
          ("1.25", "0.7", "0.9", "6.9", "8.7", "14.73", "0.0100", "102"), ("1.5", "0.7", "0.9", "7.4", "9.4", "13.3", "0.0100", "111"),
          ("2.5", "0.8", "1", "9.2", "11.4", "7.98", "0.0095", "170"), ("4", "0.8", "1.2", "10.5", "13.1", "4.95", "0.0070", "235")],
    "4": [("0.75", "0.6", "0.8", "6.6", "8.3", "26", "0.0110", "83"), ("1", "0.6", "0.9", "7.1", "9", "19.5", "0.0100", "100"),
          ("1.5", "0.7", "1", "8.4", "10.5", "13.3", "0.0100", "141"), ("2.5", "0.8", "1.1", "10.1", "12.5", "7.98", "0.0095", "218"),
          ("4", "0.8", "1.2", "11.5", "14.3", "4.95", "0.0070", "294")],
    "5": [("0.75", "0.6", "0.9", "7.4", "9.3", "26", "0.0110", "102"), ("1", "0.6", "0.9", "7.8", "9.8", "19.5", "0.0100", "121"),
          ("1.5", "0.7", "1.1", "9.3", "11.6", "13.3", "0.0100", "174"), ("2.5", "0.8", "1.2", "11.2", "13.6", "7.98", "0.0095", "270"),
          ("4", "0.8", "1.4", "13", "16.1", "4.95", "0.0070", "370")]}
_H05V2V2 = {
    "2": [("0.5", "0.6", "0.7", "5.2", "6.6", "39", "0.0130", "44"), ("0.75", "0.6", "0.8", "5.7", "7.2", "26", "0.0110", "57"),
          ("1", "0.6", "0.8", "5.9", "7.5", "19.5", "0.0100", "65"), ("1.5", "0.7", "0.8", "6.8", "8.6", "13.3", "0.0100", "88"),
          ("2.5", "0.8", "1", "8.4", "10.6", "7.98", "0.0095", "139"), ("4", "0.8", "1.1", "9.7", "12.1", "4.95", "0.0070", "185")],
    "3": [("0.5", "0.6", "0.7", "5.5", "7", "39", "0.0130", "53"), ("0.75", "0.6", "0.8", "6", "7.6", "26", "0.0110", "70"),
          ("1", "0.6", "0.8", "6.3", "8", "19.5", "0.0100", "80"), ("1.5", "0.7", "0.9", "7.4", "9.4", "13.3", "0.0100", "111"),
          ("2.5", "0.8", "1.1", "9.2", "11.4", "7.98", "0.0095", "170"), ("4", "0.8", "1.2", "10.5", "13.1", "4.95", "0.0070", "235")],
    "4": [("0.5", "0.6", "0.8", "6.2", "7.9", "39", "0.0130", "67"), ("0.75", "0.6", "0.8", "6.6", "8.3", "26", "0.0110", "83"),
          ("1", "0.6", "0.9", "7.1", "9", "19.5", "0.0100", "100"), ("1.5", "0.7", "1", "8.4", "10.5", "13.3", "0.0100", "141"),
          ("2.5", "0.8", "1.1", "10.1", "12.5", "7.98", "0.0095", "218"), ("4", "0.8", "1.2", "11.5", "14.3", "4.95", "0.0070", "294")],
    "5": [("0.75", "0.6", "0.9", "7.4", "9.3", "26", "0.0110", "102"), ("1", "0.6", "0.9", "7.8", "9.8", "19.5", "0.0100", "121"),
          ("1.5", "0.7", "1.1", "9.3", "11.6", "13.3", "0.0100", "174"), ("2.5", "0.8", "1.2", "11.2", "13.9", "7.98", "0.0095", "270"),
          ("4", "0.8", "1.4", "13", "16.1", "4.95", "0.0070", "370")]}


def _single_flex_table(rows, ir_temp):
    return (["Size mm²", "Insulation mm", "Min. dia. mm", "Max. dia. mm", "Max. resistance Ω/km 20 °C",
             f"Min. insulation resistance MΩ/km {ir_temp}", "Approx. weight kg/km"], [list(r) for r in rows])


def _cord_table(by_cores, ir_temp):
    return (["Cores", "Size mm²", "Insulation mm", "Sheath mm", "Min. dia. mm", "Max. dia. mm",
             "Max. resistance Ω/km 20 °C", f"Min. insulation resistance MΩ/km {ir_temp}", "Approx. weight kg/km"],
            [[c] + list(r) for c, rows in by_cores.items() for r in rows])


ARM_HEAD = ["Size mm²", "Dia. under armour mm", "Armour wire mm", "Overall dia. mm", "Approx. weight kg/km",
            "Max. armour resistance Ω/km", "Max. conductor resistance Ω/km", "Current rating A (free air)", "Volt drop mV/A/m"]
INS_COND = {"0.5": "0.5 mm² class 1 (1/0.8 mm)", "1.0": "1.0 mm² class 1 (1/1.13 mm)", "1.5": "1.5 mm² class 2 (7/0.53 mm)"}


def _ins_table(typ):
    blocks = [T[f"INS-{typ}-{s}"] for s in ("0.5", "1.0", "1.5")]
    pairs = blocks[0]["pairs"]
    assert all(b["pairs"] == pairs for b in blocks)
    rows = [[INS_COND[b["size"]], r[0].replace("Armor", "Armour")] + r[1:] for b in blocks for r in b["rows"]]
    return (["Conductor", "Dimension (mm)"] + [f"{p} pr" for p in pairs], rows), sorted({b["page"] for b in blocks})


# ---------------------------------------------------------------- items
def _item(**k):
    k.setdefault("standards_note", "")
    return k


ITEMS = []

# PVC insulated wiring cable 6491X
ITEMS.append(_item(
    code="6491X", slug="ducab-6491x-single-core-pvc-insulated-wiring-cable-bs-6004", source=PVC,
    name="Ducab 6491X 450/750V Single Core PVC Insulated Wiring Cable (BS 6004)", seo="Ducab 6491X Single Core PVC Wire BS 6004",
    short="6491X 450/750V single core PVC insulated wiring cable", construction="Cu/PVC (6491X)", voltage="450/750 V",
    cores="1", range="1.5 to 630 mm²", detail="450/750V 6491X single core PVC insulated, non-sheathed, 1.5mm² to 630mm², BS 6004",
    intro=("Single core PVC insulated, non-sheathed wiring cable type 6491X, rated 450/750 V and made by Ducab to BS 6004. "
           "Sizes from 1.5 mm² to 630 mm² for wiring in conduit and trunking, lighting fittings, switchgear and control gear."),
    specs=[("Rated voltage", "450/750 V; up to 1000 V a.c. in fixed protected installations (catalogue)"), ("Cores", "1"),
           ("Sizes", "1.5 to 630 mm²"),
           ("Conductor", "Stranded plain annealed copper, class 2 to BS 6360 / IEC 60228; solid conductors up to 2.5 mm²"),
           ("Insulation", "PVC type TI 1 to BS 7655, 70 °C; heat resistant PVC type TI 3 (90 °C) on request"),
           ("Core colours", "Red, black, blue, green/yellow, brown, grey (BS 6004); others on request"),
           ("Finish", "Smooth; continuously marked DUCAB"), ("Packing", "6491X: 100 metre coils; other lengths on request")],
    standards=["BS 6004", "IEC 60227 (6491X)", "VDE 0281"],
    notes=["Sizes marked * have solid conductors; all others are stranded.",
           "Diameters are Ducab maxima and also apply to heat resistant PVC (TI 3) wiring cable.",
           "Yellow is not in the standard colour list of this catalogue: order it as a special colour for UAE phase marking.",
           OLD_EDITION.format("2009")],
    applications=["Wiring in conduit and trunking (catalogue).",
                  "Fixed protected installations in lighting fittings, appliances, switchgear and control gear (catalogue)."],
    annex=["C1@pvc", "T:7", "R1@pvc", "S1@pvc"], gallery=((PVC, 7), (PVC, 6)),
    table=(["Size mm²", "Max. diameter mm", "Approx. weight kg/km"], [list(r) for r in PVC_6491X]),
    table_note="Catalogue Table 1. * solid conductor, all others stranded. Diameters are Ducab maxima.",
    compliance=[RATING_UAE, COLOURS_UAE, DBC, "Run a separate circuit protective conductor (DEWA 2017 section 7; FEWA cl. 13.3).", OUTDATED],
    draw="wire --colours red"))

# Smokemaster
_SM_COMMON = [("Insulation", "XLPE (Ducab Smokemaster), 90 °C continuous; 250 °C under short circuit"),
              ("Bedding", "LSZH (Ducab Smokemaster)"), ("Oversheath", "LSZH (Ducab Smokemaster), black")]
_SM_STD = ["BS 6724", "IEC 60332-3 Category C (flame propagation)", "IEC 60754-1 and -2 (acid gas)"]
_SM_NOTES = [OLD_EDITION.format("2013")]
ITEMS.append(_item(
    code="SM-BS7211", slug="ducab-smokemaster-lszh-single-core-wiring-cable-bs-7211", source=SMOKE,
    name="Ducab Smokemaster 450/750V LSZH Single Core Wiring Cable (BS 7211)", seo="Ducab Smokemaster LSZH Wire BS 7211",
    short="Smokemaster 450/750V LSZH single core wiring cable", construction="Cu/LSZH (XL)", voltage="450/750 V", cores="1",
    range="1.5 to 630 mm²", detail="450/750V single core LSZH crosslinked insulated wiring cable, 1.5mm² to 630mm², BS 7211",
    intro=("Single core wiring cable with stranded copper conductor and crosslinked Ducab Smokemaster low smoke zero halogen "
           "insulation, rated 450/750 V and made by Ducab to BS 7211. Sizes from 1.5 mm² to 630 mm² for conduit and trunking "
           "in buildings where low smoke cable is required."),
    specs=[("Rated voltage", "450/750 V"), ("Cores", "1"), ("Sizes", "1.5 to 630 mm²"),
           ("Conductor", "Stranded plain annealed copper"),
           ("Insulation", "Crosslinked Ducab Smokemaster LSZH compound; 90 °C continuous, 250 °C short circuit"),
           ("Core colours", "Red, black, yellow, blue, green/yellow as standard; others to order"),
           ("Marking", "Ducab Smokemaster LSZH BS 7211 legend on the insulation"),
           ("Rating conditions", "Bunched, enclosed in conduit on a wall or in trunking (method 3), ambient 30 °C")],
    standards=["BS 7211", "IEC 60754-1 and -2 (acid gas)", "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
    notes=[OLD_EDITION.format("2013")],
    applications=["Wiring in conduit and trunking in buildings where low smoke zero halogen cable is required (catalogue).",
                  "Final circuits and sub-circuits in public buildings, car parks and high-rise buildings."],
    annex=["G1@sm", "G2@sm", "T:11", "G3@sm"], gallery=((SMOKE, 11), (SMOKE, 9)),
    table=(["Size mm²", "Insulation mm", "Mean overall dia. (upper limit) mm", "Approx. weight kg/km",
            "Max. conductor resistance Ω/km 20 °C", "2 cables 1-ph a.c. A", "2 cables mV/A/m", "3 or 4 cables 3-ph A",
            "3 or 4 cables mV/A/m"], T["SM-7211"]),
    table_note="Catalogue Table 1. Current ratings for cables bunched and enclosed in conduit or trunking (method 3), ambient 30 °C.",
    compliance=[RATING_UAE, VDROP, COLOURS_UAE, "Dubai: DBC G.4.7.1 [p.428] lists BS 7211 LSF wiring cable for fixed wiring.",
                "Run a separate circuit protective conductor (DEWA 2017 section 7; FEWA cl. 13.3)."],
    draw="wire --colours red"))
for code, slug, label, cores, key, page, tab_no, colours, draw in [
    ("SM-1C", "ducab-smokemaster-lszh-single-core-xlpe-awa-armoured-cable-bs-6724", "Single Core", "1", "SM-1C", 13, "2",
     "Red or black", "1c-awa --colours red"),
    ("SM-2C", "ducab-smokemaster-lszh-2-core-xlpe-swa-armoured-cable-bs-6724", "2 Core", "2", "SM-2C", 13, "3",
     "Red, black", "2c-swa --colours red,black"),
    ("SM-3C", "ducab-smokemaster-lszh-3-core-xlpe-swa-armoured-cable-bs-6724", "3 Core", "3", "SM-3C", 14, "4",
     "Red, yellow, blue", "3c-swa"),
    ("SM-4C", "ducab-smokemaster-lszh-4-core-xlpe-swa-armoured-cable-bs-6724", "4 Core", "4", "SM-4C", 14, "5",
     "Red, yellow, blue, black", "4c-swa"),
]:
    rows = T[key]
    rng = f"{rows[0][0].strip('*')} to {rows[-1][0].strip('*')} mm²"
    armour = "Aluminium wires (AWA), for single core AC" if cores == "1" else "Galvanised steel wires (SWA)"
    one = cores == "1"
    ITEMS.append(_item(
        code=code, slug=slug, source=SMOKE,
        name=f"Ducab Smokemaster 0.6/1kV {label} XLPE/{'AWA' if one else 'SWA'}/LSZH Armoured Cable (BS 6724)",
        seo=f"Ducab Smokemaster {label} {'AWA' if one else 'SWA'} LSZH Cable",
        short=f"Smokemaster 0.6/1kV {label.lower()} XLPE/{'AWA' if one else 'SWA'}/LSZH armoured cable",
        construction=f"Cu/XLPE/LSZH/{'AWA' if one else 'SWA'}/LSZH", voltage="600/1000 V", cores=cores, range=rng,
        detail=f"600/1000V, {label.lower()} Cu/XLPE/LSZH/{'AWA' if one else 'SWA'}/LSZH, {rng}, BS 6724",
        intro=(f"{label[0]}{label[1:].lower()} copper power cable with XLPE insulation, low smoke zero halogen (LSZH) bedding and sheath and "
               f"{'aluminium' if one else 'galvanised steel'} wire armour, rated 600/1000 V and made by Ducab to BS 6724 "
               f"(Smokemaster). Sizes {rng}, for buildings where low smoke, halogen free cable is required."),
        specs=[("Rated voltage", "600/1000 V"), ("Cores", cores), ("Sizes", rng),
               ("Conductor", "Circular or shaped stranded plain annealed copper")] + _SM_COMMON[:2]
              + [("Armour", armour + "; to be earthed, with a separate ECC per circuit"), _SM_COMMON[2],
                 ("Core colours", colours), ("Minimum bending radius", "6 x D (circular conductors), 8 x D (shaped)"),
                 ("Rating conditions", "Free air, ambient 30 °C, conductor 90 °C")],
        standards=list(_SM_STD),
        notes=(["Armour wire diameters are larger than those specified in BS 6724 for sizes marked * (catalogue)."] if one else
               ["Sizes marked * have circular conductors; all others are sector shaped (catalogue)."]) + _SM_NOTES,
        applications=["Sub-mains and feeders in buildings where low smoke zero halogen cable is required (catalogue).",
                      "Installation in air; also suitable where sections of the cable are underground (catalogue)."],
        annex=["G1@sm", "G2@sm", "C1@sm", f"T:{page}", "G3@sm"], gallery=((SMOKE, page), (SMOKE, 12)),
        table=((["Size mm²", "Dia. under armour mm", "Armour wire mm", "Overall dia. mm", "Approx. weight kg/km",
                 "Max. armour resistance Ω/km", "Max. conductor resistance Ω/km", "2 cables flat spaced A", "mV/A/m",
                 "3 cables trefoil A", "mV/A/m"] if one else ARM_HEAD), rows),
        table_note=(f"Catalogue Table {tab_no}. Ratings in free air, ambient 30 °C, conductor 90 °C. "
                    + ("* armour wire larger than BS 6724." if one else "* circular conductor, all others sector shaped.")),
        compliance=[RATING_UAE, VDROP, EARTH, COLOURS_UAE, "Dubai: DBC G.4.7.1 [p.428] lists BS 6724 LSF armoured cable."]
                   + ([SINGLE_AC] if one else []),
        draw=draw))
rows = T["SM-1C-3300"]
ITEMS.append(_item(
    code="SM-1C-3300", slug="ducab-smokemaster-1-9-3-3kv-single-core-xlpe-awa-armoured-cable-bs-6724", source=SMOKE,
    name="Ducab Smokemaster 1.9/3.3kV Single Core XLPE/AWA/LSZH Armoured Cable (BS 6724)",
    seo="Ducab Smokemaster 3.3kV 1 Core AWA LSZH Cable",
    short="Smokemaster 1.9/3.3kV single core XLPE/AWA/LSZH armoured cable", construction="Cu/XLPE/LSZH/AWA/LSZH",
    voltage="1900/3300 V", cores="1", range="50 to 1000 mm²",
    detail="1900/3300V, single core Cu/XLPE/LSZH/AWA/LSZH, 50mm² to 1000mm², BS 6724",
    intro=("Single core copper power cable with XLPE insulation, LSZH bedding and sheath and aluminium wire armour, rated "
           "1900/3300 V and made by Ducab to BS 6724 (Smokemaster). Sizes 50 mm² to 1000 mm²."),
    specs=[("Rated voltage", "1900/3300 V"), ("Cores", "1"), ("Sizes", "50 to 1000 mm²"),
           ("Conductor", "Circular stranded plain annealed copper")] + _SM_COMMON[:2]
          + [("Armour", "Aluminium wires (AWA), for single core AC; to be earthed"), _SM_COMMON[2],
             ("Core colour", "Red or black"), ("Rating conditions", "Three cables in trefoil, free air, ambient 30 °C, conductor 90 °C")],
    standards=list(_SM_STD),
    notes=["Armour wire diameters are larger than those specified in BS 6724 for sizes marked * (catalogue)."] + _SM_NOTES,
    applications=["1.9/3.3 kV feeders to motors and plant where low smoke zero halogen cable is required."],
    annex=["G1@sm", "G2@sm", "C1@sm", "T:15", "G3@sm"], gallery=((SMOKE, 15), (SMOKE, 12)),
    table=(["Size mm²", "Dia. under armour mm", "Armour wire mm", "Overall dia. mm", "Approx. weight kg/km",
            "Max. armour resistance Ω/km", "Max. conductor resistance Ω/km", "3 cables trefoil A"], rows),
    table_note="Catalogue Table 7. Ratings for three cables in trefoil, free air, ambient 30 °C, conductor 90 °C. * armour wire larger than BS 6724.",
    compliance=[RATING_UAE, SINGLE_AC, "Dubai: DBC G.4.7.1 [p.428] lists BS 6724 LSF armoured cable."],
    draw="1c-awa --colours red"))
ITEMS.append(_item(
    code="SM-AUX", slug="ducab-smokemaster-lszh-multicore-auxiliary-control-armoured-cable-bs-6724", source=SMOKE,
    name="Ducab Smokemaster 0.6/1kV Multicore Auxiliary Control XLPE/SWA/LSZH Cable (BS 6724)",
    seo="Ducab Smokemaster Multicore SWA LSZH Control",
    short="Smokemaster 0.6/1kV multicore auxiliary control XLPE/SWA/LSZH armoured cable", construction="Cu/XLPE/LSZH/SWA/LSZH",
    voltage="600/1000 V", cores="7, 12, 19, 27, 37, 48", range="1.5, 2.5 and 4 mm²",
    detail="600/1000V, 7 to 48 core auxiliary control Cu/XLPE/LSZH/SWA/LSZH, 1.5 to 4mm², BS 6724",
    intro=("Multicore auxiliary control cable with XLPE insulated copper cores, LSZH bedding and sheath and galvanised steel "
           "wire armour, rated 600/1000 V and made by Ducab to BS 6724 (Smokemaster). 7 to 48 cores in 1.5, 2.5 and 4 mm²."),
    specs=[("Rated voltage", "600/1000 V"), ("Cores", "7, 12, 19, 27, 37, 48"), ("Sizes", "1.5, 2.5 and 4 mm²"),
           ("Conductor", "Stranded plain annealed copper")] + _SM_COMMON[:2]
          + [("Armour", "Galvanised steel wires (SWA); to be earthed"), _SM_COMMON[2],
             ("Core identification", "White, printed with black numerals"),
             ("Rating conditions", "Free air, ambient 30 °C, conductor 90 °C")],
    standards=list(_SM_STD),
    notes=["Data for multicore cables with larger conductors is available on request (catalogue)."] + _SM_NOTES,
    applications=["Control, interlock and indication circuits in buildings where low smoke zero halogen cable is required."],
    annex=["G1@sm", "G2@sm", "C1@sm", "T:15", "G3@sm"], gallery=((SMOKE, 15), (SMOKE, 12)),
    table=(["Cores", "Size mm²", "Dia. under armour mm", "Armour wire mm", "Overall dia. mm", "Approx. weight kg/km",
            "Approx. armour resistance Ω/km", "Max. conductor resistance Ω/km", "Current rating A", "Volt drop mV/A/m"],
           T["SM-AUX"]),
    table_note="Catalogue Table 6. Ratings in free air, ambient 30 °C, conductor 90 °C.",
    compliance=[RATING_UAE, EARTH, "Dubai: DBC G.4.7.1 [p.428] lists BS 6724 LSF armoured cable."],
    draw="aux"))

# DuFlex
_DF_NOTE = OLD_EDITION.format("2009")
for code, slug, name, seo, short, v, std, app, ins, tbl, page, draw in [
    ("H05V-K", "ducab-duflex-h05v-k-single-core-flexible-pvc-wire", "Ducab DuFlex H05V-K 300/500V Single Core Flexible PVC Wire (BS 6004)",
     "Ducab DuFlex H05V-K 300/500V Flexible Wire", "DuFlex H05V-K 300/500V single core flexible PVC wire", "300/500 V", "BS 6004",
     ["Surface mounted or embedded conduits, for signalling or control circuits only (catalogue)."],
     "PVC type TI 1 to EN 50363-3", _single_flex_table(_H05, "70 °C"), [8], "wire --colours red --conductor flexible"),
    ("H05V2-K", "ducab-duflex-h05v2-k-single-core-heat-resistant-flexible-pvc-wire", "Ducab DuFlex H05V2-K 300/500V Heat Resistant Flexible PVC Wire (BS 6004)",
     "Ducab DuFlex H05V2-K 90°C Flexible Wire", "DuFlex H05V2-K 300/500V heat resistant single core flexible PVC wire", "300/500 V",
     "BS 6004", ["Internal wiring with conductor temperature up to 90 °C; not in contact with objects above 85 °C; not for fixed "
                 "installation in distribution systems (catalogue)."],
     "PVC type TI 3 to EN 50363-3 (90 °C)", _single_flex_table(_H05, "90 °C"), [9], "wire --colours red --conductor flexible"),
    ("H07V-K", "ducab-duflex-h07v-k-single-core-flexible-pvc-cable", "Ducab DuFlex H07V-K 450/750V Single Core Flexible PVC Cable (BS 6004)",
     "Ducab DuFlex H07V-K 450/750V Flexible Cable", "DuFlex H07V-K 450/750V single core flexible PVC cable", "450/750 V", "BS 6004",
     ["Channels with cover; fixed protected installation in or on light fittings, appliances, switchgear and control gear "
      "up to 1000 V a.c. or 750 V to earth d.c. (catalogue).", "Panel wiring in switchboards and control panels."],
     "PVC type TI 1 to EN 50363-3", _single_flex_table(_H07, "70 °C"), [10, 11], "wire --colours red --conductor flexible"),
    ("H07V2-K", "ducab-duflex-h07v2-k-single-core-heat-resistant-flexible-pvc-cable", "Ducab DuFlex H07V2-K 450/750V Heat Resistant Flexible PVC Cable (BS 6004)",
     "Ducab DuFlex H07V2-K 90°C Flexible Cable", "DuFlex H07V2-K 450/750V heat resistant single core flexible PVC cable", "450/750 V",
     "BS 6004", ["Internal wiring with conductor temperature up to 90 °C; not in contact with objects above 85 °C; not for fixed "
                 "installation in distribution systems (catalogue)."],
     "PVC type TI 3 to EN 50363-3 (90 °C)", _single_flex_table(_H07[:8], "90 °C"), [12, 13], "wire --colours red --conductor flexible"),
]:
    head, rows = tbl
    ITEMS.append(_item(
        code=code, slug=slug, source=DUFLEX, name=name, seo=seo, short=short, construction=f"{code} Cu/PVC", voltage=v, cores="1",
        range=f"{rows[0][0]} to {rows[-1][0]} mm²", detail=f"{v} {code} single core flexible PVC, {rows[0][0]} to {rows[-1][0]}mm², {std}",
        intro=(f"Single core PVC insulated, non-sheathed cable type {code} with a flexible class 5 copper conductor, rated {v} "
               f"and made by Ducab to {std} (DuFlex range). Sizes {rows[0][0]} to {rows[-1][0]} mm²."),
        specs=[("Rated voltage", v), ("Cores", "1"), ("Sizes", f"{rows[0][0]} to {rows[-1][0]} mm²"),
               ("Conductor", "Flexible class 5 copper to BS EN 60228"), ("Insulation", ins),
               ("Packing", "Coils or plastic spools of 100 m" + ("; above 16 mm² 500 or 1000 m on wooden drums" if v == "450/750 V" else ""))],
        standards=[std, "BS EN 60228 (conductor)", "EN 50363-3 (insulation)"],
        notes=["Insulation colour is not stated for this type in the catalogue; state it on the order.", _DF_NOTE],
        applications=app, annex=["C1@df"] + [f"T:{p}" for p in page], gallery=((DUFLEX, page[-1]), (DUFLEX, 7)),
        table=(head, rows), table_note=f"Catalogue table {code}. Values as printed.",
        compliance=[COLOURS_UAE, DBC, "Run a separate circuit protective conductor (DEWA 2017 section 7; FEWA cl. 13.3)."],
        draw=draw))
for code, slug, name, seo, short, v, std, app, ins, sheath, colours, tbl, pages, cores in [
    ("H03VV-F", "ducab-duflex-h03vv-f-light-duty-pvc-flexible-cord", "Ducab DuFlex H03VV-F 300/300V Light Duty PVC Flexible Cord (BS 6500)",
     "Ducab DuFlex H03VV-F Light Duty Flexible Cord", "DuFlex H03VV-F 300/300V light duty PVC flexible cord", "300/300 V", "BS 6500",
     ["Light duty cable for domestic premises, kitchens and offices, and light portable appliances such as radios and table "
      "lamps (catalogue)."], "PVC type TI 2 to EN 50363-3", "PVC type TM 2 to EN 50363-4-1, white",
     "2 core blue, brown; 3 core green/yellow, blue, brown; 4 core green/yellow, black, blue, brown",
     _cord_table(_H03VV, "70 °C"), [14, 15], "2, 3, 4"),
    ("H03V2V2-F", "ducab-duflex-h03v2v2-f-light-duty-90c-pvc-flexible-cord", "Ducab DuFlex H03V2V2-F 300/300V Light Duty 90°C PVC Flexible Cord (BS 6500)",
     "Ducab DuFlex H03V2V2-F 90°C Flexible Cord", "DuFlex H03V2V2-F 300/300V light duty 90 °C PVC flexible cord", "300/300 V", "BS 6500",
     ["Light duty cable for domestic premises, kitchens and offices, and light portable appliances; suitable for 90 °C "
      "conductor temperature in normal use (catalogue)."], "PVC type TI 3 to EN 50363-3 (90 °C)",
     "PVC type TM 3 to EN 50363-4-1, white",
     "2 core blue, brown; 3 core green/yellow, blue, brown; 4 core green/yellow, black, blue, brown",
     _cord_table(_H03V2V2, "90 °C"), [16, 17], "2, 3, 4"),
    ("H05VV-F", "ducab-duflex-h05vv-f-ordinary-duty-pvc-flexible-cord", "Ducab DuFlex H05VV-F 300/500V Ordinary Duty PVC Flexible Cord (BS 6500)",
     "Ducab DuFlex H05VV-F 300/500V Flexible Cord", "DuFlex H05VV-F 300/500V ordinary duty PVC flexible cord", "300/500 V",
     "BS 6500 (up to 2.5 mm²); BS 7919 (4 mm²)",
     ["Offices and household appliances such as computers, washing machines, dryers and refrigerators, and outdoor "
      "industrial use (catalogue)."], "PVC type TI 2 to EN 50363-3", "PVC type TM 2 to EN 50363-4-1, white; other colours on request",
     "2 core blue, brown; 3 core green/yellow, blue, brown; 4 core green/yellow, brown, black, grey or green/yellow, blue, "
     "brown, black; 5 core green/yellow, blue, brown, black, grey", _cord_table(_H05VV, "70 °C"), [18, 19], "2, 3, 4, 5"),
    ("H05V2V2-F", "ducab-duflex-h05v2v2-f-ordinary-duty-90c-pvc-flexible-cord", "Ducab DuFlex H05V2V2-F 300/500V Ordinary Duty 90°C PVC Flexible Cord (BS 6500)",
     "Ducab DuFlex H05V2V2-F 90°C Flexible Cord", "DuFlex H05V2V2-F 300/500V ordinary duty 90 °C PVC flexible cord", "300/500 V",
     "BS 6500 (up to 2.5 mm²); BS 7919 (4 mm²)",
     ["Offices and household appliances and outdoor industrial use; suitable for 90 °C conductor temperature in normal use "
      "(catalogue)."], "PVC type TI 3 to EN 50363-3 (90 °C)", "PVC type TM 3 to EN 50363-4-1, white; other colours on request",
     "2 core blue, brown; 3 core green/yellow, blue, brown; 4 core green/yellow, brown, black, grey or green/yellow, blue, "
     "brown, black; 5 core green/yellow, blue, brown, black, grey", _cord_table(_H05V2V2, "90 °C"), [20, 21], "2, 3, 4, 5"),
]:
    head, rows = tbl
    sizes = sorted({r[1] for r in rows}, key=float)
    rng = f"{sizes[0]} to {sizes[-1]} mm²"
    ITEMS.append(_item(
        code=code, slug=slug, source=DUFLEX, name=name, seo=seo, short=short, construction=f"{code} Cu/PVC/PVC", voltage=v,
        cores=cores, range=rng, detail=f"{v} {code} {cores} core circular PVC flexible cord, {rng}, {std.split(' (')[0]}",
        intro=(f"Circular PVC insulated and sheathed flexible cord type {code} with flexible class 5 copper conductors, "
               f"{cores} cores, rated {v} and made by Ducab to {std} (DuFlex range). Sizes {rng}."),
        specs=[("Rated voltage", v), ("Cores", cores), ("Sizes", rng), ("Conductor", "Flexible class 5 copper to BS EN 60228"),
               ("Insulation", ins), ("Core colours", colours), ("Sheath", sheath),
               ("Packing", "Coils of 100 m; other lengths on request")],
        standards=[std, "BS EN 60228 (conductor)", "EN 50363-3 and EN 50363-4-1 (compounds)"],
        notes=["Flexible cords are for connecting appliances and equipment, not for fixed wiring.",
               "The catalogue table header prints the two diameter columns as Max / Max; the first is the minimum (as in "
               "the other DuFlex tables)." if code.startswith("H03") else "Values as printed in the catalogue.", _DF_NOTE],
        applications=app, annex=["C1@df"] + [f"T:{p}" for p in pages], gallery=((DUFLEX, pages[-1]), (DUFLEX, 7)),
        table=(head, rows), table_note=f"Catalogue table {code}. Values as printed.",
        compliance=["Flexible cord colours brown, blue, green/yellow are the harmonised flexible cord colours printed in the "
                    "catalogue; fixed wiring in the UAE uses red, yellow, blue, black (DEWA App. 6)."],
        draw="flex --sheath white"))

# Instrumentation, BS 5308 Part 1
_INS_TYPES = {
    "1.1": ("Type 1.1", "PE insulated, overall screened, PVC sheathed", "unarmoured", "inst1", []),
    "1.2": ("Type 1.2", "PE insulated, individual and overall screened, PVC sheathed", "unarmoured", "inst1 --pair-screen yes", []),
    "2.1": ("Type 2.1", "PE insulated, overall screened, SWA armoured, PVC sheathed", "armoured", "inst2", ["SWA"]),
    "2.2": ("Type 2.2", "PE insulated, individual and overall screened, SWA armoured, PVC sheathed", "armoured",
            "inst2 --pair-screen yes", ["SWA"]),
    "3.1": ("Type 3.1", "PE insulated, overall screened, lead alloy sheathed, SWA armoured, PVC sheathed", "lead sheathed armoured",
            "inst3", ["lead", "SWA"]),
    "3.2": ("Type 3.2", "PE insulated, individual and overall screened, lead alloy sheathed, SWA armoured, PVC sheathed",
            "lead sheathed armoured", "inst3 --pair-screen yes", ["lead", "SWA"]),
}
for typ, (label, desc, kind, draw, extra) in _INS_TYPES.items():
    table, pages = _ins_table(typ)
    pairs = table[0][2:]
    rng = f"{pairs[0].split()[0]} to {pairs[-1].split()[0]} pairs"
    indiv = "individual and overall" in desc
    ITEMS.append(_item(
        code=f"BS5308-{typ}", slug=f"ducab-bs-5308-part-1-instrumentation-cable-type-{typ.replace('.', '-')}", source=INST,
        name=f"Ducab BS 5308 Part 1 {label} Instrumentation Cable, {kind.title()}, {'Individual and Overall' if 'individual' in desc else 'Overall'} Screened",
        seo=f"Ducab BS 5308 {label} Instrumentation Cable",
        short=f"BS 5308 Part 1 {label.lower()} {kind} instrumentation cable", construction=desc, voltage="300/500 V",
        cores=rng, range="0.5, 1.0 and 1.5 mm²",
        detail=f"300/500V BS 5308 Part 1 {label}, {kind}, {rng}, 0.5 to 1.5mm²",
        intro=(f"Instrumentation cable to BS 5308 Part 1 {label}: {desc}. Single and multi pair, {rng} in 0.5, 1.0 and "
               "1.5 mm², rated 300/500 V, made by Ducab for process control, signalling and data circuits."),
        specs=[("Rated voltage", "300/500 V (Uo/U)"), ("Max. operating temperature", "70 °C"), ("Pairs", rng),
               ("Conductor", "Annealed copper: 0.5 and 1.0 mm² solid (class 1), 1.5 mm² stranded (class 2), BS EN 60228"),
               ("Insulation", "Polyethylene to BS 6234 type 03"),
               ("Screen", ("Individual and collective" if indiv else "Collective") + " aluminium/Mylar tape with tinned copper "
                                                                                    "drain wire (0.5 mm²)"),
               ("Pair identification", "Black and white pairs, pair number printed on the white core")]
              + ([("Bedding", "Polyethylene" if "lead" not in extra else "PVC")] if extra else [])
              + ([("Lead sheath", "Lead alloy to BS EN 12548 (hydrocarbon barrier)")] if "lead" in extra else [])
              + ([("Armour", "Galvanised steel wire (SWA) to BS EN 10257-1; to be earthed")] if extra else [])
              + [("Oversheath", "PVC type TM1")],
        standards=["BS 5308 Part 1", "BS EN 60228 (conductors)", "BS 6234 type 03 (insulation)"],
        notes=["BS 5308 has been superseded by BS EN 50288-7; confirm that the consultant accepts BS 5308 Part 1 cable.",
               "XLPE insulated (90 °C) versions on client request (catalogue).", OLD_EDITION.format("2009")],
        applications=["Industrial process control, signalling, communication and data (analog/digital) circuits (catalogue).",
                      ("On cable trays, in conduit or direct burial (catalogue)." if extra else "On cable trays and in conduit.")],
        annex=["C1@in"] + [f"T:{p}" for p in pages], gallery=((INST, pages[0]), (INST, 7)),
        table=table, table_note="Catalogue tables, nominal dimensions in mm, by number of pairs.",
        compliance=["BS 5308 is superseded by BS EN 50288-7: check the project specification."]
                   + ([EARTH.replace("for each circuit", "where required")] if extra else []),
        draw=draw))

# Control and auxiliary cables
for ins_name, std_arm, ins_spec in (("XLPE", "BS 5467", "XLPE, 90 °C"), ("PVC", "BS 6346", "PVC, 70 °C")):
    x = ins_name == "XLPE"
    pick = (lambda r, a, b: r[a] if x else r[b])
    arm_rows = [[r[0].capitalize(), r[1], r[2], pick(r, 3, 4), pick(r, 5, 6), pick(r, 7, 8), pick(r, 9, 10)] for r in T["CTL-ARM"]]
    aux_rows = [[r[1], r[0], pick(r, 2, 3), pick(r, 4, 5), pick(r, 6, 7), pick(r, 8, 9)] for r in T["AUX-ARM"]]
    un_rows = [[r[0].capitalize(), r[1], r[2], pick(r, 3, 4), pick(r, 5, 6)] for r in T["CTL-UN"]]
    auxu_rows = [[r[1], r[0], pick(r, 2, 3), pick(r, 4, 5)] for r in T["AUX-UN"]]
    common = [("Conductor", "Seven-wire stranded plain annealed copper to BS 6360 / IEC 60228"), ("Insulation", ins_spec)]
    old = [OLD_EDITION.format("2009")] + (["BS 6346 is an old standard: check the project specification."] if not x else [])
    for code, slug, name, seo, short, cores, rng, armd, aux, tbl, head, page, draw in [
        (f"CTL-{ins_name}-SWA", f"ducab-control-cable-cu-{ins_name.lower()}-swa-pvc-armoured-{'bs-5467' if x else 'bs-6346'}",
         f"Ducab 0.6/1kV 2, 3 and 4 Core Control Cable Cu/{ins_name}/SWA/PVC ({std_arm})",
         f"Ducab Control Cable {ins_name}/SWA/PVC {std_arm}", f"0.6/1kV 2, 3 and 4 core {ins_name}/SWA/PVC control cable",
         "2, 3, 4", "1.5 to 10 mm²", True, False, arm_rows,
         ["Cores", "Size mm²", "Strands No./mm", "Dia. under armour mm", "Armour wire mm", "Overall dia. mm", "Approx. weight kg/km"],
         8, "small-swa --cores 4 --colours red,yellow,blue,black"),
        (f"AUX-{ins_name}-SWA", f"ducab-auxiliary-multicore-cable-cu-{ins_name.lower()}-swa-pvc-armoured-{'bs-5467' if x else 'bs-6346'}",
         f"Ducab 0.6/1kV Multicore Auxiliary Cable Cu/{ins_name}/SWA/PVC ({std_arm})",
         f"Ducab Auxiliary Cable {ins_name}/SWA/PVC {std_arm}", f"0.6/1kV 7 to 48 core {ins_name}/SWA/PVC auxiliary cable",
         "7, 12, 19, 27, 37, 48", "1.5, 2.5 and 4 mm²", True, True, aux_rows,
         ["Cores", "Size mm²", "Dia. under armour mm", "Armour wire mm", "Overall dia. mm", "Approx. weight kg/km"], 8, "aux"),
        (f"CTL-{ins_name}-UN", f"ducab-control-cable-cu-{ins_name.lower()}-pvc-unarmoured-iec-60502-1",
         f"Ducab 0.6/1kV 2, 3 and 4 Core Control Cable Cu/{ins_name}/PVC Unarmoured (IEC 60502-1)",
         f"Ducab Control Cable {ins_name}/PVC Unarmoured", f"0.6/1kV 2, 3 and 4 core {ins_name}/PVC unarmoured control cable",
         "2, 3, 4", "1.5 to 10 mm²", False, False, un_rows,
         ["Cores", "Size mm²", "Strands No./mm", "Overall dia. mm", "Approx. weight kg/km"], 9,
         "small-un --colours red,yellow,blue,black"),
        (f"AUX-{ins_name}-UN", f"ducab-auxiliary-multicore-cable-cu-{ins_name.lower()}-pvc-unarmoured-iec-60502-1",
         f"Ducab 0.6/1kV Multicore Auxiliary Cable Cu/{ins_name}/PVC Unarmoured (IEC 60502-1)",
         f"Ducab Auxiliary Cable {ins_name}/PVC Unarmoured", f"0.6/1kV 5 to 48 core {ins_name}/PVC unarmoured auxiliary cable",
         "5, 7, 12, 19, 27, 37, 48", "1.5, 2.5 and 4 mm²", False, True, auxu_rows,
         ["Cores", "Size mm²", "Overall dia. mm", "Approx. weight kg/km"], 9, "aux-un"),
    ]:
        std = std_arm if armd else "IEC 60502-1"
        constr = f"Cu/{ins_name}/PVC/SWA/PVC" if armd else f"Cu/{ins_name}/PVC"
        ITEMS.append(_item(
            code=code, slug=slug, source=CTL, name=name, seo=seo, short=short, construction=constr, voltage="600/1000 V",
            cores=cores, range=rng, detail=f"600/1000V, {cores} core {constr}, {rng}, {std}",
            intro=(f"{'Auxiliary' if aux else 'Control'} cable with {ins_name} insulated stranded copper cores"
                   + (", PVC bedding, galvanised steel wire armour" if armd else "") + f" and a black PVC oversheath, rated "
                   f"600/1000 V and made by Ducab to {std}. {cores} cores, {rng}."),
            specs=[("Rated voltage", "600/1000 V"), ("Cores", cores), ("Sizes", rng)] + common
                  + ([("Bedding", "Extruded PVC"), ("Armour", "Galvanised steel wires, left hand lay; to be earthed, with a "
                                                              "separate ECC per circuit")] if armd else [])
                  + [("Oversheath", "Black PVC (type TM 1 or type 9 to BS 7655" + ("" if armd else "; ST2 to IEC 60502-1") + ")"),
                     ("Core identification", "White cores printed with black numbers" if aux else
                      "2 core red, black; 3 core red, yellow, blue; 4 core red, yellow, blue, black"),
                     ("Options", "Overall copper tape or laminate screen; solid conductors up to 2.5 mm²; MDPE sheath; "
                                 "LSF version to BS 6724")],
            standards=[std, "BS 6360 / IEC 60228 (conductors)", "IEC 60332-1, now IEC 60332-1-2 (flame propagation)"],
            notes=(["Fillers of polypropylene are applied where needed (catalogue)."]
                   + (["Unarmoured cables are not suitable for direct burial in the ground (catalogue)."] if not armd else [])
                   + old),
            applications=["Control, interlock, metering and indication circuits in substations, plant rooms and industrial "
                          "installations." if not aux else "Multicore control and auxiliary wiring between panels, "
                          "marshalling boxes and field equipment."],
            annex=["C1@ct", f"T:{page}", "R1@ct", "S1@ct"], gallery=((CTL, page), (CTL, 6)),
            table=(head, tbl), table_note=f"Catalogue Table {'1' if code.startswith('CTL') and armd else '2' if armd else '5' if code.startswith('CTL') else '6'} "
                                          f"({ins_name} columns). Values as printed; diameters and weights approximate.",
            compliance=[RATING_UAE, (EARTH if armd else "Run a separate circuit protective conductor (DEWA 2017 section 7)."),
                        (COLOURS_UAE if not aux else "Numbered cores: mark the functions on the drawings and at terminations.")]
                       + ([] if x else [DBC]),
            draw=draw))


def image_name(item):
    return f"{item['slug']}.webp"


def submittal_path(item):
    return f"{SUBMITTAL_DIR}/{item['slug']}-technical-submittal.pdf"


def seo_title(it):
    t = f"{it['seo']} | Buildora"
    assert len(t) <= 60, t
    return t


for _it in ITEMS:
    _it["table_title"] = "size and dimensions table"
    if _it["source"] in (SMOKE, DUFLEX, CTL):
        _it["rev"] = "01"                                   # 22 Dec 2026: table references, partner mark on photo, BS 7211 standard


def ducab_more_products():
    return [{
        "slug": it["slug"], "wa_name": it["name"], "category": "cables", "image": image_name(it), "name": it["name"],
        "detail": it["detail"], "brands": [BRAND], "description": it["intro"],
        "sizes": [f"{k}: {v}" for k, v in it["specs"]], "spec_table": True, "seo_title": seo_title(it),
    } for it in ITEMS]


def ducab_more_enrichment():
    return {it["slug"]: {
        "applications": it["applications"], "notes": it["notes"], "standards": it["standards"],
        "submittal": "/" + submittal_path(it), "submittal_docs": "the Ducab catalogue pages for this cable",
        "size_table": it["table"], "size_table_note": it["table_note"],
        "hub": ("/ducab-cables-uae.html", "All Ducab cables and technical submittals"),
    } for it in ITEMS}


assert len(ITEMS) == 30, len(ITEMS)
assert len({i["slug"] for i in ITEMS}) == len({i["code"] for i in ITEMS}) == 30
assert all(len(i["table"][1]) >= 2 and all(len(r) == len(i["table"][0]) for r in i["table"][1]) for i in ITEMS), \
    [(i["code"], len(i["table"][0]), {len(r) for r in i["table"][1]}) for i in ITEMS]
assert all(a in ANNEX or a.startswith("T:") for i in ITEMS for a in i["annex"])
