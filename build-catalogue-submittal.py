#!/usr/bin/env python3
"""
Technical submittals from a maker's catalogue pages, in the reference format (same as the Ducab and Legrand
submittals): Buildora pages (cover, product data, size table, documents and scope), then the family's
manufacturer pages, unchanged, scaled onto A4 with a Buildora page stamp in the top and bottom margins.

    python3 build-catalogue-submittal.py <data module> <out dir> <source key>=<pdf> ... [code ...]
    e.g. python3 build-catalogue-submittal.py submittals_elsewedy assets/submittals catalogue.pdf=~/…/Elsewedy-energy-cables-catalogue-2026.pdf solar.pdf=~/…/Elsewedy-brochure-2026.pdf

With out dir = assets/submittals it also writes the two gallery images of each product.

The data module gives MAKER, MAKER_SHORT, DOC_CODE, SOURCES {key: {doc, pages, kicker, redact_bottom, clip_bottom,
key_split}}, ANNEX, STAMP_TITLE, EDITION, ITEMS (each with compliance, table_note, table_title), image_name(),
submittal_path(). redact_bottom: the maker's footer text in that band (former partner marks, old page numbers)
is removed with mutool; clip_bottom: the footer bar is clipped off. Both are listed in the submittal's documents note.
"""
import importlib
import importlib.util
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pypdf
from pypdf import Transformation

ROOT = Path(__file__).parent
REDACT_JS = ROOT / "redact-band.js"


def _load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bds = _load("bds", "build-ducab-submittal.py")      # stamps(), relabel(), A4 and margin constants
bs, esc = bds.bs, bds.esc
A4W, A4H, TOP, BOTTOM = bds.A4W, bds.A4H, bds.TOP, bds.BOTTOM
se = None                                            # the data module, set in main()


def doc_of(src):
    return se.SOURCES[src]["doc"]


def cover_item(it):
    src = se.SOURCES[it["source"]]
    changes = ["Buildora stamps and page numbers added in the margins"]
    used = {p[1] for p in annex_list(it)}
    if any(se.SOURCES[s].get("redact_bottom") or se.SOURCES[s].get("clip_bottom") for s in used):
        changes.append("the maker's footer bar (old page number and former partner mark) trimmed")
    if any(se.SOURCES[s].get("redact_words") for s in used):
        changes.append("former partner marks removed")
    if any(se.SOURCES[s].get("mask_images") for s in used):
        changes.append("the former partner mark on the cable photo covered")
    return {
        "ref": it["code"], "range": f"{se.MAKER_SHORT} cables", "short": it["short"], "specs": it["specs"],
        "standards": it["standards"], "notes": it["notes"], "applications": it["applications"],
        "doc_ref": f"BMT-TS-{se.DOC_CODE}-{it['code']} · Rev {it.get('rev', '00')} · {bs.ISSUE}",
        "kicker": f"Manufacturer: {se.MAKER} · {src['kicker']}",
        "subtitle_html": f"{esc(it['short'])} · <b>{esc(it['construction'])}</b>",
        "id_rows": [("Manufacturer", se.MAKER), ("Product", it["short"]), ("Construction", it["construction"]),
                    ("Rated voltage", it["voltage"]), ("Cores", it["cores"]), ("Sizes", it["range"]),
                    ("Standards", ", ".join(s.replace(" (as printed in the catalogue)", "") for s in it["standards"][:3]))],
        "extra_page_html": size_table_html(it),
        "docs_note": f"Manufacturer pages unchanged except: {'; '.join(changes)}. "
                     f"Where a {src['doc']} page lists other cable types or aluminium conductors, only the rows for this cable apply.",
        "scope": "Supply of the listed cable in the stated size, number of cores and length, on drums; manufacturer "
                 "documents and submittal coordination; delivery to site in the UAE as per the approved order.",
        "scope_others": "Cable sizing, voltage drop and protection design; glands, lugs, terminations, containment and "
                        "trenching; laying and pulling; insulation resistance testing, commissioning and as-built records; "
                        "receiving and secure storage of drums on site.",
        "care": "Take care not to damage the sheath during installation and follow the "
                f"{getattr(se, 'CARE_GUIDE', 'installation guidance')} in the annex. Buildora provides the manufacturer documents, available test certificates, the delivery "
                "schedule and warranty documents at handover. Certificate of origin and drum test reports can be issued "
                "with delivery on request.",
        "compliance": it["compliance"],
        "compliance_scope": "UAE authorities",
    }


def size_table_html(it):
    head, rows = it["table"]
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
    fs = "8px" if len(rows) <= 22 else "6.6px" if len(rows) <= 40 else "5.4px"
    return (f'<h2 style="margin-top:0">Size table: {esc(it["short"])}</h2>'
            f'<table class="sz" style="font-size:{fs}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
            f'<p class="small">{esc(it["table_note"])}</p>'
            '<style>.sz th,.sz td{width:auto;padding:1.5px 3px;text-align:center;border:1px solid #e3e6e5}'
            '.sz th{background:#f4f6f5;font-size:inherit}</style>')


def annex_list(it):
    """[(code, source key, title, [pages])]; family table pages ("T:<src>:<page>" or "T:<page>") form annex T."""
    out = []
    for a in it["annex"]:
        if a.startswith("T:"):
            parts = a.split(":")
            src, p = (parts[1], int(parts[2])) if len(parts) == 3 else (it["source"], int(parts[1]))
            if out and out[-1][0] == "T":                   # consecutive family pages form one annex
                out[-1][3].append(p)
                continue
            out.append(("T", src, f"{it['short'][0].upper() + it['short'][1:]}: {it['table_title']}", [p]))
        else:
            src, title, a0, a1 = se.ANNEX[a]
            out.append((a, src, title, list(range(a0, a1 + 1))))
    return out


def cover_pdf(it, rows, total, td, key_html=""):
    """Render the Buildora pages; with total, each footer starts with 'Page i of total'."""
    item = cover_item(it)
    item["docs_extra_html"] = (f'<p class="small">Source: {esc(se.EDITION[it["source"]])}. Manufacturer page numbers '
                               'are shown in brackets.</p>' + key_html)
    html = bs.cover_html(item, rows, (ROOT / "assets/images/products" / se.image_name(it)).as_uri())
    if total:
        parts = html.split('<div class="ft">')
        html = parts[0] + "".join(f'<div class="ft">Page {i} of {total} · {x}' for i, x in enumerate(parts[1:], 1))
    hp, cp = td / f"{it['code']}.html", td / f"{it['code']}-cover.pdf"
    hp.write_text(html, encoding="utf-8")
    bs.chrome_pdf(hp, cp)
    return pypdf.PdfReader(cp).pages


def table_key(readers, pages, n_cover):
    """Key on the documents page: every 'Table N' / 'Tables N-M' in the annexed text and the submittal page that
    carries that table. A source's key_split page starts a part with its own table numbers (e.g. a handling guide)."""
    def part(src, p):
        split = se.SOURCES[src].get("key_split")
        return (src, bool(split and p >= split[0])), (split[1] if split and p >= split[0] else doc_of(src).capitalize())
    texts = [(readers[src].pages[p - 1].extract_text() or "", src, p) for src, p in pages]
    heads = {}
    for k, (t, src, p) in enumerate(texts):
        # a title is "Table N" ending its line, or "TABLE N NAME" / "Table N   Ducab ..." starting it; not "see Table N"
        for num in re.findall(r"(?m)^\s*(?:Table|TABLE) (\d+)\s+(?:Ducab|[A-Z]{4,})|", t) + re.findall(
                r"(?m)^\s*(?:Copper conductor cables )?(?:Table \d+ )*?Table (\d+)(?=(?: Table \d+)*\s*$)", t) + re.findall(
                r"(?m)^\s*Table \d+ Table (\d+)\s*$", t):
            if not num:
                continue
            heads.setdefault((part(src, p)[0], int(num)), n_cover + 1 + k)
    refs = {}                                               # (part label, submittal pages) -> references
    for k, (t, src, p) in enumerate(texts):
        t = re.sub(r"(?<=\b\d) (?=\d\b)", "", re.sub(r"\s+", " ", t))
        pk, label_part = part(src, p)
        for ref, a, b in re.findall(r"(Tables? (\d+)(?:\s*(?:[-–]|to|and)\s*(\d+))?)", t):
            nums = range(int(a), int(b or a) + 1)
            where = sorted({heads[(pk, n)] for n in nums if (pk, n) in heads})
            miss = [str(n) for n in nums if (pk, n) not in heads]
            label = ref if not b else f"{ref} (cited p. {n_cover + 1 + k})"
            if miss:
                label += f" (Tables {' and '.join(miss)}: {getattr(se, 'KEY_MISSING', 'other cable types')}, not included)"
            key = (label_part, ", ".join(map(str, where)) or "-")
            if label not in refs.setdefault(key, []):
                refs[key].append(label)
    if not refs:
        return ""
    lines = "; ".join(f"{pt} {', '.join(labels)}: p. {pg}" for (pt, pg), labels in refs.items())
    return f'<p class="small">Tables in the manufacturer pages and the page in this submittal that carries them: {esc(lines)}.</p>'


def build(srcs, it, out_dir, td, n_cover=None):
    if n_cover is None:                                     # first pass: how many Buildora pages the size table needs
        return build(srcs, it, out_dir, td, build(srcs, it, out_dir, td, -4))
    probe, n_cover = n_cover < 0, abs(n_cover)
    annex = annex_list(it)
    shown = {a: a.split("@")[0] for a, *_ in annex}         # "C1@pvc" -> "C1": annex keys are unique per data module
    lab = bds.relabel([shown[a] for a, *_ in annex if a != "T"] + ["T"])
    lab = {a: lab[shown[a]] for a in shown}
    lab["T"] = "T1"
    rows, stamp_rows, pages, cur = [], [], [], n_cover + 1
    for a, src, title, pgs in annex:
        doc = doc_of(src)
        cat = f"{pgs[0]}" if len(pgs) == 1 else f"{pgs[0]}-{pgs[-1]}"
        rows.append((lab[a], f"{se.MAKER_SHORT} {doc}: {title} ({doc} p. {cat})",
                     f"{cur}" if len(pgs) == 1 else f"{cur} to {cur + len(pgs) - 1}"))
        short = "Size table" if a == "T" else se.STAMP_TITLE[a]
        for k, p in enumerate(pgs, 1):
            stamp_rows.append((f"Annex {lab[a]}: {se.MAKER_SHORT} {doc}, {short} · sheet {k} of {len(pgs)}", cur + k - 1))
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
    readers = {k: pypdf.PdfReader(v) for k, v in srcs.items()}     # fresh copies: pages get clipped below
    for (src, p), stamp in zip(pages, bds.stamps(td, stamp_rows)):
        pg = readers[src].pages[p - 1]
        box = pg.mediabox
        pw, ph = float(box.width), float(box.height)
        clip = se.SOURCES[src].get("clip_bottom", 0)
        if clip:                                            # hide the maker's footer bar
            cs = pg.get_contents()
            cs.set_data(b"q %.3f %.3f %.3f %.3f re W n\n" % (float(box.left), float(box.bottom) + clip, pw, ph - clip)
                        + cs.get_data() + b"\nQ")
            pg.replace_contents(cs)
        scale = min((A4H - TOP - BOTTOM) / ph, (A4W - 2 * 28) / pw)
        x0 = (A4W - pw * scale) / 2
        stamp.merge_transformed_page(pg, Transformation().translate(-float(box.left), -float(box.bottom))
                                     .scale(scale, scale).translate(x0, BOTTOM + (A4H - TOP - BOTTOM - ph * scale) / 2))
        w.add_page(stamp).compress_content_streams()
    w.add_metadata({"/Title": f"Technical submittal: {se.MAKER_SHORT} {it['short']}", "/Author": "Buildora Materials Trading LLC",
                    "/Subject": f"{se.MAKER_SHORT} {it['construction']} {it['voltage']} product data and manufacturer documents"})
    w.compress_identical_objects(remove_identicals=True, remove_orphans=True)
    out = Path(out_dir) / Path(se.submittal_path(it)).name
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as fh:
        w.write(fh)
    print(f"{out}  {total} pages  {out.stat().st_size / 1e6:.1f} MB")
    return n_cover


def mask_images(src, out, masks):
    """Cover a word printed on a photo: each pixel row in the box is blended from the pixels just left and right of it."""
    w = pypdf.PdfWriter(clone_from=src)
    for size, (pgs, boxes) in masks.items():
        for p in pgs:
            hit = [i for i in w.pages[p - 1].images if i.image.size == size]
            assert len(hit) == 1, f"page {p}: {len(hit)} images of size {size}"
            im = hit[0].image.convert("RGB")
            px = im.load()
            for x0, y0, x1, y1 in boxes:
                for y in range(y0, y1):
                    a, b = ([sum(px[x, y][c] for x in xs) / len(xs) for c in range(3)]
                            for xs in (range(x0 - 5, x0), range(x1, x1 + 5)))
                    for x in range(x0, x1):
                        f = (x - x0) / (x1 - x0)
                        px[x, y] = tuple(round(a[c] * (1 - f) + b[c] * f) for c in range(3))
            hit[0].replace(im, quality=95)
    w.write(out)


def prepare_sources(args, td):
    """key=path pairs -> {key: path}; sources with redact_bottom get a copy with that footer text removed."""
    srcs = {}
    for a in args:
        key, path = a.split("=", 1)
        path = str(Path(path).expanduser())
        info = se.SOURCES[key]
        n = len(pypdf.PdfReader(path).pages)
        assert n == info["pages"], f"{key}: {n} pages, expected {info['pages']} (wrong file?)"
        if info.get("redact_words"):                       # (word, [pages]): a former partner mark inside the text
            word, pgs = info["redact_words"]
            out = td / f"words-{key}"
            subprocess.run(["mutool", "run", str(ROOT / "redact-words.js"), path, str(out), word, ",".join(map(str, pgs))],
                           check=True)
            path = str(out)
        if info.get("mask_images"):
            out = td / f"photo-{key}"
            mask_images(path, out, info["mask_images"])
            path = str(out)
        band = info.get("redact_bottom")
        if band:
            out = td / f"clean-{key}"
            h = float(pypdf.PdfReader(path).pages[0].mediabox.height)
            subprocess.run(["mutool", "run", str(REDACT_JS), path, str(out), str(h - band), str(h)], check=True)
            path = str(out)
        srcs[key] = path
    missing = set(se.SOURCES) - set(srcs)
    assert not missing, f"missing sources: {missing}"
    return srcs


def main(module, out_dir, *rest):
    global se
    se = importlib.import_module(module)
    srcs_args = [a for a in rest if "=" in a]
    codes = [a for a in rest if "=" not in a]
    site = Path(out_dir).resolve() == (ROOT / se.SUBMITTAL_DIR).resolve()
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        srcs = prepare_sources(srcs_args, td)
        for it in se.ITEMS:
            if not codes or it["code"] in codes:
                build(srcs, it, out_dir, td)
                if site:                                    # gallery: the family's own manufacturer pages
                    for n, (gsrc, gp) in zip((2, 3), it["gallery"]):
                        bds.bds.save_webp(bds.bds.render(srcs[gsrc], gp, 110),
                                          bs.EXTRA_DIR / f"{it['slug']}-{n}.webp", 1000)


if __name__ == "__main__":
    main(*sys.argv[1:])
