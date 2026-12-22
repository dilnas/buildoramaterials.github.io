#!/usr/bin/env python3
"""
Ducab technical submittal in the reference format (same as the Legrand submittals):
3 Buildora pages (cover, product data, documents and scope), then the family's Ducab catalogue
pages, unchanged, on A4 with a Buildora page stamp in the top and bottom margins.

    python3 build-ducab-submittal.py "<Ducab_XLPE_Catalogue.pdf>" <out dir> [code ...]

The old BICC mark is blanked and each catalogue page number is replaced by its page number in
the submittal. The company profile (pages 3-5, names partner utilities) and the gland selection
pages (40-42, list other companies' gland and cleat products) are left out.
"""
import importlib.util
import re
import sys
import tempfile
from pathlib import Path

import pypdf
from pypdf import Transformation

from submittals_ducab import ANNEX, ITEMS

ROOT = Path(__file__).parent
_s = importlib.util.spec_from_file_location("bds", ROOT / "build-ducab-submittals.py")
bds = importlib.util.module_from_spec(_s)
_s.loader.exec_module(bds)
bs, esc = bds.bs, bds.esc

LEAVE_OUT = {"G1", "GL"}
STAMP_TITLE = {  # short annex names for the page stamp (full titles are in the documents table)
    "G2": "Product range and construction", "G3": "Design, installation, protective conductors", "G4": "Voltage drop and rating factors",
    "G5": "Installation spacing, short circuit", "G6": "Armour short circuit, resistance", "D1": "1 core dimensions",
    "R1": "1 core current ratings", "D2": "2 core dimensions", "R2": "2 core current ratings", "D3": "3 core dimensions",
    "R3": "3 core current ratings", "D4": "4 core dimensions", "R4": "4 core current ratings", "D5": "4 core RN dimensions",
    "R5": "4 core RN current ratings", "V34": "3 and 4 core volt drops by load", "M33": "1.9/3.3 kV cables",
    "L1": "Lead sheathed, 0.6/1 kV", "L2": "Lead sheathed, 1.9/3.3 kV", "LR": "Lead sheath and armour resistance",
    "PL": "Partial load data",
}
TRIM = (21, 21, 595.276, 841.89)            # catalogue TrimBox: x, y, width, height (A4 inside the bleed)
A4W, A4H = 595.276, 841.89
MM = 72 / 25.4
CLIP = (21, 58, 595.276, 862.89 - 58)          # catalogue footer bar (with its page number) ends at y 57
TOP, BOTTOM = 24 * MM, 18 * MM              # stamp margins
SCALE = (A4H - TOP - BOTTOM) / TRIM[3]
OTHER_NAMES = ["BICC", "ADWEA", "BASEC", "RoSPA", "Telcleat", "Ranger", "Easypac", "Raychem", "Hawke", "CMP",  # DEWA, DoE, FEWA allowed: cited as authorities in the compliance box
               "LCIE", "Nexans", "Prysmian", *bs.PRIVATE_NAMES]


EDITION = "Ducab “XLPE Insulated Low Voltage Cables” catalogue (undated; PDF issued 14 June 2015)"
COMPLIANCE = [  # checked against the DEWA, DBC, DoE and FEWA texts
    "Ratings are at catalogue conditions (air 30 °C, ground 15 °C, 1.2 K.m/W); derate with the catalogue factors to: "
    "Dubai 48 °C air, 40 °C ground, 2.0 K.m/W (DEWA 2017 cl. 1.3); Abu Dhabi 50 °C air, 35 °C ground (DoE EWR 2020); "
    "Northern Emirates 48 °C air, 35 °C ground (FEWA 2020).",
    "Voltage drop: Dubai 4 % (DEWA cl. 4.2.3); Abu Dhabi 4 % in the installation (DoE EWR cl. 7.5.10); Northern "
    "Emirates 20 V to the end of a final circuit (FEWA).",
    "Earthing: earth the armour, and run a separate earth continuity conductor for each circuit (DEWA 2017 section 7; "
    "FEWA cl. 13.3).",
    "Core colours in the product data follow UAE fixed-wiring rules: red, yellow, blue phases, black neutral (DEWA "
    "App. 6, DBC Table G.7, DoE App. A8, FEWA App. 8).",
    "DBC G.4.7.1 [p.428] lists BS 5467 for fixed wiring; LSZH sheath on request where low smoke cable is required.",
    "Catalogue worked examples are illustrative; recalculate for the project.",
]
def compliance(it):
    """Site compliance lines for this family; cables without armour get no armour wording."""
    lines = COMPLIANCE + COMPLIANCE_BY_CORES.get(it["cores"], [])
    if "unarmoured" not in it["slug"]:
        return lines
    single = it["cores"] == "1"
    swap = {
        "Earthing:": "Earthing: this cable has no armour; run a separate earth continuity conductor for each circuit (DEWA 2017 "
                     "section 7; FEWA cl. 13.3).",
        "DBC G.4.7.1": ("DBC G.4.7.1 [p.428] lists BS 7889 for fixed wiring; LSZH sheath on request where low smoke cable is required."
                        if single else
                        "DBC G.4.7.1 [p.428] does not list IEC 60502-1 for fixed wiring: for Dubai, obtain DEWA or consultant "
                        "acceptance first, or use the armoured cable to BS 5467."),
        "Single core AC:": "Single core AC: lay in trefoil, with non-ferrous gland plates (DEWA 2017 section 7 [p.60]).",
    }
    return [next((new for key, new in swap.items() if line.startswith(key)), line) for line in lines]


OUTDATED = ("The catalogue cites the IEE Wiring Regulations 16th Edition and ERA reports; the current wiring "
            "regulations are BS 7671:2018+A4:2026.")
COMPLIANCE_BY_CORES = {
    "1": ["Single core AC: no steel armour (DEWA 2017 [p.38]); this cable is AWA. Lay in trefoil, non-ferrous gland "
          "plates, armour earthed (DEWA 2017 section 7 [p.60])."],
}
KEY = {  # every table reference found in the annexed catalogue text needs an entry (build fails otherwise)
    "Table 2": ("rating factors for ground temperature", [13]),
    "Tables 3 to 6": ("rating factors for cables in the ground: soil, depth and grouping", [13, 14, 15]),
    "Tables 2 to 6 and 8 to 12": ("all rating factors: in the ground, in ducts and in air", [13, 14, 15, 16, 17]),
    "Table 12": ("rating factors for air temperature", [17]),
    "Table 31": ("volt drops at reduced load, 3 and 4 core armoured cables", [32]),
    "Table 26": ("current rating table used in the catalogue's multicore worked example; for this cable use", "RATING"),
    "Tables between 18 to 34": ("current rating tables; for this cable use", "RATING"),
}
RATING_ANNEX = ("R", "M33", "L1", "L2")


def table_refs(src, pages):
    """Table references in the catalogue text of the included pages, digits re-joined ("1 2" -> "12")."""
    refs = {}
    for p in pages:
        t = re.sub(r"\s+", " ", src[p - 1].extract_text() or "")
        t = re.sub(r"(?<=\b\d) (?=\d\b)", "", t)
        for m in re.findall(r"Tables? (?:between )?\d+(?: (?:to|and|&) \d+)*", t):
            refs.setdefault(m, p)
    return refs


def relabel(codes):
    """Annex codes in order with no gaps per letter group: G2,G3 -> G1,G2; D4 -> D1; V34 -> V1."""
    out, seen = {}, {}
    for c in codes:
        pre = c.rstrip("0123456789")
        if pre == c:
            out[c] = c
            continue
        seen[pre] = seen.get(pre, 0) + 1
        out[c] = f"{pre}{seen[pre]}"
    return out


def stamps(td, rows):
    """One A4 stamp page per annex page: Buildora logo + annex line at the top; origin note + page number below."""
    logo = (ROOT / "assets/images/buildora-logo.svg").as_uri()
    css = ("@page{size:A4;margin:0}body{margin:0;font-family:Inter,'DejaVu Sans',Arial,sans-serif;font-feature-settings:'calt' 0,'case' 0}"
           ".pg{position:relative;width:210mm;height:297mm;page-break-after:always;overflow:hidden}"
           ".pg:last-child{page-break-after:auto}"
           ".logo{position:absolute;top:9mm;left:15mm;height:6.5mm}"
           ".an{position:absolute;top:10.5mm;right:15mm;font-size:8pt;font-weight:600;color:#1a5c50}"
           ".rule{position:absolute;top:18.5mm;left:15mm;right:15mm;border-top:1px solid #f47920}"
           ".ft{position:absolute;bottom:8mm;left:15mm;right:15mm;font-size:7.5pt;color:#5f6b66;display:flex;"
           "justify-content:space-between}.ft b{color:#1c2321;font-weight:600}")
    pages = "".join(
        f'<div class="pg"><img class="logo" src="{logo}"><div class="an">{esc(a)}</div><div class="rule"></div>'
        f'<div class="ft"><span>Buildora Materials Trading LLC · original manufacturer document, page stamp added</span>'
        f'<b>Page {n} of {total}</b></div></div>' for a, n, total in rows)
    hp, op = td / "stamps.html", td / "stamps.pdf"
    hp.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{pages}</body></html>",
                  encoding="utf-8")
    bs.chrome_pdf(hp, op)
    out = pypdf.PdfReader(op).pages
    assert len(out) == len(rows), f"stamp pages {len(out)} != {len(rows)}"
    return out


def build(src, it, out_dir, td):
    n_cover = 3
    annex = [a for a in it["annex"] if a not in LEAVE_OUT]
    rows, pages, stamp_rows, cur = [], [], [], n_cover + 1
    lab = relabel(annex)
    for a in annex:
        title, first, last = ANNEX[a]
        new = [p for p in range(first, last + 1) if p not in pages]
        if not new:
            continue
        cat = f"{new[0] - 2}" if len(new) == 1 else f"{new[0] - 2}-{new[-1] - 2}"  # printed page = PDF page - 2
        rows.append((lab[a], f"Ducab catalogue: {title} (catalogue p. {cat})",
                     f"{cur}" if len(new) == 1 else f"{cur} to {cur + len(new) - 1}"))
        for k, p in enumerate(new, 1):
            stamp_rows.append((f"Annex {lab[a]}: Ducab catalogue, {STAMP_TITLE[a]} · sheet {k} of {len(new)}", cur + k - 1, None))
        pages += new
        cur += len(new)
    total = n_cover + len(pages)
    stamp_rows = [(a, n, total) for a, n, _ in stamp_rows]

    main_img = ROOT / "assets/images/products" / bds.image_name(it)
    item = bds.cover_item(it)
    item.pop("extra_page_html")
    item["docs_note"] = ("Manufacturer pages unchanged except: Buildora stamps and page numbers added; crop marks and the "
                         "maker's footer bar trimmed; former partner marks removed. Tables that also list aluminium "
                         "conductors apply here to the copper columns only.")
    item["notes"] = it["notes"] + [OUTDATED]
    item["compliance"], item["compliance_scope"] = compliance(it), "UAE authorities"
    key_rows = []
    rating = [p for a in annex if a.startswith(RATING_ANNEX) for p in range(ANNEX[a][1], ANNEX[a][2] + 1)]
    for ref, at in sorted(table_refs(pypdf.PdfReader(src).pages, pages).items(), key=lambda x: x[1]):
        assert ref in KEY, f"{it['code']}: catalogue reference {ref!r} on PDF page {at} has no KEY entry"
        what, target = KEY[ref]
        target = rating if target == "RATING" else target
        mine = [n_cover + 1 + pages.index(p) for p in target if p in pages]
        where = (f"{mine[0]}" if len(mine) == 1 else f"{mine[0]} to {mine[-1]}") if mine else "not included (other cable types)"
        cited = n_cover + 1 + pages.index(at)
        key_rows.append(f"<tr><td>{esc(ref)} (p. {cited})</td><td>{esc(what)}</td><td>{where}</td></tr>")
    item["docs_extra_html"] = (
        f'<p class="small">Source: {esc(EDITION)}. Catalogue page numbers are shown in brackets. '
        "Catalogue tables are not numbered on the pages; references in the catalogue text (page where cited):</p>"
        '<table><tr><th style="width:18%">Catalogue reference</th><th>Content</th><th style="width:16%">Page in this submittal</th></tr>'
        + "".join(key_rows) + "</table>") if key_rows else f'<p class="small">Source: {esc(EDITION)}.</p>'
    hp = td / f"{it['code']}.html"
    hp.write_text(bs.cover_html(item, rows, main_img.as_uri()), encoding="utf-8")
    cp = td / f"{it['code']}-cover.pdf"
    bs.chrome_pdf(hp, cp)
    cover = pypdf.PdfReader(cp).pages
    assert len(cover) == n_cover, f"{it['code']}: cover has {len(cover)} pages, expected {n_cover}"

    w = pypdf.PdfWriter()
    for p in cover:
        w.add_page(p)
    src_pages = pypdf.PdfReader(src).pages
    st_pages = stamps(td, stamp_rows)
    x0 = (A4W - TRIM[2] * SCALE) / 2
    for (p, stamp) in zip(pages, st_pages):
        pg = src_pages[p - 1]
        bds.renumber(pg, len(w.pages) + 1)
        bds.remove_bicc(pg)
        c = pg["/Contents"].get_object()
        c.set_data(b"q %.3f %.3f %.3f %.3f re W n\n" % CLIP + c.get_data() + b"\nQ")  # clip bleed, crop marks and the orange footer bar
        stamp.merge_transformed_page(pg, Transformation().translate(-TRIM[0], -TRIM[1]).scale(SCALE, SCALE)
                                     .translate(x0, BOTTOM))
        w.add_page(stamp).compress_content_streams()
    w.add_metadata({"/Title": f"Technical submittal: Ducab {it['short']}", "/Author": "Buildora Materials Trading LLC",
                    "/Subject": f"Ducab {it['construction']} {it['voltage']} product data and manufacturer documents"})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = Path(out_dir) / f"ducab-{it['slug'].removeprefix('ducab-')}-technical-submittal.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as fh:
        w.write(fh)
    text = " ".join((pg.extract_text() or "") for pg in pypdf.PdfReader(out).pages)
    left = [n for n in OTHER_NAMES if n in text.replace("FlamBICC", "")]
    assert not left, f"{out.name}: other company names left: {left}"
    print(f"{out}  {total} pages  {out.stat().st_size / 1e6:.1f} MB")


def main(src, out_dir, *codes):
    with tempfile.TemporaryDirectory() as td:
        for it in ITEMS:
            if not codes or it["code"] in codes:
                build(src, it, out_dir, Path(td))


if __name__ == "__main__":
    main(*sys.argv[1:])
