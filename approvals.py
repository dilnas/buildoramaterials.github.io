"""
UAE approval column of technical-submittals/index.html: what an official public list shows for each submittal PDF.
Checked 24 December 2026. A maker on a list is not an approval of the single product; never write "approved" for one.
Sources: Dubai Municipality vendor list for electrical materials (Sewerage and Recycled Water Projects Department, August 2026);
BASEC certificates of Dubai Cable Company, licences 083/001, 083/002 and 083/003; Dubai Municipality certified products (factory assessment).
"""
from datetime import date

DM = "Maker on the Dubai Municipality vendor list, sewerage projects (Aug 2026): "
B = "ducab-"
S = B + "smokemaster-"
# file name start: (certificate, standard, covered sizes); all valid to 18 June 2029
BASEC = {
    B + "single-core-xlpe-pvc-unarmoured": ("083/002/092", "BS 7889", "1.5 to 1000 mm²"),
    B + "single-core-xlpe-awa-pvc": ("083/002/091", "BS 5467", "150 to 1000 mm²"),
    B + "2-core-xlpe-swa-pvc": ("083/002/091", "BS 5467", "16 to 400 mm²"),
    B + "3-core-xlpe-swa-pvc": ("083/002/091", "BS 5467", "16 to 400 mm²"),
    B + "4-core-xlpe-swa-pvc": ("083/002/091", "BS 5467", "16 to 400 mm²"),
    B + "multicore-xlpe-pvc-unarmoured": ("083/002/095", "IEC 60502-1", "16 to 400 mm²"),
    B + "6491x": ("083/002/082", "BS EN 50525-2-31", "1.5 to 1000 mm²"),
    S + "lszh-single-core-wiring": ("083/002/083", "BS EN 50525-3-41", "1.5 to 630 mm²"),
    S + "lszh-single-core-xlpe-awa": ("083/002/093", "BS 6724", "150 to 1000 mm²"),
    S + "lszh-2-core": ("083/003/097 and 083/002/093", "BS 6724", "1.5 to 400 mm²"),
    S + "lszh-3-core": ("083/003/097 and 083/002/093", "BS 6724", "1.5 to 400 mm²"),
    S + "lszh-4-core": ("083/003/097 and 083/002/093", "BS 6724", "1.5 to 400 mm²"),
    B + "control-cable-cu-xlpe-swa": ("083/001/077", "BS 5467", "2 to 4 cores, 1.5 to 400 mm²"),
    B + "auxiliary-multicore-cable-cu-xlpe-swa": ("083/001/077", "BS 5467", "7 to 37 cores, 1.5 to 4 mm²"),
    S + "lszh-multicore-auxiliary": ("083/001/078", "BS 6724", "7 to 37 cores, 1.5 to 4 mm²"),
    B + "duflex-h07v2-k": ("083/003/124", "BS EN 50525-2-31", "1.5 to 35 mm²"),
    B + "duflex-h03vv-f": ("083/003/122", "BS EN 50525-2-11", "0.5 to 0.75 mm²"),
    B + "duflex-h05vv-f": ("083/003/122", "BS EN 50525-2-11", "0.75 to 4 mm²"),
    B + "duflex-h03v2v2-f": ("083/003/123", "BS EN 50525-2-11", "0.5 to 0.75 mm²"),
    B + "duflex-h05v2v2-f": ("083/003/123", "BS EN 50525-2-11", "0.75 to 4 mm²"),
}
# Cables without a submittal: {product slug: (what the certificates cover, last valid day)}. Each PDF was read on 24 December 2026:
# https://www.basec.org.uk/uploads/certificates/<number with dashes>.pdf (RR Kabel 186/001/026 and 037: the copies on rrkabel.com).
# Only pages that state the wire type; the single colour pages do not. Elsewedy is left out: its certificates ended on 4 November 2026.
_OMAN, _NCI, _RR, _RIYADH = "2027-10-22", "2028-01-04", "2029-07-03", "2027-02-19"
CERTIFIED = {
    "oman-s-core-cable-2-5mm-red": ("158/001/090, BS EN 50525-2-31, stranded H07V-R 1.5 to 1000 mm² and solid H07V-U 1.5 to 10 mm²", _OMAN),
    "oman-cables-lszh-single-core-wire-h07z": ("158/002/002, BS EN 50525-3-41, stranded H07Z-R 1.5 to 630 mm² and solid H07Z-U 1.5 to 10 mm²", _OMAN),
    "oman-armoured-cable-50mmx4c": ("158/001/107, BS 5467, 1 core 50 to 1000 mm², 2 to 4 core 1.5 to 400 mm², 5 core 1.5 to 70 mm²", _OMAN),
    "nci-s-core-wire-2-5mm-red-100yrd": ("172/001/023, BS EN 50525-2-31, stranded H07V-R 1.5 to 300 mm²", _NCI),
    "nci-lszh-single-core-wire-h07z": ("172/001/024, BS EN 50525-3-41, stranded H07Z-R 1.5 to 300 mm²", _NCI),
    "nci-armoured-cable-bs-5467-bs-6724": ("172/001/026 (BS 5467) and 172/001/025 (BS 6724), 1 core 50 to 1000 mm², 2 to 4 core 1.5 to 400 mm²", _NCI),
    "rr-s-core-2-5mm-red": ("186/001/026, BS EN 50525-2-31, stranded H07V-R 1.5 to 185 mm²", _RR),
    "rr-kabel-lszh-single-core-wire-6491b": ("186/001/036, BS EN 50525-3-41, stranded H07Z-R and flexible H07Z-K 1.5 to 120 mm², flexible H05Z-K 0.5 to 1 mm²", _RR),
    "rr-kabel-h05vv-f-flexible-cable": ("186/001/030, BS EN 50525-2-11, 2 to 5 core 0.75 to 4 mm²", _RR),
    "rr-kabel-armoured-cable-bs-5467": ("186/001/037, BS 5467, 1 core 50 to 400 mm², 2 to 4 core 1.5 to 400 mm²", _RR),
    "riyadh-lsf-s-core-4mm-red": ("242/001/003, BS EN 50525-3-41, stranded H07Z-R 1.5 to 400 mm²", _RIYADH),
}
DN = "Dubai and the Northern Emirates"
# file name start: restriction already stated in the submittal or found by tools/check_compliance.py
LIMITS = {
    "abb-kse340tpn": "in Abu Dhabi as isolator for motors, water heaters or air conditioning",
    "asmaco-": "in Dubai for structural facade glazing", "barton-": f"in {DN} under floor tiles",
    "belden-7965e": "in Dubai for fixed telecom cabling", "copeland-": "in the Northern Emirates without starting equipment",
    "decoduct-light-grade": f"in {DN}", "decoduct-medium-grade": f"in {DN}", "decoduct-pliable": f"in {DN} as the conduit system",
    "gewiss-gw40001": "outdoors on Dubai construction sites", "hattersley-": "in Dubai as isolation valve at sanitary fittings",
    "herz-": "in Dubai as balancing valve on hot water return", "hilti-": "for cable tray supports in Dubai villas",
    "himel-": "as safety isolating transformer", "jaquar-": "in Dubai for hand washbasins at the standard flow rate",
    "kedbrooke-": "in Dubai as the full conduit system",
    "legrand-0697": "as a general socket", "legrand-281125": "in any emirate as a general socket",
    "legrand-281123": "in any emirate as a general socket", "legrand-281111": f"in {DN} (single pole)",
    "legrand-281113": f"in {DN} (single pole)", "mk-essentials-13a-single-pole": f"in {DN}",
    "mpi-atlas-": "for hot water", "omron-k8ak-pm": "", "omron-k8ak-pw": "", "omron-k8dt-pz": "", "omron-k8dt-vs": "", "omron-k8dt-vw": "",
    "raktherm-pex-female": "in Dubai until WRAS or WRc approval is shown", "raktherm-ppr": "in Dubai until WRAS or WRc approval is shown",
    "siemens-5sx5216": "in Dubai for AC final circuits", "wiska-esskv": "in Abu Dhabi for armoured cable without an earth tag",
}
LIMITS = {k: v or f"in {DN} as the only under-voltage relay of AC units" for k, v in LIMITS.items()}
LIMITS["legrand-069711"] = ""   # weatherproof switch: the socket limit does not apply
PAINT = {"jotun-": ("CL17020457", "10 May 2027"), "national-": ("CL16020390", "31 August 2027"), "terraco-": ("CL17020519", "12 November 2027")}


def _first(table, name):
    hits = [k for k in table if name.startswith(k)]
    return table[max(hits, key=len)] if hits else None


def found(name):
    """What the public lists show for this PDF; empty when nothing was found."""
    out = []
    cable = name.startswith(("ducab-", "elsewedy-")) and not name.startswith("ducab-connect-")   # lugs are not on the cable list
    if cable and name.startswith("ducab-"):
        kind = ("instrumentation cables" if "bs-5308" in name else "control cables" if "control" in name or "auxiliary" in name
                else "3.3 kV cables" if "3-3kv" in name else "wires" if "duflex" in name or "wiring" in name else "LV cables")
        out.append(DM + kind)
    elif cable and "solar" not in name and "h1z2z2" not in name:
        out.append(DM + ("wires" if "wire" in name else "LV cables"))
    elif name.startswith("decoduct-") and "cement" not in name:
        out.append(DM + "PVC pipes and fittings")
    elif name.startswith("barton-"):
        out.append(DM + "galvanised steel conduits")
    elif (name.startswith(("mk-", "crabtree-")) and "data" not in name and "mv428" not in name) or name.startswith(
            ("legrand-2810", "legrand-2811", "legrand-0697")) and not name.startswith(("legrand-281165", "legrand-281162", "legrand-281147", "legrand-281148")):
        out.append(DM + "switches and sockets")
    if name.startswith(("furse-copperbond", "furse-copper-earth-plate")):
        out.append(DM + "earthing and lightning protection")
    c = _first(BASEC, name)
    if c and "3-3kv" not in name and "reduced-neutral" not in name:
        out.append(f"BASEC certificate {c[0]}, {c[1]}, {c[2]}, valid to June 2029")
    p = _first(PAINT, name)
    if p:
        out.append(f"Maker holds Dubai Municipality certificate {p[0]} (low-emitting paints and adhesives), valid to {p[1]}; this product is not named on the list")
    return out


def certificate(slug, today=None):
    """The BASEC line of a cable without a submittal; empty without proof and after the certificate ends."""
    text, until = CERTIFIED.get(slug, ("", ""))
    if (today or date.today()).isoformat() > until:
        return ""
    return f"BASEC certificate {text}, valid to {date.fromisoformat(until):%d %B %Y}".replace("valid to 0", "valid to ")


def limit(name):
    x = _first(LIMITS, name)
    return f"Not accepted {x}" if x else ""


def cell(name):
    """Plain text lines for the website; empty without proof, and empty for a product with a "not accepted" limit (owner's rules)."""
    if limit(name):    # a vendor list line alone would mislead here; the limit itself stays in the submittal PDF
        return []
    return [x for x in found(name) if "not named on the list" not in x]    # a company certificate alone is no proof for the product
