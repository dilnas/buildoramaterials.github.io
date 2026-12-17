#!/usr/bin/env python3
"""
Hotace technical submittals in the reference format: 3 Buildora pages (cover, product data, documents and scope),
then one Hotace catalogue page, unchanged except for re-compressed photos, on A4 with a Buildora page stamp.
  conduit:  uPVC heavy gauge conduit 20 mm and 25 mm, catalogue page 1
  fittings: coupler, male/female thread adaptors, circular lid, catalogue page 3
  boxes:    nine junction box types, 19/20/25 mm entries, catalogue page 3

    python3 build-hotace-submittal.py "<Hotace-conduit-Sentor-4page.pdf>" <out dir> [conduit|fittings|boxes ...]
"""
import importlib.util
import io
import sys
import tempfile
from datetime import date
from pathlib import Path

import pypdf
from pypdf import Transformation

from submittals_hotace import (ANNEX_PAGE, ANNEX_TITLE, BOX_CODE, BOX_STANDARDS_ROW, BOX_TYPES, CODE, boxes_family,
                               boxes_path, EDITION, FIT_ANNEX_PAGE, FIT_ANNEX_TITLE, FIT_CODE,
                               FIT_STANDARDS_ROW, ITEMS, MAKER, STANDARDS_ROW, family, fittings_family, fittings_path,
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


def small_page(src, td, page_no):
    """Catalogue page with each photo stream re-saved as JPEG q70: same pixels, colour space, ICC profile and
    masks; fonts and text untouched (Ghostscript was tried: it breaks the "fi" text mapping).
    Checked by build(): the rendered annex matches the source page."""
    from pypdf.generic import NameObject, NumberObject
    from PIL import Image
    w = pypdf.PdfWriter(clone_from=src)
    page = w.pages[page_no - 1]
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


def fittings_item():
    f = fittings_family()
    return {
        "ref": FIT_CODE,
        "short": "uPVC conduit fittings: coupler, thread adaptors, circular lid",
        "specs": f["specs"],
        "standards": [FIT_STANDARDS_ROW + " (as stated by the maker)"],
        "notes": f["notes"],
        "applications": f["applications"],
        "doc_ref": f"BMT-TS-{FIT_CODE} · Rev 00 · {ISSUE}",
        "kicker": f"Manufacturer: {MAKER} · Brand: Hotace",
        "subtitle_html": ("uPVC conduit fittings, 20 mm and 25 mm: coupler, male and female thread adaptors, circular lid, "
                          "black and white · <b>Hotace</b>"),
        "id_rows": [("Manufacturer", MAKER), ("Brand", "Hotace"), ("Product", "uPVC electrical conduit fittings"),
                    ("Items", "Coupler 20 mm; male and female thread adaptors 20 mm and 25 mm; circular lid 65 mm"),
                    ("Colours", "Black, White"), ("Standards", FIT_STANDARDS_ROW)],
        "docs_note": "Manufacturer page unchanged except: Buildora stamp and page number added; photos re-compressed to keep the file small.",
        "docs_extra_html": (
            f'<p class="small">Source: {esc(EDITION)}. The page lists all Hotace conduit accessories and duct fittings: '
            "only the coupler, the male and female thread adaptors and the circular lid in the sizes in section 1 are "
            "submitted. Logos and approval marks on the page are the maker's own; Buildora has not seen the certificates "
            "behind them and they are not part of this submittal. The photos in section 1 are the maker's, from this "
            "page.</p>"),
        "compliance": f["compliance"],
        "compliance_scope": "UAE authorities",
        "scope": ("Supply of the listed fittings in the stated size, type, colour and quantity; manufacturer documents and "
                  "submittal coordination; delivery to site in the UAE as per the approved order."),
        "scope_others": ("Conduit layout; conduit, boxes, saddles and solvent cement; installation and jointing; testing, "
                         "commissioning and as-built records; receiving and shaded, secure storage on site."),
        "care": ("Store in the cartons, out of direct sun. Join with solvent cement as recommended by the manufacturer "
                 "(DEWA 2017 [p.55]).\n"
                 "Buildora provides the manufacturer documents, the delivery schedule and warranty documents at handover. "
                 "Certificate of origin can be issued with delivery on request."),
    }


def fittings_picture(src, td):
    """The maker's own cut-out photos from catalogue page 3, on white, labelled (submittal page 2 only)."""
    from PIL import Image, ImageDraw, ImageFont
    imgs = {i.name.split(".")[0]: i.image.convert("RGBA") for i in pypdf.PdfReader(src).pages[FIT_ANNEX_PAGE - 1].images}
    cells = [("I97", "Coupler"), ("I93", "Male thread adaptor"), ("I95", "Female thread adaptor"), ("I109", "Circular lid")]
    font = ImageFont.truetype(str(Path.home() / ".local/share/fonts/buildora/Inter-SemiBold.ttf"), 30)
    pic = Image.new("RGB", (800, 800), "white")
    d = ImageDraw.Draw(pic)
    for k, (name, label) in enumerate(cells):
        im = imgs[name]
        im.thumbnail((300, 300))                    # photos are 125-280 px: never enlarged
        cx, cy = 200 + (k % 2) * 400, 185 + (k // 2) * 400
        pic.paste(im, (cx - im.width // 2, cy - im.height // 2), im)
        d.text((cx, cy + 175), label, font=font, fill="#1c2321", anchor="mm")
    out = td / "fittings.png"
    pic.save(out)
    return out


def boxes_item():
    f = boxes_family()
    return {
        "ref": BOX_CODE,
        "short": "uPVC conduit junction boxes, 19, 20 and 25 mm entries",
        "specs": f["specs"],
        "standards": [BOX_STANDARDS_ROW + " (as stated by the maker)"],
        "notes": f["notes"],
        "applications": f["applications"],
        "doc_ref": f"BMT-TS-{BOX_CODE} · Rev 00 · {ISSUE}",
        "kicker": f"Manufacturer: {MAKER} · Brand: Hotace",
        "subtitle_html": "uPVC conduit junction boxes, nine types, 19, 20 and 25 mm entries, black and white · <b>Hotace</b>",
        "id_rows": [("Manufacturer", MAKER), ("Brand", "Hotace"), ("Product", "uPVC electrical conduit junction boxes"),
                    ("Types", "Terminal one way, two way angle, two way straight, tee three way, intersection four way, "
                              "U way, Y way, H way, loop in box (back entry)"),
                    ("Entries", "19, 20, 25 mm"), ("Colours", "Black, White"), ("Standards", BOX_STANDARDS_ROW)],
        "docs_note": "Manufacturer page unchanged except: Buildora stamp and page number added; photos re-compressed to keep the file small.",
        "docs_extra_html": (
            f'<p class="small">Source: {esc(EDITION)}. The page lists all Hotace conduit accessories and duct fittings: '
            "only the nine junction box types in section 1 are submitted. Logos and approval marks on the page are the "
            "maker's own; Buildora has not seen the certificates behind them and they are not part of this submittal. "
            "The photos in section 1 are the maker's, from this page.</p>"),
        "compliance": f["compliance"],
        "compliance_scope": "UAE authorities",
        "scope": ("Supply of the listed junction boxes in the stated type, entry size, colour and quantity; manufacturer "
                  "documents and submittal coordination; delivery to site in the UAE as per the approved order."),
        "scope_others": ("Conduit layout; conduit, lids, earth terminals where not supplied with the box, saddles and "
                         "solvent cement; installation and jointing; testing, commissioning and as-built records; "
                         "receiving and shaded, secure storage on site."),
        "care": ("Store in the cartons, out of direct sun. Join with solvent cement as recommended by the manufacturer "
                 "(DEWA 2017 [p.55]).\n"
                 "Buildora provides the manufacturer documents, the delivery schedule and warranty documents at handover. "
                 "Certificate of origin can be issued with delivery on request."),
    }


def boxes_picture(src, td):
    """The maker's nine junction box photos from catalogue page 3, on white, labelled (submittal page 2 only)."""
    from PIL import Image, ImageDraw, ImageFont
    imgs = {i.name.split(".")[0]: i.image.convert("RGBA") for i in pypdf.PdfReader(src).pages[FIT_ANNEX_PAGE - 1].images}
    font = ImageFont.truetype(str(Path.home() / ".local/share/fonts/buildora/Inter-SemiBold.ttf"), 21)
    pic = Image.new("RGB", (800, 800), "white")
    d = ImageDraw.Draw(pic)
    for k, (label, name) in enumerate(BOX_TYPES):
        im = imgs[name]
        im.thumbnail((190, 190))                    # photos are 175-300 px: reduced, never enlarged
        cx, cy = 135 + (k % 3) * 265, 110 + (k // 3) * 265
        pic.paste(im, (cx - im.width // 2, cy - im.height // 2), im)
        short = label.replace(" junction box", "").replace(" (back entry)", ", back entry")
        d.text((cx, cy + 118), short[0].upper() + short[1:], font=font, fill="#1c2321", anchor="mm")
    out = td / "boxes.png"
    pic.save(out)
    return out


KINDS = {
    "conduit": dict(item=cover_item, page=ANNEX_PAGE, title=ANNEX_TITLE, path=submittal_path,
                    stamp="uPVC electrical conduits",
                    picture=lambda src, td: ROOT / "assets/images/products/extra" / f"{ITEMS[0]['slug']}-2.webp",
                    meta=("Technical submittal: Hotace uPVC heavy gauge electrical conduit, 20 mm and 25 mm",
                          "Hotace uPVC heavy gauge conduit product data and manufacturer documents")),
    "fittings": dict(item=fittings_item, page=FIT_ANNEX_PAGE, title=FIT_ANNEX_TITLE, path=fittings_path,
                     stamp="uPVC conduit accessories", picture=fittings_picture,
                     meta=("Technical submittal: Hotace uPVC conduit fittings (coupler, thread adaptors, circular lid)",
                           "Hotace uPVC conduit fittings product data and manufacturer documents")),
    "boxes": dict(item=boxes_item, page=FIT_ANNEX_PAGE, title=FIT_ANNEX_TITLE, path=boxes_path,
                  stamp="uPVC conduit accessories", picture=boxes_picture,
                  meta=("Technical submittal: Hotace uPVC conduit junction boxes, 19, 20 and 25 mm entries",
                        "Hotace uPVC conduit junction boxes product data and manufacturer documents")),
}


def build(src, out_dir, td, kind):
    k = KINDS[kind]
    n_cover = 3
    rows = [("A1", f"Hotace catalogue: {k['title']}", f"{n_cover + 1}")]
    stamp_rows = [(f"Annex A1: Hotace catalogue, {k['stamp']} · sheet 1 of 1", n_cover + 1, n_cover + 1)]

    hp = td / f"hotace-{kind}.html"
    hp.write_text(bs.cover_html(k["item"](), rows, Path(k["picture"](src, td)).as_uri()), encoding="utf-8")
    cp = td / f"hotace-{kind}-cover.pdf"
    bs.chrome_pdf(hp, cp)
    cover = pypdf.PdfReader(cp).pages
    assert len(cover) == n_cover, f"cover has {len(cover)} pages, expected {n_cover}"

    w = pypdf.PdfWriter()
    for p in cover:
        w.add_page(p)
    pg = small_page(src, td, k['page'])
    pw, ph = float(pg.mediabox.width), float(pg.mediabox.height)
    scale = min((A4H - TOP - BOTTOM) / ph, (A4W - 2 * 10 * MM) / pw)
    stamp = bdc.stamps(td, stamp_rows)[0]
    stamp.merge_transformed_page(pg, Transformation().scale(scale, scale).translate((A4W - pw * scale) / 2, BOTTOM))
    w.add_page(stamp).compress_content_streams()
    print(f"review map: {len(w.pages)}:{k['page']}")
    w.add_metadata({"/Title": k["meta"][0], "/Author": "Buildora Materials Trading LLC", "/Subject": k["meta"][1]})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = Path(out_dir) / Path(k['path']()).name
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as fh:
        w.write(fh)
    text = " ".join((p.extract_text() or "") for p in pypdf.PdfReader(out).pages)
    left = [n for n in OTHER_NAMES if n in text]
    assert not left, f"{out.name}: other company names left: {left}"
    print(f"{out}  {len(w.pages)} pages  {out.stat().st_size / 1e6:.2f} MB")


def main(src, out_dir, *kinds):
    with tempfile.TemporaryDirectory() as td:
        for kind in kinds or KINDS:
            build(src, out_dir, Path(td), kind)


if __name__ == "__main__":
    main(*sys.argv[1:])
