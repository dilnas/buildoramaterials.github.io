#!/usr/bin/env python3
"""
Build one public technical submittal PDF per Legrand item, plus the product
photos and gallery images, from the project submittal PDF.

    python3 build-submittals.py "<path to the project submittal PDF>"

The project PDF itself is never copied into the repo: it names the project and
client. Each output has a new cover and data pages (no project, client or
quantities) followed by that item's original Legrand annex pages, with the
project line and old page numbers removed from the page stamp.

Needs: pypdf, Pillow, mutool (mupdf-tools) and google-chrome.
"""
import html
import io
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import pypdf
from PIL import Image, ImageChops

from submittals_data import ANNEX, ITEMS, submittal_path

ROOT = Path(__file__).parent
IMG_DIR = ROOT / "assets/images/products"
EXTRA_DIR = IMG_DIR / "extra"
ISSUE = date.today().strftime("%d %B %Y")
GREEN, ORANGE = "#1a5c50", "#f47920"
# This repo is public. Project and client names stay in the private references repo, one per line,
# the project name printed in the page stamp first. A missing file stops the build.
PRIVATE_NAMES = (ROOT.parent / "buildora-submittal-references/private-names.txt").read_text(encoding="utf-8").split("\n")
PRIVATE_NAMES = [n.strip() for n in PRIVATE_NAMES if n.strip()]
assert PRIVATE_NAMES, "private-names.txt is empty"
BANNED = (*(n.lower() for n in PRIVATE_NAMES), " of 63")


def esc(t):
    return html.escape(str(t), quote=True)


def clean_annex_page(page):
    """Blank the project line and the old 'Page n of 63' in the page stamp."""
    stream = page["/Contents"].get_object()
    data = stream.get_data()
    new, n1 = re.subn(rb"\((?:[^()\\]|\\.)*" + re.escape(PRIVATE_NAMES[0].encode()) + rb"\) Tj", b"() Tj", data)
    new, n2 = re.subn(rb"\(Page \d+ of 63\) Tj", b"() Tj", new)
    assert n1 == 1 and n2 == 1, f"stamp not found as expected ({n1}, {n2})"
    stream.set_data(new)


def photos(reader):
    """{'p06_1': PIL image, ...} from the data-sheet pages 6 to 12."""
    out = {}
    for pi in range(5, 12):
        for j, im in enumerate(reader.pages[pi].images):
            out[f"p{pi + 1:02d}_{j}"] = Image.open(io.BytesIO(im.data))
    return out


def to_webp(im, dest, side):
    """Product on white side x side, trimmed and fitted inside the band the product page shows:
    the main image is cropped to about 4:3, so the product keeps to the middle 66 % of the height
    (Buildora product page standard, section 3.2)."""
    im = im.convert("RGBA")
    bg = Image.new("RGB", im.size, "white")
    bg.paste(im, mask=im.split()[3])
    diff = ImageChops.difference(bg, Image.new("RGB", bg.size, "white")).convert("L")
    box = diff.point(lambda v: 255 if v > 18 else 0).getbbox()
    if box:
        bg = bg.crop(box)
    scale = min(side * 0.94 / bg.width, side * 0.64 / bg.height)
    assert scale <= 1.25, f"{dest.name}: source too small ({bg.size}), would be enlarged {scale:.1f}x"
    bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
    out = Image.new("RGB", (side, side), "white")
    out.paste(bg, ((side - bg.width) // 2, (side - bg.height) // 2))
    out.save(dest, "WEBP", quality=88, method=6)
    return out.size


def render_page(pdf_path, page_no, dest):
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "p.png"
        subprocess.run(["mutool", "draw", "-r", "110", "-o", str(png), str(pdf_path), str(page_no)],
                       check=True, capture_output=True)
        to_webp(Image.open(png), dest, 1000)


def cover_html(it, annex_rows, photo_rel):
    spec_rows = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in it["specs"])
    std = "".join(f"<li>{esc(s)}</li>" for s in it["standards"]) or "<li>See the Legrand datasheet in the annex.</li>"
    notes = "".join(f"<li>{esc(s)}</li>" for s in it["notes"])
    apps = "".join(f"<li>{esc(s)}</li>" for s in it["applications"])
    docs = "".join(f"<tr><td>{esc(a)}</td><td>{esc(t)}</td><td>{p}</td></tr>" for a, t, p in annex_rows)
    ref = it["ref"]
    doc_ref = it.get("doc_ref") or f"BMT-TS-LG-{ref} · Rev {it.get('rev', '00')} · {ISSUE}"
    id_rows = it.get("id_rows") or [("Manufacturer", "Legrand"), ("Range", it["range"]), ("Reference", ref), ("Finish", it["finish"])]
    id_html = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in id_rows)
    kicker = it.get("kicker") or f"Manufacturer: Legrand · Range: {it['range']}"
    subtitle = it.get("subtitle_html") or f"{esc(it['short'])}, {esc(it['finish'].lower())} · <b>Legrand {esc(ref)}</b>"
    docs_note = it.get("docs_note") or ("Manufacturer pages unchanged except: Buildora stamps and page numbers added; project "
                                        "details from an earlier Buildora stamp removed.\n"
                                        "Product-family documents apply only to the references they list. Extracts are marked as such.")
    scope = it.get("scope") or ("Supply of the listed accessory in the stated quantity and finish; manufacturer documents and submittal "
                                "coordination; delivery to site in the UAE as per the approved order.")
    scope_others = it.get("scope_others") or ("Point schedule, circuit design, cable sizing and protection; back boxes, cabling, containment, "
                                              "installation and terminations; testing, commissioning and as-built records; receiving and dry, "
                                              "secure storage on site.")
    care = it.get("care") or ("Clean with a soft, slightly damp cloth. Do not use acetone, tar remover or trichloroethylene (manufacturer instruction).\n"
                              "Buildora provides product datasheets, available certificates, the delivery schedule and warranty documents at handover.\n"
                              "Certificate of origin and a signed project warranty can be issued with delivery on request.")
    extra = it.get("extra_page_html", "")
    # "approvals" only when a certificate is actually attached as an annex
    std_title = "Standards and approvals" if any("certificate" in t.lower() for _, t, _ in annex_rows) else "Standards"
    comp = it.get("compliance") or []
    compliance = (f'<h2>Site compliance ({esc(it.get("compliance_scope", "UAE"))})</h2><div class="note"><ul>'
                  + "".join(f"<li>{esc(c)}</li>" for c in comp) + "</ul></div>") if comp else ""
    box = "".join(f"<div>&#9744; {x}</div>" for x in ("A Approved", "B Approved as noted", "C Revise and resubmit", "D Rejected"))
    head = f"""<div class="hd"><img src="{ROOT / 'assets/images/buildora-logo-white.svg'}" alt="Buildora">
<div class="hr">TECHNICAL SUBMITTAL · PRODUCT DATA<br>{esc(doc_ref)}</div></div>"""
    foot = ('<div class="ft">Buildora Materials Trading LLC · CWS-1V-228162, 26th Floor, Amber Gem Tower, Ajman, UAE · '
            '+971 50 101 8048 · sales@buildoramaterials.com · buildoramaterials.com</div>')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
/* static TTFs installed in ~/.local/share/fonts/buildora (not variable web fonts: Chrome turns those into Type3 shapes) */
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: Inter, Arial, sans-serif; color: #1c2321; font-size: 10px; line-height: 1.4; font-feature-settings: 'calt' 0, 'case' 0; }}  /* Inter alternates lose their text mapping */
.pg {{ width: 210mm; height: 297mm; position: relative; padding: 30mm 16mm 18mm; page-break-after: always; overflow: hidden; }}
.pg:last-child {{ page-break-after: auto; }}
.hd {{ position: absolute; top: 0; left: 0; right: 0; height: 20mm; background: {GREEN}; display: flex; align-items: center; justify-content: space-between; padding: 0 16mm; }}
.hd img {{ height: 9mm; }}
.hr {{ color: #fff; text-align: right; font-size: 9px; letter-spacing: .03em; }}
.ft {{ position: absolute; bottom: 8mm; left: 16mm; right: 16mm; border-top: 1px solid #ccd; padding-top: 2mm; font-size: 7.5px; color: #5f6b66; }}
h1, h2 {{ font-family: Montserrat, Inter, Arial, sans-serif; }}
h1 {{ font-size: 22px; margin: 0 0 2px; color: {GREEN}; }}
h2 {{ font-size: 13px; color: {GREEN}; border-bottom: 2px solid {ORANGE}; padding-bottom: 2px; margin: 10px 0 5px; }}
.sub {{ font-size: 13px; margin: 0 0 12px; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ text-align: left; vertical-align: top; padding: 3px 6px; border-bottom: 1px solid #e3e6e5; }}
th {{ width: 34%; color: #3d4744; font-weight: 600; background: #f4f6f5; }}
.fill td {{ height: 9mm; }}
.rev {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; margin-top: 8px; }}
.rev > div {{ border: 1px solid #b9c2bf; padding: 8px; min-height: 42mm; }}
.rev b {{ display: block; margin-bottom: 6px; color: {GREEN}; }}
.rev .sig {{ margin-top: 10px; border-top: 1px dashed #b9c2bf; padding-top: 4px; color: #5f6b66; }}
.prod {{ display: grid; grid-template-columns: 58mm 1fr; gap: 6mm; align-items: start; }}
.prod img {{ width: 58mm; border: 1px solid #e3e6e5; }}
ul {{ margin: 0; padding-left: 16px; }} li {{ margin: 2px 0; }}
.note {{ background: #fff6ee; border-left: 3px solid {ORANGE}; padding: 5px 8px; font-size: 9px; line-height: 1.35; }}
.small {{ font-size: 9px; color: #5f6b66; }}
</style></head><body>
<div class="pg">{head}
<p class="small" style="margin:0 0 2mm">{esc(kicker)}</p>
<h1>Technical submittal</h1>
<p class="sub">{subtitle}</p>
<table>
{id_html}
<tr><th>Submitted by</th><td>Buildora Materials Trading LLC (supplier), Ajman, UAE</td></tr>
<tr><th>Submittal reference</th><td>{esc(doc_ref)}</td></tr>
</table>
<h2>Project details (to be completed by the contractor)</h2>
<table class="fill">
<tr><th>Project</th><td></td></tr><tr><th>Submitted to</th><td></td></tr>
<tr><th>Consultant</th><td></td></tr><tr><th>Specification section</th><td></td></tr>
<tr><th>BOQ item / sizes and lengths</th><td></td></tr>
<tr><th>Quantity</th><td></td></tr>
</table>
<h2>Review</h2>
<div class="rev"><div><b>CONTRACTOR REVIEW</b>{box}<div class="sig">Name / signature / date:</div></div>
<div><b>CONSULTANT REVIEW</b>{box}<div class="sig">Name / signature / date:</div></div></div>
{foot}</div>

<div class="pg">{head}
<h2 style="margin-top:0">1. Product data</h2>
<div class="prod"><img src="{photo_rel}" alt=""><table>{spec_rows}</table></div>
<h2>2. {std_title}</h2><ul>{std}</ul>
<h2>3. Technical notes</h2><div class="note"><ul>{notes}</ul></div>
{compliance}
<h2>4. Typical applications</h2><ul>{apps}</ul>
{foot}</div>
{('<div class="pg">' + head + extra + foot + '</div>') if extra else ''}
<div class="pg">{head}
<h2 style="margin-top:0">5. Documents included</h2>
<table><tr><th style="width:10%">Annex</th><th style="width:70%">Document</th><th>Pages</th></tr>{docs}</table>
<p class="small">{docs_note}</p>
{it.get("docs_extra_html", "")}
<h2>6. Scope of supply</h2>
<table><tr><th>Buildora Materials Trading LLC</th><td>{esc(scope)}</td></tr>
<tr><th>Contractor / MEP / others</th><td>{esc(scope_others)}</td></tr></table>
<h2>7. Warranty</h2>
<p>One year from the date of supply against defects in design, material or workmanship, as per the quotation.
Improper use, incorrect installation and customer-supplied materials are excluded.</p>
<h2>8. Care and handover</h2>
<p>{esc(care)}</p>
<h2>9. Changes</h2>
<p>Any change to quantity, reference, finish or specification after approval is a variation. Buildora confirms scope, price and
lead time in writing; procurement proceeds only after written approval.</p>
<p class="note" style="margin-top:12px">For a project-specific compliance statement against your specification, contact Buildora:
+971 50 101 8048 · sales@buildoramaterials.com</p>
{foot}</div>
</body></html>"""


def chrome_pdf(html_path, pdf_path):
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", "--virtual-time-budget=15000", f"--print-to-pdf={pdf_path}", f"file://{html_path}"],
                   check=True, capture_output=True, timeout=120)


def relabel(codes):
    """Annex codes renumbered per submittal so each letter group runs 1, 2, 3 (A4, D1 -> A1, D1)."""
    out, seen = {}, {}
    for c in codes:
        pre = c.rstrip("0123456789")
        seen[pre] = seen.get(pre, 0) + 1
        out[c] = f"{pre}{seen[pre]}" if pre != c else c
    return out


def restamp(page, old, new):
    """Rename the annex code in the existing Buildora stamp text ('Annex A4\\072' -> 'Annex A1\\072')."""
    stream = page["/Contents"].get_object()
    data, n = re.subn(rb"\(Annex " + old.encode() + rb"\\072", b"(Annex " + new.encode() + b"\\072", stream.get_data())
    assert n == 1, f"annex stamp {old} not found ({n})"
    stream.set_data(data)


def page_numbers(td, first, total, count):
    """Overlay pages carrying only 'Page X of N', placed where the old stamp page number was (x 487.97, y 19.84)."""
    css = ("@page{size:A4;margin:0}body{margin:0;font-family:Inter,'DejaVu Sans',sans-serif;"
           "font-feature-settings:'calt' 0,'case' 0}.pg{position:relative;width:210mm;height:297mm;"
           "page-break-after:always}.pg:last-child{page-break-after:auto}"
           ".n{position:absolute;right:20mm;bottom:5.6mm;font-size:7.5pt;font-weight:700;color:#1c2321}")
    body = "".join(f'<div class="pg"><div class="n">Page {first + k} of {total}</div></div>' for k in range(count))
    hp, op = td / "pagenums.html", td / "pagenums.pdf"
    hp.write_text(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>",
                  encoding="utf-8")
    chrome_pdf(hp, op)
    pages = pypdf.PdfReader(op).pages
    assert len(pages) == count
    return pages


def main(src, out_dir=None, *refs):
    """Without out_dir: rebuild every item into assets/submittals and refresh the photos (website).
    With out_dir (and optional refs): write only those PDFs there, for review; website files untouched."""
    reader = pypdf.PdfReader(src)
    items = [it for it in ITEMS if not refs or it["ref"] in refs]
    used = sorted({p for it in items for a in it["annex"] for p in range(ANNEX[a][1], ANNEX[a][2] + 1)})
    for p in used:
        clean_annex_page(reader.pages[p - 1])
    pics = photos(reader)
    if not out_dir:
        (ROOT / "assets/submittals").mkdir(parents=True, exist_ok=True)
        EXTRA_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        for it in items:
            ref = it["ref"].lower()
            main_img = IMG_DIR / f"legrand-{ref}.webp"
            if not out_dir and it["photo"]:
                to_webp(pics[it["photo"]], main_img, 800)

            # Cover + data pages, then annex pages.
            n_cover = 3
            rows, pages, cur = [], [], n_cover + 1
            base = [a.split("-")[0] for a in it["annex"]]
            lab = relabel(base)
            for a, b in zip(it["annex"], base):
                title, first, last = ANNEX[a]
                n = last - first + 1
                rows.append((lab[b], title, f"{cur}" if n == 1 else f"{cur} to {cur + n - 1}"))
                pages += list(range(first, last + 1))
                cur += n
            hp = td / f"{ref}.html"
            hp.write_text(cover_html(it, rows, main_img.as_uri()), encoding="utf-8")
            cp = td / f"{ref}-cover.pdf"
            chrome_pdf(hp, cp)
            cover = pypdf.PdfReader(cp)
            assert len(cover.pages) == n_cover, f"{ref}: cover has {len(cover.pages)} pages, expected {n_cover}"

            w = pypdf.PdfWriter()
            for pg in cover.pages:
                w.add_page(pg)
            total = n_cover + len(pages)
            fresh = pypdf.PdfReader(src)  # own copy: stamps are renamed per submittal
            owner = {p: b for a, b in zip(it["annex"], base) for p in range(ANNEX[a][1], ANNEX[a][2] + 1)}
            for p, num in zip(pages, page_numbers(td, n_cover + 1, total, len(pages))):
                src_page = fresh.pages[p - 1]
                clean_annex_page(src_page)
                if lab[owner[p]] != owner[p]:
                    restamp(src_page, owner[p], lab[owner[p]])
                pg = w.add_page(src_page)
                pg.merge_page(num)
            print("review map:", ",".join(f"{n_cover + 1 + k}:{p}" for k, p in enumerate(pages)))
            w.add_metadata({"/Title": f"Technical submittal: Legrand {it['ref']}, {it['short']}",
                            "/Author": "Buildora Materials Trading LLC",
                            "/Subject": f"Legrand {it['range']} {it['ref']} product data and manufacturer documents"})
            for pg in w.pages:
                pg.compress_content_streams()
            w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
            out = Path(out_dir) / Path(submittal_path(it)).name if out_dir else ROOT / submittal_path(it)
            with open(out, "wb") as fh:
                w.write(fh)

            # Gallery: the first two annex pages, so buyers see the drawing and data.
            if out_dir:
                print(f"{out}  {len(w.pages)} pages  {out.stat().st_size / 1e6:.1f} MB")
                continue
            ann = pypdf.PdfWriter()
            for p in pages[:2]:
                ann.add_page(reader.pages[p - 1])
            ap = td / f"{ref}-annex.pdf"
            with open(ap, "wb") as fh:
                ann.write(fh)
            render_page(ap, 1, EXTRA_DIR / f"{it['slug']}-2.webp")
            render_page(ap, 2 if len(pages) > 1 else 1, EXTRA_DIR / f"{it['slug']}-3.webp")

            text = " ".join((pg.extract_text() or "") for pg in pypdf.PdfReader(out).pages).lower()
            leaks = [b for b in BANNED if b in text]
            assert not leaks, f"{out.name}: project text left in output: {leaks}"
            print(f"{out.relative_to(ROOT)}  {len(w.pages)} pages  {out.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main(*sys.argv[1:])
