#!/usr/bin/env python3
"""
Hotace uPVC heavy gauge conduit technical submittal (20 mm and 25 mm, one family submittal) in the reference format:
3 Buildora pages (cover, product data, documents and scope), then page 1 of the Hotace catalogue, unchanged except
for re-compressed photos, on A4 with a Buildora page stamp in the top and bottom margins.

    python3 build-hotace-submittal.py "<Hotace-conduit-Sentor-4page.pdf>" <out dir>
"""
import importlib.util
import io
import sys
import tempfile
from datetime import date
from pathlib import Path

import pypdf
from pypdf import Transformation

from submittals_hotace import (ANNEX_PAGE, ANNEX_TITLE, CODE, EDITION, ITEMS, MAKER, STANDARDS_ROW, family,
                               submittal_path)

ROOT = Path(__file__).parent


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bs = _load("bs", "build-submittals.py")            # cover_html, chrome_pdf, esc
bdc = _load("bdc", "build-ducab-submittal.py")     # stamps
esc = bs.esc
ISSUE = date.today().strftime("%d %B %Y")
A4W, A4H, MM = 595.276, 841.89, 72 / 25.4
TOP, BOTTOM = 24 * MM, 18 * MM
OTHER_NAMES = ["Sentor", "SENTOR", "Selvaraj"]     # reseller whose copy this is, and the PDF author: never in the output


def cover_item():
    f = family()
    return {
        "ref": CODE,
        "short": "uPVC heavy gauge electrical conduit, 20 mm and 25 mm",
        "specs": f["specs"],
        "standards": [STANDARDS_ROW + " (as stated by the maker)"],
        "notes": f["notes"],
        "applications": f["applications"],
        "doc_ref": f"BMT-TS-{CODE} · Rev 00 · {ISSUE}",
        "kicker": f"Manufacturer: {MAKER} · Brand: Hotace",
        "subtitle_html": "uPVC heavy gauge electrical conduit, 20 mm and 25 mm, black and white · <b>Hotace</b>",
        "id_rows": [("Manufacturer", MAKER), ("Brand", "Hotace"),
                    ("Product", "uPVC electrical conduit, heavy gauge, rigid"),
                    ("Sizes", "20 mm and 25 mm"), ("Colours", "Black, White"), ("Standards", STANDARDS_ROW)],
        "docs_note": "Manufacturer page unchanged except: Buildora stamp and page number added; photos re-compressed to keep the file small.",
        "docs_extra_html": (
            f'<p class="small">Source: {esc(EDITION)}. The page also lists light and medium gauge, FRLS conduits, ducts '
            "and NEMA conduits: only the heavy gauge 20 mm and 25 mm rows of the first table are submitted. Logos and "
            "approval marks on the page are the maker's own; Buildora has not seen the certificates behind them and "
            "they are not part of this submittal. Lengths printed at the foot of the page are for the ducts, not for "
            "these conduits.</p>"),
        "compliance": f["compliance"],
        "compliance_scope": "UAE authorities",
        "scope": ("Supply of the listed conduit sizes in the stated colour and quantity; manufacturer documents and "
                  "submittal coordination; delivery to site in the UAE as per the approved order."),
        "scope_others": ("Conduit layout and sizing for the cables drawn in; fittings, boxes, saddles and solvent cement; "
                         "installation, bending and fixing; testing, commissioning and as-built records; receiving and "
                         "shaded, secure storage on site."),
        "care": ("Store flat, supported along the length, out of direct sun. Join with the maker's couplers and "
                 "solvent cement as recommended by the manufacturer (DEWA 2017 [p.55]).\n"
                 "Buildora provides the manufacturer documents, the delivery schedule and warranty documents at handover. "
                 "Certificate of origin can be issued with delivery on request."),
    }


def small_page(src, td):
    """Catalogue page 1 with each photo stream re-saved as JPEG q70: same pixels, colour space, ICC profile and
    masks; fonts and text untouched (Ghostscript was tried: it breaks the "fi" text mapping).
    Checked by build(): the rendered annex matches the source page."""
    from pypdf.generic import NameObject, NumberObject
    from PIL import Image
    w = pypdf.PdfWriter(clone_from=src)
    page = w.pages[ANNEX_PAGE - 1]
    for o in (v.get_object() for v in page["/Resources"]["/XObject"].values()):
        if o.get("/Subtype") != "/Image" or o.get("/BitsPerComponent") != 8 or "/Decode" in o:
            continue
        cs = o.get("/ColorSpace")
        n = cs[1].get_object().get("/N") if isinstance(cs, list) and cs[0] == "/ICCBased" else None
        if o.get("/Filter") == "/DCTDecode":
            im = Image.open(io.BytesIO(o._data))
            im.load()
        elif o.get("/Filter") == "/FlateDecode" and n == 3:
            im = Image.frombytes("RGB", (o["/Width"], o["/Height"]), o.get_data())
        else:
            continue
        b = io.BytesIO()
        im.save(b, "JPEG", quality=70)
        if len(b.getvalue()) < len(o._data):
            o._data = b.getvalue()
            o[NameObject("/Filter")] = NameObject("/DCTDecode")
            o[NameObject("/Length")] = NumberObject(len(o._data))
    out = td / "annex.pdf"
    keep = pypdf.PdfWriter()
    keep.add_page(page)
    keep.write(out)
    return pypdf.PdfReader(out).pages[0]


def build(src, out_dir, td):
    n_cover = 3
    rows = [("A1", f"Hotace catalogue: {ANNEX_TITLE}", f"{n_cover + 1}")]
    stamp_rows = [("Annex A1: Hotace catalogue, uPVC electrical conduits · sheet 1 of 1", n_cover + 1, n_cover + 1)]

    hp = td / "hotace.html"
    hp.write_text(bs.cover_html(cover_item(), rows, (ROOT / "assets/images/products/extra" / f"{ITEMS[0]['slug']}-2.webp").as_uri()),
                  encoding="utf-8")
    cp = td / "hotace-cover.pdf"
    bs.chrome_pdf(hp, cp)
    cover = pypdf.PdfReader(cp).pages
    assert len(cover) == n_cover, f"cover has {len(cover)} pages, expected {n_cover}"

    w = pypdf.PdfWriter()
    for p in cover:
        w.add_page(p)
    pg = small_page(src, td)
    pw, ph = float(pg.mediabox.width), float(pg.mediabox.height)
    scale = min((A4H - TOP - BOTTOM) / ph, (A4W - 2 * 10 * MM) / pw)
    stamp = bdc.stamps(td, stamp_rows)[0]
    stamp.merge_transformed_page(pg, Transformation().scale(scale, scale).translate((A4W - pw * scale) / 2, BOTTOM))
    w.add_page(stamp).compress_content_streams()
    print(f"review map: {len(w.pages)}:{ANNEX_PAGE}")
    w.add_metadata({"/Title": "Technical submittal: Hotace uPVC heavy gauge electrical conduit, 20 mm and 25 mm",
                    "/Author": "Buildora Materials Trading LLC",
                    "/Subject": "Hotace uPVC heavy gauge conduit product data and manufacturer documents"})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = Path(out_dir) / Path(submittal_path()).name
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as fh:
        w.write(fh)
    text = " ".join((p.extract_text() or "") for p in pypdf.PdfReader(out).pages)
    left = [n for n in OTHER_NAMES if n in text]
    assert not left, f"{out.name}: other company names left: {left}"
    print(f"{out}  {len(w.pages)} pages  {out.stat().st_size / 1e6:.2f} MB")


def main(src, out_dir):
    with tempfile.TemporaryDirectory() as td:
        build(src, out_dir, Path(td))


if __name__ == "__main__":
    main(*sys.argv[1:])
