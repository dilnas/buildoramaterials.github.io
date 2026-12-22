#!/usr/bin/env python3
"""
Build one public technical submittal PDF per Ducab cable family, plus the
product image and two gallery images, from the Ducab XLPE LV catalogue.

    python3 build-ducab-submittals.py "<Ducab_XLPE_Catalogue.pdf>"

Each PDF: a Buildora cover, product data, the copper size table, documents and
scope, followed by that family's Ducab catalogue pages, unchanged.

Needs: pypdf, Pillow, mutool (mupdf-tools) and google-chrome.
"""
import importlib.util
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pypdf
from PIL import Image, ImageChops

from submittals_ducab import ANNEX, BRAND, ITEMS, image_name, submittal_path

ROOT = Path(__file__).parent
_spec = importlib.util.spec_from_file_location("bs", ROOT / "build-submittals.py")
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)
esc, ISSUE = bs.esc, bs.ISSUE
IMG_DIR, EXTRA_DIR = bs.IMG_DIR, bs.EXTRA_DIR
CATALOGUE = "Ducab catalogue “XLPE Insulated Low Voltage Cables”"


def render(src, page_no, dpi):
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "p.png"
        subprocess.run(["mutool", "draw", "-r", str(dpi), "-o", str(png), str(src), str(page_no)],
                       check=True, capture_output=True)
        return Image.open(png).convert("RGB")


def drawing(src, page_no):
    """The cable drawing near the top of a dimensions page, trimmed to its content."""
    im = render(src, page_no, 220)
    w, h = im.size
    band = im.crop((int(w * 0.08), int(h * 0.20), int(w * 0.95), int(h * 0.38)))
    mask = ImageChops.difference(band, Image.new("RGB", band.size, "white")).convert("L").point(lambda v: 255 if v > 24 else 0)
    # Keep the first block of content rows (the drawing); the caption below it starts after a white gap.
    rows = [mask.crop((0, y, mask.width, y + 1)).getbbox() is not None for y in range(mask.height)]
    top = rows.index(True)
    bottom = top
    while bottom < len(rows) and any(rows[bottom:bottom + 20]):
        bottom += 1
    box = mask.crop((0, top, mask.width, bottom)).getbbox()
    assert box, f"no drawing found on page {page_no}"
    box = (box[0], top, box[2], bottom)
    pad = 24
    band = band.crop((max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, band.width), min(box[3] + pad, band.height)))
    side = max(band.size)  # square, so the product gallery box does not crop the drawing
    canvas = Image.new("RGB", (side, side), "white")
    canvas.paste(band, ((canvas.width - band.width) // 2, (canvas.height - band.height) // 2))
    return canvas


PAGE_NO = re.compile(rb"(/TT6 1 Tf\s+12 0 0 12 )([\d.]+)( 36\.6143 Tm.{0,60}?)\((\d+)\)Tj", re.S)


def renumber(page, new_no):
    """Replace the catalogue's printed page number (footer circle) with the submittal page number."""
    stream = page["/Contents"].get_object()
    data = stream.get_data()
    m = PAGE_NO.search(data)
    assert m and len(PAGE_NO.findall(data)) == 1, "catalogue page number not found once"
    old, new = m.group(4), str(new_no).encode()
    x = float(m.group(2)) + (len(old) - len(new)) * 6.672 / 2  # Helvetica digit = 0.556 em at 12 pt; keep it centred
    stream.set_data(data[:m.start()] + m.group(1) + f"{x:.4f}".encode() + m.group(3) + b"(" + new + b")Tj" + data[m.end():])


BICC = re.compile(rb"(0 0 19 )([\d.]+)( [\d.]+ Tm\s+0 0 0 0 k\s+\S+ Tc\s+)\[\(BI\)-6\.1\(CC\)\]TJ")


def remove_bicc(page):
    """Blank the old 'BICC' mark in the catalogue footer bar; return 'left' or 'right' (its side)."""
    stream = page["/Contents"].get_object()
    data = stream.get_data()
    found = BICC.findall(data)
    assert len(found) == 1, "BICC mark not found once"
    stream.set_data(BICC.sub(rb"\1\2\3[()]TJ", data))
    return "left" if float(found[0][1]) < 300 else "right"


def footer_overlay(td, doc_ref):
    """Two-page PDF (left, right) the size of a catalogue page: Buildora logo and submittal ref in the footer bar."""
    logo = (ROOT / "assets/images/buildora-logo-white.svg").as_uri()
    css = ("@page{size:637.276pt 883.89pt;margin:0}body{margin:0}"
           ".pg{position:relative;width:637.276pt;height:883.89pt;page-break-after:always;overflow:hidden}"
           ".pg:last-child{page-break-after:auto}"
           "img{position:absolute;bottom:24pt;height:17pt}"
           ".ref{position:absolute;bottom:27pt;left:0;right:0;text-align:center;color:#fff;"
           "font:600 7.5pt Inter,'DejaVu Sans',Arial,sans-serif;letter-spacing:.02em}")
    ref = f'<div class="ref">Technical submittal {esc(doc_ref.split(" · ")[0])}</div>'
    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>"
            f'<div class="pg"><img src="{logo}" style="left:79pt">{ref}</div>'
            f'<div class="pg"><img src="{logo}" style="right:67pt">{ref}</div></body></html>')
    hp, op = td / "overlay.html", td / "overlay.pdf"
    hp.write_text(html, encoding="utf-8")
    bs.chrome_pdf(hp, op)
    pages = pypdf.PdfReader(op).pages
    assert len(pages) == 2, f"overlay has {len(pages)} pages"
    return {"left": pages[0], "right": pages[1]}


def save_webp(im, dest, max_side):
    im = im.copy()
    im.thumbnail((max_side, max_side))
    im.save(dest, "WEBP", quality=86)


def size_table_html(it):
    head, rows = it["table"]
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    fs = "8.5px" if len(rows) <= 20 else "7.2px"
    return (f'<h2 style="margin-top:0">Size table: copper conductors, {esc(it["voltage"])}</h2>'
            f'<table class="sz" style="font-size:{fs}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
            '<p class="small">Values from the Ducab catalogue. Diameters and weights are approximate. Current ratings are for '
            'one circuit, conductor at 90 °C, air 30 °C, ground 15 °C, depth 0.5 m, soil 1.2 K.m/W. Apply the rating factors '
            'in the annex for other conditions. "(circular)" marks circular conductors; others are sector shaped where the '
            'catalogue says so.</p>'
            '<style>.sz th,.sz td{width:auto;padding:2px 4px;text-align:center;border:1px solid #e3e6e5}'
            '.sz th{background:#f4f6f5;font-size:inherit}</style>')


def cover_item(it):
    """The item in the shape bs.cover_html expects."""
    return {
        "ref": it["code"],
        "range": "XLPE insulated low voltage cables",
        "short": it["short"],
        "specs": it["specs"],
        "standards": it["standards"],
        "notes": it["notes"],
        "applications": it["applications"],
        "doc_ref": f"BMT-TS-DC-{it['code']} · Rev {it.get('rev', '00')} · {ISSUE}",
        "kicker": f"Manufacturer: {BRAND} (Dubai Cable Company) · XLPE insulated low voltage cables",
        "subtitle_html": f"{esc(it['short'])} · <b>{esc(it['construction'])}</b>",
        "id_rows": [("Manufacturer", f"{BRAND} (Dubai Cable Company), UAE"), ("Product", it["short"]),
                    ("Construction", it["construction"]), ("Rated voltage", it["voltage"]), ("Cores", it["cores"]),
                    ("Sizes", it["range"] + " (copper)"), ("Standards", it.get("cover_standards") or ", ".join(s.split(" (")[0] for s in it["standards"][:2]))],
        "extra_page_html": size_table_html(it),
        "docs_note": f"Pages from the {CATALOGUE} follow unchanged. Tables that also list aluminium conductors apply here "
                     "to the copper columns only.",
        "scope": "Supply of the listed cable in the stated size, number of cores and length, on drums; manufacturer "
                 "documents and submittal coordination; delivery to site in the UAE as per the approved order.",
        "scope_others": "Cable sizing, voltage drop and protection design; glands, lugs, terminations, containment and "
                        "trenching; laying and pulling; insulation resistance testing, commissioning and as-built records; "
                        "receiving and secure storage of drums on site.",
        "care": "Take care not to damage the oversheath during installation, and do not bend the cable below the minimum "
                "radius in the product data (manufacturer guidance). Compression connectors are recommended; soldered "
                "connectors limit the short-circuit temperature to 160 °C (Ducab catalogue). Buildora provides the "
                "manufacturer documents, available test certificates, the delivery schedule and warranty documents at "
                "handover. Certificate of origin and drum test reports can be issued with delivery on request.",
    }


def main(src):
    reader = pypdf.PdfReader(src)
    assert len(reader.pages) == 44, "unexpected catalogue: expected the 44-page Ducab XLPE LV catalogue"
    (ROOT / "assets/submittals").mkdir(parents=True, exist_ok=True)
    EXTRA_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for it in ITEMS:
            kind, pg = it["image"]
            main_img = IMG_DIR / image_name(it)
            if kind != "draw":  # "draw": Buildora drawing from tools/draw_cable.py, kept in the repo
                save_webp(drawing(src, pg) if kind == "crop" else render(src, pg, 110), main_img, 800)
            for n, gp in zip((2, 3), it["gallery"]):
                save_webp(render(src, gp, 110), EXTRA_DIR / f"{it['slug']}-{n}.webp", 1000)

            n_cover = 4
            rows, pages, cur = [], [], n_cover + 1
            for a in it["annex"]:
                title, first, last = ANNEX[a]
                new = [p for p in range(first, last + 1) if p not in pages]  # L1 and L2 share page 36
                if not new:
                    continue
                rows.append((a, title, f"{cur}" if len(new) == 1 else f"{cur} to {cur + len(new) - 1}"))
                pages += new
                cur += len(new)
            hp = td / f"{it['code']}.html"
            total = n_cover + len(pages)
            parts = bs.cover_html(cover_item(it), rows, main_img.as_uri()).split('<div class="ft">')
            html = parts[0] + "".join(f'<div class="ft">Page {i} of {total} · {x}' for i, x in enumerate(parts[1:], 1))
            hp.write_text(html, encoding="utf-8")
            cp = td / f"{it['code']}-cover.pdf"
            bs.chrome_pdf(hp, cp)
            cover = pypdf.PdfReader(cp)
            assert len(cover.pages) == n_cover, f"{it['code']}: cover has {len(cover.pages)} pages, expected {n_cover}"

            w = pypdf.PdfWriter()
            for p in cover.pages:
                w.add_page(p)
            src_pages = pypdf.PdfReader(src).pages  # fresh copy: page numbers differ per submittal
            overlay = footer_overlay(td, cover_item(it)["doc_ref"])
            for n, p in enumerate(pages, n_cover + 1):
                pg = src_pages[p - 1]
                renumber(pg, n)
                pg.merge_page(overlay[remove_bicc(pg)])
                w.add_page(pg).compress_content_streams()
            w.add_metadata({"/Title": f"Technical submittal: {BRAND} {it['short']}",
                            "/Author": "Buildora Materials Trading LLC",
                            "/Subject": f"{BRAND} {it['construction']} {it['voltage']} product data and catalogue pages"})
            w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
            out = ROOT / submittal_path(it)
            with open(out, "wb") as fh:
                w.write(fh)
            print(f"{out.relative_to(ROOT)}  {len(w.pages)} pages  {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1])
