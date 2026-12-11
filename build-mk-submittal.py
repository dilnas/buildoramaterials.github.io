#!/usr/bin/env python3
"""
MK Essentials technical submittal in the reference format (same as the Legrand and Ducab submittals):
3 Buildora pages (cover, product data, documents and scope), then the item's pages from the MK
Essentials brochure, unchanged, on A4 with a Buildora page stamp in the top and bottom margins.

    python3 build-mk-submittal.py "<MK-Essentials-brochure.pdf>" <out dir> [REF ...]

The brochure is laid out as two-page spreads: each annex page is one half of a spread, and the
brochure's own page number (bottom 36 pt) is trimmed so the page carries one page number.
"""
import importlib.util
import sys
import tempfile
from datetime import date
from pathlib import Path

import pypdf
from pypdf import Transformation

from submittals_mk import ANNEX, EDITION, ITEMS, STAMP_TITLE, submittal_path, image_name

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
HALF_W, H = 595.275, 841.89                        # one brochure page inside a spread
CUT = 36                                           # brochure page number sits at y 24; content starts above y 40
A4W, A4H, MM = 595.276, 841.89, 72 / 25.4
TOP, BOTTOM = 24 * MM, 18 * MM
SCALE = (A4H - TOP - BOTTOM) / (H - CUT)
OTHER_NAMES = ["Emaar", "EMAAR", "SASO"]          # back-page office address and KSA approvals: never on these pages


def _mul(m, n):
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return [a * A + b * C, a * B + b * D, c * A + d * C, c * B + d * D, e * A + f * C + E, e * B + f * D + F]


def keep_text_in(page, reader, x0, x1, y0):
    """Drop text-showing operators whose start point lies outside x0..x1 or below y0, so the other half of
    the spread and the brochure page number are not left as hidden, searchable text."""
    from pypdf.generic import ContentStream
    cs = ContentStream(page.get_contents(), reader)
    ctm, stack, tm, tlm, tl, out, dropped = [1, 0, 0, 1, 0, 0], [], None, None, 0.0, [], 0
    for ops, op in cs.operations:
        if op == b"q":
            stack.append(ctm)
        elif op == b"Q":
            ctm = stack.pop()
        elif op == b"cm":
            ctm = _mul([float(v) for v in ops], ctm)
        elif op == b"BT":
            tm = tlm = [1, 0, 0, 1, 0, 0]
        elif op == b"Tm":
            tm = tlm = [float(v) for v in ops]
        elif op in (b"Td", b"TD"):
            if op == b"TD":
                tl = -float(ops[1])
            tm = tlm = _mul([1, 0, 0, 1, float(ops[0]), float(ops[1])], tlm)
        elif op == b"TL":
            tl = float(ops[0])
        elif op in (b"T*", b"'", b'"'):
            tm = tlm = _mul([1, 0, 0, 1, 0, -tl], tlm)
        if op in (b"Tj", b"TJ", b"'", b'"'):
            x, y = _mul(tm, ctm)[4:]
            if not (x0 - 2 <= x <= x1 and y >= y0):
                dropped += 1
                if op in (b"'", b'"'):
                    out.append(([], b"T*"))       # keep the line move, drop the text
                continue
        out.append((ops, op))
    cs.operations = out
    page.replace_contents(cs)
    return dropped


def cover_item(it, rows):
    ref = it["ref"]
    std = ", ".join(it["standards"]) + (f" ({it['standards_note']})" if it.get("standards_note") else "")
    return {
        "ref": ref,
        "short": it["short"],
        "specs": it["specs"],
        "standards": [std],
        "notes": it["notes"],
        "applications": it["applications"],
        "doc_ref": f"BMT-TS-MK-{ref} · Rev 00 · {ISSUE}",
        "kicker": "Manufacturer: MK Electric · Range: MK Essentials",
        "subtitle_html": f"{esc(it['short'][0].upper() + it['short'][1:])}, white · <b>MK {esc(ref)}</b>",
        "id_rows": [("Manufacturer", "MK Electric"), ("Range", "MK Essentials"), ("Product", it["short"][0].upper() + it["short"][1:]),
                    ("Reference", ref), ("Finish", "White (WHI)"), ("Standards", std)],
        "docs_note": ("Manufacturer pages unchanged except: Buildora stamps and page numbers added; each brochure spread "
                      "split into single pages and the brochure's own page number trimmed."),
        "docs_extra_html": (
            f'<p class="small">Source: {esc(EDITION)}. Brochure page numbers are shown in brackets. '
            "The selector page note “*** Please refer to the finishes in page 18” points to the metal front plates "
            "(brochure p. 18, not included; the plate code is in section 1). The features page photos show a socket "
            "outlet: the features listed apply across the MK Essentials range. The 25 year guarantee on that page is "
            "MK's own, on MK's terms; Buildora's warranty is in section 7.</p>"),
        "compliance": it["compliance"],
        "compliance_scope": "UAE authorities",
        "scope": ("Supply of the listed accessory in the stated quantity and finish; manufacturer documents and submittal "
                  "coordination; delivery to site in the UAE as per the approved order."),
        "care": ("Clean with a soft, slightly damp cloth; no solvents or abrasive cleaners. The clip-on surround can be "
                 "removed and refitted after decorating (MK brochure).\n"
                 "Buildora provides the manufacturer documents, the delivery schedule and warranty documents at handover. "
                 "Certificate of origin can be issued with delivery on request."),
    }


def build(src, it, out_dir, td):
    n_cover = 3
    rows, stamp_rows, seen = [], [], {}
    for k, a in enumerate(it["annex"]):
        title, _, _, bp = ANNEX[a]
        grp = a.split("-")[0]
        seen[grp] = seen.get(grp, 0) + 1
        code = f"{grp}{seen[grp]}"              # each letter group runs 1, 2, 3 per submittal
        rows.append((code, f"MK Essentials brochure: {title} (brochure p. {bp})", f"{n_cover + 1 + k}"))
        stamp_rows.append((f"Annex {code}: MK brochure, {STAMP_TITLE[a]} · sheet 1 of 1", n_cover + 1 + k))
    total = n_cover + len(it["annex"])
    stamp_rows = [(a, n, total) for a, n in stamp_rows]

    hp = td / f"{it['ref']}.html"
    hp.write_text(bs.cover_html(cover_item(it, rows), rows, (ROOT / "assets/images/products" / image_name(it)).as_uri()),
                  encoding="utf-8")
    cp = td / f"{it['ref']}-cover.pdf"
    bs.chrome_pdf(hp, cp)
    cover = pypdf.PdfReader(cp).pages
    assert len(cover) == n_cover, f"{it['ref']}: cover has {len(cover)} pages, expected {n_cover}"

    w = pypdf.PdfWriter()
    for p in cover:
        w.add_page(p)
    x0 = (A4W - HALF_W * SCALE) / 2
    review = []
    for a, stamp in zip(it["annex"], bdc.stamps(td, stamp_rows)):
        _, pdf_page, half, _ = ANNEX[a]
        pg = pypdf.PdfReader(src).pages[pdf_page - 1]       # fresh copy per page: the clip is written into it
        off = HALF_W * half
        src_reader = pg.pdf
        keep_text_in(pg, src_reader, off, off + HALF_W, CUT)
        clip = pypdf.generic.DecodedStreamObject()
        clip.set_data(b"q %.3f %.3f %.3f %.3f re W n\n" % (off, CUT, HALF_W, H - CUT) + pg.get_contents().get_data() + b"\nQ")
        pg.replace_contents(clip)   # keep only this half of the spread, above the brochure page number
        stamp.merge_transformed_page(pg, Transformation().translate(-off, -CUT).scale(SCALE, SCALE).translate(x0, BOTTOM))
        w.add_page(stamp).compress_content_streams()
        review.append(f"{len(w.pages)}:{pdf_page}{'LR'[half]}")
    print("review map:", ",".join(review))
    w.add_metadata({"/Title": f"Technical submittal: MK {it['ref']}, {it['short']}", "/Author": "Buildora Materials Trading LLC",
                    "/Subject": f"MK Essentials {it['ref']} product data and manufacturer documents"})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = Path(out_dir) / Path(submittal_path(it)).name
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as fh:
        w.write(fh)
    text = " ".join((pg.extract_text() or "") for pg in pypdf.PdfReader(out).pages)
    left = [n for n in OTHER_NAMES if n in text]
    assert not left, f"{out.name}: other company names left: {left}"
    print(f"{out}  {total} pages  {out.stat().st_size / 1e6:.2f} MB")
    if out.parent.resolve() == (ROOT / "assets/submittals").resolve():
        # website build: gallery images are the two brochure pages, so buyers see the selector table and features
        for k in (1, 2):
            bs.render_page(out, n_cover + k, ROOT / "assets/images/products/extra" / f"{it['slug']}-{k + 1}.webp")


def main(src, out_dir, *refs):
    with tempfile.TemporaryDirectory() as td:
        for it in ITEMS:
            if not refs or it["ref"] in refs:
                build(src, it, out_dir, Path(td))


if __name__ == "__main__":
    main(*sys.argv[1:])
