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
