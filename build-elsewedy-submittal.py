#!/usr/bin/env python3
"""
Elsewedy technical submittals in the reference format (same as the Ducab and Legrand submittals):
3 Buildora pages (cover, product data with the size table, documents and scope), then the family's
Elsewedy catalogue pages, unchanged, scaled onto A4 with a Buildora page stamp in the top and bottom margins.

    python3 build-elsewedy-submittal.py <catalogue.pdf> <solar brochure.pdf> <out dir> [code ...]

With out dir = assets/submittals it also writes the two gallery images of each product.

Catalogue pages keep Elsewedy's own printed page number; the stamp gives the submittal page number and
the documents table lists both. The company pages, partner page and certificate thumbnails are left out.
"""
import importlib.util
import re
import sys
import tempfile
from pathlib import Path

import pypdf
from pypdf import Transformation

import submittals_elsewedy as se

ROOT = Path(__file__).parent


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bds = _load("bds", "build-ducab-submittal.py")      # stamps(), relabel(), A4 and margin constants
bs, esc = bds.bs, bds.esc
A4W, A4H, TOP, BOTTOM = bds.A4W, bds.A4H, bds.TOP, bds.BOTTOM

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


def cover_item(it):
    src = "brochure" if it["source"] == se.SOLAR else "catalogue"
    return {
        "ref": it["code"], "range": "Elsewedy power cables", "short": it["short"], "specs": it["specs"],
        "standards": it["standards"], "notes": it["notes"], "applications": it["applications"],
        "doc_ref": f"BMT-TS-EL-{it['code']} · Rev 00 · {bs.ISSUE}",
        "kicker": f"Manufacturer: Elsewedy Electric · {'PV solar cables' if src == 'brochure' else 'power cables'}",
        "subtitle_html": f"{esc(it['short'])} · <b>{esc(it['construction'])}</b>",
        "id_rows": [("Manufacturer", "Elsewedy Electric"), ("Product", it["short"]), ("Construction", it["construction"]),
                    ("Rated voltage", it["voltage"]), ("Cores", it["cores"]), ("Sizes", it["range"]),
                    ("Standards", ", ".join(s.replace(" (as printed in the catalogue)", "") for s in it["standards"][:3]))],
        "extra_page_html": size_table_html(it),
        "docs_note": f"Manufacturer pages unchanged except: Buildora stamps and page numbers added in the margins. "
                     f"Where a {src} page lists other cable types or aluminium conductors, only the rows for this cable apply.",
        "scope": "Supply of the listed cable in the stated size, number of cores and length, on drums; manufacturer "
                 "documents and submittal coordination; delivery to site in the UAE as per the approved order.",
        "scope_others": "Cable sizing, voltage drop and protection design; glands, lugs, terminations, containment and "
                        "trenching; laying and pulling; insulation resistance testing, commissioning and as-built records; "
                        "receiving and secure storage of drums on site.",
        "care": "Take care not to damage the sheath during installation and follow the drum handling and laying guide "
                "in the annex. Buildora provides the manufacturer documents, available test certificates, the delivery "
                "schedule and warranty documents at handover. Certificate of origin and drum test reports can be issued "
                "with delivery on request.",
        "compliance": (COMPLIANCE_SOLAR if src == "brochure" else COMPLIANCE + (COMPLIANCE_1C if it["cores"] == "1"
                                                                                and it["voltage"] != "450/750 V" else [])),
        "compliance_scope": "UAE authorities",
    }


def size_table_html(it):
    head, rows = it["table"]
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    fs = "8px" if len(rows) <= 22 else "6.6px" if len(rows) <= 40 else "5.4px"
    note = ("Values from the Elsewedy catalogue as printed; diameters and weights are approximate. Current ratings for "
            "one circuit at air 30 °C, ground 20 °C, soil 1.0 K.m/W, depth 0.5 m; apply the rating factors in the annex "
            "for other conditions. RM = round, SM = sector, RE = round solid conductor.") if it["source"] == se.CATALOGUE \
        else "Values from the Elsewedy H1Z2Z2-K brochure as printed; current ratings at 60 °C ambient."
    return (f'<h2 style="margin-top:0">Size table: {esc(it["short"])}</h2>'
            f'<table class="sz" style="font-size:{fs}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
            f'<p class="small">{esc(note)}</p>'
            '<style>.sz th,.sz td{width:auto;padding:1.5px 3px;text-align:center;border:1px solid #e3e6e5}'
            '.sz th{background:#f4f6f5;font-size:inherit}</style>')


def annex_list(it):
    """[(code, source key, title, [pages])], family table pages as code T."""
    out = []
    for a in it["annex"]:
        if a.startswith("T:"):
            p = int(a[2:])
            if out and out[-1][0] == "T":                   # consecutive family pages form one annex
                out[-1][3].append(p)
                continue
            out.append(("T", se.CATALOGUE, f"{it['short'][0].upper() + it['short'][1:]}: size, resistance, current "
                                           "rating, diameter and weight table", [p]))
        else:
            src, title, a0, a1 = se.ANNEX[a]
            out.append((a, src, title, list(range(a0, a1 + 1))))
    return out


def cover_pdf(it, rows, total, td, key_html=""):
    """Render the Buildora pages; with total, each footer starts with 'Page i of total'."""
    item = cover_item(it)
    item["docs_extra_html"] = f'<p class="small">Source: {esc(se.EDITION[it["source"]])}. Manufacturer page numbers are shown in brackets.</p>' + key_html
    html = bs.cover_html(item, rows, (ROOT / "assets/images/products" / se.image_name(it)).as_uri())
    if total:
        parts = html.split('<div class="ft">')
        html = parts[0] + "".join(f'<div class="ft">Page {i} of {total} · {x}' for i, x in enumerate(parts[1:], 1))
    hp, cp = td / f"{it['code']}.html", td / f"{it['code']}-cover.pdf"
    hp.write_text(html, encoding="utf-8")
    bs.chrome_pdf(hp, cp)
    return pypdf.PdfReader(cp).pages


def table_key(readers, pages, n_cover):
    """Rows for the page-3 key: every 'Table N' / 'Tables N-M' in the annexed text and the submittal page that
    carries that table. The drum handling guide (catalogue p. 158 on) numbers its own Tables 1 to 3."""
    texts = [(readers[src].pages[p - 1].extract_text() or "", src, p) for src, p in pages]
    heads = {}
    for k, (t, src, p) in enumerate(texts):
        for num in re.findall(r"(?m)^\s*Table (\d+)\s*$", t):
            heads.setdefault((p >= 158, int(num)), n_cover + 1 + k)
    refs = {}                                               # (part, submittal page of the table) -> references
    for k, (t, src, p) in enumerate(texts):
        t = re.sub(r"(?<=\b\d) (?=\d\b)", "", re.sub(r"\s+", " ", t))
        part = "Drum handling guide" if p >= 158 else "Catalogue"
        for ref, a, b in re.findall(r"(Tables? (\d+)(?:\s*[-–]\s*(\d+))?)", t):
            nums = range(int(a), int(b or a) + 1)
            where = sorted({heads[(p >= 158, n)] for n in nums if (p >= 158, n) in heads})
            miss = [str(n) for n in nums if (p >= 158, n) not in heads]
            label = ref if not b else f"{ref} (cited p. {n_cover + 1 + k})"
            if miss:
                label += f" (Tables {' and '.join(miss)}: aluminium or other cable types, not included)"
            key = (part, ", ".join(map(str, where)) or "-")
            if label not in refs.setdefault(key, []):
                refs[key].append(label)
    if not refs:
        return ""
    lines = "; ".join(f"{part} {', '.join(labels)}: p. {pg}" for (part, pg), labels in refs.items())
    return f'<p class="small">Tables in the manufacturer pages and the page in this submittal that carries them: {esc(lines)}.</p>'


def build(srcs, it, out_dir, td, n_cover=None):
    if n_cover is None:                                     # first pass: how many Buildora pages the size table needs
        return build(srcs, it, out_dir, td, build(srcs, it, out_dir, td, -4))
    probe, n_cover = n_cover < 0, abs(n_cover)
    annex = annex_list(it)
    lab = bds.relabel([a for a, *_ in annex if a != "T"] + ["T"])
    lab["T"] = "T1"
    rows, stamp_rows, pages, cur = [], [], [], n_cover + 1
    for a, src, title, pgs in annex:
        doc = "brochure" if src == se.SOLAR else "catalogue"
        cat = f"{pgs[0]}" if len(pgs) == 1 else f"{pgs[0]}-{pgs[-1]}"
        rows.append((lab[a], f"Elsewedy {doc}: {title} ({doc} p. {cat})",
                     f"{cur}" if len(pgs) == 1 else f"{cur} to {cur + len(pgs) - 1}"))
        short = "Size table" if a == "T" else se.STAMP_TITLE[a]
        for k, p in enumerate(pgs, 1):
            stamp_rows.append((f"Annex {lab[a]}: Elsewedy {doc}, {short} · sheet {k} of {len(pgs)}", cur + k - 1))
            pages.append((src, p))
        cur += len(pgs)
    total = n_cover + len(pages)
    stamp_rows = [(a, n, total) for a, n in stamp_rows]

    readers = {k: pypdf.PdfReader(v) for k, v in srcs.items()}
    cover = cover_pdf(it, rows, total, td, table_key(readers, pages, n_cover))
    if probe:
        return len(cover)
    assert len(cover) == n_cover, f"{it['code']}: cover has {len(cover)} pages, expected {n_cover}"

    w = pypdf.PdfWriter()
    for p in cover:
        w.add_page(p)
    for (src, p), stamp in zip(pages, bds.stamps(td, stamp_rows)):
        pg = readers[src].pages[p - 1]
        box = pg.mediabox
        pw, ph = float(box.width), float(box.height)
        scale = min((A4H - TOP - BOTTOM) / ph, (A4W - 2 * 28) / pw)
        x0 = (A4W - pw * scale) / 2
        stamp.merge_transformed_page(pg, Transformation().translate(-float(box.left), -float(box.bottom))
                                     .scale(scale, scale).translate(x0, BOTTOM + (A4H - TOP - BOTTOM - ph * scale) / 2))
        w.add_page(stamp).compress_content_streams()
    w.add_metadata({"/Title": f"Technical submittal: Elsewedy {it['short']}", "/Author": "Buildora Materials Trading LLC",
                    "/Subject": f"Elsewedy {it['construction']} {it['voltage']} product data and manufacturer documents"})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = Path(out_dir) / Path(se.submittal_path(it)).name
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as fh:
        w.write(fh)
    print(f"{out}  {total} pages  {out.stat().st_size / 1e6:.1f} MB")
    return n_cover


def main(catalogue, solar, out_dir, *codes):
    assert len(pypdf.PdfReader(catalogue).pages) == 170, "expected the 170-page Elsewedy Power Cables catalogue"
    srcs = {se.CATALOGUE: catalogue, se.SOLAR: solar}
    site = Path(out_dir).resolve() == (ROOT / se.SUBMITTAL_DIR).resolve()
    with tempfile.TemporaryDirectory() as td:
        for it in se.ITEMS:
            if not codes or it["code"] in codes:
                build(srcs, it, out_dir, Path(td))
                if site:                                    # gallery: the family's own manufacturer pages
                    for n, gp in zip((2, 3), it["gallery"]):
                        bds.bds.save_webp(bds.bds.render(srcs[it["source"]], gp, 110),
                                          bs.EXTRA_DIR / f"{it['slug']}-{n}.webp", 1000)


if __name__ == "__main__":
    main(*sys.argv[1:])
