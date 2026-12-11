#!/usr/bin/env python3
"""
Extract the size tables of three Ducab catalogues that have a text layer into ducab_more_tables.py.
Values are copied as printed; nothing is calculated. (The DuFlex and PVC wiring catalogues have no text layer:
their tables are transcribed by hand in submittals_ducab_more.py.)

    python3 -I extract-ducab-more-tables.py <Smokemaster.pdf> <control-auxiliary.pdf> <instrumentation.pdf>
"""
import pprint
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
NUM = re.compile(r"\*?\d+(?:\.\d+)?(?:/\d+(?:\.\d+)?)?\*?$")      # 12.1, *1.5, 7/0.53


def tokens(pdf, page):
    txt = subprocess.run(["mutool", "draw", "-q", "-F", "txt", "-o", "-", pdf, str(page)],
                         capture_output=True, text=True, check=True).stdout
    return [re.sub(r"(?<=\d)\. (?=\d)", ".", t.strip()) for t in txt.split("\n") if t.strip()]  # "1. 5" -> "1.5"


def rows_after(tok, start, width, stop=None, first_col=None):
    """Rows of `width` numeric tokens following tok[start]; stops at the first non-numeric token."""
    out, i = [], start
    while i + width <= len(tok) and all(NUM.match(t) for t in tok[i:i + width]):
        if first_col and not first_col(tok[i]):
            break
        out.append(tok[i:i + width])
        i += width
    return out, i


def idx(tok, text, after=0):
    for i in range(after, len(tok)):
        if tok[i].startswith(text):
            return i
    raise SystemExit(f"marker {text!r} not found")


def smokemaster(pdf):
    t = {}
    tok = tokens(pdf, 11)
    t["SM-7211"], _ = rows_after(tok, idx(tok, "mm2") + 9, 9)
    tok = tokens(pdf, 13)
    i = idx(tok, "Single phase a.c or d.c") + 1
    t["SM-2C"], i = rows_after(tok, i, 9)
    i = idx(tok, "V Copper Power Cables 600/1000", i) + 1
    t["SM-1C"], _ = rows_after(tok, i, 11)
    tok = tokens(pdf, 14)
    i = idx(tok, "Three phase a.c") + 1
    t["SM-3C"], i = rows_after(tok, i, 9)
    i = idx(tok, "Three phase a.c", i) + 1
    t["SM-4C"], _ = rows_after(tok, i, 9)
    tok = tokens(pdf, 15)
    i = idx(tok, "Three cable in Trefoil") + 1
    t["SM-1C-3300"], i = rows_after(tok, i, 8)
    i = idx(tok, "V Copper Auxilliary Control Cables 600/1000", i) + 1
    rows, cond = [], None
    while i < len(tok) and NUM.match(tok[i]):            # rows: cores [size] dia-under wire od wt armour-r cond-r amp mV
        if tok[i + 1] in ("1.5", "2.5", "4") and tok[i] == "7":
            cond = tok[i + 1]
            rows.append([tok[i], cond] + tok[i + 2:i + 10])
            i += 10
        else:
            rows.append([tok[i], cond] + tok[i + 1:i + 9])
            i += 9
    t["SM-AUX"] = rows
    return t


def control(pdf):
    t = {}
    tok = tokens(pdf, 8)
    for name, head in (("CTL-ARM", "Two Core"),):
        i = idx(tok, "TABLE 1 CONTROL CABLES")
        rows = []
        for cores in ("Two Core", "Three Core", "Four Core"):
            i = idx(tok, cores, i) + 1
            if cores == "Two Core":
                i = idx(tok, "PVC", i)               # skip XLPE/PVC header labels
                while not NUM.match(tok[i]):
                    i += 1
            r, i = rows_after(tok, i, 10)
            rows += [[cores.split()[0].lower()] + x for x in r]
        t[name] = rows
    i = idx(tok, "TABLE 2 AUXILIARY CABLES")
    rows = []
    for size, strand in (("1.5", "7/0.53"), ("2.5", "7/0.67"), ("4", "7/0.85")):
        i = idx(tok, f"Conductor {size} mm2", i)
        i = idx(tok, f"({strand}", i) + 1
        r, i = rows_after(tok, i, 9)
        rows += [[size] + x for x in r]
    t["AUX-ARM"] = rows
    tok = tokens(pdf, 9)
    rows, i = [], idx(tok, "TABLE 5 CONTROL CABLES")
    for cores in ("Two Core", "Three Core", "Four Core"):
        i = idx(tok, cores, i) + 1
        r, i = rows_after(tok, i, 6)
        rows += [[cores.split()[0].lower()] + x for x in r]
    t["CTL-UN"] = rows
    rows, i = [], idx(tok, "TABLE 6 AUXILIARY CABLES")
    for size in ("1.5", "2.5", "4"):
        i = idx(tok, f"Conductor {size} mm2", i) + 1
        while not re.fullmatch(r"\d+", tok[i]):        # skip XLPE/PVC labels and the strand note
            i += 1
        r, i = rows_after(tok, i, 5)
        rows += [[size] + x for x in r]
    t["AUX-UN"] = rows
    return t


def instrumentation(pdf):
    """18 tables in page order (Types 1.1, 1.2, 2.1, 2.2, 3.1, 3.2; each 0.5, 1.0, 1.5 mm²)."""
    blocks = []
    for p in range(8, 16):
        tok = tokens(pdf, p)
        starts = [k for k, x in enumerate(tok) if x.lower().startswith("nominal dimensions of")]
        for n, s in enumerate(starts):
            end = starts[n + 1] if n + 1 < len(starts) else len(tok)
            b = tok[s:end]
            size = re.search(r"of ([\d.]+) mm", b[0]).group(1)
            i = b.index("No.") + 1
            pairs = []
            while i < len(b) and re.fullmatch(r"\d+", b[i]):
                pairs.append(b[i])
                i += 1
            params = []
            while i + 1 + len(pairs) < len(b) + 1 and b[i + 1] == "mm":
                vals = b[i + 2:i + 2 + len(pairs)]
                if len(vals) < len(pairs) or not all(NUM.match(v) for v in vals):
                    break
                params.append([b[i]] + vals)
                i += 2 + len(pairs)
            blocks.append({"page": p, "size": size, "pairs": pairs, "rows": params})
    assert len(blocks) == 18, f"instrumentation: {len(blocks)} tables, expected 18"
    names = ["INS-1.1", "INS-1.2", "INS-2.1", "INS-2.2", "INS-3.1", "INS-3.2"]
    return {names[k // 3] + "-" + b["size"]: b for k, b in enumerate(blocks)}


def main(smoke, ctl, ins):
    tables = {**smokemaster(smoke), **control(ctl), **instrumentation(ins)}
    for k, v in tables.items():
        n = len(v["rows"]) if isinstance(v, dict) else len(v)
        print(f"{k:16} {n} rows", (v["pairs"], [r[0] for r in v["rows"]]) if isinstance(v, dict) else v[0])
        assert n >= 2, k
    out = ROOT / "ducab_more_tables.py"
    out.write_text('"""Ducab Smokemaster, control/auxiliary and instrumentation size tables. Generated by '
                   'extract-ducab-more-tables.py; do not edit."""\nTABLES = '
                   + pprint.pformat(tables, width=130, sort_dicts=False) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main(*sys.argv[1:])
