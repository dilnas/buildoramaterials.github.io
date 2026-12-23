"""Types of more makers, copied from the ordering lists in their documents (the submittal PDF of each product).
slug: (labels, {(one choice per label): type code}, the type selected at first). Read by product_options.py."""

MAKER_TYPES = {}


def _add(slug, labels, types, first):
    MAKER_TYPES[slug] = (labels, types, first)


def _coil(v):                                    # "24 VAC" is printed AC24 in some type codes
    return v[-2:] + v.split()[0]


# --- Omron -------------------------------------------------------------------------------------------------
_add("omron-j7tc-thermal-overload-relay", ["Setting range"], {(f"{r} A",): f"J7TC-01-{c}" for r, c in (
    ("0.1-0.15", "E15"), ("0.13-0.2", "E20"), ("0.18-0.27", "E27"), ("0.24-0.36", "E36"), ("0.34-0.52", "E52"), ("0.48-0.72", "E72"),
    ("0.64-0.96", "E96"), ("0.8-1.2", "1E2"), ("0.95-1.45", "1E4"), ("1.1-1.65", "1E6"), ("1.4-2.1", "2E1"), ("1.7-2.6", "2E6"),
    ("2.2-3.4", "3E4"), ("2.8-4.2", "4E2"), ("4-6", "6"), ("5-7.5", "7E5"), ("6-9", "9"), ("7-10.5", "10"), ("9-13", "13"))}, "J7TC-01-6")
_add("omron-g3na-solid-state-relay", ["Load voltage", "Load current", "Input"], {
    (load, f"{a} A", i): f"G3NA-{p}{a:02d}B-UTU{'-2' if a in two else ''} {c}"
    for load, p, amps, two in (("24 to 240 VAC", "2", (5, 10, 20, 25, 40, 50, 75, 90), (75, 90)),
                               ("200 to 480 VAC", "4", (10, 20, 25, 40, 50, 75, 90), (25, 40, 50, 75, 90)), ("5 to 200 VDC", "D2", (10,), ()))
    for a in amps for i, c in (("5 to 24 VDC", "DC5-24"), ("100 to 240 VAC", "AC100-240"))}, "G3NA-240B-UTU DC5-24")
_add("omron-g7z-power-relay-40a", ["Contacts", "Auxiliary contacts", "Coil"], {
    (k, x, v): f"G7Z-{c}{y} {v}" for k, c in (("4NO", "4A"), ("3NO + 1NC", "3A1B"), ("2NO + 2NC", "2A2B"))
    for x, y in (("None", ""), ("2NO", "-20Z-R"), ("1NO + 1NC", "-11Z-R"), ("2NC", "-02Z-R")) for v in ("12 VDC", "24 VDC")}, "G7Z-4A 24 VDC")
_add("omron-g7sa-safety-relay-forcibly-guided-contacts", ["Contacts", "Coil"], {
    (k, f"{v} VDC"): f"G7SA-{c} {v} VDC" for k, c in (("3NO + 1NC", "3A1B"), ("2NO + 2NC", "2A2B"), ("5NO + 1NC", "5A1B"), ("4NO + 2NC", "4A2B"), ("3NO + 3NC", "3A3B"))
    for v in (12, 18, 21, 24, 48, 110)}, "G7SA-3A1B 24 VDC")
_add("omron-g9sa-safety-relay-unit", ["Unit", "Supply"], {
    **{(u, v): f"G9SA-{c} {v}" for u, c in (("Emergency stop, 3NO", "301"), ("Emergency stop, 5NO", "501"), ("OFF-delay up to 7.5 s", "321-T075"),
        ("OFF-delay up to 15 s", "321-T15"), ("OFF-delay up to 30 s", "321-T30"), ("Two-hand controller", "TH301")) for v in ("24 VAC/VDC", "100 to 240 VAC")},
    **{(u, "Expansion unit: no choice"): f"G9SA-{c}" for u, c in (("Expansion unit, 3NO", "EX301"), ("Expansion unit, OFF-delay up to 7.5 s", "EX031-T075"),
        ("Expansion unit, OFF-delay up to 15 s", "EX031-T15"), ("Expansion unit, OFF-delay up to 30 s", "EX031-T30"))}}, "G9SA-301 24 VAC/VDC")
_add("omron-g9sb-slim-safety-relay-unit", ["Type"], {(t,): f"G9SB-{c}" for t, c in (
    ("2NO, auto-reset, 2 channels, inverse input", "2002-A"), ("2NO, auto-reset, 1 or 2 channels, + common input", "200-B"),
    ("2NO, manual-reset, 2 channels, inverse input", "2002-C"), ("2NO, manual-reset, 1 or 2 channels, + common input", "200-D"),
    ("3NO, 24 VDC, direct breaking", "3010"),
    ("3NO + 1NC, auto-reset, 2 channels, inverse input", "3012-A"), ("3NO + 1NC, auto-reset, 1 or 2 channels, + common input", "301-B"),
    ("3NO + 1NC, manual-reset, 2 channels, inverse input", "3012-C"), ("3NO + 1NC, manual-reset, 1 or 2 channels, + common input", "301-D"))}, "G9SB-2002-A")
_add("omron-g2r-s-plug-in-relay", ["Poles", "Version", "Coil"], {
    (p, t, v): f"G2R-{n}-S{c} {v} (S)" for p, n in (("1 pole, 10 A", 1), ("2 poles, 5 A", 2))
    for t, c, ac in (("General-purpose", "", 1), ("LED indicator", "N", 1), ("LED indicator, test button", "NI", 1),
                     ("Diode", "D", 0), ("LED indicator, diode", "ND", 0), ("LED indicator, diode, test button", "NDI", 0))
    for v in [f"{x} VAC" for x in (24, 48, 110, 120, 230, 240)] * ac + [f"{x} VDC" for x in (6, 12, 24, 48)]}, "G2R-1-SN 24 VDC (S)")
_add("omron-j7kca-contactor-relay", ["Contacts", "Coil"], {
    (k, v): f"J7KCA-{c} {_coil(v)}" for k, c in (("4NO", 40), ("3NO + 1NC", 31), ("2NO + 2NC", 22))
    for v in [f"{x} VAC" for x in (24, 48, 100, 110, 120, 200, 220, 230, 240, 380, 400, 440, 500)]
    + [f"{x} VDC" for x in (12, 24, 48, 60, 100, 110, 120, 200, 210, 220)]}, "J7KCA-22 AC230")
_add("omron-g2rv-sl-slim-relay-6mm", ["Terminals", "Type", "Input voltage"], {
    (t, k, v): f"G2RV-SL{n + d}{s} {v}" for t, n in (("Screw", 700), ("Push-in", 500))
    for k, d, s, volts in (("Standard", 0, "", None), ("Standard, test switch", 1, "", ("24 VDC", "24 VAC/DC")), ("Input type", 0, "-AP", None))
    for v in volts or ("12 VDC", "24 VDC", "24 VAC/DC", "48 VAC/DC", "110 VAC", "230 VAC")}, "G2RV-SL700 24 VDC")
_add("omron-g6d-f4pu-g3dz-f4pu-terminal-relay", ["Output", "Terminals", "Coil / input"], {
    (o, t, v): f"{c}-F4{s} {v}" for o, c in (("Mechanical relay", "G6D"), ("Power MOS FET relay", "G3DZ"))
    for t, s in (("Push-In Plus", "PU"), ("Screw", "B")) for v in ("12 VDC", "24 VDC")}, "G6D-F4PU 24 VDC")
_add("omron-g70v-io-relay-terminal-16-points", ["Function", "Connector side", "Common"], {
    (f, k, t): f"G70V-{c}16P{p}{s if t != 'Not connected' else ''}"
    for f, c, s, joined, commons in (("Input", "SID", "-C16", "16 points connected", ("NPN (- common)", "PNP (+ common)")),
                                     ("Output", "SOC", "-C4", "Every 4 points connected", ("NPN (+ common)", "PNP (- common)")))
    for k, p in zip(commons, ("", "-1")) for t in ("Not connected", joined)}, "G70V-SOC16P")
_add("omron-zen-v2-programmable-relay", ["Type", "I/O points", "Supply and output"], {
    (t, f"{io} I/O", o): f"ZEN-{size}C{n}{c}-V2"
    for t, n, sizes, tr in (("Standard, LCD", 1, ((10, 10), (20, 20)), 1), ("LED type, no display", 2, ((10, 10), (20, 20)), 1),
                            ("Economy, no expansion", 3, ((10, 10), (20, 20)), 0), ("Communications type", 4, ((9, 10),), 0))
    for io, size in sizes for o, c in (("100 to 240 VAC, relay", "AR-A"), ("12 to 24 VDC, relay", "DR-D"), ("12 to 24 VDC, transistor", "DT-D"))[:2 + tr]}, "ZEN-10C1AR-A-V2")
_add("omron-e2q5-square-proximity-sensor", ["Sensing distance", "Output", "Contact"], {
    (d, o, k): f"E2Q5-N{c}{p}{n}-M1" for d, c in (("20 mm, shielded", "20"), ("40 mm, non-shielded", "40M"))
    for o, p in (("PNP", "F"), ("NPN", "E")) for k, n in (("NO", 1), ("NO + NC", 3))}, "E2Q5-N20F1-M1")
_add("omron-e2q6-rectangular-proximity-sensor", ["Sensing distance", "Output"], {
    (d, o): f"E2Q6-N{c}{p}3-H" for d, c in (("20 mm, shielded", "20"), ("30 mm, unshielded", "30M")) for o, p in (("PNP", "F"), ("NPN", "E"))}, "E2Q6-N20F3-H")
_add("omron-e2s-super-compact-square-proximity-sensor", ["Sensing surface", "Sensing distance", "Output", "Contact"], {
    (f, d, o, k): f"E2S-{a}{b}{n + i} 1M" for f, a in (("Top", "W"), ("Front", "Q")) for d, b in (("1.6 mm", 1), ("2.5 mm", 2))
    for o, n in (("PNP, 3-wire", 5), ("NPN, 3-wire", 3), ("DC 2-wire", 1)) for i, k in enumerate(("NO", "NC"))}, "E2S-W15 1M")
_add("omron-e2v-all-metal-proximity-sensor", ["Size and sensing distance", "Connection", "Output", "Contact"], {
    (f"{m}, {x} mm", c, o, k): f"E2V-X{x}{p}{n}{s}"
    for m, x, far in (("M12", 2, 0), ("M12", 4, 1), ("M18", 5, 0), ("M18", 8, 1), ("M30", 10, 0), ("M30", 15, 1))
    for c, s, only_no in (("Pre-wired, 2 m", " 2M", 0), ("M12 connector", "-M1", 0), ("M12 pre-wired connector, 0.3 m", "-M1TJ 0.3M", 1))[:3 if far else 1]
    for o, p in (("PNP", "B"), ("NPN", "C")) for k, n in (("NO", 1), ("NC", 2))[:1 if only_no else 2]}, "E2V-X2B1 2M")
_add("omron-e2a-cylindrical-proximity-sensor", ["Size and sensing distance", "Barrel", "Connection", "Output", "Contact"], {
    (f"{m}, {int(d)} mm, {'shielded' if h == 'S' else 'non-shielded'}", b, c, o, k): f"E2A-{body}{m[1:].zfill(2)}{x}{h}{d}-{w}-{p}{n}{' 2M' if w == 'WP' else ''}"
    for m, h, d, barrels in (("M8", "S", "02", "KL"), ("M8", "N", "04", "KL"), ("M12", "S", "04", "KL"), ("M12", "N", "08", "KL"), ("M18", "S", "08", "KL"),
                             ("M18", "N", "16", "KL"), ("M30", "S", "15", "KL"), ("M30", "N", "20", "K"), ("M30", "N", "30", "L"))
    for b, x in (("Short", "K"), ("Long", "L")) if x in barrels
    for c, w, body in ((("Pre-wired 2 m, stainless steel", "WP", "S"), ("M12 connector, stainless steel", "M1", "S"), ("M12 connector, brass", "M1", "M"),
                        ("M8 connector, stainless steel", "M5", "S")) if m == "M8" else (("Pre-wired 2 m, brass", "WP", "M"), ("M12 connector, brass", "M1", "M")))
    for o, p in (("PNP", "B"), ("NPN", "C")) for k, n in (("NO", 1), ("NC", 2))}, "E2A-M12KS04-WP-B1 2M")
_add("omron-e2e-small-diameter-proximity-sensor", ["Size and sensing distance", "Connection", "Output", "Contact"], {
    (f"{m}, {d} mm, {h}", c, o, k): f"E2E-{x}-{w}-{p}{n}{s}"
    for m, d, h, x, conns in (
        ("3 mm dia.", "0.8", "shielded", "C03SR8", "WJ"), ("4 mm dia.", "1.2", "shielded", "C04S12", "WJM"), ("5.4 mm dia.", "1", "shielded", "C05S01", "W"),
        ("6.5 mm dia.", "2", "shielded", "C06S02", "WJM"), ("M4", "0.8", "shielded", "S04SR8", "WJ"), ("M5", "1.2", "shielded", "S05S12", "WJM"),
        ("3 mm dia.", "2", "unshielded", "C03N02", "WJ"), ("4 mm dia.", "3", "unshielded", "C04N03", "WJM"), ("6.5 mm dia.", "4", "unshielded", "C06N04", "WJM"),
        ("M4", "2", "unshielded", "S04N02", "WJ"), ("M5", "3", "unshielded", "S05N03", "WJM"))
    for c, w, s in (("Pre-wired, 2 m", "WC", " 2M"), ("Pre-wired, 5 m", "WC", " 5M"), ("M8 pre-wired connector, 0.3 m", "CJ", " 0.3M"), ("M8 connector", "MC", ""))
    if {"WC": "W", "CJ": "J", "MC": "M"}[w] in conns
    for o, p in (("PNP", "B"), ("NPN", "C")) for k, n in (("NO", 1), ("NC", 2))}, "E2E-S05S12-WC-B1 2M")
_add("omron-e2em-extended-range-proximity-sensor", ["Size and sensing distance", "Output", "Connection", "Contact"], {
    (t, o, c, k): f"E2EM-X{x}{p}{n}{s}"
    for t, x, two, three in (("M8, 2 mm, shielded", "2", 0, 1), ("M12, 4 mm, shielded", "4", 1, 1), ("M18, 8 mm, shielded", "8", 1, 1), ("M30, 15 mm, shielded", "15", 1, 1),
                             ("M18, 16 mm, unshielded", "16M", 1, 0), ("M30, 30 mm, unshielded", "30M", 1, 0))
    for o, p, c, s, ok in (("PNP, 3-wire", "B", "Pre-wired", "", three), ("PNP, 3-wire", "B", "Connector", "-M1", three), ("NPN, 3-wire", "C", "Pre-wired", "", three),
                           ("NPN, 3-wire", "C", "Connector", "-M1", three), ("DC 2-wire", "X", "Pre-wired", "", two)) if ok
    for k, n in (("NO", 1), ("NC", 2))}, "E2EM-X4B1")
_add("omron-e3fc-stainless-steel-photoelectric-sensor", ["Type", "Output", "Connection"], {
    (t, o, c): f"E3FC-{x}{p}{n}{y}{s}" for t, x, y in (("Through-beam, 20 m", "T", 1), ("Retro-reflective, 0.1 to 4 m", "R", 1),
        ("Diffuse-reflective, 300 mm, red light", "D", 2), ("Diffuse-reflective, 1 m, red light", "D", 3), ("Diffuse-reflective, 300 mm, infrared", "D", 5),
        ("Diffuse-reflective, 1 m, infrared", "D", 6), ("Background suppression, 100 mm", "L", 1), ("Background suppression, 200 mm", "L", 2),
        ("Transparent objects, 100 to 500 mm", "B", 1))
    for o, p in (("PNP", "P"), ("NPN", "N")) for c, n, s in (("Pre-wired, 2 m", 1, " 2M"), ("M12 connector", 2, ""))}, "E3FC-DP12 2M")
_add("omron-e3t-ultracompact-photoelectric-sensor", ["Type", "Output", "Operation"], {
    (t, o, k): f"E3T-{x}{n + i}{s} 2M" for t, x, s, modes in (
        *((f"Through-beam {d}, {'side view' if b == 'S' else 'flat'}, {light}{', M3 mounting' if m else ''}", f"{b}T{r}", m + f, "LD")
          for b, m, ds in (("S", "", (("2 m", 3), ("1 m", 1), ("300 mm", 2))), ("F", "", (("500 mm", 1), ("300 mm", 2))), ("S", "M", (("1 m", 1), ("300 mm", 2))))
          for f, light in (("", "red light"), ("F", "infrared")) for d, r in ds),
        ("Retro-reflective, 200 mm with E39-R4", "SR4", "", "LD"),
        *((f"{t}, M3 mounting" if m else t, x, m, "LD") for m in ("", "M") for t, x in (("Diffuse-reflective, 5 to 30 mm", "FD1"),
          ("Limited-reflective, 5 to 15 mm", "SL1"), ("Limited-reflective, 5 to 30 mm", "SL2"))),
        ("Background suppression, 1 to 15 mm", "FL1", "", "LD"), ("Background suppression, 1 to 30 mm", "FL2", "", "LD"),
        ("Cylindrical, through-beam, 1 m", "CT1", "", "D"), ("Cylindrical, through-beam, 500 mm", "CT2", "S", "D"), ("Cylindrical, diffuse, 3 to 50 mm", "CD1", "", "L"))
    for o, n in (("PNP", 3), ("NPN", 1)) for i, k in enumerate(("Light-ON", "Dark-ON")) if k[0] in modes}, "E3T-ST13 2M")
_add("omron-e2fm-stainless-steel-proximity-sensor", ["Size", "Output", "Connection"], {
    (m, o, c): f"E2FM-X{x}{s}" for m, x in (("M8, 1.5 mm", "1R5"), ("M12, 2 mm", "2"), ("M18, 5 mm", "5"), ("M30, 10 mm", "10"))
    for o, c, s in (("PNP, NO", "Pre-wired, 2 m", "B1 2M"), ("PNP, NO", "M12 connector", "B1-M1"), ("NPN, NO", "Pre-wired, 2 m", "C1 2M"),
                    ("NPN, NO", "M12 connector", "C1-M1"), ("DC 2-wire, NO", "Pre-wired, 2 m", "D1 2M"), ("DC 2-wire, NO", "M12 pre-wired connector, 0.3 m", "D1-M1TGJ 0.3M"),
                    ("DC 2-wire, NO, no polarity", "M12 pre-wired connector, 0.3 m", "D1-M1TGJ-T 0.3M"))
    if not (x == "1R5" and s.endswith("-T 0.3M"))}, "E2FM-X2B1 2M")
_add("omron-e3as-hl-cmos-laser-photoelectric-sensor", ["Setting range", "Beam", "Output", "Connection"], {
    (d, b, o, c): f"E3AS-HL{r}{l}M{p}{s}" for d, r in (("35 to 150 mm", 150), ("35 to 500 mm", 500)) for b, l in (("Spot", ""), ("Line", "L"))
    for o, p in (("PNP, IO-Link", "T"), ("NPN", "N"))
    for c, s in (("Pre-wired, 2 m", " 2M"), ("Pre-wired, 5 m", " 5M"), ("M8 connector", " M3"), ("M8 pre-wired connector, 0.3 m", "-M3J 0.3M"),
                 ("M12 pre-wired connector, 0.3 m", "-M1TJ 0.3M"))}, "E3AS-HL500MT 2M")
_add("omron-zx1-laser-displacement-sensor", ["Measurement range", "Output", "Connection"], {
    (f"{r} ±{t} mm", o, c): f"ZX1-LD{r}A{p}{s}" for r, t in ((50, 10), (100, 35), (300, 150), (600, 400)) for o, p in (("PNP", 8), ("NPN", 6))
    for c, s in (("Pre-wired, 2 m", "1 2M"), ("Pre-wired, 5 m", "1 5M"), ("Pre-wired connector, 0.5 m", "6 0.5M"))}, "ZX1-LD100A81 2M")
_add("omron-sr201a-safety-monitoring-relay", ["Supply"], {("24 VAC/DC",): "SR201A01", ("110 VAC",): "SR201A02"}, "SR201A01")
_add("omron-e3k-long-range-ac-dc-photoelectric-sensor", ["Type"], {("Retroreflective, 10 m",): "E3K-R10K4", ("Diffuse reflective, 2 m",): "E3K-D2K4"}, "E3K-R10K4")
_AK = (("24 VAC/DC", "24VAC/DC"), ("100 to 240 VAC", "100-240VAC"))
_add("omron-k8ak-th-temperature-monitoring-relay", ["Input", "Supply"], {(t, v): f"K8AK-TH{c} {w}" for t, c in (
    ("Thermocouple or platinum, 1° steps", "11S"), ("Thermocouple, 10° steps", "12S")) for v, w in _AK}, "K8AK-TH11S 100-240VAC")
_add("omron-k8ak-as-single-phase-current-relay", ["Setting range", "Supply"], {(t, v): f"K8AK-AS{n} {w}" for n, t in enumerate(
    ("2 to 500 mA AC/DC", "0.1 to 8 A AC/DC", "10 to 200 A AC, with CT"), 1) for v, w in _AK}, "K8AK-AS2 100-240VAC")
for _s, _first in (("omron-k8dt-as-current-monitoring-relay", "K8DT-AS2CA"), ("omron-k8dt-aw-current-monitoring-relay", "K8DT-AW2CA"),
                   ("omron-k8dt-vs-voltage-monitoring-relay", "K8DT-VS3CA"), ("omron-k8dt-vw-over-under-voltage-relay", "K8DT-VW3CA")):
    _ranges = {2: "1 to 150 V AC/DC", 3: "20 to 600 V AC/DC"} if "-V" in _first else {1: "2 to 500 mA AC/DC", 2: "0.1 to 5 A AC/DC", 3: "10 to 200 A AC, with CT"}
    _add(_s, ["Setting range", "Supply", "Output"], {(t, v, o): f"{_first[:7]}{n}{x}{y}" for n, t in _ranges.items()
         for v, y in (("24 VAC/DC", "D"), ("100 to 240 VAC", "A")) for o, x in (("Relay, SPDT", "C"), ("Transistor, NPN", "T"))}, _first)
_V3 = {1: "200 to 240 VAC, 3-wire", 2: "380 to 480 VAC, 3-wire"}
_add("omron-k8dt-pz-three-phase-voltage-asymmetry-relay", ["Rated input", "Output"], {
    (v, o): f"K8DT-PZ{n}{c}N" for n, v in _V3.items() for o, c in (("Relay, SPDT", "C"), ("Transistor, NPN", "T"))}, "K8DT-PZ2CN")
_add("omron-k8ds-pa-asymmetry-phase-loss-relay", ["Rated input"], {(v,): f"K8DS-PA{n}" for n, v in _V3.items()}, "K8DS-PA2")
for _s, _c in (("omron-k8ak-pm-three-phase-voltage-phase-relay", "K8AK-PM"), ("omron-k8ak-pw-three-phase-voltage-relay", "K8AK-PW")):
    _add(_s, ["Rated input"], {("200 to 240 VAC 3-wire, 115 to 138 VAC 4-wire",): _c + "1", ("380 to 480 VAC 3-wire, 220 to 277 VAC 4-wire",): _c + "2"}, _c + "2")

# --- Gewiss ------------------------------------------------------------------------------------------------
_add("gewiss-44-ce-apta-junction-box", ["Size", "Colour"], {
    (s, c): f"GW{n}{x}" for s, n, k in (("88 x 57 x 51 mm", 44902, "K"), ("88 x 88 x 51 mm", 44903, "K"), ("108 x 108 x 58 mm", 44904, "N"))
    for c, x in (("Grey", k + "K"), ("Black", k + "BK"), ("White", k + "WK"))}, "GW44903KK")
_add("gewiss-90-am-switch-disconnector", ["Poles", "Rated current"], {
    ("2P", "40 A"): "GW96182", ("2P", "63 A"): "GW96183", ("4P", "40 A"): "GW96192", ("4P", "63 A"): "GW96193", ("4P", "80 A"): "GW96194"}, "GW96193")
_add("gewiss-90-rcd-type-f", ["Type", "Rated current"], {
    **{(t, f"{a} A"): f"GWD{n + 4 * i}" for t, n in (("RCCB, 2P", 4261), ("RCCB, 4P", 4281)) for i, a in enumerate((25, 40, 63))},
    **{(t, f"{a} A"): f"GW{n + i}" for t, n in (("RCBO 2P, 6 kA, curve B", 95975), ("RCBO 2P, 6 kA, curve C", 95935),
       ("RCBO 2P, 10 kA, curve B", 95965), ("RCBO 2P, 10 kA, curve C", 95955)) for i, a in enumerate((6, 10, 16, 20, 25, 32, 13))}}, "GWD4265")

# --- Decoduct ----------------------------------------------------------------------------------------------
_MM = {2: "20 mm", 3: "25 mm", 4: "32 mm", 5: "38 mm", 6: "50 mm"}
_WB = ("White", "Black")
for _s, _c in (("decoduct-medium-grade-conduit", "DCH"), ("decoduct-light-grade-conduit", "DCL")):
    _add(_s, ["Size", "Colour"], {(d, c): f"{_c} {n}, {c.lower()}" for n, d in _MM.items() for c in _WB}, _c + " 2, white")
_add("decoduct-pliable-corrugated-conduit-light-gauge", ["Size", "Colour"], {(_MM[n], c): f"DPL {n}, {c.lower()}" for n in (2, 3) for c in _WB + ("Grey",)}, "DPL 2, white")
_add("decoduct-conduit-normal-bends", ["Type", "Size", "Colour"], {
    (t, _MM[n], c): f"{k} {n}, {c.lower()}" for t, k, ns in (("Slip type", "DLB", (2, 3, 4, 5, 6)), ("Heavy gauge", "DHB", (2, 3, 4, 5, 6))) for n in ns for c in _WB}, "DLB 2, white")
_add("decoduct-circular-junction-boxes", ["Type", "Size", "Colour"], {
    **{(t, _MM[n], c): f"{k} {n}, {c.lower()}" for t, k in (("Terminal, one way", "DJO"), ("Through, two way", "DJT"), ("Angle, two way", "DJA"), ("U, two way", "DJU"),
       ("Y, three way", "DJY"), ("H, four way", "DJH"), ("Loop-in box", "DLI")) for n in (2, 3) for c in _WB},
    **{("Lid", "66 mm", c): f"DLC 1, {c.lower()}" for c in _WB}}, "DJT 2, white")
_add("decoduct-spacer-bar-saddles-and-spring-clips", ["Type", "Size", "Colour"], {
    (t, _MM[n], c): f"{k}{n}, {c.lower()}" for t, k, ns in (("Spacer bar saddle", "DSB ", (2, 3, 4, 5, 6)), ("Round spring clip", "DRC", (2, 3))) for n in ns for c in _WB}, "DSB 2, white")

# --- Furse -------------------------------------------------------------------------------------------------
_add("furse-copperbond-earth-rod", ["Rod, threaded"], {(f"{d} inch, {n} mm",): c for d, rods in (
    ("1/2", "RB105 1200 RB110 1500 RB115 1800 RB125 2400"), ("5/8", "RB205-FU 1200 RB210 1500 RB215 1800 RB220-FU 2100 RB225 2400 RB235 3000"),
    ("3/4", "RB305 1200 RB310 1500 RB315 1800 RB320-FU 2100 RB325 2400 RB335 3000")) for c, n in zip(rods.split()[::2], rods.split()[1::2])}, "RB210")
_add("furse-copper-earth-plate-and-lattice-mat", ["Type"], {(t,): c for t, c in (
    ("Plate, 600 x 600 x 1.5 mm", "PE005"), ("Plate, 600 x 600 x 3 mm", "PE010"), ("Plate, 900 x 900 x 1.5 mm", "PE015"), ("Plate, 900 x 900 x 3 mm", "PE020"),
    ("Lattice mat, 600 x 600 x 3 mm", "PE110"), ("Lattice mat, 900 x 900 x 3 mm", "PE120"))}, "PE010")
_add("furse-esp-240t1l-surge-protection-device", ["Impulse current", "Earthing system"], {
    (f"{k} kA", e): f"ESP 240T1L/{k}/{e}" for k in ("12.5", "7") for e in ("TNS", "TNC", "TT")}, "ESP 240T1L/12.5/TNS")

# --- Other makers ------------------------------------------------------------------------------------------
_add("bicc-components-bct-se-copper-lugs", ["Conductor size"], {("95 mm²",): "BCT-SE-95-12", ("150 mm²",): "BCT-SE-150-12", ("300 mm²",): "BCT-SE-300-12", ("630 mm²",): "BCT-SE-630-16"}, "BCT-SE-95-12")
_add("r-stahl-8265-ex-d-enclosures-light-metal", ["Size (L x W x H)"], {(f"{d} mm",): f"8265/0{n}" for n, d in enumerate(
    ("125 x 125 x 132", "155 x 155 x 132", "195 x 195 x 172", "236 x 236 x 227", "285 x 285 x 230", "335 x 335 x 281"), 1)}, "8265/01")
_add("legrand-keor-mod-plus-modular-ups", ["Power"], {("420 kW",): "311412", ("600 kW",): "311413"}, "311412")
_add("obo-bettermann-dug-350-v-movable-mounting-lid", ["Type"], {("For cassettes of size 4",): "DUG 350 V4, 7400506", ("For cassettes of size 9",): "DUG 350 V9, 7400514"}, "DUG 350 V4, 7400506")
_add("bosch-t-118-a-jigsaw-blade-metal", ["Pack"], {(f"Pack of {n}",): c for n, c in ((3, "2 608 631 507"), (5, "2 608 631 013"), (25, "2 608 638 470"), (100, "2 608 631 964"))}, "2 608 631 013")
_add("barton-galvanised-conduit-bends-and-couplings", ["Type", "Size"], {
    (t, s): f"{c}, {s}" for t, c in (("Normal bend", "R141"), ("Solid coupling", "R101")) for s in ("20 mm", "25 mm")}, "R141, 20 mm")

# Batch 043B: Gewiss, Legrand, Weidmüller
_add("gewiss-70-rt-hp-rotary-isolator", ["Version", "Rated current", "Poles"], {(v, a, x.split(":")[0]): x.split(":")[1] for v, a, c in (
    ('Plastic box, black knob', '16 A', '2P:GW70401P 3P:GW70402P 3P+N:GW70402NP 4P:GW70403P 6P:GW70601P 8P:GW70621P'),
    ('Plastic box, black knob', '25 A', '2P:GW70416P 3P:GW70417P 3P+N:GW70417NP 4P:GW70418P 6P:GW70602P 8P:GW70622P'),
    ('Plastic box, black knob', '32 A', '2P:GW70404P 3P:GW70405P 3P+N:GW70405NP 4P:GW70406P 6P:GW70603P 8P:GW70623P'),
    ('Plastic box, black knob', '40 A', '2P:GW70413P 3P:GW70414P 3P+N:GW70414NP 4P:GW70415P 6P:GW70604P 8P:GW70624P'),
    ('Plastic box, black knob', '63 A', '3P:GW70407P 3P+N:GW70407NP 4P:GW70408P 6P:GW70605P 8P:GW70625P'),
    ('Plastic box, black knob', '80 A', '3P:GW70419P 3P+N:GW70419NP 4P:GW70420P'),
    ('Plastic box, black knob', '100 A', '3P:GW70421P 3P+N:GW70421NP 4P:GW70422P 6P:GW70607P 8P:GW70627P'),
    ('Plastic box, black knob', '125 A', '3P:GW70423P 3P+N:GW70423NP 4P:GW70424P'),
    ('Plastic box, black knob', '160 A', '3P:GW70425P 3P+N:GW70425NP 4P:GW70426P'),
    ('Plastic box, red emergency knob', '16 A', '2P:GW70431P 3P:GW70432P 3P+N:GW70432NP 4P:GW70433P 6P:GW70641P 8P:GW70661P'),
    ('Plastic box, red emergency knob', '25 A', '2P:GW70486P 3P:GW70487P 3P+N:GW70487NP 4P:GW70488P 6P:GW70642P 8P:GW70662P'),
    ('Plastic box, red emergency knob', '32 A', '2P:GW70434P 3P:GW70435P 3P+N:GW70435NP 4P:GW70436P 6P:GW70643P 8P:GW70663P'),
    ('Plastic box, red emergency knob', '40 A', '2P:GW70441P 3P:GW70442P 3P+N:GW70442NP 4P:GW70443P 6P:GW70644P 8P:GW70664P'),
    ('Plastic box, red emergency knob', '63 A', '3P:GW70437P 3P+N:GW70437NP 4P:GW70438P 6P:GW70645P 8P:GW70665P'),
    ('Plastic box, red emergency knob', '80 A', '3P:GW70489P 3P+N:GW70489NP 4P:GW70490P'),
    ('Plastic box, red emergency knob', '100 A', '3P:GW70491P 3P+N:GW70491NP 4P:GW70492P 6P:GW70647P 8P:GW70667P'),
    ('Plastic box, red emergency knob', '125 A', '3P:GW70493P 3P+N:GW70493NP 4P:GW70494P'),
    ('Plastic box, red emergency knob', '160 A', '3P:GW70495P 3P+N:GW70495NP 4P:GW70496P'),
    ('Aluminium box, black knob', '16 A', '2P:GW70301M 3P:GW70302M 3P+N:GW70302NM 4P:GW70303M 6P:GW70801M 8P:GW70821M'),
    ('Aluminium box, black knob', '25 A', '2P:GW70316M 3P:GW70317M 3P+N:GW70317NM 4P:GW70318M 6P:GW70802M 8P:GW70822M'),
    ('Aluminium box, black knob', '32 A', '2P:GW70304M 3P:GW70305M 3P+N:GW70305NM 4P:GW70306M 6P:GW70803M 8P:GW70823M'),
    ('Aluminium box, black knob', '40 A', '2P:GW70313M 3P:GW70314M 3P+N:GW70314NM 4P:GW70315M 6P:GW70804M 8P:GW70824M'),
    ('Aluminium box, black knob', '40 A, large box', '2P:GW70901M 3P:GW70902M 3P+N:GW70902NM 4P:GW70903M'),
    ('Aluminium box, black knob', '63 A', '3P:GW70307M 3P+N:GW70307NM 4P:GW70308M 6P:GW70805M 8P:GW70825M'),
    ('Aluminium box, black knob', '80 A', '3P:GW70319M 3P+N:GW70319NM 4P:GW70320M'),
    ('Aluminium box, black knob', '100 A', '3P:GW70321M 3P+N:GW70321NM 4P:GW70322M 6P:GW70807M 8P:GW70827M'),
    ('Aluminium box, black knob', '125 A', '3P:GW70323M 3P+N:GW70323NM 4P:GW70324M'),
    ('Aluminium box, black knob', '160 A', '3P:GW70325M 3P+N:GW70325NM 4P:GW70326M'),
    ('Aluminium box, red emergency knob', '16 A', '2P:GW70331M 3P:GW70332M 3P+N:GW70332NM 4P:GW70333M 6P:GW70841M 8P:GW70861M'),
    ('Aluminium box, red emergency knob', '25 A', '2P:GW70386M 3P:GW70387M 3P+N:GW70387NM 4P:GW70388M 6P:GW70842M 8P:GW70862M'),
    ('Aluminium box, red emergency knob', '32 A', '2P:GW70334M 3P:GW70335M 3P+N:GW70335NM 4P:GW70336M 6P:GW70843M 8P:GW70863M'),
    ('Aluminium box, red emergency knob', '40 A', '2P:GW70341M 3P:GW70342M 3P+N:GW70342NM 4P:GW70343M 6P:GW70844M 8P:GW70864M'),
    ('Aluminium box, red emergency knob', '40 A, large box', '2P:GW70931M 3P:GW70932M 3P+N:GW70932NM 4P:GW70933M'),
    ('Aluminium box, red emergency knob', '63 A', '3P:GW70337M 3P+N:GW70337NM 4P:GW70338M 6P:GW70845M 8P:GW70865M'),
    ('Aluminium box, red emergency knob', '80 A', '3P:GW70389M 3P+N:GW70389NM 4P:GW70390M'),
    ('Aluminium box, red emergency knob', '100 A', '3P:GW70391M 3P+N:GW70391NM 4P:GW70392M 6P:GW70847M 8P:GW70867M'),
    ('Aluminium box, red emergency knob', '125 A', '3P:GW70393M 3P+N:GW70393NM 4P:GW70394M'),
    ('Aluminium box, red emergency knob', '160 A', '3P:GW70395M 3P+N:GW70395NM 4P:GW70396M'),
    ('For boards, door knob and shaft', '16 A', '2P:GW70001 3P:GW70002 4P:GW70003'),
    ('For boards, door knob and shaft', '25 A', '3P:GW70052 4P:GW70053'),
    ('For boards, door knob and shaft', '32 A', '2P:GW70004 3P:GW70005 4P:GW70006'),
    ('For boards, door knob and shaft', '40 A', '3P:GW70055 4P:GW70056'),
    ('For boards, door knob and shaft', '63 A', '3P:GW70007 4P:GW70008'),
    ('For boards, door knob and shaft', '80 A', '3P:GW70058 4P:GW70059'),
    ('For boards, door knob and shaft', '100 A', '3P:GW70061 4P:GW70062'),
    ('For boards, door knob and shaft', '125 A', '3P:GW70064 4P:GW70065'),
    ('For boards, door knob and shaft', '160 A', '3P:GW70067 4P:GW70068'),
    ('For boards, door knob and shaft', '200 A', '3P:GW70070 4P:GW70071'),
    ('For boards, door knob and shaft', '250 A', '3P:GW70073 4P:GW70074'),
    ('For boards, door knob and shaft', '315 A', '3P:GW70076 4P:GW70077'),
    ('For boards, door knob and shaft', '400 A', '3P:GW70079 4P:GW70080'),
    ('For boards, door knob and shaft', '630 A', '3P:GW70085 4P:GW70086'),
    ('For boards, door knob and shaft', '800 A', '3P:GW70088 4P:GW70089'),
    ('For boards, door knob and shaft', '1000 A', '3P:GW70091 4P:GW70092'),
    ('DIN rail, black knob', '16 A', '2P:GW70201 3P:GW70202 4P:GW70203'),
    ('DIN rail, black knob', '32 A', '2P:GW70204 3P:GW70205 4P:GW70206'),
    ('DIN rail, black knob', '63 A', '3P:GW70207 4P:GW70208'),
    ('DC 1500 V, plastic box', '16 A', '4P:GW70253'), ('DC 1500 V, plastic box', '25 A', '4P:GW70256'), ('DC 1500 V, plastic box', '32 A', '4P:GW70259'),
    ) for x in c.split()}, "GW70405P")
_add("gewiss-90-idp-type-b-rccb", ["Poles", "Rated current", "Sensitivity"], {
    (p, f"{a} A", s): f"GWD{b + d + o}" for p, b in (("2P", 4502), ("4P", 4527)) for a, d in ((25, 0), (40, 5), (63, 10)) for s, o in (("30 mA", 0), ("300 mA", 2))}, "GWD4532")
_add("gewiss-smt-motor-protection-circuit-breaker", ["Setting range"], {(r + " A",): f"GWD{6501 + n}" for n, r in enumerate((
    "0.1 to 0.16", "0.16 to 0.25", "0.25 to 0.4", "0.4 to 0.63", "0.63 to 1", "1 to 1.6", "1.6 to 2.5", "2.5 to 4", "4 to 6.3", "6.3 to 10", "9 to 14", "13 to 18", "17 to 23", "23 to 27", "25 to 32"))}, "GWD6510")
_add("legrand-keor-dk-single-phase-ups", ["Type", "Power"], {(t, f"{k} kVA"): f"3113{n + j}" for t, n, ks in (
    ("British plug, with batteries", 34, (1, 2, 3)), ("British plug, 8 A charger, no battery", 37, (1, 2, 3)), ("Hard-wired, with batteries", 48, (5, 6)),
    ("Hard-wired, no battery", 50, (5, 6, 10)), ("Rack, hard-wired, no battery", 53, (10, 15, 20))) for j, k in enumerate(ks)}, "311334")
_add("legrand-keor-mp-three-phase-ups", ["Power"], {(f"{k} kVA",): f"LGR {n}" for k, n in ((60, 311235), (80, 311237), (100, 311239), (120, 311240), (160, 311241), (200, 311242))}, "LGR 311235")
_add("gewiss-bfr-wire-mesh-cable-tray", ["Height", "Width", "Finish"], {(f"{h} mm", f"{w} mm", f): f"MV50{d}{m}{n}"
    for h, m, ws in ((30, 2, {50: 0, 100: 1, 150: 2, 200: 3, 300: 5, 400: 6, 500: 7}), (60, 3, {50: 0, 100: 1, 150: 2, 200: 3, 250: 4, 300: 5, 400: 6, 500: 7, 600: 8}),
                     (110, 4, {150: 2, 200: 3, 300: 5, 400: 6, 500: 7, 600: 8}))
    for w, n in ws.items() for f, d in (("Z100", 5), ("EZ", 4), ("HDG", 2), ("HP", 7), ("Stainless 304L", 6), ("Stainless 316L", 8))}, "MV50533")
_add("gewiss-brn-cable-tray", ["Type", "Height", "Width", "Finish"], {(t, f"{h} mm", f"{w} mm", f): f"MV{c}0{d}{hl}{wl}"
    for t, c in (("BRN HL, perforated", "H"), ("BRN NP, closed base", "G")) for h, hl in ((50, "G"), (80, "L"), (95, "N"))
    for w, wl in ((65, "C"), (95, "D"), (155, "F"), (215, "H"), (305, "L"), (395, "P"), (515, "U"), (605, "X")) if h == 50 or w > 65
    for f, d in (("Z275", "013"), ("HDG", "023"))}, "MVH0013GH")
_add("weidmuller-zap-tw-zdu-zpe-2-5n-end-plate", ["Type"], {("For 2.5N blocks, dark beige, pack of 20",): "1933790000", ("For 2.5N/4AN blocks, orange, pack of 50",): "1349290000"}, "1933790000")

# Batch uaesmall
_add("cmp-brass-earth-tags", ["Thread", "Size"], {**{("Metric", f"M{n}"): f"{n}ET" for n in (16, 20, 25, 32, 40, 50, 63, 75, 90, 100)},
    **{("NPT", s + " inch"): f"{c}NPTET" for s, c in (("1/2", "050"), ("3/4", "075"), ("1", "100"), ("1 1/4", "125"), ("1 1/2", "150"), ("2", "200"), ("2 1/2", "250"), ("3", "300"), ("3 1/2", "350"), ("4", "400"))}}, "20ET")
_add("schneider-s3d-wall-mounted-steel-enclosure", ["Size (H x W x D)"], {("400 x 300 x 200 mm, IP66",): "NSYS3D4320", ("1400 x 1000 x 300 mm, double door, IP55",): "NSYS3D141030D"}, "NSYS3D4320")
_add("littelfuse-217-series-5x20-glass-fuse", ["Current rating"], {(a + " A",): "0217" + c for a, c in (x.split(":") for x in (
    "0.032:.032 0.04:.040 0.05:.050 0.063:.063 0.08:.080 0.1:.100 0.125:.125 0.16:.160 0.2:.200 0.25:.250 0.315:.315 0.4:.400 0.5:.500 0.63:.630 0.8:.800 1:001 1.25:1.25 1.6:01.6 "
    "2:002 2.5:02.5 3.15:3.15 4:004 5:005 6.3:06.3 8:008 10:010 15:015").split())}, "0217.500")
_add("energizer-rechargeable-battery-aa-9v", ["Size"], {("AA, 2300 mAh",): "NH15-2300", ("9V, 175 mAh",): "NH22-175"}, "NH15-2300")

# Batch dx3siemens
# Siemens codes: catalogue LV 10, 10/2021. Digit 5 is the pole code, digits 6-7 the current, the suffix the curve.
_SP = {"1": "1P", "5": "1P+N", "2": "2P", "3": "3P", "6": "3P+N", "4": "4P"}
_SA = {"14": "0.3", "05": "0.5", "15": "1.6", "11": "5", "18": "15", "91": "100", "92": "125"}
def _siemens(series, rows, label=None):   # rows: {"pole+curve digits": "current digits"}
    return {((label,) if label else ()) + (_SP[k[0]], "ABCD"[int(k[1]) - 5], f"{_SA.get(a, a.lstrip('0'))} A"): f"{series}{k[0]}{a}-{k[1]}"
            for ks, cur in rows.items() for k in ks.split() for a in cur.split()}
_add("siemens-5sl6-5sl4-miniature-circuit-breaker", ["Breaking capacity", "Poles", "Curve", "Rated current"], {**_siemens("5SL6", {
    "17 27 37 47 57 67": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "16": "02 04 06 10 13 16 20 25 32 40 50 63",
    "26 36 46 56 66": "06 10 13 16 20 25 32 40 50 63"}, "6 kA (5SL6)"),
  **_siemens("5SL4", {
    "17 18 27 28 37 38 47 48 57 58 67 68": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "16 26 36 46 56 66": "01 02 03 04 06 08 10 13 16 20 25 32 40 50 63"}, "10 kA (5SL4)")}, "5SL6116-7")
_add("siemens-5sy-miniature-circuit-breaker", ["Breaking capacity", "Poles", "Curve", "Rated current"], {**_siemens("5SY6", {
    "17 27 37": "14 05 01 15 02 03 04 11 06 08 10 13 18 16 20 25 30 32 40 50 63",
    "47 57 67": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "16": "02 04 06 10 13 16 20 25 32 40 50 63",
    "26 36 46 56 66": "06 10 13 16 20 25 32 40 50 63"}, "6 kA (5SY6)"),
  **_siemens("5SY4", {
    "17 27 37": "14 05 01 15 02 03 04 11 06 08 10 13 18 16 20 25 30 32 35 40 45 50 60 63 80",
    "18 28 38 48 58 68": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "47 57 67": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63 80",
    "15 25 35": "05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "16 26 36": "01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63 80",
    "45 55 65": "01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "56": "15 04 06 10 13 16 20 25 32 40 50 63",
    "66": "06 10 13 16 20 25 32 40 50 63",
    "46": "06 10 13 16 20 25 32 40 50 63 80"}, "10 kA (5SY4)"),
  **_siemens("5SY7", {
    "17 18 27 28 37 38 47 48 57 58 67 68": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "16 26 36 46 56 66": "06 10 13 16 20 25 32 40 50 63"}, "15 kA (5SY7)"),
  **_siemens("5SY8", {
    "17 18 27 28 37 38 47 48 57 58 67 68": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63"}, "25 kA (5SY8)")}, "5SY4116-7")
_add("siemens-5sp4-miniature-circuit-breaker-80-125a", ["Poles", "Curve", "Rated current"], {**_siemens("5SP4", {
    "16 17 26 27 36 37 46 47": "80 91 92",
    "18 28 38 48": "80 91"})}, "5SP4380-7")
_add("siemens-5sy5-ac-dc-miniature-circuit-breaker", ["Poles", "Curve", "Rated current"], {**_siemens("5SY5", {
    "17 27 47": "14 05 01 15 02 03 04 06 08 10 13 16 20 25 32 40 50 63",
    "16 26": "02 04 06 08 10 13 16 20 25 32 40 50 63",
    "46": "06 10 13 16 20 25 32 40 50 63"})}, "5SY5216-7")
# Legrand codes: export catalogue 2018, p. 68 (25 kA) and p. 69 (50 kA); only the 1.5-module ratings that the data sheets F01217EN and F01220EN cover.
_add("legrand-dx3-25ka-50ka-miniature-circuit-breaker", ["Breaking capacity", "Poles", "Curve", "Rated current"], {(k, p, c, f"{a} A"): f"{n + j}"
    for k, b in (("25 kA", (("1P", "C", 409758, (32, 40, 50, 63)), ("2P", "C", 409771, (32, 40, 50, 63)), ("3P", "C", 409784, (32, 40, 50, 63)), ("4P", "C", 409797, (32, 40, 50, 63)), ("1P", "D", 409807, (16, 20, 25, 32, 40, 50, 63)), ("2P", "D", 409823, (32, 40)), ("3P", "D", 409833, (16, 20, 25, 32, 40, 50, 63)), ("4P", "D", 409846, (16, 20, 25, 32, 40, 50, 63)))),
      ("50 kA", (("1P", "C", 410134, (10, 16, 20, 25, 32, 40, 50, 63)), ("2P", "C", 410147, (10, 16, 20, 25, 32, 40, 50, 63)), ("3P", "C", 410160, (10, 16, 20, 25, 32, 40, 50, 63)), ("4P", "C", 410173, (10, 16, 20, 25, 32, 40, 50, 63)), ("1P", "D", 410186, (10, 16, 20, 25, 32, 40, 50, 63)), ("2P", "D", 410199, (10, 16, 20, 25, 32, 40)), ("3P", "D", 410212, (10, 16, 20, 25, 32, 40, 50, 63)), ("4P", "D", 410225, (10, 16, 20, 25, 32, 40, 50, 63)))))
    for p, c, n, am in b for j, a in enumerate(am)}, "409785")

# Batch opple
_add("opple-e2-slim-led-downlight", ["Shape", "Power", "Colour temperature"], {
    ("Round", "6 W, size 100", "3000 K"): "540001178910", ("Round", "6 W, size 100", "4000 K"): "540001178110", ("Round", "6 W, size 100", "6500 K"): "540001178610", ("Round", "12 W, size 150", "3000 K"): "540001180310",
    ("Round", "12 W, size 150", "4000 K"): "540001179410", ("Round", "12 W, size 150", "6500 K"): "540001178710", ("Round", "18 W, size 200", "3000 K"): "540001179210", ("Round", "18 W, size 200", "4000 K"): "540001178510",
    ("Round", "18 W, size 200", "6500 K"): "540001180210", ("Round", "24 W, size 200", "3000 K"): "540001179610", ("Round", "24 W, size 200", "4000 K"): "540001179010", ("Round", "24 W, size 200", "6500 K"): "540001178310",
    ("Square", "6 W, size 100", "3000 K"): "540001180010", ("Square", "6 W, size 100", "4000 K"): "540001179310", ("Square", "6 W, size 100", "6500 K"): "540001179810", ("Square", "12 W, size 150", "3000 K"): "540001179110",
    ("Square", "12 W, size 150", "4000 K"): "540001178410", ("Square", "12 W, size 150", "6500 K"): "540001180110", ("Square", "18 W, size 200", "3000 K"): "540001179510", ("Square", "18 W, size 200", "4000 K"): "540001178810",
    ("Square", "18 W, size 200", "6500 K"): "540001178210", ("Square", "24 W, size 200", "3000 K"): "540001179910", ("Square", "24 W, size 200", "4000 K"): "540001180410", ("Square", "24 W, size 200", "6500 K"): "540001179710"}, "540001179410")
_add("opple-u4-backlit-led-panel", ["Size and power", "Colour temperature"], {
    ("295 x 295 mm, 18 W", "4000 K"): "542003095110", ("295 x 295 mm, 18 W", "6500 K"): "542003095210", ("595 x 595 mm, 32 W", "4000 K"): "542003095510", ("595 x 595 mm, 32 W", "6500 K"): "542003095610",
    ("595 x 595 mm, 45 W", "4000 K"): "542003095310", ("595 x 595 mm, 45 W", "6500 K"): "542003095410", ("295 x 1195 mm, 36 W", "4000 K"): "542003095710", ("295 x 1195 mm, 36 W", "6500 K"): "542003095810",
    ("595 x 1195 mm, 72 W", "4000 K"): "542003079610", ("595 x 1195 mm, 72 W", "6500 K"): "542003079510"}, "542003095510")
_add("opple-p5-led-highbay", ["Control", "Power", "Colour temperature", "Beam"], {
    ("On-off", "75 W", "4000 K", "60°"): "545001053610", ("On-off", "75 W", "4000 K", "100°"): "545001053710", ("On-off", "75 W", "4000 K", "60+100°"): "545001053810", ("On-off", "75 W", "5700 K", "60°"): "545001053910",
    ("On-off", "75 W", "5700 K", "100°"): "545001054010", ("On-off", "75 W", "5700 K", "60+100°"): "545001054110", ("On-off", "120 W", "4000 K", "60°"): "545001054210", ("On-off", "120 W", "4000 K", "100°"): "545001054310",
    ("On-off", "120 W", "4000 K", "60+100°"): "545001054410", ("On-off", "120 W", "5700 K", "60°"): "545001054510", ("On-off", "120 W", "5700 K", "100°"): "545001054610", ("On-off", "120 W", "5700 K", "60+100°"): "545001054710",
    ("On-off", "150 W", "4000 K", "60°"): "545001054810", ("On-off", "150 W", "4000 K", "100°"): "545001054910", ("On-off", "150 W", "4000 K", "60+100°"): "545001055010", ("On-off", "150 W", "5700 K", "60°"): "545001055110",
    ("On-off", "150 W", "5700 K", "100°"): "545001055210", ("On-off", "150 W", "5700 K", "60+100°"): "545001055310", ("On-off", "200 W", "4000 K", "60°"): "545001055410", ("On-off", "200 W", "4000 K", "100°"): "545001055510",
    ("On-off", "200 W", "4000 K", "60+100°"): "545001055610", ("On-off", "200 W", "5700 K", "60°"): "545001055710", ("On-off", "200 W", "5700 K", "100°"): "545001055810", ("On-off", "200 W", "5700 K", "60+100°"): "545001055910",
    ("On-off", "240 W", "4000 K", "60°"): "545001056010", ("On-off", "240 W", "4000 K", "100°"): "545001056110", ("On-off", "240 W", "4000 K", "60+100°"): "545001056210", ("On-off", "240 W", "5700 K", "60°"): "545001056310",
    ("On-off", "240 W", "5700 K", "100°"): "545001056410", ("On-off", "240 W", "5700 K", "60+100°"): "545001056510", ("Motion and daylight sensor", "75 W", "5700 K", "60°"): "545001056910", ("Motion and daylight sensor", "75 W", "5700 K", "100°"): "545001057010",
    ("Motion and daylight sensor", "120 W", "5700 K", "60°"): "545001057510", ("Motion and daylight sensor", "120 W", "5700 K", "100°"): "545001057610", ("Motion and daylight sensor", "150 W", "5700 K", "60°"): "545001058110", ("Motion and daylight sensor", "150 W", "5700 K", "100°"): "545001058210",
    ("Motion and daylight sensor", "200 W", "5700 K", "60°"): "545001058710", ("Motion and daylight sensor", "200 W", "5700 K", "100°"): "545001058810", ("Motion and daylight sensor", "240 W", "5700 K", "60°"): "545001059310", ("Motion and daylight sensor", "240 W", "5700 K", "100°"): "545001059410"}, "545001054610")
_add("opple-e2-led-highbay", ["Power", "Beam"], {
    ("50 W", "60°"): "545001042200", ("50 W", "90°"): "545001042500", ("100 W", "60°"): "545001042400", ("100 W", "90°"): "545001041800",
    ("150 W", "60°"): "545001042100", ("150 W", "90°"): "545001042000", ("200 W", "60°"): "545001042300", ("200 W", "90°"): "545001041600",
    ("240 W", "60°"): "545001041900", ("240 W", "90°"): "545001041700"}, "545001041600")
_add("opple-e2-waterproof-led-batten", ["Length and power", "Colour temperature"], {
    ("650 mm, 9 W", "4000 K"): "543022013810", ("650 mm, 9 W", "6500 K"): "543022015410", ("1260 mm, 18 W", "4000 K"): "543022014010", ("1260 mm, 18 W", "6500 K"): "543022014110",
    ("1560 mm, 34 W", "4000 K"): "543022014310", ("1560 mm, 34 W", "6500 K"): "543022014210", ("650 mm, 22 W", "4000 K"): "543022014410", ("650 mm, 22 W", "6500 K"): "543022014510",
    ("1260 mm, 46 W", "4000 K"): "543022014610", ("1260 mm, 46 W", "6500 K"): "543022014810", ("1560 mm, 55 W", "4000 K"): "543022014710", ("1560 mm, 55 W", "6500 K"): "543022014910"}, "543022014610")
_add("opple-e4-led-floodlight", ["Power", "Colour temperature"], {
    ("10 W", "3000 K"): "709000074100", ("10 W", "5700 K"): "709000074200", ("20 W", "3000 K"): "709000074300", ("20 W", "5700 K"): "709000074400",
    ("30 W", "3000 K"): "709000074500", ("30 W", "5700 K"): "709000074600", ("50 W", "3000 K"): "709000074700", ("50 W", "5700 K"): "709000074800",
    ("70 W", "3000 K"): "709000074900", ("70 W", "5700 K"): "709000075000", ("100 W", "3000 K"): "709000075100", ("100 W", "5700 K"): "709000075200",
    ("150 W", "3000 K"): "709000075300", ("150 W", "5700 K"): "709000075400", ("200 W", "3000 K"): "709000075500", ("200 W", "5700 K"): "709000075600"}, "709000075200")

# Batch easy9mix
# catalogue PDF p. 79 to 93: 486 types
_add("abb-s300p-miniature-circuit-breaker", ['Poles', 'Curve', 'Rated current'], {
    ('1P', 'B', '6 A'): 'S301P-B6', ('1P', 'B', '8 A'): 'S301P-B8', ('1P', 'B', '10 A'): 'S301P-B10', ('1P', 'B', '13 A'): 'S301P-B13',
    ('1P', 'B', '16 A'): 'S301P-B16', ('1P', 'B', '20 A'): 'S301P-B20', ('1P', 'B', '25 A'): 'S301P-B25', ('1P', 'B', '32 A'): 'S301P-B32',
    ('1P', 'B', '40 A'): 'S301P-B40', ('1P', 'B', '50 A'): 'S301P-B50', ('1P', 'B', '63 A'): 'S301P-B63', ('1P', 'C', '0.5 A'): 'S301P-C0,5',
    ('1P', 'C', '1 A'): 'S301P-C1', ('1P', 'C', '1.6 A'): 'S301P-C1,6', ('1P', 'C', '2 A'): 'S301P-C2', ('1P', 'C', '3 A'): 'S301P-C3',
    ('1P', 'C', '4 A'): 'S301P-C4', ('1P', 'C', '6 A'): 'S301P-C6', ('1P', 'C', '8 A'): 'S301P-C8', ('1P', 'C', '10 A'): 'S301P-C10',
    ('1P', 'C', '13 A'): 'S301P-C13', ('1P', 'C', '16 A'): 'S301P-C16', ('1P', 'C', '20 A'): 'S301P-C20', ('1P', 'C', '25 A'): 'S301P-C25',
    ('1P', 'C', '32 A'): 'S301P-C32', ('1P', 'C', '40 A'): 'S301P-C40', ('1P', 'C', '50 A'): 'S301P-C50', ('1P', 'C', '63 A'): 'S301P-C63',
    ('1P', 'D', '0.5 A'): 'S301P-D0,5', ('1P', 'D', '1 A'): 'S301P-D1', ('1P', 'D', '1.6 A'): 'S301P-D1,6', ('1P', 'D', '2 A'): 'S301P-D2',
    ('1P', 'D', '3 A'): 'S301P-D3', ('1P', 'D', '4 A'): 'S301P-D4', ('1P', 'D', '6 A'): 'S301P-D6', ('1P', 'D', '8 A'): 'S301P-D8',
    ('1P', 'D', '10 A'): 'S301P-D10', ('1P', 'D', '13 A'): 'S301P-D13', ('1P', 'D', '16 A'): 'S301P-D16', ('1P', 'D', '20 A'): 'S301P-D20',
    ('1P', 'D', '25 A'): 'S301P-D25', ('1P', 'D', '32 A'): 'S301P-D32', ('1P', 'D', '40 A'): 'S301P-D40', ('1P', 'D', '50 A'): 'S301P-D50',
    ('1P', 'D', '63 A'): 'S301P-D63', ('1P', 'K', '0.2 A'): 'S301P-K0,2', ('1P', 'K', '0.3 A'): 'S301P-K0,3', ('1P', 'K', '0.5 A'): 'S301P-K0,5',
    ('1P', 'K', '0.75 A'): 'S301P-K0,75', ('1P', 'K', '1 A'): 'S301P-K1', ('1P', 'K', '1.6 A'): 'S301P-K1,6', ('1P', 'K', '2 A'): 'S301P-K2',
    ('1P', 'K', '3 A'): 'S301P-K3', ('1P', 'K', '4 A'): 'S301P-K4', ('1P', 'K', '6 A'): 'S301P-K6', ('1P', 'K', '8 A'): 'S301P-K8',
    ('1P', 'K', '10 A'): 'S301P-K10', ('1P', 'K', '13 A'): 'S301P-K13', ('1P', 'K', '16 A'): 'S301P-K16', ('1P', 'K', '20 A'): 'S301P-K20',
    ('1P', 'K', '25 A'): 'S301P-K25', ('1P', 'K', '32 A'): 'S301P-K32', ('1P', 'K', '40 A'): 'S301P-K40', ('1P', 'K', '50 A'): 'S301P-K50',
    ('1P', 'K', '63 A'): 'S301P-K63', ('1P', 'Z', '0.5 A'): 'S301P-Z0,5', ('1P', 'Z', '1 A'): 'S301P-Z1', ('1P', 'Z', '1.6 A'): 'S301P-Z1,6',
    ('1P', 'Z', '2 A'): 'S301P-Z2', ('1P', 'Z', '3 A'): 'S301P-Z3', ('1P', 'Z', '4 A'): 'S301P-Z4', ('1P', 'Z', '6 A'): 'S301P-Z6',
    ('1P', 'Z', '8 A'): 'S301P-Z8', ('1P', 'Z', '10 A'): 'S301P-Z10', ('1P', 'Z', '16 A'): 'S301P-Z16', ('1P', 'Z', '20 A'): 'S301P-Z20',
    ('1P', 'Z', '25 A'): 'S301P-Z25', ('1P', 'Z', '32 A'): 'S301P-Z32', ('1P', 'Z', '40 A'): 'S301P-Z40', ('1P', 'Z', '50 A'): 'S301P-Z50',
    ('1P', 'Z', '63 A'): 'S301P-Z63', ('1P+N', 'B', '6 A'): 'S301P-B6NA', ('1P+N', 'B', '8 A'): 'S301P-B8NA', ('1P+N', 'B', '10 A'): 'S301P-B10NA',
    ('1P+N', 'B', '13 A'): 'S301P-B13NA', ('1P+N', 'B', '16 A'): 'S301P-B16NA', ('1P+N', 'B', '20 A'): 'S301P-B20NA', ('1P+N', 'B', '25 A'): 'S301P-B25NA',
    ('1P+N', 'B', '32 A'): 'S301P-B32NA', ('1P+N', 'B', '40 A'): 'S301P-B40NA', ('1P+N', 'B', '50 A'): 'S301P-B50NA', ('1P+N', 'B', '63 A'): 'S301P-B63NA',
    ('1P+N', 'C', '0.5 A'): 'S301P-C0,5NA', ('1P+N', 'C', '1 A'): 'S301P-C1NA', ('1P+N', 'C', '1.6 A'): 'S301P-C1,6NA', ('1P+N', 'C', '2 A'): 'S301P-C2NA',
    ('1P+N', 'C', '3 A'): 'S301P-C3NA', ('1P+N', 'C', '4 A'): 'S301P-C4NA', ('1P+N', 'C', '6 A'): 'S301P-C6NA', ('1P+N', 'C', '8 A'): 'S301P-C8NA',
    ('1P+N', 'C', '10 A'): 'S301P-C10NA', ('1P+N', 'C', '13 A'): 'S301P-C13NA', ('1P+N', 'C', '16 A'): 'S301P-C16NA', ('1P+N', 'C', '20 A'): 'S301P-C20NA',
    ('1P+N', 'C', '25 A'): 'S301P-C25NA', ('1P+N', 'C', '32 A'): 'S301P-C32NA', ('1P+N', 'C', '40 A'): 'S301P-C40NA', ('1P+N', 'C', '50 A'): 'S301P-C50NA',
    ('1P+N', 'C', '63 A'): 'S301P-C63NA', ('1P+N', 'D', '0.5 A'): 'S301P-D0,5NA', ('1P+N', 'D', '1 A'): 'S301P-D1NA', ('1P+N', 'D', '1.6 A'): 'S301P-D1,6NA',
    ('1P+N', 'D', '2 A'): 'S301P-D2NA', ('1P+N', 'D', '3 A'): 'S301P-D3NA', ('1P+N', 'D', '4 A'): 'S301P-D4NA', ('1P+N', 'D', '6 A'): 'S301P-D6NA',
    ('1P+N', 'D', '8 A'): 'S301P-D8NA', ('1P+N', 'D', '10 A'): 'S301P-D10NA', ('1P+N', 'D', '13 A'): 'S301P-D13NA', ('1P+N', 'D', '16 A'): 'S301P-D16NA',
    ('1P+N', 'D', '20 A'): 'S301P-D20NA', ('1P+N', 'D', '25 A'): 'S301P-D25NA', ('1P+N', 'D', '32 A'): 'S301P-D32NA', ('1P+N', 'D', '40 A'): 'S301P-D40NA',
    ('1P+N', 'D', '50 A'): 'S301P-D50NA', ('1P+N', 'D', '63 A'): 'S301P-D63NA', ('1P+N', 'K', '0.2 A'): 'S301P-K0,2NA', ('1P+N', 'K', '0.3 A'): 'S301P-K0,3NA',
    ('1P+N', 'K', '0.5 A'): 'S301P-K0,5NA', ('1P+N', 'K', '0.75 A'): 'S301P-K0,75NA', ('1P+N', 'K', '1 A'): 'S301P-K1NA', ('1P+N', 'K', '1.6 A'): 'S301P-K1,6NA',
    ('1P+N', 'K', '2 A'): 'S301P-K2NA', ('1P+N', 'K', '3 A'): 'S301P-K3NA', ('1P+N', 'K', '4 A'): 'S301P-K4NA', ('1P+N', 'K', '6 A'): 'S301P-K6NA',
    ('1P+N', 'K', '8 A'): 'S301P-K8NA', ('1P+N', 'K', '10 A'): 'S301P-K10NA', ('1P+N', 'K', '13 A'): 'S301P-K13NA', ('1P+N', 'K', '16 A'): 'S301P-K16NA',
    ('1P+N', 'K', '20 A'): 'S301P-K20NA', ('1P+N', 'K', '25 A'): 'S301P-K25NA', ('1P+N', 'K', '32 A'): 'S301P-K32NA', ('1P+N', 'K', '40 A'): 'S301P-K40NA',
    ('1P+N', 'K', '50 A'): 'S301P-K50NA', ('1P+N', 'K', '63 A'): 'S301P-K63NA', ('1P+N', 'Z', '0.5 A'): 'S301P-Z0,5NA', ('1P+N', 'Z', '1 A'): 'S301P-Z1NA',
    ('1P+N', 'Z', '1.6 A'): 'S301P-Z1,6NA', ('1P+N', 'Z', '2 A'): 'S301P-Z2NA', ('1P+N', 'Z', '3 A'): 'S301P-Z3NA', ('1P+N', 'Z', '4 A'): 'S301P-Z4NA',
    ('1P+N', 'Z', '6 A'): 'S301P-Z6NA', ('1P+N', 'Z', '8 A'): 'S301P-Z8NA', ('1P+N', 'Z', '10 A'): 'S301P-Z10NA', ('1P+N', 'Z', '16 A'): 'S301P-Z16NA',
    ('1P+N', 'Z', '20 A'): 'S301P-Z20NA', ('1P+N', 'Z', '25 A'): 'S301P-Z25NA', ('1P+N', 'Z', '32 A'): 'S301P-Z32NA', ('1P+N', 'Z', '40 A'): 'S301P-Z40NA',
    ('1P+N', 'Z', '50 A'): 'S301P-Z50NA', ('1P+N', 'Z', '63 A'): 'S301P-Z63NA', ('2P', 'B', '6 A'): 'S302P-B6', ('2P', 'B', '8 A'): 'S302P-B8',
    ('2P', 'B', '10 A'): 'S302P-B10', ('2P', 'B', '13 A'): 'S302P-B13', ('2P', 'B', '16 A'): 'S302P-B16', ('2P', 'B', '20 A'): 'S302P-B20',
    ('2P', 'B', '25 A'): 'S302P-B25', ('2P', 'B', '32 A'): 'S302P-B32', ('2P', 'B', '40 A'): 'S302P-B40', ('2P', 'B', '50 A'): 'S302P-B50',
    ('2P', 'B', '63 A'): 'S302P-B63', ('2P', 'C', '0.5 A'): 'S302P-C0,5', ('2P', 'C', '1 A'): 'S302P-C1', ('2P', 'C', '1.6 A'): 'S302P-C1,6',
    ('2P', 'C', '2 A'): 'S302P-C2', ('2P', 'C', '3 A'): 'S302P-C3', ('2P', 'C', '4 A'): 'S302P-C4', ('2P', 'C', '6 A'): 'S302P-C6',
    ('2P', 'C', '8 A'): 'S302P-C8', ('2P', 'C', '10 A'): 'S302P-C10', ('2P', 'C', '13 A'): 'S302P-C13', ('2P', 'C', '16 A'): 'S302P-C16',
    ('2P', 'C', '20 A'): 'S302P-C20', ('2P', 'C', '25 A'): 'S302P-C25', ('2P', 'C', '32 A'): 'S302P-C32', ('2P', 'C', '40 A'): 'S302P-C40',
    ('2P', 'C', '50 A'): 'S302P-C50', ('2P', 'C', '63 A'): 'S302P-C63', ('2P', 'D', '0.5 A'): 'S302P-D0,5', ('2P', 'D', '1 A'): 'S302P-D1',
    ('2P', 'D', '1.6 A'): 'S302P-D1,6', ('2P', 'D', '2 A'): 'S302P-D2', ('2P', 'D', '3 A'): 'S302P-D3', ('2P', 'D', '4 A'): 'S302P-D4',
    ('2P', 'D', '6 A'): 'S302P-D6', ('2P', 'D', '8 A'): 'S302P-D8', ('2P', 'D', '10 A'): 'S302P-D10', ('2P', 'D', '13 A'): 'S302P-D13',
    ('2P', 'D', '16 A'): 'S302P-D16', ('2P', 'D', '20 A'): 'S302P-D20', ('2P', 'D', '25 A'): 'S302P-D25', ('2P', 'D', '32 A'): 'S302P-D32',
    ('2P', 'D', '40 A'): 'S302P-D40', ('2P', 'D', '50 A'): 'S302P-D50', ('2P', 'D', '63 A'): 'S302P-D63', ('2P', 'K', '0.2 A'): 'S302P-K0,2',
    ('2P', 'K', '0.3 A'): 'S302P-K0,3', ('2P', 'K', '0.5 A'): 'S302P-K0,5', ('2P', 'K', '0.75 A'): 'S302P-K0,75', ('2P', 'K', '1 A'): 'S302P-K1',
    ('2P', 'K', '1.6 A'): 'S302P-K1,6', ('2P', 'K', '2 A'): 'S302P-K2', ('2P', 'K', '3 A'): 'S302P-K3', ('2P', 'K', '4 A'): 'S302P-K4',
    ('2P', 'K', '6 A'): 'S302P-K6', ('2P', 'K', '8 A'): 'S302P-K8', ('2P', 'K', '10 A'): 'S302P-K10', ('2P', 'K', '13 A'): 'S302P-K13',
    ('2P', 'K', '16 A'): 'S302P-K16', ('2P', 'K', '20 A'): 'S302P-K20', ('2P', 'K', '25 A'): 'S302P-K25', ('2P', 'K', '32 A'): 'S302P-K32',
    ('2P', 'K', '40 A'): 'S302P-K40', ('2P', 'K', '50 A'): 'S302P-K50', ('2P', 'K', '63 A'): 'S302P-K63', ('2P', 'Z', '0.5 A'): 'S302P-Z0,5',
    ('2P', 'Z', '1 A'): 'S302P-Z1', ('2P', 'Z', '1.6 A'): 'S302P-Z1,6', ('2P', 'Z', '2 A'): 'S302P-Z2', ('2P', 'Z', '3 A'): 'S302P-Z3',
    ('2P', 'Z', '4 A'): 'S302P-Z4', ('2P', 'Z', '6 A'): 'S302P-Z6', ('2P', 'Z', '8 A'): 'S302P-Z8', ('2P', 'Z', '10 A'): 'S302P-Z10',
    ('2P', 'Z', '16 A'): 'S302P-Z16', ('2P', 'Z', '20 A'): 'S302P-Z20', ('2P', 'Z', '25 A'): 'S302P-Z25', ('2P', 'Z', '32 A'): 'S302P-Z32',
    ('2P', 'Z', '40 A'): 'S302P-Z40', ('2P', 'Z', '50 A'): 'S302P-Z50', ('2P', 'Z', '63 A'): 'S302P-Z63', ('3P', 'B', '6 A'): 'S303P-B6',
    ('3P', 'B', '8 A'): 'S303P-B8', ('3P', 'B', '10 A'): 'S303P-B10', ('3P', 'B', '13 A'): 'S303P-B13', ('3P', 'B', '16 A'): 'S303P-B16',
    ('3P', 'B', '20 A'): 'S303P-B20', ('3P', 'B', '25 A'): 'S303P-B25', ('3P', 'B', '32 A'): 'S303P-B32', ('3P', 'B', '40 A'): 'S303P-B40',
    ('3P', 'B', '50 A'): 'S303P-B50', ('3P', 'B', '63 A'): 'S303P-B63', ('3P', 'C', '0.5 A'): 'S303P-C0,5', ('3P', 'C', '1 A'): 'S303P-C1',
    ('3P', 'C', '1.6 A'): 'S303P-C1,6', ('3P', 'C', '2 A'): 'S303P-C2', ('3P', 'C', '3 A'): 'S303P-C3', ('3P', 'C', '4 A'): 'S303P-C4',
    ('3P', 'C', '6 A'): 'S303P-C6', ('3P', 'C', '8 A'): 'S303P-C8', ('3P', 'C', '10 A'): 'S303P-C10', ('3P', 'C', '13 A'): 'S303P-C13',
    ('3P', 'C', '16 A'): 'S303P-C16', ('3P', 'C', '20 A'): 'S303P-C20', ('3P', 'C', '25 A'): 'S303P-C25', ('3P', 'C', '32 A'): 'S303P-C32',
    ('3P', 'C', '40 A'): 'S303P-C40', ('3P', 'C', '50 A'): 'S303P-C50', ('3P', 'C', '63 A'): 'S303P-C63', ('3P', 'D', '0.5 A'): 'S303P-D0,5',
    ('3P', 'D', '1 A'): 'S303P-D1', ('3P', 'D', '1.6 A'): 'S303P-D1,6', ('3P', 'D', '2 A'): 'S303P-D2', ('3P', 'D', '3 A'): 'S303P-D3',
    ('3P', 'D', '4 A'): 'S303P-D4', ('3P', 'D', '6 A'): 'S303P-D6', ('3P', 'D', '8 A'): 'S303P-D8', ('3P', 'D', '10 A'): 'S303P-D10',
    ('3P', 'D', '13 A'): 'S303P-D13', ('3P', 'D', '16 A'): 'S303P-D16', ('3P', 'D', '20 A'): 'S303P-D20', ('3P', 'D', '25 A'): 'S303P-D25',
    ('3P', 'D', '32 A'): 'S303P-D32', ('3P', 'D', '40 A'): 'S303P-D40', ('3P', 'D', '50 A'): 'S303P-D50', ('3P', 'D', '63 A'): 'S303P-D63',
    ('3P', 'K', '0.2 A'): 'S303P-K0,2', ('3P', 'K', '0.3 A'): 'S303P-K0,3', ('3P', 'K', '0.5 A'): 'S303P-K0,5', ('3P', 'K', '0.75 A'): 'S303P-K0,75',
    ('3P', 'K', '1 A'): 'S303P-K1', ('3P', 'K', '1.6 A'): 'S303P-K1,6', ('3P', 'K', '2 A'): 'S303P-K2', ('3P', 'K', '3 A'): 'S303P-K3',
    ('3P', 'K', '4 A'): 'S303P-K4', ('3P', 'K', '6 A'): 'S303P-K6', ('3P', 'K', '8 A'): 'S303P-K8', ('3P', 'K', '10 A'): 'S303P-K10',
    ('3P', 'K', '13 A'): 'S303P-K13', ('3P', 'K', '16 A'): 'S303P-K16', ('3P', 'K', '20 A'): 'S303P-K20', ('3P', 'K', '25 A'): 'S303P-K25',
    ('3P', 'K', '32 A'): 'S303P-K32', ('3P', 'K', '40 A'): 'S303P-K40', ('3P', 'K', '50 A'): 'S303P-K50', ('3P', 'K', '63 A'): 'S303P-K63',
    ('3P', 'Z', '0.5 A'): 'S303P-Z0,5', ('3P', 'Z', '1 A'): 'S303P-Z1', ('3P', 'Z', '1.6 A'): 'S303P-Z1,6', ('3P', 'Z', '2 A'): 'S303P-Z2',
    ('3P', 'Z', '3 A'): 'S303P-Z3', ('3P', 'Z', '4 A'): 'S303P-Z4', ('3P', 'Z', '6 A'): 'S303P-Z6', ('3P', 'Z', '8 A'): 'S303P-Z8',
    ('3P', 'Z', '10 A'): 'S303P-Z10', ('3P', 'Z', '16 A'): 'S303P-Z16', ('3P', 'Z', '20 A'): 'S303P-Z20', ('3P', 'Z', '25 A'): 'S303P-Z25',
    ('3P', 'Z', '32 A'): 'S303P-Z32', ('3P', 'Z', '40 A'): 'S303P-Z40', ('3P', 'Z', '50 A'): 'S303P-Z50', ('3P', 'Z', '63 A'): 'S303P-Z63',
    ('3P+N', 'B', '6 A'): 'S303P-B6NA', ('3P+N', 'B', '8 A'): 'S303P-B8NA', ('3P+N', 'B', '10 A'): 'S303P-B10NA', ('3P+N', 'B', '13 A'): 'S303P-B13NA',
    ('3P+N', 'B', '16 A'): 'S303P-B16NA', ('3P+N', 'B', '20 A'): 'S303P-B20NA', ('3P+N', 'B', '25 A'): 'S303P-B25NA', ('3P+N', 'B', '32 A'): 'S303P-B32NA',
    ('3P+N', 'B', '40 A'): 'S303P-B40NA', ('3P+N', 'B', '50 A'): 'S303P-B50NA', ('3P+N', 'B', '63 A'): 'S303P-B63NA', ('3P+N', 'C', '0.5 A'): 'S303P-C0,5NA',
    ('3P+N', 'C', '1 A'): 'S303P-C1NA', ('3P+N', 'C', '1.6 A'): 'S303P-C1,6NA', ('3P+N', 'C', '2 A'): 'S303P-C2NA', ('3P+N', 'C', '3 A'): 'S303P-C3NA',
    ('3P+N', 'C', '4 A'): 'S303P-C4NA', ('3P+N', 'C', '6 A'): 'S303P-C6NA', ('3P+N', 'C', '8 A'): 'S303P-C8NA', ('3P+N', 'C', '10 A'): 'S303P-C10NA',
    ('3P+N', 'C', '13 A'): 'S303P-C13NA', ('3P+N', 'C', '16 A'): 'S303P-C16NA', ('3P+N', 'C', '20 A'): 'S303P-C20NA', ('3P+N', 'C', '25 A'): 'S303P-C25NA',
    ('3P+N', 'C', '32 A'): 'S303P-C32NA', ('3P+N', 'C', '40 A'): 'S303P-C40NA', ('3P+N', 'C', '50 A'): 'S303P-C50NA', ('3P+N', 'C', '63 A'): 'S303P-C63NA',
    ('3P+N', 'D', '0.5 A'): 'S303P-D0,5NA', ('3P+N', 'D', '1 A'): 'S303P-D1NA', ('3P+N', 'D', '1.6 A'): 'S303P-D1,6NA', ('3P+N', 'D', '2 A'): 'S303P-D2NA',
    ('3P+N', 'D', '3 A'): 'S303P-D3NA', ('3P+N', 'D', '4 A'): 'S303P-D4NA', ('3P+N', 'D', '6 A'): 'S303P-D6NA', ('3P+N', 'D', '8 A'): 'S303P-D8NA',
    ('3P+N', 'D', '10 A'): 'S303P-D10NA', ('3P+N', 'D', '13 A'): 'S303P-D13NA', ('3P+N', 'D', '16 A'): 'S303P-D16NA', ('3P+N', 'D', '20 A'): 'S303P-D20NA',
    ('3P+N', 'D', '25 A'): 'S303P-D25NA', ('3P+N', 'D', '32 A'): 'S303P-D32NA', ('3P+N', 'D', '40 A'): 'S303P-D40NA', ('3P+N', 'D', '50 A'): 'S303P-D50NA',
    ('3P+N', 'D', '63 A'): 'S303P-D63NA', ('3P+N', 'K', '0.2 A'): 'S303P-K0,2NA', ('3P+N', 'K', '0.3 A'): 'S303P-K0,3NA', ('3P+N', 'K', '0.5 A'): 'S303P-K0,5NA',
    ('3P+N', 'K', '0.75 A'): 'S303P-K0,75NA', ('3P+N', 'K', '1 A'): 'S303P-K1NA', ('3P+N', 'K', '1.6 A'): 'S303P-K1,6NA', ('3P+N', 'K', '2 A'): 'S303P-K2NA',
    ('3P+N', 'K', '3 A'): 'S303P-K3NA', ('3P+N', 'K', '4 A'): 'S303P-K4NA', ('3P+N', 'K', '6 A'): 'S303P-K6NA', ('3P+N', 'K', '8 A'): 'S303P-K8NA',
    ('3P+N', 'K', '10 A'): 'S303P-K10NA', ('3P+N', 'K', '13 A'): 'S303P-K13NA', ('3P+N', 'K', '16 A'): 'S303P-K16NA', ('3P+N', 'K', '20 A'): 'S303P-K20NA',
    ('3P+N', 'K', '25 A'): 'S303P-K25NA', ('3P+N', 'K', '32 A'): 'S303P-K32NA', ('3P+N', 'K', '40 A'): 'S303P-K40NA', ('3P+N', 'K', '50 A'): 'S303P-K50NA',
    ('3P+N', 'K', '63 A'): 'S303P-K63NA', ('3P+N', 'Z', '0.5 A'): 'S303P-Z0,5NA', ('3P+N', 'Z', '1 A'): 'S303P-Z1NA', ('3P+N', 'Z', '1.6 A'): 'S303P-Z1,6NA',
    ('3P+N', 'Z', '2 A'): 'S303P-Z2NA', ('3P+N', 'Z', '3 A'): 'S303P-Z3NA', ('3P+N', 'Z', '4 A'): 'S303P-Z4NA', ('3P+N', 'Z', '6 A'): 'S303P-Z6NA',
    ('3P+N', 'Z', '8 A'): 'S303P-Z8NA', ('3P+N', 'Z', '10 A'): 'S303P-Z10NA', ('3P+N', 'Z', '16 A'): 'S303P-Z16NA', ('3P+N', 'Z', '20 A'): 'S303P-Z20NA',
    ('3P+N', 'Z', '25 A'): 'S303P-Z25NA', ('3P+N', 'Z', '32 A'): 'S303P-Z32NA', ('3P+N', 'Z', '40 A'): 'S303P-Z40NA', ('3P+N', 'Z', '50 A'): 'S303P-Z50NA',
    ('3P+N', 'Z', '63 A'): 'S303P-Z63NA', ('4P', 'B', '6 A'): 'S304P-B6', ('4P', 'B', '8 A'): 'S304P-B8', ('4P', 'B', '10 A'): 'S304P-B10',
    ('4P', 'B', '13 A'): 'S304P-B13', ('4P', 'B', '16 A'): 'S304P-B16', ('4P', 'B', '20 A'): 'S304P-B20', ('4P', 'B', '25 A'): 'S304P-B25',
    ('4P', 'B', '32 A'): 'S304P-B32', ('4P', 'B', '40 A'): 'S304P-B40', ('4P', 'B', '50 A'): 'S304P-B50', ('4P', 'B', '63 A'): 'S304P-B63',
    ('4P', 'C', '0.5 A'): 'S304P-C0,5', ('4P', 'C', '1 A'): 'S304P-C1', ('4P', 'C', '1.6 A'): 'S304P-C1,6', ('4P', 'C', '2 A'): 'S304P-C2',
    ('4P', 'C', '3 A'): 'S304P-C3', ('4P', 'C', '4 A'): 'S304P-C4', ('4P', 'C', '6 A'): 'S304P-C6', ('4P', 'C', '8 A'): 'S304P-C8',
    ('4P', 'C', '10 A'): 'S304P-C10', ('4P', 'C', '13 A'): 'S304P-C13', ('4P', 'C', '16 A'): 'S304P-C16', ('4P', 'C', '20 A'): 'S304P-C20',
    ('4P', 'C', '25 A'): 'S304P-C25', ('4P', 'C', '32 A'): 'S304P-C32', ('4P', 'C', '40 A'): 'S304P-C40', ('4P', 'C', '50 A'): 'S304P-C50',
    ('4P', 'C', '63 A'): 'S304P-C63', ('4P', 'D', '0.5 A'): 'S304P-D0,5', ('4P', 'D', '1 A'): 'S304P-D1', ('4P', 'D', '1.6 A'): 'S304P-D1,6',
    ('4P', 'D', '2 A'): 'S304P-D2', ('4P', 'D', '3 A'): 'S304P-D3', ('4P', 'D', '4 A'): 'S304P-D4', ('4P', 'D', '6 A'): 'S304P-D6',
    ('4P', 'D', '8 A'): 'S304P-D8', ('4P', 'D', '10 A'): 'S304P-D10', ('4P', 'D', '13 A'): 'S304P-D13', ('4P', 'D', '16 A'): 'S304P-D16',
    ('4P', 'D', '20 A'): 'S304P-D20', ('4P', 'D', '25 A'): 'S304P-D25', ('4P', 'D', '32 A'): 'S304P-D32', ('4P', 'D', '40 A'): 'S304P-D40',
    ('4P', 'D', '50 A'): 'S304P-D50', ('4P', 'D', '63 A'): 'S304P-D63', ('4P', 'K', '0.2 A'): 'S304P-K0,2', ('4P', 'K', '0.3 A'): 'S304P-K0,3',
    ('4P', 'K', '0.5 A'): 'S304P-K0,5', ('4P', 'K', '0.75 A'): 'S304P-K0,75', ('4P', 'K', '1 A'): 'S304P-K1', ('4P', 'K', '1.6 A'): 'S304P-K1,6',
    ('4P', 'K', '2 A'): 'S304P-K2', ('4P', 'K', '3 A'): 'S304P-K3', ('4P', 'K', '4 A'): 'S304P-K4', ('4P', 'K', '6 A'): 'S304P-K6',
    ('4P', 'K', '8 A'): 'S304P-K8', ('4P', 'K', '10 A'): 'S304P-K10', ('4P', 'K', '13 A'): 'S304P-K13', ('4P', 'K', '16 A'): 'S304P-K16',
    ('4P', 'K', '20 A'): 'S304P-K20', ('4P', 'K', '25 A'): 'S304P-K25', ('4P', 'K', '32 A'): 'S304P-K32', ('4P', 'K', '40 A'): 'S304P-K40',
    ('4P', 'K', '50 A'): 'S304P-K50', ('4P', 'K', '63 A'): 'S304P-K63', ('4P', 'Z', '0.5 A'): 'S304P-Z0,5', ('4P', 'Z', '1 A'): 'S304P-Z1',
    ('4P', 'Z', '1.6 A'): 'S304P-Z1,6', ('4P', 'Z', '2 A'): 'S304P-Z2', ('4P', 'Z', '3 A'): 'S304P-Z3', ('4P', 'Z', '4 A'): 'S304P-Z4',
    ('4P', 'Z', '6 A'): 'S304P-Z6', ('4P', 'Z', '8 A'): 'S304P-Z8', ('4P', 'Z', '10 A'): 'S304P-Z10', ('4P', 'Z', '16 A'): 'S304P-Z16',
    ('4P', 'Z', '20 A'): 'S304P-Z20', ('4P', 'Z', '25 A'): 'S304P-Z25', ('4P', 'Z', '32 A'): 'S304P-Z32', ('4P', 'Z', '40 A'): 'S304P-Z40',
    ('4P', 'Z', '50 A'): 'S304P-Z50', ('4P', 'Z', '63 A'): 'S304P-Z63',
}, "S301P-C16")
# catalogue PDF p. 119 to 121: 42 types
_add("abb-sn201-1p-n-miniature-circuit-breaker", ['Breaking capacity', 'Curve', 'Rated current'], {
    ('6 kA (SN 201)', 'B', '6 A'): 'SN201B6', ('6 kA (SN 201)', 'B', '10 A'): 'SN201B10', ('6 kA (SN 201)', 'B', '13 A'): 'SN201B13', ('6 kA (SN 201)', 'B', '16 A'): 'SN201B16',
    ('6 kA (SN 201)', 'B', '20 A'): 'SN201B20', ('6 kA (SN 201)', 'B', '25 A'): 'SN201B25', ('6 kA (SN 201)', 'B', '32 A'): 'SN201B32', ('6 kA (SN 201)', 'B', '40 A'): 'SN201B40',
    ('6 kA (SN 201)', 'C', '2 A'): 'SN201C2', ('6 kA (SN 201)', 'C', '3 A'): 'SN201C3', ('6 kA (SN 201)', 'C', '4 A'): 'SN201C4', ('6 kA (SN 201)', 'C', '6 A'): 'SN201C6',
    ('6 kA (SN 201)', 'C', '10 A'): 'SN201C10', ('6 kA (SN 201)', 'C', '13 A'): 'SN201C13', ('6 kA (SN 201)', 'C', '16 A'): 'SN201C16', ('6 kA (SN 201)', 'C', '20 A'): 'SN201C20',
    ('6 kA (SN 201)', 'C', '25 A'): 'SN201C25', ('6 kA (SN 201)', 'C', '32 A'): 'SN201C32', ('6 kA (SN 201)', 'C', '40 A'): 'SN201C40', ('6 kA (SN 201)', 'D', '6 A'): 'SN201D6',
    ('6 kA (SN 201)', 'D', '10 A'): 'SN201D10', ('6 kA (SN 201)', 'D', '16 A'): 'SN201D16', ('6 kA (SN 201)', 'D', '20 A'): 'SN201D20', ('6 kA (SN 201)', 'D', '25 A'): 'SN201D25',
    ('6 kA (SN 201)', 'D', '32 A'): 'SN201D32', ('6 kA (SN 201)', 'D', '40 A'): 'SN201D40', ('10 kA (SN 201 M)', 'B', '6 A'): 'SN201MB6', ('10 kA (SN 201 M)', 'B', '10 A'): 'SN201MB10',
    ('10 kA (SN 201 M)', 'B', '16 A'): 'SN201MB16', ('10 kA (SN 201 M)', 'B', '20 A'): 'SN201MB20', ('10 kA (SN 201 M)', 'B', '25 A'): 'SN201MB25', ('10 kA (SN 201 M)', 'B', '32 A'): 'SN201MB32',
    ('10 kA (SN 201 M)', 'B', '40 A'): 'SN201MB40', ('10 kA (SN 201 M)', 'C', '2 A'): 'SN201MC2', ('10 kA (SN 201 M)', 'C', '4 A'): 'SN201MC4', ('10 kA (SN 201 M)', 'C', '6 A'): 'SN201MC6',
    ('10 kA (SN 201 M)', 'C', '10 A'): 'SN201MC10', ('10 kA (SN 201 M)', 'C', '16 A'): 'SN201MC16', ('10 kA (SN 201 M)', 'C', '20 A'): 'SN201MC20', ('10 kA (SN 201 M)', 'C', '25 A'): 'SN201MC25',
    ('10 kA (SN 201 M)', 'C', '32 A'): 'SN201MC32', ('10 kA (SN 201 M)', 'C', '40 A'): 'SN201MC40',
}, "SN201C16")
# catalogue PDF p. 206 to 248: 915 types
_add("abb-s800-high-performance-miniature-circuit-breaker", ['Version', 'Poles', 'Curve', 'Rated current', 'Terminals'], {
    ('S800P (50 kA, 80 to 125 A)', '1P', 'B', '80 A', 'Cage'): 'S801P-B80', ('S800P (50 kA, 80 to 125 A)', '1P', 'B', '80 A', 'Ring lug'): 'S801P-B80-R', ('S800P (50 kA, 80 to 125 A)', '1P', 'B', '100 A', 'Cage'): 'S801P-B100', ('S800P (50 kA, 80 to 125 A)', '1P', 'B', '100 A', 'Ring lug'): 'S801P-B100-R',
    ('S800P (50 kA, 80 to 125 A)', '1P', 'B', '125 A', 'Cage'): 'S801P-B125', ('S800P (50 kA, 80 to 125 A)', '1P', 'B', '125 A', 'Ring lug'): 'S801P-B125-R', ('S800P (50 kA, 80 to 125 A)', '1P', 'C', '80 A', 'Cage'): 'S801P-C80', ('S800P (50 kA, 80 to 125 A)', '1P', 'C', '80 A', 'Ring lug'): 'S801P-C80-R',
    ('S800P (50 kA, 80 to 125 A)', '1P', 'C', '100 A', 'Cage'): 'S801P-C100', ('S800P (50 kA, 80 to 125 A)', '1P', 'C', '100 A', 'Ring lug'): 'S801P-C100-R', ('S800P (50 kA, 80 to 125 A)', '1P', 'C', '125 A', 'Cage'): 'S801P-C125', ('S800P (50 kA, 80 to 125 A)', '1P', 'C', '125 A', 'Ring lug'): 'S801P-C125-R',
    ('S800P (50 kA, 80 to 125 A)', '1P', 'D', '80 A', 'Cage'): 'S801P-D80', ('S800P (50 kA, 80 to 125 A)', '1P', 'D', '80 A', 'Ring lug'): 'S801P-D80-R', ('S800P (50 kA, 80 to 125 A)', '1P', 'D', '100 A', 'Cage'): 'S801P-D100', ('S800P (50 kA, 80 to 125 A)', '1P', 'D', '100 A', 'Ring lug'): 'S801P-D100-R',
    ('S800P (50 kA, 80 to 125 A)', '1P', 'D', '125 A', 'Cage'): 'S801P-D125', ('S800P (50 kA, 80 to 125 A)', '1P', 'D', '125 A', 'Ring lug'): 'S801P-D125-R', ('S800P (50 kA, 80 to 125 A)', '1P', 'K', '80 A', 'Cage'): 'S801P-K80', ('S800P (50 kA, 80 to 125 A)', '1P', 'K', '80 A', 'Ring lug'): 'S801P-K80-R',
    ('S800P (50 kA, 80 to 125 A)', '1P', 'K', '100 A', 'Cage'): 'S801P-K100', ('S800P (50 kA, 80 to 125 A)', '1P', 'K', '100 A', 'Ring lug'): 'S801P-K100-R', ('S800P (50 kA, 80 to 125 A)', '1P', 'K', '125 A', 'Cage'): 'S801P-K125', ('S800P (50 kA, 80 to 125 A)', '1P', 'K', '125 A', 'Ring lug'): 'S801P-K125-R',
    ('S800P (50 kA, 80 to 125 A)', '2P', 'B', '80 A', 'Cage'): 'S802P-B80', ('S800P (50 kA, 80 to 125 A)', '2P', 'B', '80 A', 'Ring lug'): 'S802P-B80-R', ('S800P (50 kA, 80 to 125 A)', '2P', 'B', '100 A', 'Cage'): 'S802P-B100', ('S800P (50 kA, 80 to 125 A)', '2P', 'B', '100 A', 'Ring lug'): 'S802P-B100-R',
    ('S800P (50 kA, 80 to 125 A)', '2P', 'B', '125 A', 'Cage'): 'S802P-B125', ('S800P (50 kA, 80 to 125 A)', '2P', 'B', '125 A', 'Ring lug'): 'S802P-B125-R', ('S800P (50 kA, 80 to 125 A)', '2P', 'C', '80 A', 'Cage'): 'S802P-C80', ('S800P (50 kA, 80 to 125 A)', '2P', 'C', '80 A', 'Ring lug'): 'S802P-C80-R',
    ('S800P (50 kA, 80 to 125 A)', '2P', 'C', '100 A', 'Cage'): 'S802P-C100', ('S800P (50 kA, 80 to 125 A)', '2P', 'C', '100 A', 'Ring lug'): 'S802P-C100-R', ('S800P (50 kA, 80 to 125 A)', '2P', 'C', '125 A', 'Cage'): 'S802P-C125', ('S800P (50 kA, 80 to 125 A)', '2P', 'C', '125 A', 'Ring lug'): 'S802P-C125-R',
    ('S800P (50 kA, 80 to 125 A)', '2P', 'D', '80 A', 'Cage'): 'S802P-D80', ('S800P (50 kA, 80 to 125 A)', '2P', 'D', '80 A', 'Ring lug'): 'S802P-D80-R', ('S800P (50 kA, 80 to 125 A)', '2P', 'D', '100 A', 'Cage'): 'S802P-D100', ('S800P (50 kA, 80 to 125 A)', '2P', 'D', '100 A', 'Ring lug'): 'S802P-D100-R',
    ('S800P (50 kA, 80 to 125 A)', '2P', 'D', '125 A', 'Cage'): 'S802P-D125', ('S800P (50 kA, 80 to 125 A)', '2P', 'D', '125 A', 'Ring lug'): 'S802P-D125-R', ('S800P (50 kA, 80 to 125 A)', '2P', 'K', '80 A', 'Cage'): 'S802P-K80', ('S800P (50 kA, 80 to 125 A)', '2P', 'K', '80 A', 'Ring lug'): 'S802P-K80-R',
    ('S800P (50 kA, 80 to 125 A)', '2P', 'K', '100 A', 'Cage'): 'S802P-K100', ('S800P (50 kA, 80 to 125 A)', '2P', 'K', '100 A', 'Ring lug'): 'S802P-K100-R', ('S800P (50 kA, 80 to 125 A)', '2P', 'K', '125 A', 'Cage'): 'S802P-K125', ('S800P (50 kA, 80 to 125 A)', '2P', 'K', '125 A', 'Ring lug'): 'S802P-K125-R',
    ('S800P (50 kA, 80 to 125 A)', '3P', 'B', '80 A', 'Cage'): 'S803P-B80', ('S800P (50 kA, 80 to 125 A)', '3P', 'B', '80 A', 'Ring lug'): 'S803P-B80-R', ('S800P (50 kA, 80 to 125 A)', '3P', 'B', '100 A', 'Cage'): 'S803P-B100', ('S800P (50 kA, 80 to 125 A)', '3P', 'B', '100 A', 'Ring lug'): 'S803P-B100-R',
    ('S800P (50 kA, 80 to 125 A)', '3P', 'B', '125 A', 'Cage'): 'S803P-B125', ('S800P (50 kA, 80 to 125 A)', '3P', 'B', '125 A', 'Ring lug'): 'S803P-B125-R', ('S800P (50 kA, 80 to 125 A)', '3P', 'C', '80 A', 'Cage'): 'S803P-C80', ('S800P (50 kA, 80 to 125 A)', '3P', 'C', '80 A', 'Ring lug'): 'S803P-C80-R',
    ('S800P (50 kA, 80 to 125 A)', '3P', 'C', '100 A', 'Cage'): 'S803P-C100', ('S800P (50 kA, 80 to 125 A)', '3P', 'C', '100 A', 'Ring lug'): 'S803P-C100-R', ('S800P (50 kA, 80 to 125 A)', '3P', 'C', '125 A', 'Cage'): 'S803P-C125', ('S800P (50 kA, 80 to 125 A)', '3P', 'C', '125 A', 'Ring lug'): 'S803P-C125-R',
    ('S800P (50 kA, 80 to 125 A)', '3P', 'D', '80 A', 'Cage'): 'S803P-D80', ('S800P (50 kA, 80 to 125 A)', '3P', 'D', '80 A', 'Ring lug'): 'S803P-D80-R', ('S800P (50 kA, 80 to 125 A)', '3P', 'D', '100 A', 'Cage'): 'S803P-D100', ('S800P (50 kA, 80 to 125 A)', '3P', 'D', '100 A', 'Ring lug'): 'S803P-D100-R',
    ('S800P (50 kA, 80 to 125 A)', '3P', 'D', '125 A', 'Cage'): 'S803P-D125', ('S800P (50 kA, 80 to 125 A)', '3P', 'D', '125 A', 'Ring lug'): 'S803P-D125-R', ('S800P (50 kA, 80 to 125 A)', '3P', 'K', '80 A', 'Cage'): 'S803P-K80', ('S800P (50 kA, 80 to 125 A)', '3P', 'K', '80 A', 'Ring lug'): 'S803P-K80-R',
    ('S800P (50 kA, 80 to 125 A)', '3P', 'K', '100 A', 'Cage'): 'S803P-K100', ('S800P (50 kA, 80 to 125 A)', '3P', 'K', '100 A', 'Ring lug'): 'S803P-K100-R', ('S800P (50 kA, 80 to 125 A)', '3P', 'K', '125 A', 'Cage'): 'S803P-K125', ('S800P (50 kA, 80 to 125 A)', '3P', 'K', '125 A', 'Ring lug'): 'S803P-K125-R',
    ('S800P (50 kA, 80 to 125 A)', '4P', 'B', '80 A', 'Cage'): 'S804P-B80', ('S800P (50 kA, 80 to 125 A)', '4P', 'B', '80 A', 'Ring lug'): 'S804P-B80-R', ('S800P (50 kA, 80 to 125 A)', '4P', 'B', '100 A', 'Cage'): 'S804P-B100', ('S800P (50 kA, 80 to 125 A)', '4P', 'B', '100 A', 'Ring lug'): 'S804P-B100-R',
    ('S800P (50 kA, 80 to 125 A)', '4P', 'B', '125 A', 'Cage'): 'S804P-B125', ('S800P (50 kA, 80 to 125 A)', '4P', 'B', '125 A', 'Ring lug'): 'S804P-B125-R', ('S800P (50 kA, 80 to 125 A)', '4P', 'C', '80 A', 'Cage'): 'S804P-C80', ('S800P (50 kA, 80 to 125 A)', '4P', 'C', '80 A', 'Ring lug'): 'S804P-C80-R',
    ('S800P (50 kA, 80 to 125 A)', '4P', 'C', '100 A', 'Cage'): 'S804P-C100', ('S800P (50 kA, 80 to 125 A)', '4P', 'C', '100 A', 'Ring lug'): 'S804P-C100-R', ('S800P (50 kA, 80 to 125 A)', '4P', 'C', '125 A', 'Cage'): 'S804P-C125', ('S800P (50 kA, 80 to 125 A)', '4P', 'C', '125 A', 'Ring lug'): 'S804P-C125-R',
    ('S800P (50 kA, 80 to 125 A)', '4P', 'D', '80 A', 'Cage'): 'S804P-D80', ('S800P (50 kA, 80 to 125 A)', '4P', 'D', '80 A', 'Ring lug'): 'S804P-D80-R', ('S800P (50 kA, 80 to 125 A)', '4P', 'D', '100 A', 'Cage'): 'S804P-D100', ('S800P (50 kA, 80 to 125 A)', '4P', 'D', '100 A', 'Ring lug'): 'S804P-D100-R',
    ('S800P (50 kA, 80 to 125 A)', '4P', 'D', '125 A', 'Cage'): 'S804P-D125', ('S800P (50 kA, 80 to 125 A)', '4P', 'D', '125 A', 'Ring lug'): 'S804P-D125-R', ('S800P (50 kA, 80 to 125 A)', '4P', 'K', '80 A', 'Cage'): 'S804P-K80', ('S800P (50 kA, 80 to 125 A)', '4P', 'K', '80 A', 'Ring lug'): 'S804P-K80-R',
    ('S800P (50 kA, 80 to 125 A)', '4P', 'K', '100 A', 'Cage'): 'S804P-K100', ('S800P (50 kA, 80 to 125 A)', '4P', 'K', '100 A', 'Ring lug'): 'S804P-K100-R', ('S800P (50 kA, 80 to 125 A)', '4P', 'K', '125 A', 'Cage'): 'S804P-K125', ('S800P (50 kA, 80 to 125 A)', '4P', 'K', '125 A', 'Ring lug'): 'S804P-K125-R',
    ('S800S (50 kA)', '1P', 'B', '0.5 A', 'Cage'): 'S801S-B0,5', ('S800S (50 kA)', '1P', 'B', '1 A', 'Cage'): 'S801S-B1', ('S800S (50 kA)', '1P', 'B', '1.6 A', 'Cage'): 'S801S-B1,6', ('S800S (50 kA)', '1P', 'B', '2 A', 'Cage'): 'S801S-B2',
    ('S800S (50 kA)', '1P', 'B', '2.5 A', 'Cage'): 'S801S-B2,5', ('S800S (50 kA)', '1P', 'B', '3 A', 'Cage'): 'S801S-B3', ('S800S (50 kA)', '1P', 'B', '4 A', 'Cage'): 'S801S-B4', ('S800S (50 kA)', '1P', 'B', '5 A', 'Cage'): 'S801S-B5',
    ('S800S (50 kA)', '1P', 'B', '6 A', 'Cage'): 'S801S-B6', ('S800S (50 kA)', '1P', 'B', '6 A', 'Ring lug'): 'S801S-B6-R', ('S800S (50 kA)', '1P', 'B', '8 A', 'Cage'): 'S801S-B8', ('S800S (50 kA)', '1P', 'B', '8 A', 'Ring lug'): 'S801S-B8-R',
    ('S800S (50 kA)', '1P', 'B', '10 A', 'Cage'): 'S801S-B10', ('S800S (50 kA)', '1P', 'B', '10 A', 'Ring lug'): 'S801S-B10-R', ('S800S (50 kA)', '1P', 'B', '13 A', 'Cage'): 'S801S-B13', ('S800S (50 kA)', '1P', 'B', '13 A', 'Ring lug'): 'S801S-B13-R',
    ('S800S (50 kA)', '1P', 'B', '16 A', 'Cage'): 'S801S-B16', ('S800S (50 kA)', '1P', 'B', '16 A', 'Ring lug'): 'S801S-B16-R', ('S800S (50 kA)', '1P', 'B', '20 A', 'Cage'): 'S801S-B20', ('S800S (50 kA)', '1P', 'B', '20 A', 'Ring lug'): 'S801S-B20-R',
    ('S800S (50 kA)', '1P', 'B', '25 A', 'Cage'): 'S801S-B25', ('S800S (50 kA)', '1P', 'B', '25 A', 'Ring lug'): 'S801S-B25-R', ('S800S (50 kA)', '1P', 'B', '32 A', 'Cage'): 'S801S-B32', ('S800S (50 kA)', '1P', 'B', '32 A', 'Ring lug'): 'S801S-B32-R',
    ('S800S (50 kA)', '1P', 'B', '40 A', 'Cage'): 'S801S-B40', ('S800S (50 kA)', '1P', 'B', '40 A', 'Ring lug'): 'S801S-B40-R', ('S800S (50 kA)', '1P', 'B', '50 A', 'Cage'): 'S801S-B50', ('S800S (50 kA)', '1P', 'B', '50 A', 'Ring lug'): 'S801S-B50-R',
    ('S800S (50 kA)', '1P', 'B', '63 A', 'Cage'): 'S801S-B63', ('S800S (50 kA)', '1P', 'B', '63 A', 'Ring lug'): 'S801S-B63-R', ('S800S (50 kA)', '1P', 'C', '0.5 A', 'Cage'): 'S801S-C0,5', ('S800S (50 kA)', '1P', 'C', '1 A', 'Cage'): 'S801S-C1',
    ('S800S (50 kA)', '1P', 'C', '1.6 A', 'Cage'): 'S801S-C1,6', ('S800S (50 kA)', '1P', 'C', '2 A', 'Cage'): 'S801S-C2', ('S800S (50 kA)', '1P', 'C', '2.5 A', 'Cage'): 'S801S-C2,5', ('S800S (50 kA)', '1P', 'C', '3 A', 'Cage'): 'S801S-C3',
    ('S800S (50 kA)', '1P', 'C', '4 A', 'Cage'): 'S801S-C4', ('S800S (50 kA)', '1P', 'C', '5 A', 'Cage'): 'S801S-C5', ('S800S (50 kA)', '1P', 'C', '6 A', 'Cage'): 'S801S-C6', ('S800S (50 kA)', '1P', 'C', '6 A', 'Ring lug'): 'S801S-C6-R',
    ('S800S (50 kA)', '1P', 'C', '8 A', 'Cage'): 'S801S-C8', ('S800S (50 kA)', '1P', 'C', '8 A', 'Ring lug'): 'S801S-C8-R', ('S800S (50 kA)', '1P', 'C', '10 A', 'Cage'): 'S801S-C10', ('S800S (50 kA)', '1P', 'C', '10 A', 'Ring lug'): 'S801S-C10-R',
    ('S800S (50 kA)', '1P', 'C', '13 A', 'Cage'): 'S801S-C13', ('S800S (50 kA)', '1P', 'C', '13 A', 'Ring lug'): 'S801S-C13-R', ('S800S (50 kA)', '1P', 'C', '16 A', 'Cage'): 'S801S-C16', ('S800S (50 kA)', '1P', 'C', '16 A', 'Ring lug'): 'S801S-C16-R',
    ('S800S (50 kA)', '1P', 'C', '20 A', 'Cage'): 'S801S-C20', ('S800S (50 kA)', '1P', 'C', '20 A', 'Ring lug'): 'S801S-C20-R', ('S800S (50 kA)', '1P', 'C', '25 A', 'Cage'): 'S801S-C25', ('S800S (50 kA)', '1P', 'C', '25 A', 'Ring lug'): 'S801S-C25-R',
    ('S800S (50 kA)', '1P', 'C', '32 A', 'Cage'): 'S801S-C32', ('S800S (50 kA)', '1P', 'C', '32 A', 'Ring lug'): 'S801S-C32-R', ('S800S (50 kA)', '1P', 'C', '40 A', 'Cage'): 'S801S-C40', ('S800S (50 kA)', '1P', 'C', '40 A', 'Ring lug'): 'S801S-C40-R',
    ('S800S (50 kA)', '1P', 'C', '50 A', 'Cage'): 'S801S-C50', ('S800S (50 kA)', '1P', 'C', '50 A', 'Ring lug'): 'S801S-C50-R', ('S800S (50 kA)', '1P', 'C', '63 A', 'Cage'): 'S801S-C63', ('S800S (50 kA)', '1P', 'C', '63 A', 'Ring lug'): 'S801S-C63-R',
    ('S800S (50 kA)', '1P', 'D', '0.5 A', 'Cage'): 'S801S-D0,5', ('S800S (50 kA)', '1P', 'D', '1 A', 'Cage'): 'S801S-D1', ('S800S (50 kA)', '1P', 'D', '1.6 A', 'Cage'): 'S801S-D1,6', ('S800S (50 kA)', '1P', 'D', '2 A', 'Cage'): 'S801S-D2',
    ('S800S (50 kA)', '1P', 'D', '2.5 A', 'Cage'): 'S801S-D2,5', ('S800S (50 kA)', '1P', 'D', '3 A', 'Cage'): 'S801S-D3', ('S800S (50 kA)', '1P', 'D', '4 A', 'Cage'): 'S801S-D4', ('S800S (50 kA)', '1P', 'D', '5 A', 'Cage'): 'S801S-D5',
    ('S800S (50 kA)', '1P', 'D', '6 A', 'Cage'): 'S801S-D6', ('S800S (50 kA)', '1P', 'D', '6 A', 'Ring lug'): 'S801S-D6-R', ('S800S (50 kA)', '1P', 'D', '8 A', 'Cage'): 'S801S-D8', ('S800S (50 kA)', '1P', 'D', '8 A', 'Ring lug'): 'S801S-D8-R',
    ('S800S (50 kA)', '1P', 'D', '10 A', 'Cage'): 'S801S-D10', ('S800S (50 kA)', '1P', 'D', '10 A', 'Ring lug'): 'S801S-D10-R', ('S800S (50 kA)', '1P', 'D', '13 A', 'Cage'): 'S801S-D13', ('S800S (50 kA)', '1P', 'D', '13 A', 'Ring lug'): 'S801S-D13-R',
    ('S800S (50 kA)', '1P', 'D', '16 A', 'Cage'): 'S801S-D16', ('S800S (50 kA)', '1P', 'D', '16 A', 'Ring lug'): 'S801S-D16-R', ('S800S (50 kA)', '1P', 'D', '20 A', 'Cage'): 'S801S-D20', ('S800S (50 kA)', '1P', 'D', '20 A', 'Ring lug'): 'S801S-D20-R',
    ('S800S (50 kA)', '1P', 'D', '25 A', 'Cage'): 'S801S-D25', ('S800S (50 kA)', '1P', 'D', '25 A', 'Ring lug'): 'S801S-D25-R', ('S800S (50 kA)', '1P', 'D', '32 A', 'Cage'): 'S801S-D32', ('S800S (50 kA)', '1P', 'D', '32 A', 'Ring lug'): 'S801S-D32-R',
    ('S800S (50 kA)', '1P', 'D', '40 A', 'Cage'): 'S801S-D40', ('S800S (50 kA)', '1P', 'D', '40 A', 'Ring lug'): 'S801S-D40-R', ('S800S (50 kA)', '1P', 'D', '50 A', 'Cage'): 'S801S-D50', ('S800S (50 kA)', '1P', 'D', '50 A', 'Ring lug'): 'S801S-D50-R',
    ('S800S (50 kA)', '1P', 'D', '63 A', 'Cage'): 'S801S-D63', ('S800S (50 kA)', '1P', 'D', '63 A', 'Ring lug'): 'S801S-D63-R', ('S800S (50 kA)', '1P', 'K', '0.5 A', 'Cage'): 'S801S-K0,5', ('S800S (50 kA)', '1P', 'K', '1 A', 'Cage'): 'S801S-K1',
    ('S800S (50 kA)', '1P', 'K', '1.6 A', 'Cage'): 'S801S-K1,6', ('S800S (50 kA)', '1P', 'K', '2 A', 'Cage'): 'S801S-K2', ('S800S (50 kA)', '1P', 'K', '2.5 A', 'Cage'): 'S801S-K2,5', ('S800S (50 kA)', '1P', 'K', '3 A', 'Cage'): 'S801S-K3',
    ('S800S (50 kA)', '1P', 'K', '4 A', 'Cage'): 'S801S-K4', ('S800S (50 kA)', '1P', 'K', '5 A', 'Cage'): 'S801S-K5', ('S800S (50 kA)', '1P', 'K', '6 A', 'Cage'): 'S801S-K6', ('S800S (50 kA)', '1P', 'K', '6 A', 'Ring lug'): 'S801S-K6-R',
    ('S800S (50 kA)', '1P', 'K', '8 A', 'Cage'): 'S801S-K8', ('S800S (50 kA)', '1P', 'K', '8 A', 'Ring lug'): 'S801S-K8-R', ('S800S (50 kA)', '1P', 'K', '10 A', 'Cage'): 'S801S-K10', ('S800S (50 kA)', '1P', 'K', '10 A', 'Ring lug'): 'S801S-K10-R',
    ('S800S (50 kA)', '1P', 'K', '13 A', 'Cage'): 'S801S-K13', ('S800S (50 kA)', '1P', 'K', '13 A', 'Ring lug'): 'S801S-K13-R', ('S800S (50 kA)', '1P', 'K', '16 A', 'Cage'): 'S801S-K16', ('S800S (50 kA)', '1P', 'K', '16 A', 'Ring lug'): 'S801S-K16-R',
    ('S800S (50 kA)', '1P', 'K', '20 A', 'Cage'): 'S801S-K20', ('S800S (50 kA)', '1P', 'K', '20 A', 'Ring lug'): 'S801S-K20-R', ('S800S (50 kA)', '1P', 'K', '25 A', 'Cage'): 'S801S-K25', ('S800S (50 kA)', '1P', 'K', '25 A', 'Ring lug'): 'S801S-K25-R',
    ('S800S (50 kA)', '1P', 'K', '32 A', 'Cage'): 'S801S-K32', ('S800S (50 kA)', '1P', 'K', '32 A', 'Ring lug'): 'S801S-K32-R', ('S800S (50 kA)', '1P', 'K', '40 A', 'Cage'): 'S801S-K40', ('S800S (50 kA)', '1P', 'K', '40 A', 'Ring lug'): 'S801S-K40-R',
    ('S800S (50 kA)', '1P', 'K', '50 A', 'Cage'): 'S801S-K50', ('S800S (50 kA)', '1P', 'K', '50 A', 'Ring lug'): 'S801S-K50-R', ('S800S (50 kA)', '1P', 'K', '63 A', 'Cage'): 'S801S-K63', ('S800S (50 kA)', '1P', 'K', '63 A', 'Ring lug'): 'S801S-K63-R',
    ('S800S (50 kA)', '2P', 'B', '0.5 A', 'Cage'): 'S802S-B0,5', ('S800S (50 kA)', '2P', 'B', '1 A', 'Cage'): 'S802S-B1', ('S800S (50 kA)', '2P', 'B', '1.6 A', 'Cage'): 'S802S-B1,6', ('S800S (50 kA)', '2P', 'B', '2 A', 'Cage'): 'S802S-B2',
    ('S800S (50 kA)', '2P', 'B', '2.5 A', 'Cage'): 'S802S-B2,5', ('S800S (50 kA)', '2P', 'B', '3 A', 'Cage'): 'S802S-B3', ('S800S (50 kA)', '2P', 'B', '4 A', 'Cage'): 'S802S-B4', ('S800S (50 kA)', '2P', 'B', '5 A', 'Cage'): 'S802S-B5',
    ('S800S (50 kA)', '2P', 'B', '6 A', 'Cage'): 'S802S-B6', ('S800S (50 kA)', '2P', 'B', '6 A', 'Ring lug'): 'S802S-B6-R', ('S800S (50 kA)', '2P', 'B', '8 A', 'Cage'): 'S802S-B8', ('S800S (50 kA)', '2P', 'B', '8 A', 'Ring lug'): 'S802S-B8-R',
    ('S800S (50 kA)', '2P', 'B', '10 A', 'Cage'): 'S802S-B10', ('S800S (50 kA)', '2P', 'B', '10 A', 'Ring lug'): 'S802S-B10-R', ('S800S (50 kA)', '2P', 'B', '13 A', 'Cage'): 'S802S-B13', ('S800S (50 kA)', '2P', 'B', '13 A', 'Ring lug'): 'S802S-B13-R',
    ('S800S (50 kA)', '2P', 'B', '16 A', 'Cage'): 'S802S-B16', ('S800S (50 kA)', '2P', 'B', '16 A', 'Ring lug'): 'S802S-B16-R', ('S800S (50 kA)', '2P', 'B', '20 A', 'Cage'): 'S802S-B20', ('S800S (50 kA)', '2P', 'B', '20 A', 'Ring lug'): 'S802S-B20-R',
    ('S800S (50 kA)', '2P', 'B', '25 A', 'Cage'): 'S802S-B25', ('S800S (50 kA)', '2P', 'B', '25 A', 'Ring lug'): 'S802S-B25-R', ('S800S (50 kA)', '2P', 'B', '32 A', 'Cage'): 'S802S-B32', ('S800S (50 kA)', '2P', 'B', '32 A', 'Ring lug'): 'S802S-B32-R',
    ('S800S (50 kA)', '2P', 'B', '40 A', 'Cage'): 'S802S-B40', ('S800S (50 kA)', '2P', 'B', '40 A', 'Ring lug'): 'S802S-B40-R', ('S800S (50 kA)', '2P', 'B', '50 A', 'Cage'): 'S802S-B50', ('S800S (50 kA)', '2P', 'B', '50 A', 'Ring lug'): 'S802S-B50-R',
    ('S800S (50 kA)', '2P', 'B', '63 A', 'Cage'): 'S802S-B63', ('S800S (50 kA)', '2P', 'B', '63 A', 'Ring lug'): 'S802S-B63-R', ('S800S (50 kA)', '2P', 'C', '0.5 A', 'Cage'): 'S802S-C0,5', ('S800S (50 kA)', '2P', 'C', '1 A', 'Cage'): 'S802S-C1',
    ('S800S (50 kA)', '2P', 'C', '1.6 A', 'Cage'): 'S802S-C1,6', ('S800S (50 kA)', '2P', 'C', '2 A', 'Cage'): 'S802S-C2', ('S800S (50 kA)', '2P', 'C', '2.5 A', 'Cage'): 'S802S-C2,5', ('S800S (50 kA)', '2P', 'C', '3 A', 'Cage'): 'S802S-C3',
    ('S800S (50 kA)', '2P', 'C', '4 A', 'Cage'): 'S802S-C4', ('S800S (50 kA)', '2P', 'C', '5 A', 'Cage'): 'S802S-C5', ('S800S (50 kA)', '2P', 'C', '6 A', 'Cage'): 'S802S-C6', ('S800S (50 kA)', '2P', 'C', '6 A', 'Ring lug'): 'S802S-C6-R',
    ('S800S (50 kA)', '2P', 'C', '8 A', 'Cage'): 'S802S-C8', ('S800S (50 kA)', '2P', 'C', '8 A', 'Ring lug'): 'S802S-C8-R', ('S800S (50 kA)', '2P', 'C', '10 A', 'Cage'): 'S802S-C10', ('S800S (50 kA)', '2P', 'C', '10 A', 'Ring lug'): 'S802S-C10-R',
    ('S800S (50 kA)', '2P', 'C', '13 A', 'Cage'): 'S802S-C13', ('S800S (50 kA)', '2P', 'C', '13 A', 'Ring lug'): 'S802S-C13-R', ('S800S (50 kA)', '2P', 'C', '16 A', 'Cage'): 'S802S-C16', ('S800S (50 kA)', '2P', 'C', '16 A', 'Ring lug'): 'S802S-C16-R',
    ('S800S (50 kA)', '2P', 'C', '20 A', 'Cage'): 'S802S-C20', ('S800S (50 kA)', '2P', 'C', '20 A', 'Ring lug'): 'S802S-C20-R', ('S800S (50 kA)', '2P', 'C', '25 A', 'Cage'): 'S802S-C25', ('S800S (50 kA)', '2P', 'C', '25 A', 'Ring lug'): 'S802S-C25-R',
    ('S800S (50 kA)', '2P', 'C', '32 A', 'Cage'): 'S802S-C32', ('S800S (50 kA)', '2P', 'C', '32 A', 'Ring lug'): 'S802S-C32-R', ('S800S (50 kA)', '2P', 'C', '40 A', 'Cage'): 'S802S-C40', ('S800S (50 kA)', '2P', 'C', '40 A', 'Ring lug'): 'S802S-C40-R',
    ('S800S (50 kA)', '2P', 'C', '50 A', 'Cage'): 'S802S-C50', ('S800S (50 kA)', '2P', 'C', '50 A', 'Ring lug'): 'S802S-C50-R', ('S800S (50 kA)', '2P', 'C', '63 A', 'Cage'): 'S802S-C63', ('S800S (50 kA)', '2P', 'C', '63 A', 'Ring lug'): 'S802S-C63-R',
    ('S800S (50 kA)', '2P', 'D', '0.5 A', 'Cage'): 'S802S-D0,5', ('S800S (50 kA)', '2P', 'D', '1 A', 'Cage'): 'S802S-D1', ('S800S (50 kA)', '2P', 'D', '1.6 A', 'Cage'): 'S802S-D1,6', ('S800S (50 kA)', '2P', 'D', '2 A', 'Cage'): 'S802S-D2',
    ('S800S (50 kA)', '2P', 'D', '2.5 A', 'Cage'): 'S802S-D2,5', ('S800S (50 kA)', '2P', 'D', '3 A', 'Cage'): 'S802S-D3', ('S800S (50 kA)', '2P', 'D', '4 A', 'Cage'): 'S802S-D4', ('S800S (50 kA)', '2P', 'D', '5 A', 'Cage'): 'S802S-D5',
    ('S800S (50 kA)', '2P', 'D', '6 A', 'Cage'): 'S802S-D6', ('S800S (50 kA)', '2P', 'D', '6 A', 'Ring lug'): 'S802S-D6-R', ('S800S (50 kA)', '2P', 'D', '8 A', 'Cage'): 'S802S-D8', ('S800S (50 kA)', '2P', 'D', '8 A', 'Ring lug'): 'S802S-D8-R',
    ('S800S (50 kA)', '2P', 'D', '10 A', 'Cage'): 'S802S-D10', ('S800S (50 kA)', '2P', 'D', '10 A', 'Ring lug'): 'S802S-D10-R', ('S800S (50 kA)', '2P', 'D', '13 A', 'Cage'): 'S802S-D13', ('S800S (50 kA)', '2P', 'D', '13 A', 'Ring lug'): 'S802S-D13-R',
    ('S800S (50 kA)', '2P', 'D', '16 A', 'Cage'): 'S802S-D16', ('S800S (50 kA)', '2P', 'D', '16 A', 'Ring lug'): 'S802S-D16-R', ('S800S (50 kA)', '2P', 'D', '20 A', 'Cage'): 'S802S-D20', ('S800S (50 kA)', '2P', 'D', '20 A', 'Ring lug'): 'S802S-D20-R',
    ('S800S (50 kA)', '2P', 'D', '25 A', 'Cage'): 'S802S-D25', ('S800S (50 kA)', '2P', 'D', '25 A', 'Ring lug'): 'S802S-D25-R', ('S800S (50 kA)', '2P', 'D', '32 A', 'Cage'): 'S802S-D32', ('S800S (50 kA)', '2P', 'D', '32 A', 'Ring lug'): 'S802S-D32-R',
    ('S800S (50 kA)', '2P', 'D', '40 A', 'Cage'): 'S802S-D40', ('S800S (50 kA)', '2P', 'D', '40 A', 'Ring lug'): 'S802S-D40-R', ('S800S (50 kA)', '2P', 'D', '50 A', 'Cage'): 'S802S-D50', ('S800S (50 kA)', '2P', 'D', '50 A', 'Ring lug'): 'S802S-D50-R',
    ('S800S (50 kA)', '2P', 'D', '63 A', 'Cage'): 'S802S-D63', ('S800S (50 kA)', '2P', 'D', '63 A', 'Ring lug'): 'S802S-D63-R', ('S800S (50 kA)', '2P', 'K', '0.5 A', 'Cage'): 'S802S-K0,5', ('S800S (50 kA)', '2P', 'K', '1 A', 'Cage'): 'S802S-K1',
    ('S800S (50 kA)', '2P', 'K', '1.6 A', 'Cage'): 'S802S-K1,6', ('S800S (50 kA)', '2P', 'K', '2 A', 'Cage'): 'S802S-K2', ('S800S (50 kA)', '2P', 'K', '2.5 A', 'Cage'): 'S802S-K2,5', ('S800S (50 kA)', '2P', 'K', '3 A', 'Cage'): 'S802S-K3',
    ('S800S (50 kA)', '2P', 'K', '4 A', 'Cage'): 'S802S-K4', ('S800S (50 kA)', '2P', 'K', '5 A', 'Cage'): 'S802S-K5', ('S800S (50 kA)', '2P', 'K', '6 A', 'Cage'): 'S802S-K6', ('S800S (50 kA)', '2P', 'K', '6 A', 'Ring lug'): 'S802S-K6-R',
    ('S800S (50 kA)', '2P', 'K', '8 A', 'Cage'): 'S802S-K8', ('S800S (50 kA)', '2P', 'K', '8 A', 'Ring lug'): 'S802S-K8-R', ('S800S (50 kA)', '2P', 'K', '10 A', 'Cage'): 'S802S-K10', ('S800S (50 kA)', '2P', 'K', '10 A', 'Ring lug'): 'S802S-K10-R',
    ('S800S (50 kA)', '2P', 'K', '13 A', 'Cage'): 'S802S-K13', ('S800S (50 kA)', '2P', 'K', '13 A', 'Ring lug'): 'S802S-K13-R', ('S800S (50 kA)', '2P', 'K', '16 A', 'Cage'): 'S802S-K16', ('S800S (50 kA)', '2P', 'K', '16 A', 'Ring lug'): 'S802S-K16-R',
    ('S800S (50 kA)', '2P', 'K', '20 A', 'Cage'): 'S802S-K20', ('S800S (50 kA)', '2P', 'K', '20 A', 'Ring lug'): 'S802S-K20-R', ('S800S (50 kA)', '2P', 'K', '25 A', 'Cage'): 'S802S-K25', ('S800S (50 kA)', '2P', 'K', '25 A', 'Ring lug'): 'S802S-K25-R',
    ('S800S (50 kA)', '2P', 'K', '32 A', 'Cage'): 'S802S-K32', ('S800S (50 kA)', '2P', 'K', '32 A', 'Ring lug'): 'S802S-K32-R', ('S800S (50 kA)', '2P', 'K', '40 A', 'Cage'): 'S802S-K40', ('S800S (50 kA)', '2P', 'K', '40 A', 'Ring lug'): 'S802S-K40-R',
    ('S800S (50 kA)', '2P', 'K', '50 A', 'Cage'): 'S802S-K50', ('S800S (50 kA)', '2P', 'K', '50 A', 'Ring lug'): 'S802S-K50-R', ('S800S (50 kA)', '2P', 'K', '63 A', 'Cage'): 'S802S-K63', ('S800S (50 kA)', '2P', 'K', '63 A', 'Ring lug'): 'S802S-K63-R',
    ('S800S (50 kA)', '3P', 'B', '0.5 A', 'Cage'): 'S803S-B0,5', ('S800S (50 kA)', '3P', 'B', '1 A', 'Cage'): 'S803S-B1', ('S800S (50 kA)', '3P', 'B', '1.6 A', 'Cage'): 'S803S-B1,6', ('S800S (50 kA)', '3P', 'B', '2 A', 'Cage'): 'S803S-B2',
    ('S800S (50 kA)', '3P', 'B', '2.5 A', 'Cage'): 'S803S-B2,5', ('S800S (50 kA)', '3P', 'B', '3 A', 'Cage'): 'S803S-B3', ('S800S (50 kA)', '3P', 'B', '4 A', 'Cage'): 'S803S-B4', ('S800S (50 kA)', '3P', 'B', '5 A', 'Cage'): 'S803S-B5',
    ('S800S (50 kA)', '3P', 'B', '6 A', 'Cage'): 'S803S-B6', ('S800S (50 kA)', '3P', 'B', '6 A', 'Ring lug'): 'S803S-B6-R', ('S800S (50 kA)', '3P', 'B', '8 A', 'Cage'): 'S803S-B8', ('S800S (50 kA)', '3P', 'B', '8 A', 'Ring lug'): 'S803S-B8-R',
    ('S800S (50 kA)', '3P', 'B', '10 A', 'Cage'): 'S803S-B10', ('S800S (50 kA)', '3P', 'B', '10 A', 'Ring lug'): 'S803S-B10-R', ('S800S (50 kA)', '3P', 'B', '13 A', 'Cage'): 'S803S-B13', ('S800S (50 kA)', '3P', 'B', '13 A', 'Ring lug'): 'S803S-B13-R',
    ('S800S (50 kA)', '3P', 'B', '16 A', 'Cage'): 'S803S-B16', ('S800S (50 kA)', '3P', 'B', '16 A', 'Ring lug'): 'S803S-B16-R', ('S800S (50 kA)', '3P', 'B', '20 A', 'Cage'): 'S803S-B20', ('S800S (50 kA)', '3P', 'B', '20 A', 'Ring lug'): 'S803S-B20-R',
    ('S800S (50 kA)', '3P', 'B', '25 A', 'Cage'): 'S803S-B25', ('S800S (50 kA)', '3P', 'B', '25 A', 'Ring lug'): 'S803S-B25-R', ('S800S (50 kA)', '3P', 'B', '32 A', 'Cage'): 'S803S-B32', ('S800S (50 kA)', '3P', 'B', '32 A', 'Ring lug'): 'S803S-B32-R',
    ('S800S (50 kA)', '3P', 'B', '40 A', 'Cage'): 'S803S-B40', ('S800S (50 kA)', '3P', 'B', '40 A', 'Ring lug'): 'S803S-B40-R', ('S800S (50 kA)', '3P', 'B', '50 A', 'Cage'): 'S803S-B50', ('S800S (50 kA)', '3P', 'B', '50 A', 'Ring lug'): 'S803S-B50-R',
    ('S800S (50 kA)', '3P', 'B', '63 A', 'Cage'): 'S803S-B63', ('S800S (50 kA)', '3P', 'B', '63 A', 'Ring lug'): 'S803S-B63-R', ('S800S (50 kA)', '3P', 'C', '0.5 A', 'Cage'): 'S803S-C0,5', ('S800S (50 kA)', '3P', 'C', '1 A', 'Cage'): 'S803S-C1',
    ('S800S (50 kA)', '3P', 'C', '1.6 A', 'Cage'): 'S803S-C1,6', ('S800S (50 kA)', '3P', 'C', '2 A', 'Cage'): 'S803S-C2', ('S800S (50 kA)', '3P', 'C', '2.5 A', 'Cage'): 'S803S-C2,5', ('S800S (50 kA)', '3P', 'C', '3 A', 'Cage'): 'S803S-C3',
    ('S800S (50 kA)', '3P', 'C', '4 A', 'Cage'): 'S803S-C4', ('S800S (50 kA)', '3P', 'C', '5 A', 'Cage'): 'S803S-C5', ('S800S (50 kA)', '3P', 'C', '6 A', 'Cage'): 'S803S-C6', ('S800S (50 kA)', '3P', 'C', '6 A', 'Ring lug'): 'S803S-C6-R',
    ('S800S (50 kA)', '3P', 'C', '8 A', 'Cage'): 'S803S-C8', ('S800S (50 kA)', '3P', 'C', '8 A', 'Ring lug'): 'S803S-C8-R', ('S800S (50 kA)', '3P', 'C', '10 A', 'Cage'): 'S803S-C10', ('S800S (50 kA)', '3P', 'C', '10 A', 'Ring lug'): 'S803S-C10-R',
    ('S800S (50 kA)', '3P', 'C', '13 A', 'Cage'): 'S803S-C13', ('S800S (50 kA)', '3P', 'C', '13 A', 'Ring lug'): 'S803S-C13-R', ('S800S (50 kA)', '3P', 'C', '16 A', 'Cage'): 'S803S-C16', ('S800S (50 kA)', '3P', 'C', '16 A', 'Ring lug'): 'S803S-C16-R',
    ('S800S (50 kA)', '3P', 'C', '20 A', 'Cage'): 'S803S-C20', ('S800S (50 kA)', '3P', 'C', '20 A', 'Ring lug'): 'S803S-C20-R', ('S800S (50 kA)', '3P', 'C', '25 A', 'Cage'): 'S803S-C25', ('S800S (50 kA)', '3P', 'C', '25 A', 'Ring lug'): 'S803S-C25-R',
    ('S800S (50 kA)', '3P', 'C', '32 A', 'Cage'): 'S803S-C32', ('S800S (50 kA)', '3P', 'C', '32 A', 'Ring lug'): 'S803S-C32-R', ('S800S (50 kA)', '3P', 'C', '40 A', 'Cage'): 'S803S-C40', ('S800S (50 kA)', '3P', 'C', '40 A', 'Ring lug'): 'S803S-C40-R',
    ('S800S (50 kA)', '3P', 'C', '50 A', 'Cage'): 'S803S-C50', ('S800S (50 kA)', '3P', 'C', '50 A', 'Ring lug'): 'S803S-C50-R', ('S800S (50 kA)', '3P', 'C', '63 A', 'Cage'): 'S803S-C63', ('S800S (50 kA)', '3P', 'C', '63 A', 'Ring lug'): 'S803S-C63-R',
    ('S800S (50 kA)', '3P', 'D', '0.5 A', 'Cage'): 'S803S-D0,5', ('S800S (50 kA)', '3P', 'D', '1 A', 'Cage'): 'S803S-D1', ('S800S (50 kA)', '3P', 'D', '1.6 A', 'Cage'): 'S803S-D1,6', ('S800S (50 kA)', '3P', 'D', '2 A', 'Cage'): 'S803S-D2',
    ('S800S (50 kA)', '3P', 'D', '2.5 A', 'Cage'): 'S803S-D2,5', ('S800S (50 kA)', '3P', 'D', '3 A', 'Cage'): 'S803S-D3', ('S800S (50 kA)', '3P', 'D', '4 A', 'Cage'): 'S803S-D4', ('S800S (50 kA)', '3P', 'D', '5 A', 'Cage'): 'S803S-D5',
    ('S800S (50 kA)', '3P', 'D', '6 A', 'Cage'): 'S803S-D6', ('S800S (50 kA)', '3P', 'D', '6 A', 'Ring lug'): 'S803S-D6-R', ('S800S (50 kA)', '3P', 'D', '8 A', 'Cage'): 'S803S-D8', ('S800S (50 kA)', '3P', 'D', '8 A', 'Ring lug'): 'S803S-D8-R',
    ('S800S (50 kA)', '3P', 'D', '10 A', 'Cage'): 'S803S-D10', ('S800S (50 kA)', '3P', 'D', '10 A', 'Ring lug'): 'S803S-D10-R', ('S800S (50 kA)', '3P', 'D', '13 A', 'Cage'): 'S803S-D13', ('S800S (50 kA)', '3P', 'D', '13 A', 'Ring lug'): 'S803S-D13-R',
    ('S800S (50 kA)', '3P', 'D', '16 A', 'Cage'): 'S803S-D16', ('S800S (50 kA)', '3P', 'D', '16 A', 'Ring lug'): 'S803S-D16-R', ('S800S (50 kA)', '3P', 'D', '20 A', 'Cage'): 'S803S-D20', ('S800S (50 kA)', '3P', 'D', '20 A', 'Ring lug'): 'S803S-D20-R',
    ('S800S (50 kA)', '3P', 'D', '25 A', 'Cage'): 'S803S-D25', ('S800S (50 kA)', '3P', 'D', '25 A', 'Ring lug'): 'S803S-D25-R', ('S800S (50 kA)', '3P', 'D', '32 A', 'Cage'): 'S803S-D32', ('S800S (50 kA)', '3P', 'D', '32 A', 'Ring lug'): 'S803S-D32-R',
    ('S800S (50 kA)', '3P', 'D', '40 A', 'Cage'): 'S803S-D40', ('S800S (50 kA)', '3P', 'D', '40 A', 'Ring lug'): 'S803S-D40-R', ('S800S (50 kA)', '3P', 'D', '50 A', 'Cage'): 'S803S-D50', ('S800S (50 kA)', '3P', 'D', '50 A', 'Ring lug'): 'S803S-D50-R',
    ('S800S (50 kA)', '3P', 'D', '63 A', 'Cage'): 'S803S-D63', ('S800S (50 kA)', '3P', 'D', '63 A', 'Ring lug'): 'S803S-D63-R', ('S800S (50 kA)', '3P', 'K', '0.5 A', 'Cage'): 'S803S-K0,5', ('S800S (50 kA)', '3P', 'K', '1 A', 'Cage'): 'S803S-K1',
    ('S800S (50 kA)', '3P', 'K', '1.6 A', 'Cage'): 'S803S-K1,6', ('S800S (50 kA)', '3P', 'K', '2 A', 'Cage'): 'S803S-K2', ('S800S (50 kA)', '3P', 'K', '2.5 A', 'Cage'): 'S803S-K2,5', ('S800S (50 kA)', '3P', 'K', '3 A', 'Cage'): 'S803S-K3',
    ('S800S (50 kA)', '3P', 'K', '4 A', 'Cage'): 'S803S-K4', ('S800S (50 kA)', '3P', 'K', '5 A', 'Cage'): 'S803S-K5', ('S800S (50 kA)', '3P', 'K', '6 A', 'Cage'): 'S803S-K6', ('S800S (50 kA)', '3P', 'K', '6 A', 'Ring lug'): 'S803S-K6-R',
    ('S800S (50 kA)', '3P', 'K', '8 A', 'Cage'): 'S803S-K8', ('S800S (50 kA)', '3P', 'K', '8 A', 'Ring lug'): 'S803S-K8-R', ('S800S (50 kA)', '3P', 'K', '10 A', 'Cage'): 'S803S-K10', ('S800S (50 kA)', '3P', 'K', '10 A', 'Ring lug'): 'S803S-K10-R',
    ('S800S (50 kA)', '3P', 'K', '13 A', 'Cage'): 'S803S-K13', ('S800S (50 kA)', '3P', 'K', '13 A', 'Ring lug'): 'S803S-K13-R', ('S800S (50 kA)', '3P', 'K', '16 A', 'Cage'): 'S803S-K16', ('S800S (50 kA)', '3P', 'K', '16 A', 'Ring lug'): 'S803S-K16-R',
    ('S800S (50 kA)', '3P', 'K', '20 A', 'Cage'): 'S803S-K20', ('S800S (50 kA)', '3P', 'K', '20 A', 'Ring lug'): 'S803S-K20-R', ('S800S (50 kA)', '3P', 'K', '25 A', 'Cage'): 'S803S-K25', ('S800S (50 kA)', '3P', 'K', '25 A', 'Ring lug'): 'S803S-K25-R',
    ('S800S (50 kA)', '3P', 'K', '32 A', 'Cage'): 'S803S-K32', ('S800S (50 kA)', '3P', 'K', '32 A', 'Ring lug'): 'S803S-K32-R', ('S800S (50 kA)', '3P', 'K', '40 A', 'Cage'): 'S803S-K40', ('S800S (50 kA)', '3P', 'K', '40 A', 'Ring lug'): 'S803S-K40-R',
    ('S800S (50 kA)', '3P', 'K', '50 A', 'Cage'): 'S803S-K50', ('S800S (50 kA)', '3P', 'K', '50 A', 'Ring lug'): 'S803S-K50-R', ('S800S (50 kA)', '3P', 'K', '63 A', 'Ring lug'): 'S803S-K63-R', ('S800S (50 kA)', '4P', 'B', '0.5 A', 'Cage'): 'S804S-B0,5',
    ('S800S (50 kA)', '4P', 'B', '1 A', 'Cage'): 'S804S-B1', ('S800S (50 kA)', '4P', 'B', '1.6 A', 'Cage'): 'S804S-B1,6', ('S800S (50 kA)', '4P', 'B', '2 A', 'Cage'): 'S804S-B2', ('S800S (50 kA)', '4P', 'B', '2.5 A', 'Cage'): 'S804S-B2,5',
    ('S800S (50 kA)', '4P', 'B', '3 A', 'Cage'): 'S804S-B3', ('S800S (50 kA)', '4P', 'B', '4 A', 'Cage'): 'S804S-B4', ('S800S (50 kA)', '4P', 'B', '5 A', 'Cage'): 'S804S-B5', ('S800S (50 kA)', '4P', 'B', '6 A', 'Cage'): 'S804S-B6',
    ('S800S (50 kA)', '4P', 'B', '6 A', 'Ring lug'): 'S804S-B6-R', ('S800S (50 kA)', '4P', 'B', '8 A', 'Cage'): 'S804S-B8', ('S800S (50 kA)', '4P', 'B', '8 A', 'Ring lug'): 'S804S-B8-R', ('S800S (50 kA)', '4P', 'B', '10 A', 'Cage'): 'S804S-B10',
    ('S800S (50 kA)', '4P', 'B', '10 A', 'Ring lug'): 'S804S-B10-R', ('S800S (50 kA)', '4P', 'B', '13 A', 'Cage'): 'S804S-B13', ('S800S (50 kA)', '4P', 'B', '13 A', 'Ring lug'): 'S804S-B13-R', ('S800S (50 kA)', '4P', 'B', '16 A', 'Cage'): 'S804S-B16',
    ('S800S (50 kA)', '4P', 'B', '16 A', 'Ring lug'): 'S804S-B16-R', ('S800S (50 kA)', '4P', 'B', '20 A', 'Cage'): 'S804S-B20', ('S800S (50 kA)', '4P', 'B', '20 A', 'Ring lug'): 'S804S-B20-R', ('S800S (50 kA)', '4P', 'B', '25 A', 'Cage'): 'S804S-B25',
    ('S800S (50 kA)', '4P', 'B', '25 A', 'Ring lug'): 'S804S-B25-R', ('S800S (50 kA)', '4P', 'B', '32 A', 'Cage'): 'S804S-B32', ('S800S (50 kA)', '4P', 'B', '32 A', 'Ring lug'): 'S804S-B32-R', ('S800S (50 kA)', '4P', 'B', '40 A', 'Cage'): 'S804S-B40',
    ('S800S (50 kA)', '4P', 'B', '40 A', 'Ring lug'): 'S804S-B40-R', ('S800S (50 kA)', '4P', 'B', '50 A', 'Cage'): 'S804S-B50', ('S800S (50 kA)', '4P', 'B', '50 A', 'Ring lug'): 'S804S-B50-R', ('S800S (50 kA)', '4P', 'B', '63 A', 'Cage'): 'S804S-B63',
    ('S800S (50 kA)', '4P', 'B', '63 A', 'Ring lug'): 'S804S-B63-R', ('S800S (50 kA)', '4P', 'C', '0.5 A', 'Cage'): 'S804S-C0,5', ('S800S (50 kA)', '4P', 'C', '1 A', 'Cage'): 'S804S-C1', ('S800S (50 kA)', '4P', 'C', '1.6 A', 'Cage'): 'S804S-C1,6',
    ('S800S (50 kA)', '4P', 'C', '2 A', 'Cage'): 'S804S-C2', ('S800S (50 kA)', '4P', 'C', '2.5 A', 'Cage'): 'S804S-C2,5', ('S800S (50 kA)', '4P', 'C', '3 A', 'Cage'): 'S804S-C3', ('S800S (50 kA)', '4P', 'C', '4 A', 'Cage'): 'S804S-C4',
    ('S800S (50 kA)', '4P', 'C', '5 A', 'Cage'): 'S804S-C5', ('S800S (50 kA)', '4P', 'C', '6 A', 'Cage'): 'S804S-C6', ('S800S (50 kA)', '4P', 'C', '6 A', 'Ring lug'): 'S804S-C6-R', ('S800S (50 kA)', '4P', 'C', '8 A', 'Cage'): 'S804S-C8',
    ('S800S (50 kA)', '4P', 'C', '8 A', 'Ring lug'): 'S804S-C8-R', ('S800S (50 kA)', '4P', 'C', '10 A', 'Cage'): 'S804S-C10', ('S800S (50 kA)', '4P', 'C', '10 A', 'Ring lug'): 'S804S-C10-R', ('S800S (50 kA)', '4P', 'C', '13 A', 'Cage'): 'S804S-C13',
    ('S800S (50 kA)', '4P', 'C', '13 A', 'Ring lug'): 'S804S-C13-R', ('S800S (50 kA)', '4P', 'C', '16 A', 'Cage'): 'S804S-C16', ('S800S (50 kA)', '4P', 'C', '16 A', 'Ring lug'): 'S804S-C16-R', ('S800S (50 kA)', '4P', 'C', '20 A', 'Cage'): 'S804S-C20',
    ('S800S (50 kA)', '4P', 'C', '20 A', 'Ring lug'): 'S804S-C20-R', ('S800S (50 kA)', '4P', 'C', '25 A', 'Cage'): 'S804S-C25', ('S800S (50 kA)', '4P', 'C', '25 A', 'Ring lug'): 'S804S-C25-R', ('S800S (50 kA)', '4P', 'C', '32 A', 'Cage'): 'S804S-C32',
    ('S800S (50 kA)', '4P', 'C', '32 A', 'Ring lug'): 'S804S-C32-R', ('S800S (50 kA)', '4P', 'C', '40 A', 'Cage'): 'S804S-C40', ('S800S (50 kA)', '4P', 'C', '40 A', 'Ring lug'): 'S804S-C40-R', ('S800S (50 kA)', '4P', 'C', '50 A', 'Cage'): 'S804S-C50',
    ('S800S (50 kA)', '4P', 'C', '50 A', 'Ring lug'): 'S804S-C50-R', ('S800S (50 kA)', '4P', 'C', '63 A', 'Cage'): 'S804S-C63', ('S800S (50 kA)', '4P', 'C', '63 A', 'Ring lug'): 'S804S-C63-R', ('S800S (50 kA)', '4P', 'D', '0.5 A', 'Cage'): 'S804S-D0,5',
    ('S800S (50 kA)', '4P', 'D', '1 A', 'Cage'): 'S804S-D1', ('S800S (50 kA)', '4P', 'D', '1.6 A', 'Cage'): 'S804S-D1,6', ('S800S (50 kA)', '4P', 'D', '2 A', 'Cage'): 'S804S-D2', ('S800S (50 kA)', '4P', 'D', '2.5 A', 'Cage'): 'S804S-D2,5',
    ('S800S (50 kA)', '4P', 'D', '3 A', 'Cage'): 'S804S-D3', ('S800S (50 kA)', '4P', 'D', '4 A', 'Cage'): 'S804S-D4', ('S800S (50 kA)', '4P', 'D', '5 A', 'Cage'): 'S804S-D5', ('S800S (50 kA)', '4P', 'D', '6 A', 'Cage'): 'S804S-D6',
    ('S800S (50 kA)', '4P', 'D', '6 A', 'Ring lug'): 'S804S-D6-R', ('S800S (50 kA)', '4P', 'D', '8 A', 'Cage'): 'S804S-D8', ('S800S (50 kA)', '4P', 'D', '8 A', 'Ring lug'): 'S804S-D8-R', ('S800S (50 kA)', '4P', 'D', '10 A', 'Cage'): 'S804S-D10',
    ('S800S (50 kA)', '4P', 'D', '10 A', 'Ring lug'): 'S804S-D10-R', ('S800S (50 kA)', '4P', 'D', '13 A', 'Cage'): 'S804S-D13', ('S800S (50 kA)', '4P', 'D', '13 A', 'Ring lug'): 'S804S-D13-R', ('S800S (50 kA)', '4P', 'D', '16 A', 'Cage'): 'S804S-D16',
    ('S800S (50 kA)', '4P', 'D', '16 A', 'Ring lug'): 'S804S-D16-R', ('S800S (50 kA)', '4P', 'D', '20 A', 'Cage'): 'S804S-D20', ('S800S (50 kA)', '4P', 'D', '20 A', 'Ring lug'): 'S804S-D20-R', ('S800S (50 kA)', '4P', 'D', '25 A', 'Cage'): 'S804S-D25',
    ('S800S (50 kA)', '4P', 'D', '25 A', 'Ring lug'): 'S804S-D25-R', ('S800S (50 kA)', '4P', 'D', '32 A', 'Cage'): 'S804S-D32', ('S800S (50 kA)', '4P', 'D', '32 A', 'Ring lug'): 'S804S-D32-R', ('S800S (50 kA)', '4P', 'D', '40 A', 'Cage'): 'S804S-D40',
    ('S800S (50 kA)', '4P', 'D', '40 A', 'Ring lug'): 'S804S-D40-R', ('S800S (50 kA)', '4P', 'D', '50 A', 'Cage'): 'S804S-D50', ('S800S (50 kA)', '4P', 'D', '50 A', 'Ring lug'): 'S804S-D50-R', ('S800S (50 kA)', '4P', 'D', '63 A', 'Cage'): 'S804S-D63',
    ('S800S (50 kA)', '4P', 'D', '63 A', 'Ring lug'): 'S804S-D63-R', ('S800S (50 kA)', '4P', 'K', '0.5 A', 'Cage'): 'S804S-K0,5', ('S800S (50 kA)', '4P', 'K', '1 A', 'Cage'): 'S804S-K1', ('S800S (50 kA)', '4P', 'K', '1.6 A', 'Cage'): 'S804S-K1,6',
    ('S800S (50 kA)', '4P', 'K', '2 A', 'Cage'): 'S804S-K2', ('S800S (50 kA)', '4P', 'K', '2.5 A', 'Cage'): 'S804S-K2,5', ('S800S (50 kA)', '4P', 'K', '3 A', 'Cage'): 'S804S-K3', ('S800S (50 kA)', '4P', 'K', '4 A', 'Cage'): 'S804S-K4',
    ('S800S (50 kA)', '4P', 'K', '5 A', 'Cage'): 'S804S-K5', ('S800S (50 kA)', '4P', 'K', '6 A', 'Cage'): 'S804S-K6', ('S800S (50 kA)', '4P', 'K', '6 A', 'Ring lug'): 'S804S-K6-R', ('S800S (50 kA)', '4P', 'K', '8 A', 'Cage'): 'S804S-K8',
    ('S800S (50 kA)', '4P', 'K', '8 A', 'Ring lug'): 'S804S-K8-R', ('S800S (50 kA)', '4P', 'K', '10 A', 'Cage'): 'S804S-K10', ('S800S (50 kA)', '4P', 'K', '10 A', 'Ring lug'): 'S804S-K10-R', ('S800S (50 kA)', '4P', 'K', '13 A', 'Cage'): 'S804S-K13',
    ('S800S (50 kA)', '4P', 'K', '13 A', 'Ring lug'): 'S804S-K13-R', ('S800S (50 kA)', '4P', 'K', '16 A', 'Cage'): 'S804S-K16', ('S800S (50 kA)', '4P', 'K', '16 A', 'Ring lug'): 'S804S-K16-R', ('S800S (50 kA)', '4P', 'K', '20 A', 'Cage'): 'S804S-K20',
    ('S800S (50 kA)', '4P', 'K', '20 A', 'Ring lug'): 'S804S-K20-R', ('S800S (50 kA)', '4P', 'K', '25 A', 'Cage'): 'S804S-K25', ('S800S (50 kA)', '4P', 'K', '25 A', 'Ring lug'): 'S804S-K25-R', ('S800S (50 kA)', '4P', 'K', '32 A', 'Cage'): 'S804S-K32',
    ('S800S (50 kA)', '4P', 'K', '32 A', 'Ring lug'): 'S804S-K32-R', ('S800S (50 kA)', '4P', 'K', '40 A', 'Cage'): 'S804S-K40', ('S800S (50 kA)', '4P', 'K', '40 A', 'Ring lug'): 'S804S-K40-R', ('S800S (50 kA)', '4P', 'K', '50 A', 'Cage'): 'S804S-K50',
    ('S800S (50 kA)', '4P', 'K', '50 A', 'Ring lug'): 'S804S-K50-R', ('S800S (50 kA)', '4P', 'K', '63 A', 'Cage'): 'S804S-K63', ('S800S (50 kA)', '4P', 'K', '63 A', 'Ring lug'): 'S804S-K63-R', ('S800N (36 kA)', '1P', 'B', '6 A', 'Cage'): 'S801N-B6',
    ('S800N (36 kA)', '1P', 'B', '8 A', 'Cage'): 'S801N-B8', ('S800N (36 kA)', '1P', 'B', '10 A', 'Cage'): 'S801N-B10', ('S800N (36 kA)', '1P', 'B', '13 A', 'Cage'): 'S801N-B13', ('S800N (36 kA)', '1P', 'B', '16 A', 'Cage'): 'S801N-B16',
    ('S800N (36 kA)', '1P', 'B', '20 A', 'Cage'): 'S801N-B20', ('S800N (36 kA)', '1P', 'B', '25 A', 'Cage'): 'S801N-B25', ('S800N (36 kA)', '1P', 'B', '32 A', 'Cage'): 'S801N-B32', ('S800N (36 kA)', '1P', 'B', '40 A', 'Cage'): 'S801N-B40',
    ('S800N (36 kA)', '1P', 'B', '50 A', 'Cage'): 'S801N-B50', ('S800N (36 kA)', '1P', 'B', '63 A', 'Cage'): 'S801N-B63', ('S800N (36 kA)', '1P', 'C', '6 A', 'Cage'): 'S801N-C6', ('S800N (36 kA)', '1P', 'C', '8 A', 'Cage'): 'S801N-C8',
    ('S800N (36 kA)', '1P', 'C', '10 A', 'Cage'): 'S801N-C10', ('S800N (36 kA)', '1P', 'C', '13 A', 'Cage'): 'S801N-C13', ('S800N (36 kA)', '1P', 'C', '16 A', 'Cage'): 'S801N-C16', ('S800N (36 kA)', '1P', 'C', '20 A', 'Cage'): 'S801N-C20',
    ('S800N (36 kA)', '1P', 'C', '25 A', 'Cage'): 'S801N-C25', ('S800N (36 kA)', '1P', 'C', '32 A', 'Cage'): 'S801N-C32', ('S800N (36 kA)', '1P', 'C', '40 A', 'Cage'): 'S801N-C40', ('S800N (36 kA)', '1P', 'C', '50 A', 'Cage'): 'S801N-C50',
    ('S800N (36 kA)', '1P', 'C', '63 A', 'Cage'): 'S801N-C63', ('S800N (36 kA)', '1P', 'D', '6 A', 'Cage'): 'S801N-D6', ('S800N (36 kA)', '1P', 'D', '8 A', 'Cage'): 'S801N-D8', ('S800N (36 kA)', '1P', 'D', '10 A', 'Cage'): 'S801N-D10',
    ('S800N (36 kA)', '1P', 'D', '13 A', 'Cage'): 'S801N-D13', ('S800N (36 kA)', '1P', 'D', '16 A', 'Cage'): 'S801N-D16', ('S800N (36 kA)', '1P', 'D', '20 A', 'Cage'): 'S801N-D20', ('S800N (36 kA)', '1P', 'D', '25 A', 'Cage'): 'S801N-D25',
    ('S800N (36 kA)', '1P', 'D', '32 A', 'Cage'): 'S801N-D32', ('S800N (36 kA)', '1P', 'D', '40 A', 'Cage'): 'S801N-D40', ('S800N (36 kA)', '1P', 'D', '50 A', 'Cage'): 'S801N-D50', ('S800N (36 kA)', '1P', 'D', '63 A', 'Cage'): 'S801N-D63',
    ('S800N (36 kA)', '2P', 'B', '6 A', 'Cage'): 'S802N-B6', ('S800N (36 kA)', '2P', 'B', '8 A', 'Cage'): 'S802N-B8', ('S800N (36 kA)', '2P', 'B', '10 A', 'Cage'): 'S802N-B10', ('S800N (36 kA)', '2P', 'B', '13 A', 'Cage'): 'S802N-B13',
    ('S800N (36 kA)', '2P', 'B', '16 A', 'Cage'): 'S802N-B16', ('S800N (36 kA)', '2P', 'B', '20 A', 'Cage'): 'S802N-B20', ('S800N (36 kA)', '2P', 'B', '25 A', 'Cage'): 'S802N-B25', ('S800N (36 kA)', '2P', 'B', '32 A', 'Cage'): 'S802N-B32',
    ('S800N (36 kA)', '2P', 'B', '40 A', 'Cage'): 'S802N-B40', ('S800N (36 kA)', '2P', 'B', '50 A', 'Cage'): 'S802N-B50', ('S800N (36 kA)', '2P', 'B', '63 A', 'Cage'): 'S802N-B63', ('S800N (36 kA)', '2P', 'C', '6 A', 'Cage'): 'S802N-C6',
    ('S800N (36 kA)', '2P', 'C', '8 A', 'Cage'): 'S802N-C8', ('S800N (36 kA)', '2P', 'C', '10 A', 'Cage'): 'S802N-C10', ('S800N (36 kA)', '2P', 'C', '13 A', 'Cage'): 'S802N-C13', ('S800N (36 kA)', '2P', 'C', '16 A', 'Cage'): 'S802N-C16',
    ('S800N (36 kA)', '2P', 'C', '20 A', 'Cage'): 'S802N-C20', ('S800N (36 kA)', '2P', 'C', '25 A', 'Cage'): 'S802N-C25', ('S800N (36 kA)', '2P', 'C', '32 A', 'Cage'): 'S802N-C32', ('S800N (36 kA)', '2P', 'C', '40 A', 'Cage'): 'S802N-C40',
    ('S800N (36 kA)', '2P', 'C', '50 A', 'Cage'): 'S802N-C50', ('S800N (36 kA)', '2P', 'C', '63 A', 'Cage'): 'S802N-C63', ('S800N (36 kA)', '2P', 'D', '6 A', 'Cage'): 'S802N-D6', ('S800N (36 kA)', '2P', 'D', '8 A', 'Cage'): 'S802N-D8',
    ('S800N (36 kA)', '2P', 'D', '10 A', 'Cage'): 'S802N-D10', ('S800N (36 kA)', '2P', 'D', '13 A', 'Cage'): 'S802N-D13', ('S800N (36 kA)', '2P', 'D', '16 A', 'Cage'): 'S802N-D16', ('S800N (36 kA)', '2P', 'D', '20 A', 'Cage'): 'S802N-D20',
    ('S800N (36 kA)', '2P', 'D', '25 A', 'Cage'): 'S802N-D25', ('S800N (36 kA)', '2P', 'D', '32 A', 'Cage'): 'S802N-D32', ('S800N (36 kA)', '2P', 'D', '40 A', 'Cage'): 'S802N-D40', ('S800N (36 kA)', '2P', 'D', '50 A', 'Cage'): 'S802N-D50',
    ('S800N (36 kA)', '2P', 'D', '63 A', 'Cage'): 'S802N-D63', ('S800N (36 kA)', '3P', 'B', '6 A', 'Cage'): 'S803N-B6', ('S800N (36 kA)', '3P', 'B', '8 A', 'Cage'): 'S803N-B8', ('S800N (36 kA)', '3P', 'B', '10 A', 'Cage'): 'S803N-B10',
    ('S800N (36 kA)', '3P', 'B', '13 A', 'Cage'): 'S803N-B13', ('S800N (36 kA)', '3P', 'B', '16 A', 'Cage'): 'S803N-B16', ('S800N (36 kA)', '3P', 'B', '20 A', 'Cage'): 'S803N-B20', ('S800N (36 kA)', '3P', 'B', '25 A', 'Cage'): 'S803N-B25',
    ('S800N (36 kA)', '3P', 'B', '32 A', 'Cage'): 'S803N-B32', ('S800N (36 kA)', '3P', 'B', '40 A', 'Cage'): 'S803N-B40', ('S800N (36 kA)', '3P', 'B', '50 A', 'Cage'): 'S803N-B50', ('S800N (36 kA)', '3P', 'B', '63 A', 'Cage'): 'S803N-B63',
    ('S800N (36 kA)', '3P', 'C', '6 A', 'Cage'): 'S803N-C6', ('S800N (36 kA)', '3P', 'C', '8 A', 'Cage'): 'S803N-C8', ('S800N (36 kA)', '3P', 'C', '10 A', 'Cage'): 'S803N-C10', ('S800N (36 kA)', '3P', 'C', '13 A', 'Cage'): 'S803N-C13',
    ('S800N (36 kA)', '3P', 'C', '16 A', 'Cage'): 'S803N-C16', ('S800N (36 kA)', '3P', 'C', '20 A', 'Cage'): 'S803N-C20', ('S800N (36 kA)', '3P', 'C', '25 A', 'Cage'): 'S803N-C25', ('S800N (36 kA)', '3P', 'C', '32 A', 'Cage'): 'S803N-C32',
    ('S800N (36 kA)', '3P', 'C', '40 A', 'Cage'): 'S803N-C40', ('S800N (36 kA)', '3P', 'C', '50 A', 'Cage'): 'S803N-C50', ('S800N (36 kA)', '3P', 'C', '63 A', 'Cage'): 'S803N-C63', ('S800N (36 kA)', '3P', 'D', '6 A', 'Cage'): 'S803N-D6',
    ('S800N (36 kA)', '3P', 'D', '8 A', 'Cage'): 'S803N-D8', ('S800N (36 kA)', '3P', 'D', '10 A', 'Cage'): 'S803N-D10', ('S800N (36 kA)', '3P', 'D', '13 A', 'Cage'): 'S803N-D13', ('S800N (36 kA)', '3P', 'D', '16 A', 'Cage'): 'S803N-D16',
    ('S800N (36 kA)', '3P', 'D', '20 A', 'Cage'): 'S803N-D20', ('S800N (36 kA)', '3P', 'D', '25 A', 'Cage'): 'S803N-D25', ('S800N (36 kA)', '3P', 'D', '32 A', 'Cage'): 'S803N-D32', ('S800N (36 kA)', '3P', 'D', '40 A', 'Cage'): 'S803N-D40',
    ('S800N (36 kA)', '3P', 'D', '50 A', 'Cage'): 'S803N-D50', ('S800N (36 kA)', '3P', 'D', '63 A', 'Cage'): 'S803N-D63', ('S800N (36 kA)', '4P', 'B', '6 A', 'Cage'): 'S804N-B6', ('S800N (36 kA)', '4P', 'B', '8 A', 'Cage'): 'S804N-B8',
    ('S800N (36 kA)', '4P', 'B', '10 A', 'Cage'): 'S804N-B10', ('S800N (36 kA)', '4P', 'B', '13 A', 'Cage'): 'S804N-B13', ('S800N (36 kA)', '4P', 'B', '16 A', 'Cage'): 'S804N-B16', ('S800N (36 kA)', '4P', 'B', '20 A', 'Cage'): 'S804N-B20',
    ('S800N (36 kA)', '4P', 'B', '25 A', 'Cage'): 'S804N-B25', ('S800N (36 kA)', '4P', 'B', '32 A', 'Cage'): 'S804N-B32', ('S800N (36 kA)', '4P', 'B', '40 A', 'Cage'): 'S804N-B40', ('S800N (36 kA)', '4P', 'B', '50 A', 'Cage'): 'S804N-B50',
    ('S800N (36 kA)', '4P', 'B', '63 A', 'Cage'): 'S804N-B63', ('S800N (36 kA)', '4P', 'C', '6 A', 'Cage'): 'S804N-C6', ('S800N (36 kA)', '4P', 'C', '8 A', 'Cage'): 'S804N-C8', ('S800N (36 kA)', '4P', 'C', '10 A', 'Cage'): 'S804N-C10',
    ('S800N (36 kA)', '4P', 'C', '13 A', 'Cage'): 'S804N-C13', ('S800N (36 kA)', '4P', 'C', '16 A', 'Cage'): 'S804N-C16', ('S800N (36 kA)', '4P', 'C', '20 A', 'Cage'): 'S804N-C20', ('S800N (36 kA)', '4P', 'C', '25 A', 'Cage'): 'S804N-C25',
    ('S800N (36 kA)', '4P', 'C', '32 A', 'Cage'): 'S804N-C32', ('S800N (36 kA)', '4P', 'C', '40 A', 'Cage'): 'S804N-C40', ('S800N (36 kA)', '4P', 'C', '50 A', 'Cage'): 'S804N-C50', ('S800N (36 kA)', '4P', 'C', '63 A', 'Cage'): 'S804N-C63',
    ('S800N (36 kA)', '4P', 'D', '6 A', 'Cage'): 'S804N-D6', ('S800N (36 kA)', '4P', 'D', '8 A', 'Cage'): 'S804N-D8', ('S800N (36 kA)', '4P', 'D', '10 A', 'Cage'): 'S804N-D10', ('S800N (36 kA)', '4P', 'D', '13 A', 'Cage'): 'S804N-D13',
    ('S800N (36 kA)', '4P', 'D', '16 A', 'Cage'): 'S804N-D16', ('S800N (36 kA)', '4P', 'D', '20 A', 'Cage'): 'S804N-D20', ('S800N (36 kA)', '4P', 'D', '25 A', 'Cage'): 'S804N-D25', ('S800N (36 kA)', '4P', 'D', '32 A', 'Cage'): 'S804N-D32',
    ('S800N (36 kA)', '4P', 'D', '40 A', 'Cage'): 'S804N-D40', ('S800N (36 kA)', '4P', 'D', '50 A', 'Cage'): 'S804N-D50', ('S800N (36 kA)', '4P', 'D', '63 A', 'Cage'): 'S804N-D63', ('S800C (25 kA)', '1P', 'B', '10 A', 'Cage'): 'S801C-B10',
    ('S800C (25 kA)', '1P', 'B', '13 A', 'Cage'): 'S801C-B13', ('S800C (25 kA)', '1P', 'B', '16 A', 'Cage'): 'S801C-B16', ('S800C (25 kA)', '1P', 'B', '20 A', 'Cage'): 'S801C-B20', ('S800C (25 kA)', '1P', 'B', '25 A', 'Cage'): 'S801C-B25',
    ('S800C (25 kA)', '1P', 'B', '32 A', 'Cage'): 'S801C-B32', ('S800C (25 kA)', '1P', 'B', '40 A', 'Cage'): 'S801C-B40', ('S800C (25 kA)', '1P', 'B', '50 A', 'Cage'): 'S801C-B50', ('S800C (25 kA)', '1P', 'B', '63 A', 'Cage'): 'S801C-B63',
    ('S800C (25 kA)', '1P', 'C', '10 A', 'Cage'): 'S801C-C10', ('S800C (25 kA)', '1P', 'C', '13 A', 'Cage'): 'S801C-C13', ('S800C (25 kA)', '1P', 'C', '16 A', 'Cage'): 'S801C-C16', ('S800C (25 kA)', '1P', 'C', '20 A', 'Cage'): 'S801C-C20',
    ('S800C (25 kA)', '1P', 'C', '25 A', 'Cage'): 'S801C-C25', ('S800C (25 kA)', '1P', 'C', '32 A', 'Cage'): 'S801C-C32', ('S800C (25 kA)', '1P', 'C', '40 A', 'Cage'): 'S801C-C40', ('S800C (25 kA)', '1P', 'C', '50 A', 'Cage'): 'S801C-C50',
    ('S800C (25 kA)', '1P', 'C', '63 A', 'Cage'): 'S801C-C63', ('S800C (25 kA)', '1P', 'D', '10 A', 'Cage'): 'S801C-D10', ('S800C (25 kA)', '1P', 'D', '13 A', 'Cage'): 'S801C-D13', ('S800C (25 kA)', '1P', 'D', '16 A', 'Cage'): 'S801C-D16',
    ('S800C (25 kA)', '1P', 'D', '20 A', 'Cage'): 'S801C-D20', ('S800C (25 kA)', '1P', 'D', '25 A', 'Cage'): 'S801C-D25', ('S800C (25 kA)', '1P', 'D', '32 A', 'Cage'): 'S801C-D32', ('S800C (25 kA)', '1P', 'D', '40 A', 'Cage'): 'S801C-D40',
    ('S800C (25 kA)', '1P', 'D', '50 A', 'Cage'): 'S801C-D50', ('S800C (25 kA)', '1P', 'D', '63 A', 'Cage'): 'S801C-D63', ('S800C (25 kA)', '1P', 'K', '10 A', 'Cage'): 'S801C-K10', ('S800C (25 kA)', '1P', 'K', '13 A', 'Cage'): 'S801C-K13',
    ('S800C (25 kA)', '1P', 'K', '16 A', 'Cage'): 'S801C-K16', ('S800C (25 kA)', '1P', 'K', '20 A', 'Cage'): 'S801C-K20', ('S800C (25 kA)', '1P', 'K', '25 A', 'Cage'): 'S801C-K25', ('S800C (25 kA)', '1P', 'K', '32 A', 'Cage'): 'S801C-K32',
    ('S800C (25 kA)', '1P', 'K', '40 A', 'Cage'): 'S801C-K40', ('S800C (25 kA)', '1P', 'K', '50 A', 'Cage'): 'S801C-K50', ('S800C (25 kA)', '1P', 'K', '63 A', 'Cage'): 'S801C-K63', ('S800C (25 kA)', '2P', 'B', '10 A', 'Cage'): 'S802C-B10',
    ('S800C (25 kA)', '2P', 'B', '13 A', 'Cage'): 'S802C-B13', ('S800C (25 kA)', '2P', 'B', '16 A', 'Cage'): 'S802C-B16', ('S800C (25 kA)', '2P', 'B', '20 A', 'Cage'): 'S802C-B20', ('S800C (25 kA)', '2P', 'B', '25 A', 'Cage'): 'S802C-B25',
    ('S800C (25 kA)', '2P', 'B', '32 A', 'Cage'): 'S802C-B32', ('S800C (25 kA)', '2P', 'B', '40 A', 'Cage'): 'S802C-B40', ('S800C (25 kA)', '2P', 'B', '50 A', 'Cage'): 'S802C-B50', ('S800C (25 kA)', '2P', 'B', '63 A', 'Cage'): 'S802C-B63',
    ('S800C (25 kA)', '2P', 'C', '10 A', 'Cage'): 'S802C-C10', ('S800C (25 kA)', '2P', 'C', '13 A', 'Cage'): 'S802C-C13', ('S800C (25 kA)', '2P', 'C', '16 A', 'Cage'): 'S802C-C16', ('S800C (25 kA)', '2P', 'C', '20 A', 'Cage'): 'S802C-C20',
    ('S800C (25 kA)', '2P', 'C', '25 A', 'Cage'): 'S802C-C25', ('S800C (25 kA)', '2P', 'C', '32 A', 'Cage'): 'S802C-C32', ('S800C (25 kA)', '2P', 'C', '40 A', 'Cage'): 'S802C-C40', ('S800C (25 kA)', '2P', 'C', '50 A', 'Cage'): 'S802C-C50',
    ('S800C (25 kA)', '2P', 'C', '63 A', 'Cage'): 'S802C-C63', ('S800C (25 kA)', '2P', 'D', '10 A', 'Cage'): 'S802C-D10', ('S800C (25 kA)', '2P', 'D', '13 A', 'Cage'): 'S802C-D13', ('S800C (25 kA)', '2P', 'D', '16 A', 'Cage'): 'S802C-D16',
    ('S800C (25 kA)', '2P', 'D', '20 A', 'Cage'): 'S802C-D20', ('S800C (25 kA)', '2P', 'D', '25 A', 'Cage'): 'S802C-D25', ('S800C (25 kA)', '2P', 'D', '32 A', 'Cage'): 'S802C-D32', ('S800C (25 kA)', '2P', 'D', '40 A', 'Cage'): 'S802C-D40',
    ('S800C (25 kA)', '2P', 'D', '50 A', 'Cage'): 'S802C-D50', ('S800C (25 kA)', '2P', 'D', '63 A', 'Cage'): 'S802C-D63', ('S800C (25 kA)', '2P', 'K', '10 A', 'Cage'): 'S802C-K10', ('S800C (25 kA)', '2P', 'K', '13 A', 'Cage'): 'S802C-K13',
    ('S800C (25 kA)', '2P', 'K', '16 A', 'Cage'): 'S802C-K16', ('S800C (25 kA)', '2P', 'K', '20 A', 'Cage'): 'S802C-K20', ('S800C (25 kA)', '2P', 'K', '25 A', 'Cage'): 'S802C-K25', ('S800C (25 kA)', '2P', 'K', '32 A', 'Cage'): 'S802C-K32',
    ('S800C (25 kA)', '2P', 'K', '40 A', 'Cage'): 'S802C-K40', ('S800C (25 kA)', '2P', 'K', '50 A', 'Cage'): 'S802C-K50', ('S800C (25 kA)', '2P', 'K', '63 A', 'Cage'): 'S802C-K63', ('S800C (25 kA)', '3P', 'B', '10 A', 'Cage'): 'S803C-B10',
    ('S800C (25 kA)', '3P', 'B', '13 A', 'Cage'): 'S803C-B13', ('S800C (25 kA)', '3P', 'B', '16 A', 'Cage'): 'S803C-B16', ('S800C (25 kA)', '3P', 'B', '20 A', 'Cage'): 'S803C-B20', ('S800C (25 kA)', '3P', 'B', '25 A', 'Cage'): 'S803C-B25',
    ('S800C (25 kA)', '3P', 'B', '32 A', 'Cage'): 'S803C-B32', ('S800C (25 kA)', '3P', 'B', '40 A', 'Cage'): 'S803C-B40', ('S800C (25 kA)', '3P', 'B', '50 A', 'Cage'): 'S803C-B50', ('S800C (25 kA)', '3P', 'B', '63 A', 'Cage'): 'S803C-B63',
    ('S800C (25 kA)', '3P', 'C', '10 A', 'Cage'): 'S803C-C10', ('S800C (25 kA)', '3P', 'C', '13 A', 'Cage'): 'S803C-C13', ('S800C (25 kA)', '3P', 'C', '16 A', 'Cage'): 'S803C-C16', ('S800C (25 kA)', '3P', 'C', '20 A', 'Cage'): 'S803C-C20',
    ('S800C (25 kA)', '3P', 'C', '25 A', 'Cage'): 'S803C-C25', ('S800C (25 kA)', '3P', 'C', '32 A', 'Cage'): 'S803C-C32', ('S800C (25 kA)', '3P', 'C', '40 A', 'Cage'): 'S803C-C40', ('S800C (25 kA)', '3P', 'C', '50 A', 'Cage'): 'S803C-C50',
    ('S800C (25 kA)', '3P', 'C', '63 A', 'Cage'): 'S803C-C63', ('S800C (25 kA)', '3P', 'D', '10 A', 'Cage'): 'S803C-D10', ('S800C (25 kA)', '3P', 'D', '13 A', 'Cage'): 'S803C-D13', ('S800C (25 kA)', '3P', 'D', '16 A', 'Cage'): 'S803C-D16',
    ('S800C (25 kA)', '3P', 'D', '20 A', 'Cage'): 'S803C-D20', ('S800C (25 kA)', '3P', 'D', '25 A', 'Cage'): 'S803C-D25', ('S800C (25 kA)', '3P', 'D', '32 A', 'Cage'): 'S803C-D32', ('S800C (25 kA)', '3P', 'D', '40 A', 'Cage'): 'S803C-D40',
    ('S800C (25 kA)', '3P', 'D', '50 A', 'Cage'): 'S803C-D50', ('S800C (25 kA)', '3P', 'D', '63 A', 'Cage'): 'S803C-D63', ('S800C (25 kA)', '3P', 'K', '10 A', 'Cage'): 'S803C-K10', ('S800C (25 kA)', '3P', 'K', '13 A', 'Cage'): 'S803C-K13',
    ('S800C (25 kA)', '3P', 'K', '16 A', 'Cage'): 'S803C-K16', ('S800C (25 kA)', '3P', 'K', '20 A', 'Cage'): 'S803C-K20', ('S800C (25 kA)', '3P', 'K', '25 A', 'Cage'): 'S803C-K25', ('S800C (25 kA)', '3P', 'K', '32 A', 'Cage'): 'S803C-K32',
    ('S800C (25 kA)', '3P', 'K', '40 A', 'Cage'): 'S803C-K40', ('S800C (25 kA)', '3P', 'K', '50 A', 'Cage'): 'S803C-K50', ('S800C (25 kA)', '3P', 'K', '63 A', 'Cage'): 'S803C-K63', ('S800C (25 kA)', '4P', 'B', '10 A', 'Cage'): 'S804C-B10',
    ('S800C (25 kA)', '4P', 'B', '13 A', 'Cage'): 'S804C-B13', ('S800C (25 kA)', '4P', 'B', '16 A', 'Cage'): 'S804C-B16', ('S800C (25 kA)', '4P', 'B', '20 A', 'Cage'): 'S804C-B20', ('S800C (25 kA)', '4P', 'B', '25 A', 'Cage'): 'S804C-B25',
    ('S800C (25 kA)', '4P', 'B', '32 A', 'Cage'): 'S804C-B32', ('S800C (25 kA)', '4P', 'B', '40 A', 'Cage'): 'S804C-B40', ('S800C (25 kA)', '4P', 'B', '50 A', 'Cage'): 'S804C-B50', ('S800C (25 kA)', '4P', 'B', '63 A', 'Cage'): 'S804C-B63',
    ('S800C (25 kA)', '4P', 'C', '10 A', 'Cage'): 'S804C-C10', ('S800C (25 kA)', '4P', 'C', '13 A', 'Cage'): 'S804C-C13', ('S800C (25 kA)', '4P', 'C', '16 A', 'Cage'): 'S804C-C16', ('S800C (25 kA)', '4P', 'C', '20 A', 'Cage'): 'S804C-C20',
    ('S800C (25 kA)', '4P', 'C', '25 A', 'Cage'): 'S804C-C25', ('S800C (25 kA)', '4P', 'C', '32 A', 'Cage'): 'S804C-C32', ('S800C (25 kA)', '4P', 'C', '40 A', 'Cage'): 'S804C-C40', ('S800C (25 kA)', '4P', 'C', '50 A', 'Cage'): 'S804C-C50',
    ('S800C (25 kA)', '4P', 'C', '63 A', 'Cage'): 'S804C-C63', ('S800C (25 kA)', '4P', 'D', '10 A', 'Cage'): 'S804C-D10', ('S800C (25 kA)', '4P', 'D', '13 A', 'Cage'): 'S804C-D13', ('S800C (25 kA)', '4P', 'D', '16 A', 'Cage'): 'S804C-D16',
    ('S800C (25 kA)', '4P', 'D', '20 A', 'Cage'): 'S804C-D20', ('S800C (25 kA)', '4P', 'D', '25 A', 'Cage'): 'S804C-D25', ('S800C (25 kA)', '4P', 'D', '32 A', 'Cage'): 'S804C-D32', ('S800C (25 kA)', '4P', 'D', '40 A', 'Cage'): 'S804C-D40',
    ('S800C (25 kA)', '4P', 'D', '50 A', 'Cage'): 'S804C-D50', ('S800C (25 kA)', '4P', 'D', '63 A', 'Cage'): 'S804C-D63', ('S800C (25 kA)', '4P', 'K', '10 A', 'Cage'): 'S804C-K10', ('S800C (25 kA)', '4P', 'K', '13 A', 'Cage'): 'S804C-K13',
    ('S800C (25 kA)', '4P', 'K', '16 A', 'Cage'): 'S804C-K16', ('S800C (25 kA)', '4P', 'K', '20 A', 'Cage'): 'S804C-K20', ('S800C (25 kA)', '4P', 'K', '25 A', 'Cage'): 'S804C-K25', ('S800C (25 kA)', '4P', 'K', '32 A', 'Cage'): 'S804C-K32',
    ('S800C (25 kA)', '4P', 'K', '40 A', 'Cage'): 'S804C-K40', ('S800C (25 kA)', '4P', 'K', '50 A', 'Cage'): 'S804C-K50', ('S800C (25 kA)', '4P', 'K', '63 A', 'Cage'): 'S804C-K63', ('S800B (16 kA)', '1P', 'B', '32 A', 'Cage'): 'S801B-B32',
    ('S800B (16 kA)', '1P', 'B', '40 A', 'Cage'): 'S801B-B40', ('S800B (16 kA)', '1P', 'B', '50 A', 'Cage'): 'S801B-B50', ('S800B (16 kA)', '1P', 'B', '63 A', 'Cage'): 'S801B-B63', ('S800B (16 kA)', '1P', 'C', '32 A', 'Cage'): 'S801B-C32',
    ('S800B (16 kA)', '1P', 'C', '40 A', 'Cage'): 'S801B-C40', ('S800B (16 kA)', '1P', 'C', '50 A', 'Cage'): 'S801B-C50', ('S800B (16 kA)', '1P', 'C', '63 A', 'Cage'): 'S801B-C63', ('S800B (16 kA)', '1P', 'D', '32 A', 'Cage'): 'S801B-D32',
    ('S800B (16 kA)', '1P', 'D', '40 A', 'Cage'): 'S801B-D40', ('S800B (16 kA)', '1P', 'D', '50 A', 'Cage'): 'S801B-D50', ('S800B (16 kA)', '1P', 'D', '63 A', 'Cage'): 'S801B-D63', ('S800B (16 kA)', '1P', 'K', '32 A', 'Cage'): 'S801B-K32',
    ('S800B (16 kA)', '1P', 'K', '40 A', 'Cage'): 'S801B-K40', ('S800B (16 kA)', '1P', 'K', '50 A', 'Cage'): 'S801B-K50', ('S800B (16 kA)', '1P', 'K', '63 A', 'Cage'): 'S801B-K63', ('S800B (16 kA)', '2P', 'B', '32 A', 'Cage'): 'S802B-B32',
    ('S800B (16 kA)', '2P', 'B', '40 A', 'Cage'): 'S802B-B40', ('S800B (16 kA)', '2P', 'B', '50 A', 'Cage'): 'S802B-B50', ('S800B (16 kA)', '2P', 'B', '63 A', 'Cage'): 'S802B-B63', ('S800B (16 kA)', '2P', 'C', '32 A', 'Cage'): 'S802B-C32',
    ('S800B (16 kA)', '2P', 'C', '40 A', 'Cage'): 'S802B-C40', ('S800B (16 kA)', '2P', 'C', '50 A', 'Cage'): 'S802B-C50', ('S800B (16 kA)', '2P', 'C', '63 A', 'Cage'): 'S802B-C63', ('S800B (16 kA)', '2P', 'D', '32 A', 'Cage'): 'S802B-D32',
    ('S800B (16 kA)', '2P', 'D', '40 A', 'Cage'): 'S802B-D40', ('S800B (16 kA)', '2P', 'D', '50 A', 'Cage'): 'S802B-D50', ('S800B (16 kA)', '2P', 'D', '63 A', 'Cage'): 'S802B-D63', ('S800B (16 kA)', '2P', 'K', '32 A', 'Cage'): 'S802B-K32',
    ('S800B (16 kA)', '2P', 'K', '40 A', 'Cage'): 'S802B-K40', ('S800B (16 kA)', '2P', 'K', '50 A', 'Cage'): 'S802B-K50', ('S800B (16 kA)', '2P', 'K', '63 A', 'Cage'): 'S802B-K63', ('S800B (16 kA)', '3P', 'B', '32 A', 'Cage'): 'S803B-B32',
    ('S800B (16 kA)', '3P', 'B', '40 A', 'Cage'): 'S803B-B40', ('S800B (16 kA)', '3P', 'B', '50 A', 'Cage'): 'S803B-B50', ('S800B (16 kA)', '3P', 'B', '63 A', 'Cage'): 'S803B-B63', ('S800B (16 kA)', '3P', 'C', '32 A', 'Cage'): 'S803B-C32',
    ('S800B (16 kA)', '3P', 'C', '40 A', 'Cage'): 'S803B-C40', ('S800B (16 kA)', '3P', 'C', '50 A', 'Cage'): 'S803B-C50', ('S800B (16 kA)', '3P', 'C', '63 A', 'Cage'): 'S803B-C63', ('S800B (16 kA)', '3P', 'D', '32 A', 'Cage'): 'S803B-D32',
    ('S800B (16 kA)', '3P', 'D', '40 A', 'Cage'): 'S803B-D40', ('S800B (16 kA)', '3P', 'D', '50 A', 'Cage'): 'S803B-D50', ('S800B (16 kA)', '3P', 'D', '63 A', 'Cage'): 'S803B-D63', ('S800B (16 kA)', '3P', 'K', '32 A', 'Cage'): 'S803B-K32',
    ('S800B (16 kA)', '3P', 'K', '40 A', 'Cage'): 'S803B-K40', ('S800B (16 kA)', '3P', 'K', '50 A', 'Cage'): 'S803B-K50', ('S800B (16 kA)', '3P', 'K', '63 A', 'Cage'): 'S803B-K63', ('S800B (16 kA)', '4P', 'B', '32 A', 'Cage'): 'S804B-B32',
    ('S800B (16 kA)', '4P', 'B', '40 A', 'Cage'): 'S804B-B40', ('S800B (16 kA)', '4P', 'B', '50 A', 'Cage'): 'S804B-B50', ('S800B (16 kA)', '4P', 'B', '63 A', 'Cage'): 'S804B-B63', ('S800B (16 kA)', '4P', 'C', '32 A', 'Cage'): 'S804B-C32',
    ('S800B (16 kA)', '4P', 'C', '40 A', 'Cage'): 'S804B-C40', ('S800B (16 kA)', '4P', 'C', '50 A', 'Cage'): 'S804B-C50', ('S800B (16 kA)', '4P', 'C', '63 A', 'Cage'): 'S804B-C63', ('S800B (16 kA)', '4P', 'D', '32 A', 'Cage'): 'S804B-D32',
    ('S800B (16 kA)', '4P', 'D', '40 A', 'Cage'): 'S804B-D40', ('S800B (16 kA)', '4P', 'D', '50 A', 'Cage'): 'S804B-D50', ('S800B (16 kA)', '4P', 'D', '63 A', 'Cage'): 'S804B-D63', ('S800B (16 kA)', '4P', 'K', '32 A', 'Cage'): 'S804B-K32',
    ('S800B (16 kA)', '4P', 'K', '40 A', 'Cage'): 'S804B-K40', ('S800B (16 kA)', '4P', 'K', '50 A', 'Cage'): 'S804B-K50', ('S800B (16 kA)', '4P', 'K', '63 A', 'Cage'): 'S804B-K63',
}, "S801S-C16")
# catalogue PDF p. 262: 45 types
_add("abb-s800pv-sp-solar-dc-circuit-breaker", ['Poles and voltage', 'Rated current'], {
    ('2P, 800 V DC', '5 A'): 'S802PV-SP5', ('2P, 800 V DC', '6 A'): 'S802PV-SP6', ('2P, 800 V DC', '8 A'): 'S802PV-SP8', ('2P, 800 V DC', '10 A'): 'S802PV-SP10',
    ('2P, 800 V DC', '13 A'): 'S802PV-SP13', ('2P, 800 V DC', '16 A'): 'S802PV-SP16', ('2P, 800 V DC', '20 A'): 'S802PV-SP20', ('2P, 800 V DC', '25 A'): 'S802PV-SP25',
    ('2P, 800 V DC', '32 A'): 'S802PV-SP32', ('2P, 800 V DC', '40 A'): 'S802PV-SP40', ('2P, 800 V DC', '50 A'): 'S802PV-SP50', ('2P, 800 V DC', '63 A'): 'S802PV-SP63',
    ('2P, 800 V DC', '80 A'): 'S802PV-SP80', ('2P, 800 V DC', '100 A'): 'S802PV-SP100', ('2P, 800 V DC', '125 A'): 'S802PV-SP125', ('3P, 1200 V DC', '5 A'): 'S803PV-SP5',
    ('3P, 1200 V DC', '6 A'): 'S803PV-SP6', ('3P, 1200 V DC', '8 A'): 'S803PV-SP8', ('3P, 1200 V DC', '10 A'): 'S803PV-SP10', ('3P, 1200 V DC', '13 A'): 'S803PV-SP13',
    ('3P, 1200 V DC', '16 A'): 'S803PV-SP16', ('3P, 1200 V DC', '20 A'): 'S803PV-SP20', ('3P, 1200 V DC', '25 A'): 'S803PV-SP25', ('3P, 1200 V DC', '32 A'): 'S803PV-SP32',
    ('3P, 1200 V DC', '40 A'): 'S803PV-SP40', ('3P, 1200 V DC', '50 A'): 'S803PV-SP50', ('3P, 1200 V DC', '63 A'): 'S803PV-SP63', ('3P, 1200 V DC', '80 A'): 'S803PV-SP80',
    ('3P, 1200 V DC', '100 A'): 'S803PV-SP100', ('3P, 1200 V DC', '125 A'): 'S803PV-SP125', ('4P, 1500 V DC', '5 A'): 'S804PV-SP5', ('4P, 1500 V DC', '6 A'): 'S804PV-SP6',
    ('4P, 1500 V DC', '8 A'): 'S804PV-SP8', ('4P, 1500 V DC', '10 A'): 'S804PV-SP10', ('4P, 1500 V DC', '13 A'): 'S804PV-SP13', ('4P, 1500 V DC', '16 A'): 'S804PV-SP16',
    ('4P, 1500 V DC', '20 A'): 'S804PV-SP20', ('4P, 1500 V DC', '25 A'): 'S804PV-SP25', ('4P, 1500 V DC', '32 A'): 'S804PV-SP32', ('4P, 1500 V DC', '40 A'): 'S804PV-SP40',
    ('4P, 1500 V DC', '50 A'): 'S804PV-SP50', ('4P, 1500 V DC', '63 A'): 'S804PV-SP63', ('4P, 1500 V DC', '80 A'): 'S804PV-SP80', ('4P, 1500 V DC', '100 A'): 'S804PV-SP100',
    ('4P, 1500 V DC', '125 A'): 'S804PV-SP125',
}, "S802PV-SP16")
# catalogue PDF p. 263: 12 types
_add("abb-s800pv-sd-solar-dc-switch-disconnector", ['Poles and voltage', 'Rated current'], {
    ('2P, 1000 V DC, polarized', '32 A'): 'S802PV-M32-H', ('2P, 1000 V DC, polarized', '63 A'): 'S802PV-M63-H', ('2P, 1000 V DC, polarized', '100 A'): 'S802PV-M100-H', ('2P, 800 V DC', '32 A'): 'S802PV-SD32',
    ('2P, 800 V DC', '63 A'): 'S802PV-SD63', ('2P, 800 V DC', '125 A'): 'S802PV-SD125', ('3P, 1200 V DC', '32 A'): 'S803PV-SD32', ('3P, 1200 V DC', '63 A'): 'S803PV-SD63',
    ('3P, 1200 V DC', '125 A'): 'S803PV-SD125', ('4P, 1500 V DC', '32 A'): 'S804PV-SD32', ('4P, 1500 V DC', '63 A'): 'S804PV-SD63', ('4P, 1500 V DC', '125 A'): 'S804PV-SD125',
}, "S802PV-SD32")
# catalogue PDF p. 44 and 45: 19 types
_add("schneider-altivar-ath200-hvac-variable-speed-drive", ['Supply', 'Motor power'], {
    ('Single-phase, 200 to 240 V', '0.37 kW'): 'ATH230U04M2', ('Single-phase, 200 to 240 V', '0.55 kW'): 'ATH230U06M2', ('Single-phase, 200 to 240 V', '0.75 kW'): 'ATH230U07M2', ('Single-phase, 200 to 240 V', '1.1 kW'): 'ATH230U11M2',
    ('Single-phase, 200 to 240 V', '1.5 kW'): 'ATH230U15M2', ('Single-phase, 200 to 240 V', '2.2 kW'): 'ATH230U22M2', ('Three-phase, 380 to 500 V', '0.55 kW'): 'ATH230U06N4', ('Three-phase, 380 to 500 V', '0.75 kW'): 'ATH230U07N4',
    ('Three-phase, 380 to 500 V', '1.1 kW'): 'ATH230U11N4', ('Three-phase, 380 to 500 V', '1.5 kW'): 'ATH230U15N4', ('Three-phase, 380 to 500 V', '2.2 kW'): 'ATH230U22N4', ('Three-phase, 380 to 500 V', '3 kW'): 'ATH230U30N4',
    ('Three-phase, 380 to 500 V', '4 kW'): 'ATH230U40N4', ('Three-phase, 380 to 500 V', '5.5 kW'): 'ATH230U55N4', ('Three-phase, 380 to 500 V', '7.5 kW'): 'ATH230U75N4', ('Three-phase, 380 to 500 V', '11 kW'): 'ATH230D11N4',
    ('Three-phase, 380 to 500 V', '15 kW'): 'ATH230D15N4', ('Three-phase, 380 to 500 V', '18.5 kW'): 'ATH230D18N4', ('Three-phase, 380 to 500 V', '22 kW'): 'ATH230D22N4',
}, "ATH230U40N4")
# catalogue PDF p. 55, 57, 58 and 59: 66 types
_add("schneider-altivar-ath600-hvac-variable-speed-drive", ['Mounting and protection', 'Motor power, normal duty'], {
    ('Cabinet, IP20 or IP00', '0.75 kW'): 'ATH630U07N4Z', ('Cabinet, IP20 or IP00', '1.5 kW'): 'ATH630U15N4Z', ('Cabinet, IP20 or IP00', '2.2 kW'): 'ATH630U22N4Z', ('Cabinet, IP20 or IP00', '3 kW'): 'ATH630U30N4Z',
    ('Cabinet, IP20 or IP00', '4 kW'): 'ATH630U40N4Z', ('Cabinet, IP20 or IP00', '5.5 kW'): 'ATH630U55N4Z', ('Cabinet, IP20 or IP00', '7.5 kW'): 'ATH630U75N4Z', ('Cabinet, IP20 or IP00', '11 kW'): 'ATH630D11N4Z',
    ('Cabinet, IP20 or IP00', '15 kW'): 'ATH630D15N4Z', ('Cabinet, IP20 or IP00', '18.5 kW'): 'ATH630D18N4Z', ('Cabinet, IP20 or IP00', '22 kW'): 'ATH630D22N4Z', ('Cabinet, IP20 or IP00', '30 kW'): 'ATH630D30N4Z',
    ('Cabinet, IP20 or IP00', '37 kW'): 'ATH630D37N4Z', ('Cabinet, IP20 or IP00', '45 kW'): 'ATH630D45N4Z', ('Cabinet, IP20 or IP00', '55 kW'): 'ATH630D55N4Z', ('Cabinet, IP20 or IP00', '75 kW'): 'ATH630D75N4Z',
    ('Cabinet, IP20 or IP00', '90 kW'): 'ATH630D90N4Z', ('Cabinet, IP20 or IP00', '110 kW'): 'ATH630C11N4Z', ('Cabinet, IP20 or IP00', '132 kW'): 'ATH630C13N4Z', ('Cabinet, IP20 or IP00', '160 kW'): 'ATH630C16N4Z',
    ('Cabinet, IP20 or IP00', '220 kW'): 'ATH630C22N4Z', ('Cabinet, IP20 or IP00', '250 kW'): 'ATH630C25N4Z', ('Wall or cabinet, IP21', '0.75 kW'): 'ATH630U07N4', ('Wall or cabinet, IP21', '1.5 kW'): 'ATH630U15N4',
    ('Wall or cabinet, IP21', '2.2 kW'): 'ATH630U22N4', ('Wall or cabinet, IP21', '3 kW'): 'ATH630U30N4', ('Wall or cabinet, IP21', '4 kW'): 'ATH630U40N4', ('Wall or cabinet, IP21', '5.5 kW'): 'ATH630U55N4',
    ('Wall or cabinet, IP21', '7.5 kW'): 'ATH630U75N4', ('Wall or cabinet, IP21', '11 kW'): 'ATH630D11N4', ('Wall or cabinet, IP21', '15 kW'): 'ATH630D15N4', ('Wall or cabinet, IP21', '18.5 kW'): 'ATH630D18N4',
    ('Wall or cabinet, IP21', '22 kW'): 'ATH630D22N4', ('Wall or cabinet, IP21', '30 kW'): 'ATH630D30N4', ('Wall or cabinet, IP21', '37 kW'): 'ATH630D37N4', ('Wall or cabinet, IP21', '45 kW'): 'ATH630D45N4',
    ('Wall or cabinet, IP21', '55 kW'): 'ATH630D55N4', ('Wall or cabinet, IP21', '75 kW'): 'ATH630D75N4', ('Wall or cabinet, IP21', '90 kW'): 'ATH630D90N4', ('Wall, IP55', '0.75 kW'): 'ATH650U07N4',
    ('Wall, IP55', '1.5 kW'): 'ATH650U15N4', ('Wall, IP55', '2.2 kW'): 'ATH650U22N4', ('Wall, IP55', '3 kW'): 'ATH650U30N4', ('Wall, IP55', '4 kW'): 'ATH650U40N4',
    ('Wall, IP55', '5.5 kW'): 'ATH650U55N4', ('Wall, IP55', '7.5 kW'): 'ATH650U75N4', ('Wall, IP55', '11 kW'): 'ATH650D11N4', ('Wall, IP55', '15 kW'): 'ATH650D15N4',
    ('Wall, IP55', '18.5 kW'): 'ATH650D18N4', ('Wall, IP55', '22 kW'): 'ATH650D22N4', ('Wall, IP55', '30 kW'): 'ATH650D30N4', ('Wall, IP55', '37 kW'): 'ATH650D37N4',
    ('Wall, IP55', '45 kW'): 'ATH650D45N4', ('Wall, IP55', '55 kW'): 'ATH650D55N4', ('Wall, IP55', '75 kW'): 'ATH650D75N4', ('Wall, IP55', '90 kW'): 'ATH650D90N4',
    ('Wall, IP55, C1 filter', '0.75 kW'): 'ATH650U07N4C', ('Wall, IP55, C1 filter', '1.5 kW'): 'ATH650U15N4C', ('Wall, IP55, C1 filter', '2.2 kW'): 'ATH650U22N4C', ('Wall, IP55, C1 filter', '3 kW'): 'ATH650U30N4C',
    ('Wall, IP55, C1 filter', '4 kW'): 'ATH650U40N4C', ('Wall, IP55, C1 filter', '5.5 kW'): 'ATH650U55N4C', ('Wall, IP55, C1 filter', '7.5 kW'): 'ATH650U75N4C', ('Wall, IP55, C1 filter', '11 kW'): 'ATH650D11N4C',
    ('Wall, IP55, C1 filter', '15 kW'): 'ATH650D15N4C', ('Wall, IP55, C1 filter', '18.5 kW'): 'ATH650D18N4C',
}, "ATH650U75N4")
