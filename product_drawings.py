"""Products with no picture of their own get a black and white drawing of the right kind of item, never a general stock photo.
products_data.py calls use_drawings(); a product with its own picture (any image not in GENERAL) is left alone.
Give a product a real photo by changing its `image`. New or changed drawing: edit DRAWINGS, then
  python3 product_drawings.py      writes assets/images/products/draw-<kind>.webp (needs Chrome and Pillow)
Drawings fill a 100 x 100 box. Classes: w = white with a black outline, l = black line, G = solid black, t = thin line.
"""
import re

many = lambda xs, f: "".join(f(x) for x in xs)
R = lambda c, x, y, w, h, r=1: f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
C = lambda c, x, y, r: f'<circle class="{c}" cx="{x}" cy="{y}" r="{r}"/>'
P = lambda c, d, w="": f'<path class="{c}" d="{d}"' + (f' style="stroke-width:{w}"' if w else "") + "/>"
TURN = lambda a, s: f'<g transform="rotate({a} 50 50)">{s}</g>'
TAPE = P("w", "M12 50a24 34 0 0 1 24-34h30v68H36a24 34 0 0 1-24-34z") + '<ellipse class="w" cx="66" cy="50" rx="22" ry="34"/><ellipse class="G" cx="66" cy="50" rx="11" ry="18"/>' + P("l", "M36 84h52v6H60")
CAN = P("w", "M22 26v56c0 10 56 10 56 0V26") + '<ellipse class="w" cx="50" cy="26" rx="28" ry="9"/><ellipse class="w" cx="50" cy="26" rx="21" ry="6"/>' + P("G", "M22 46c0 10 56 10 56 0v22c0 10-56 10-56 0z")
BLADE = lambda n, r: P("w", "M" + "L".join(f"{50 + rr * __import__('math').cos(a):.1f} {50 + rr * __import__('math').sin(a):.1f}" for k in range(n) for a, rr in ((k * 6.2832 / n, r), (k * 6.2832 / n + 1.2, r - 7))) + "z")

DRAWINGS = {
    # pipes and fittings
    "pipe": TURN(-25, R("w", 8, 38, 80, 24) + '<ellipse class="w" cx="88" cy="50" rx="7" ry="12"/><ellipse class="G" cx="88" cy="50" rx="3.5" ry="7.500"/>' + P("t", "M16 44h54")),
    "elbow": P("w", "M12 30h26a34 34 0 0 1 34 34v22H46V66a10 10 0 0 0-10-10H12z") + R("w", 8, 25, 12, 36, 2) + R("w", 41, 78, 36, 12, 2),
    "elbow-45": P("w", "M10 34h30l36 34-18 20-28-28H10z") + R("w", 6, 29, 13, 36, 2) + '<g transform="rotate(44 68 78)">' + R("w", 60, 60, 13, 36, 2) + "</g>",
    "tee": P("w", "M14 26h72v28H64v32H36V54H14z") + R("w", 8, 21, 12, 38, 2) + R("w", 80, 21, 12, 38, 2) + R("w", 31, 80, 38, 12, 2),
    "y-branch": P("w", "M36 14h26v22L82 18l16 18-36 34v18H36z") + R("w", 31, 8, 36, 11, 2) + R("w", 31, 82, 36, 11, 2) + '<g transform="rotate(-44 90 27)">' + R("w", 84, 10, 11, 34, 2) + "</g>",
    "coupler": TURN(-20, R("w", 14, 28, 66, 44, 2) + '<ellipse class="w" cx="80" cy="50" rx="10" ry="22"/><ellipse class="G" cx="80" cy="50" rx="6" ry="15"/>' + P("l", "M44 28v44M50 28v44")),
    "reducer": P("w", "M30 12h40v26l12 14v36H18V52l12-14z") + P("l", "M30 38h40M18 52h64") + '<ellipse class="G" cx="50" cy="12" rx="14" ry="3"/>',
    "cap": P("w", "M16 30v40c0 16 68 16 68 0V30") + '<ellipse class="w" cx="50" cy="30" rx="34" ry="13"/>' + R("G", 34, 22, 32, 7, 3) + P("t", "M28 48v26M40 52v28M52 53v28M64 51v28M75 47v26"),
    "adaptor": R("w", 10, 30, 34, 40, 2) + P("w", "M44 24h16v52H44z") + R("w", 60, 34, 28, 32) + P("l", "M66 34l4 32M73 34l4 32M80 34l4 32"),
    "floor-trap": R("w", 18, 12, 64, 12, 2) + P("w", "M26 24h48v42H26z") + P("w", "M74 36h18v20H74z") + P("w", "M38 66h24v22H38z") + many((30, 40, 50, 60, 70), lambda x: P("l", f"M{x} 15v6")),
    "saddle": P("w", "M8 70h18V52a24 24 0 0 1 48 0v18h18v12H62V52a12 12 0 0 0-24 0v30H8z") + C("G", 17, 76, 2.5) + C("G", 83, 76, 2.5),
    "valve": P("w", "M10 48h80v28H10z") + R("w", 6, 42, 14, 40, 2) + R("w", 80, 42, 14, 40, 2) + P("w", "M38 34h24l6 14H32z") + P("l", "M50 34V20", 4) + R("G", 22, 12, 56, 8, 4),
    "actuator": R("w", 22, 10, 56, 34, 4) + P("l", "M30 20h20M30 28h12") + C("G", 66, 26, 5) + P("l", "M50 44v14", 5) + P("w", "M14 58h72v24H14z") + R("w", 8, 53, 12, 34, 2) + R("w", 80, 53, 12, 34, 2),
    "pipe-coil": C("w", 50, 52, 40) + C("l", 50, 52, 34) + C("l", 50, 52, 28) + C("w", 50, 52, 22) + P("l", "M50 12h42", 5) + many((0, 90, 180, 270), lambda a: f'<g transform="rotate({a + 45} 50 52)">{R("G", 47, 10, 6, 21)}</g>'),
    "tank": P("w", "M16 30h68v56H16z") + P("w", "M16 30l10-12h48l10 12z") + R("G", 40, 10, 20, 8, 2) + P("l", "M16 44h68M16 58h68M16 72h68") + R("w", 84, 74, 9, 8),
    # cable management
    "cable-gland": P("w", "M36 8h28l4 14H32z") + P("w", "M24 22h52v22H24z") + P("l", "M40 22v22M60 22v22") + R("w", 32, 44, 36, 10) + P("w", "M22 54h56v14H22z") + P("l", "M39 54v14M61 54v14") + P("w", "M34 68h32v24H34z") + P("l", "M34 74l32 4M34 81l32 4"),
    "cable-lug": TURN(-35, P("w", "M8 40h40v20H8z") + P("w", "M48 40c6 0 8-10 24-10a20 20 0 0 1 0 40c-16 0-18-10-24-10z") + C("w", 72, 50, 9) + P("l", "M16 40v20M22 40v20M36 40v20")),
    "sleeve": TURN(-25, R("w", 10, 32, 76, 36) + '<ellipse class="w" cx="86" cy="50" rx="8" ry="18"/><ellipse class="G" cx="86" cy="50" rx="5" ry="13"/>'),
    "cable-tie": P("l", "M30 24C4 40 10 88 50 88s48-44 20-62L38 14", 6) + '<g transform="rotate(20 32 18)">' + R("G", 20, 8, 22, 20, 3) + "</g>",
    "cable-marker": many((0, 1, 2), lambda i: R("w", 10 + i * 28, 26, 24, 48, 3)) + '<g font-family="Arial" font-weight="700" font-size="24" text-anchor="middle"><text x="22" y="59">1</text><text x="50" y="59">2</text><text x="78" y="59">3</text></g>',
    "flexible-conduit": P("l", "M8 74c30 0 24-50 52-50 16 0 22 10 32 10", 24) + '<path fill="none" stroke="#fff" style="stroke-width:20;stroke-dasharray:4.500 2.600;stroke-linecap:butt" d="M8 74c30 0 24-50 52-50 16 0 22 10 32 10"/>',
    "round-lid": C("w", 50, 50, 40) + C("l", 50, 50, 34) + C("G", 28, 50, 3.5) + C("G", 72, 50, 3.5),
    "junction-box": R("w", 14, 14, 72, 72, 4) + R("l", 24, 24, 52, 52, 3) + many((20, 80), lambda x: C("G", x, 20, 2) + C("G", x, 80, 2)) + R("w", 40, 6, 20, 8) + R("w", 40, 86, 20, 8) + R("w", 6, 40, 8, 20) + R("w", 86, 40, 8, 20),
    "enclosure": R("w", 20, 8, 60, 84, 3) + R("l", 26, 14, 48, 72, 2) + R("G", 66, 44, 4, 14, 2) + P("t", "M34 26h22M34 32h16"),
    "wire-connector": R("w", 8, 34, 84, 34, 3) + many((18, 39, 60, 81), lambda x: C("w", x, 45, 6) + P("l", f"M{x - 4} 45h8") + R("G", x - 5, 58, 10, 6)) + P("l", "M28.500 34v34M49.500 34v34M70.500 34v34"),
    "spring": TURN(-30, "".join(f'<ellipse class="l" cx="{x}" cy="50" rx="5" ry="15"/>' for x in range(14, 86, 6)) + P("l", "M86 50h10M4 50h8", 3)),
    "strut": P("w", "M8 62 72 22l20 10v24L28 96 8 86z") + P("l", "M8 62l20 10v24M28 72l64-40") + many((0, 1, 2, 3), lambda i: P("G", f"M{36 + i * 13} {76 - i * 8}l7-4.500v5l-7 4.500z")),
    "floor-box": R("w", 10, 30, 80, 56, 3) + P("w", "M10 30l12-20h56l12 20z") + R("l", 18, 40, 28, 36) + R("l", 54, 40, 28, 36) + many((32, 68), lambda x: R("G", x - 2, 46, 4, 8) + R("G", x - 9, 62, 7, 4) + R("G", x + 2, 62, 7, 4)),
    # hardware
    "tape": TAPE,
    "anchor-bolt": TURN(35, R("w", 42, 8, 16, 12) + P("w", "M44 20h12v68H44z") + R("w", 36, 22, 28, 8) + P("w", "M40 44h20v32H40z") + P("l", "M50 48v26M44 34h12M44 39h12") + P("w", "M40 92l4-16h12l4 16z")),
    "wall-plug": TURN(40, P("w", "M38 10h24v8H38zM41 18h18v62l-9 12-9-12z") + P("l", "M50 40v46M41 30l-6 6M59 30l6 6M41 48l-6 6M59 48l6 6")),
    "bucket": P("l", "M16 34C16-6 84-6 84 34") + P("w", "M16 34h68l-9 56H25z") + '<ellipse class="w" cx="50" cy="34" rx="34" ry="9"/>' + P("l", "M22 60c20 8 40 8 56 0"),
    "flat-bar": P("w", "M6 78 82 14l12 6L18 86z") + P("w", "M6 78l12 8v5L6 83zM18 86 94 20v5L18 91z"),
    "ladder": P("l", "M32 8 22 94M62 8l12 86", 5) + P("l", "M31 20h34M29 34h38M28 48h42M26 62h46M24 78h50", 4),
    "nail": TURN(35, R("G", 36, 8, 28, 6, 2) + P("w", "M45 14h10v64l-5 16-5-16z") + P("t", "M45 20h10M45 24h10M45 28h10")),
    "screw": TURN(35, P("w", "M30 8h40L56 24H44z") + P("w", "M45 24h10v52l-5 18-5-18z") + many(range(32, 78, 8), lambda y: P("l", f"M41 {y}l18 5"))),
    "threaded-rod": TURN(35, R("w", 42, 4, 16, 92, 2) + many(range(8, 90, 6), lambda y: P("l", f"M42 {y}l16 4"))),
    "washer": C("w", 50, 50, 38) + C("w", 50, 50, 17) + P("t", "M22 38a30 30 0 0 1 18-17"),
    "nut": P("w", "M50 8l36 21v42L50 92 14 71V29z") + C("w", 50, 50, 20) + C("l", 50, 50, 15),
    "hinge": R("w", 12, 14, 32, 72, 2) + R("w", 56, 14, 32, 72, 2) + R("w", 44, 10, 12, 80, 4) + P("l", "M44 26h12M44 42h12M44 58h12M44 74h12") + many((26, 50, 74), lambda y: C("G", 26, y, 3) + C("G", 74, y, 3)),
    "door-bolt": P("l", "M4 44h92", 9) + P("l", "M4 44h92") + many((16, 64), lambda x: R("w", x, 32, 20, 24, 2)) + P("G", "M46 46h8l6 34H40z") + many((21, 31, 69, 79), lambda x: C("G", x, 37, 1.5)),
    "padlock": P("l", "M30 46V32a20 20 0 0 1 40 0v14", 8) + R("w", 18, 44, 64, 46, 6) + C("G", 50, 62, 6) + P("G", "M47 64h6l3 14H44z"),
    "spirit-level": R("w", 4, 36, 92, 28, 3) + R("w", 36, 42, 28, 14, 7) + '<ellipse class="G" cx="50" cy="49" rx="5" ry="3.500"/>' + P("l", "M43 42v14M57 42v14") + C("w", 18, 50, 7) + C("w", 82, 50, 7),
    "steel-tube": P("w", "M8 62 66 20h26v26L34 92H8z") + P("l", "M8 62h26v30M34 62 92 20") + R("G", 13, 67, 16, 20),
    "sheet-roll": P("w", "M10 76 66 20h20a10 10 0 0 1 0 20L30 92z") + C("w", 20, 82, 12) + C("l", 20, 82, 6) + P("w", "M32 84h50l10-14H46z"),
    "bag": P("w", "M26 24c-10 20-14 66-4 68h56c10-2 6-48-4-68z") + P("w", "M26 24 20 8l14 6 16-6 16 6 14-6-6 16z") + P("l", "M24 26c16 6 36 6 52 0", 4) + P("t", "M36 40c-4 16-4 28-2 42M62 42c4 14 4 26 2 40"),
    "cement-bag": P("w", "M16 14h68l-4 10 4 62-4 6H20l-4-6 4-62z") + P("l", "M20 24h60M20 84h60") + R("G", 30, 40, 40, 22, 2),
    "rope": '<ellipse class="w" cx="50" cy="60" rx="42" ry="28"/>' + many((34, 26, 18), lambda r: f'<ellipse class="l" cx="50" cy="60" rx="{r}" ry="{r * .66:.1f}"/>') + P("l", "M50 32C60 8 80 26 94 12", 5) + many(range(12, 90, 10), lambda x: P("t", f"M{x} 66l6 6")),
    "drum": P("w", "M20 18v64c0 12 60 12 60 0V18") + '<ellipse class="w" cx="50" cy="18" rx="30" ry="9"/>' + P("l", "M20 40c0 12 60 12 60 0M20 60c0 12 60 12 60 0") + C("G", 62, 18, 3),
    "sheet": P("w", "M6 60 46 30l48 14-40 32z") + P("w", "M6 60v8l48 16v-8zM54 76v8l40-32v-8z") + P("t", "M30 58l22-16M46 62l22-16"),
    "wheelbarrow": P("w", "M14 30h62L62 62H32z") + P("l", "M76 30l18-6M62 62l10 24M32 62 22 74", 4) + C("w", 22, 78, 13) + C("G", 22, 78, 3) + P("l", "M70 86h8", 4),
    "pallet-truck": P("l", "M78 12 70 60M68 10l20 4", 5) + R("w", 58, 52, 22, 22, 2) + P("w", "M6 66h54v9H6z") + C("w", 70, 82, 9) + C("w", 16, 82, 6),
    "wire-rope-clip": P("l", "M34 88V36a16 16 0 0 1 32 0v52", 7) + R("w", 22, 54, 56, 16, 3) + R("G", 26, 72, 16, 8) + R("G", 58, 72, 16, 8) + C("w", 50, 44, 8),
    # HVAC and lighting
    "insulation-tube": TURN(-25, R("w", 8, 28, 74, 44) + '<ellipse class="w" cx="82" cy="50" rx="11" ry="22"/><ellipse class="G" cx="82" cy="50" rx="4.500" ry="10"/>' + P("t", "M8 48h62")),
    "exhaust-fan": R("w", 8, 8, 84, 84, 6) + C("w", 50, 50, 36) + many((0, 90, 180, 270), lambda a: f'<g transform="rotate({a} 50 50)">{P("G", "M50 50c-16-8-14-28 0-30 8 8 8 22 0 30z")}</g>') + C("w", 50, 50, 6) + many((14, 86), lambda x: C("G", x, 14, 2) + C("G", x, 86, 2)),
    "thermostat": R("w", 14, 14, 72, 72, 8) + R("G", 24, 24, 52, 26, 2) + '<text x="50" y="43" font-family="Arial" font-weight="700" font-size="18" text-anchor="middle" fill="#fff">24°C</text>' + many((32, 50, 68), lambda x: C("w", x, 67, 6)),
    "gas-cylinder": P("w", "M26 40c0-14 48-14 48 0v44c0 8-48 8-48 0z") + R("w", 42, 18, 16, 14) + R("G", 36, 10, 28, 8, 3) + P("l", "M32 30V20h36v10M26 54h48M26 66h48"),
    "downlight": P("w", "M30 20h40l6 32H24z") + '<ellipse class="w" cx="50" cy="54" rx="40" ry="11"/><ellipse class="G" cx="50" cy="54" rx="24" ry="6"/>' + P("l", "M28 72l-8 18M50 74v18M72 72l8 18", 3),
    "led-strip": C("w", 40, 46, 34) + C("l", 40, 46, 26) + C("w", 40, 46, 14) + P("w", "M40 72h54v10H40z") + many((48, 60, 72, 84), lambda x: R("G", x, 75, 5, 4)),
    "linear-light": R("w", 4, 34, 92, 14, 2) + R("w", 10, 48, 80, 8, 3) + P("l", "M22 34V12M78 34V12M20 66l-6 16M42 66l-2 18M60 66l2 18M80 66l6 16"),
    "spotlight": R("w", 34, 8, 32, 8, 2) + P("l", "M50 16v14", 4) + '<g transform="rotate(30 50 46)">' + P("w", "M36 28h28v26l6 10H30l6-10z") + '<ellipse class="G" cx="50" cy="64" rx="18" ry="5"/>' + P("l", "M36 76l-6 14M50 78v14M64 76l6 14") + "</g>",
    "track-light": R("w", 4, 10, 92, 9, 2) + many((24, 66), lambda x: P("l", f"M{x} 19v12", 4) + f'<g transform="rotate(25 {x} 42)">' + P("w", f"M{x - 10} 31h20v24h-20z") + R("G", x - 12, 55, 24, 6) + P("l", f"M{x - 8} 68l-3 12M{x + 8} 68l3 12") + "</g>"),
    # painting and chemicals
    "paint-can": P("l", "M22 26C22-6 78-6 78 26") + CAN,
    "spray-can": R("G", 42, 6, 16, 10, 2) + P("w", "M34 28c0-14 32-14 32 0") + R("w", 30, 28, 40, 64, 4) + R("G", 30, 44, 40, 26, 0) + P("l", "M22 8l-8-4M22 12H12M22 16l-8 4"),
    "bottle": R("G", 40, 6, 20, 12, 2) + P("w", "M42 18h16v10c14 6 16 12 16 22v36c0 6-48 6-48 0V50c0-10 2-16 16-22z") + R("G", 26, 54, 48, 20, 0),
    "brush": P("w", "M42 6h16l2 34H40z") + R("G", 28, 40, 44, 14, 1) + P("w", "M28 54h44l-4 38H32z") + P("t", "M38 58v28M46 58v30M54 58v30M62 58v28"),
    "roller-refill": TURN(-25, R("w", 8, 32, 78, 36, 6) + '<ellipse class="w" cx="86" cy="50" rx="8" ry="18"/>' + C("G", 86, 50, 5) + P("t", "M20 40h6M36 46h6M54 40h6M28 58h6M46 60h6M64 56h6")),
    # safety
    "ear-muffs": P("l", "M20 52C16 0 84 0 80 52", 6) + R("w", 10, 46, 20, 38, 9) + R("w", 70, 46, 20, 38, 9) + R("G", 26, 50, 8, 30, 4) + R("G", 66, 50, 8, 30, 4),
    "gloves": P("w", "M34 92V62L20 46c-4-6 4-10 8-6l8 8V18c0-7 9-7 9 0v-6c0-7 10-7 10 0v6c0-6 9-6 9 0v8c0-6 8-6 8 0v40l-6 14v12z") + P("l", "M34 80h32M45 18v24M55 18v24M64 26v18"),
    "face-mask": P("w", "M22 34c16-8 40-8 56 0v28c-14 16-42 16-56 0z") + P("l", "M22 36C2 34 4 62 24 60M78 36c20-2 18 26-2 24M22 44c18 5 38 5 56 0M22 54c18 6 38 6 56 0"),
    "goggles": P("l", "M2 46h12M86 46h12", 6) + P("w", "M14 32h72v24c0 14-24 18-30 4h-12c-6 14-30 10-30-4z") + P("t", "M24 42l8-6M26 50l14-12"),
    "harness": P("l", "M34 8 62 52v36M66 8 38 52v36", 7) + P("l", "M24 52h52", 7) + P("l", "M38 78c-18 2-18 16 0 14M62 78c18 2 18 16 0 14", 5) + C("w", 50, 34, 7) + R("w", 43, 47, 14, 11, 2),
    "vest": P("w", "M26 16l14-8c2 14 18 14 20 0l14 8-4 24v52H30V40z") + P("l", "M50 20v72") + R("G", 30, 46, 40, 8, 0) + R("G", 30, 68, 40, 8, 0),
    "safety-shoes": P("w", "M22 14h32v30c8 10 34 10 38 26v8H22z") + R("G", 18, 78, 76, 10, 2) + P("l", "M54 26H42M54 34H42M56 44H44M72 56c-4 6-4 14 0 22"),
    # sanitary and tiles
    "mixer-tap": R("w", 26, 82, 40, 8, 2) + P("w", "M38 82V40a20 20 0 0 1 40 0v10H66V42a8 8 0 0 0-16 0v40z") + P("l", "M44 24 30 10", 6) + P("G", "M72 58c4 5 5 7 5 10a5 5 0 0 1-10 0c0-3 1-5 5-10z"),
    "shower": P("l", "M20 92V24a16 16 0 0 1 32 0v8", 5) + P("w", "M32 44a20 14 0 0 1 40 0z") + many((36, 46, 57, 67), lambda x: P("l", f"M{x} 52v8M{x} 66v8M{x} 80v8")),
    "tiles": many((0, 1), lambda i: many((0, 1), lambda j: R("w", 10 + i * 41, 10 + j * 41, 38, 38))) + P("t", "M18 30l14-14M60 40l20-20M20 80l18-18M62 74l12-12"),
    "tile-cross": P("G", "M42 12h16v30h30v16H58v30H42V58H12V42h30z"),
    "mirror": R("w", 22, 6, 56, 88, 4) + R("l", 28, 12, 44, 76, 2) + P("l", "M36 40l22-22M36 56l28-28M44 64l10-10"),
    "water-heater": R("w", 28, 6, 44, 72, 14) + R("G", 42, 54, 16, 10, 2) + P("l", "M40 78v14M60 78v14", 4) + P("t", "M36 20v26") + P("l", "M54 26c-6 6 6 8 0 14M46 26c-6 6 6 8 0 14"),
    # switches
    "wall-switch": R("w", 14, 14, 72, 72, 5) + R("w", 36, 30, 28, 40, 2) + P("l", "M36 50h28M50 36v6"),
    "dimmer": R("w", 14, 14, 72, 72, 5) + C("w", 50, 52, 18) + P("l", "M50 52l10-12", 4) + P("l", "M28 66a26 26 0 1 1 44 0"),
    "smart-switch": R("w", 18, 10, 64, 80, 6) + C("l", 50, 66, 9) + P("l", "M50 60v5M34 34c10-9 22-9 32 0M40 41c6-5 14-5 20 0", 3) + C("G", 50, 48, 2.5),
    "isolator": R("w", 16, 10, 68, 80, 5) + C("w", 50, 46, 22) + '<g transform="rotate(35 50 46)">' + R("G", 45, 26, 10, 40, 4) + "</g>" + '<g font-family="Arial" font-weight="700" font-size="9" text-anchor="middle"><text x="26" y="26">0</text><text x="74" y="26">I</text></g>' + P("l", "M34 80h32"),
    "weatherproof-socket": R("w", 16, 34, 68, 58, 5) + P("w", "M16 34 26 8h48l10 26z") + R("G", 47, 44, 6, 13) + R("G", 32, 68, 13, 6) + R("G", 55, 68, 13, 6),
    # tools
    "grinder": P("l", "M4 34H12", 4) + P("w", "M12 24h46v22H12z") + P("w", "M58 18h22v34H58z") + P("l", "M69 18V4", 7) + R("w", 62, 52, 14, 8) + '<ellipse class="w" cx="69" cy="72" rx="29" ry="13"/><ellipse class="G" cx="69" cy="72" rx="8" ry="3.500"/>' + P("w", "M40 60c4-10 54-10 58 0") + P("l", "M20 32h22M20 38h22"),
    "crimping-tool": P("l", "M42 46 22 94M56 46l20 48", 8) + P("w", "M34 48c-6-20 2-36 14-42v24h4V6c14 6 20 22 14 42z") + C("G", 50, 42, 4),
    "drill-bit": TURN(35, P("w", "M42 4h16v22H42z") + P("w", "M44 26h12v56l-6 12-6-12z") + many(range(28, 78, 9), lambda y: P("l", f"M44 {y + 8}l12-8", 3))),
    "shovel": TURN(35, R("w", 46, 6, 8, 52, 2) + P("l", "M38 6h24", 6) + P("w", "M34 56h32v20c0 12-10 18-16 20-6-2-16-8-16-20z") + P("t", "M50 62v22")),
    "handle": TURN(35, R("w", 44, 14, 12, 80, 5) + P("w", "M34 4h32v14H34z") + R("l", 40, 8, 20, 5)),
    "mallet": TURN(30, R("w", 24, 8, 52, 28, 4) + R("w", 45, 36, 10, 58, 4) + P("l", "M32 8v28M68 8v28")),
    "pry-bar": P("l", "M18 92 68 26c10-14 24-8 22 4", 9) + P("G", "M12 98l4-14 8 6zM84 28l12 0-2 10z"),
    "rubber-block": P("w", "M10 42 42 24l48 12-32 20z") + P("w", "M10 42v24l48 16V56zM58 56v26l32-20V36z"),
    "trowel": P("w", "M8 78 42 34l22 22z") + P("l", "M53 45l10-10v-8", 4) + '<g transform="rotate(45 72 20)">' + R("G", 58, 14, 34, 11, 5) + "</g>",
    "chop-saw": C("w", 46, 44, 32) + C("w", 46, 44, 6) + P("G", "M12 44a34 34 0 0 1 68 0z") + P("l", "M76 32l16-14", 6) + R("w", 8, 78, 84, 10, 2) + P("l", "M78 44v34", 5),
    "saw-blade": BLADE(20, 44) + C("w", 50, 50, 8) + many((0, 90, 180, 270), lambda a: f'<g transform="rotate({a} 50 50)">{P("l", "M50 30v-8")}</g>'),
    "cutting-disc": C("w", 50, 50, 42) + C("G", 50, 50, 20) + C("w", 50, 50, 7) + C("t", 50, 50, 34),
    "hole-saw": P("l", "M50 4v18", 7) + '<ellipse class="w" cx="50" cy="28" rx="30" ry="9"/>' + P("w", "M20 28v52l6 7 6-7 6 9 6-9 6 9 6-9 6 9 6-9 6 7 6-7V28c0 12-60 12-60 0z") + R("G", 40, 50, 20, 12, 4),
    "hacksaw-blade": TURN(-20, P("w", "M4 42h92v14l-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-3 3-3-3-2 3z") + C("G", 10, 47, 2) + C("G", 90, 47, 2)),
    "nail-gun": P("w", "M10 16h58v24H40l-6 36H16l6-36H10z") + P("w", "M68 12h18v44H68z") + R("G", 74, 56, 6, 14) + P("l", "M77 74v18") + P("l", "M74 74h6") + P("w", "M38 66h36v10H36z") + P("l", "M42 40c0 10 4 12 10 12M18 24h30M44 66v10M52 66v10M60 66v10"),
    "extension-reel": P("l", "M50 6v10M28 94 50 48l22 46M22 94h56", 4) + P("l", "M36 8h28", 6) + C("w", 50, 48, 32) + C("l", 50, 48, 26) + C("w", 50, 48, 18) + R("G", 48, 36, 4, 8) + R("G", 38, 50, 8, 4) + R("G", 54, 50, 8, 4),
    "router": P("w", "M34 8h32v44H34z") + P("w", "M28 52h44v14H28z") + R("w", 14, 82, 72, 8, 2) + P("l", "M34 66v16M66 66v16", 4) + R("G", 47, 66, 6, 28) + C("w", 20, 60, 9) + C("w", 80, 60, 9) + P("l", "M40 16h20M40 24h20M40 32h20"),
    "jigsaw": P("w", "M10 30c0-20 20-22 40-22h30c8 0 10 8 10 16v36H18V44h42V28H30v6z") + R("w", 8, 60, 84, 8, 2) + P("w", "M72 68h8v22l-4 5-4-5z") + P("t", "M72 74h3M72 80h3M72 86h3"),
    "spanner": TURN(40, P("w", "M42 28h16v44c12 6 12 20 4 26l-6-10h-12l-6 10c-8-6-8-20 4-26zM42 28C30 22 30 8 38 2l6 10h12l6-10c8 6 8 20-4 26z")),
    "cutter-knife": TURN(-35, P("w", "M4 40h62l6 20H4z") + P("w", "M66 42h22l10 16H71z") + P("l", "M76 42l5 16M84 42l6 16") + R("G", 20, 40, 14, 7, 2)),
    "screwdriver": TURN(40, R("G", 38, 4, 24, 42, 8) + R("w", 44, 46, 12, 6) + P("w", "M47 52h6v36l-3 8-3-8z")),
    "screw-bit": TURN(35, P("w", "M36 8h28v36l-6 8H42l-6-8z") + P("w", "M44 52h12v26l-6 14-6-14z") + P("l", "M45 8v38M55 8v38M50 78v12")),
    "measuring-tape": P("w", "M14 30c0-14 10-20 26-20 24 0 36 14 36 38v30H14z") + C("w", 42, 44, 20) + C("G", 42, 44, 6) + P("w", "M76 66h18v12H76z") + P("l", "M82 66v6M88 66v6M94 62v20"),
    "tester": TURN(40, R("w", 38, 4, 24, 46, 6) + R("G", 45, 12, 10, 18, 3) + P("w", "M42 50h16l-4 12h-8z") + P("l", "M50 62v32", 4)),
    "label-maker": P("w", "M22 34h56v48c0 10-56 10-56 0z") + R("G", 32, 42, 36, 14, 2) + P("w", "M30 10h40v24H30z") + '<text x="50" y="27" font-family="Arial" font-weight="700" font-size="14" text-anchor="middle">ABC</text>' + many((36, 50, 64), lambda x: C("G", x, 65, 2.5) + C("G", x, 75, 2.5)),
    "chalk-line": P("w", "M30 24h40l10 20-16 44H36L20 44z") + C("w", 50, 48, 13) + P("l", "M50 48l9-9", 4) + P("l", "M50 24V8M50 8h30M80 4v10"),
    "clamp-meter": P("l", "M44 38C22 30 30 6 50 6s28 24 6 32", 7) + R("w", 28, 38, 44, 56, 6) + R("G", 35, 45, 30, 15, 2) + C("w", 50, 74, 9) + P("l", "M50 74v-7"),
    "tool-box": P("l", "M34 30V16h32v14", 5) + R("w", 8, 30, 84, 56, 4) + P("l", "M8 52h84") + R("G", 42, 46, 16, 13, 2),
    "mixing-paddle": P("l", "M50 4v56", 5) + '<ellipse class="w" cx="50" cy="60" rx="24" ry="6"/><ellipse class="w" cx="50" cy="90" rx="24" ry="6"/>' + P("l", "M26 60c10 10 10 20 0 30M74 60c-10 10-10 20 0 30M50 66v24", 4),
    "soft-brush": TURN(35, R("w", 46, 4, 8, 52, 2) + R("G", 20, 54, 60, 12, 2) + P("w", "M22 66h56l6 26H16z") + P("t", "M30 70l-3 18M40 70l-1 18M50 70v18M60 70l1 18M70 70l3 18")),
    "hose": C("w", 46, 50, 38) + C("l", 46, 50, 31) + C("l", 46, 50, 24) + C("w", 46, 50, 17) + P("l", "M46 88h36", 5) + R("G", 80, 83, 14, 10, 2),
    # panel parts (mostly pages kept out of Google)
    "breaker": P("w", "M28 6h44v88H28z") + R("w", 38, 34, 24, 26, 2) + R("G", 44, 36, 12, 13, 2) + C("w", 50, 17, 6) + C("w", 50, 83, 6) + P("l", "M46 17h8M46 83h8M34 70h14"),
    "breaker-3p": R("w", 14, 8, 72, 84, 3) + P("l", "M38 8v20M62 8v20M38 72v20M62 72v20M14 28h72M14 72h72") + R("G", 42, 38, 16, 24, 3) + many((26, 50, 74), lambda x: C("w", x, 18, 5) + C("w", x, 82, 5)),
    "relay": R("w", 22, 8, 56, 60, 3) + R("G", 30, 18, 40, 20, 2) + P("l", "M30 48h40M30 56h24") + many((30, 43, 57, 70), lambda x: P("l", f"M{x} 68v22", 5)),
    "push-button": C("w", 50, 34, 28) + C("G", 50, 34, 18) + R("w", 36, 62, 28, 12) + R("w", 28, 74, 44, 18, 2) + C("w", 38, 83, 3.5) + C("w", 62, 83, 3.5),
    "capacitor": P("w", "M24 26v58c0 9 52 9 52 0V26") + '<ellipse class="w" cx="50" cy="26" rx="26" ry="8"/>' + P("l", "M40 24V8M60 24V8", 5) + P("l", "M24 44c0 9 52 9 52 0"),
    "busbar": many((0, 1, 2), lambda i: P("w", f"M8 {40 + i * 20} 70 {12 + i * 20}l22 6-62 28z") + P("w", f"M8 {40 + i * 20}l22 6v5l-22-6z") + C("G", 28, 40 + i * 20, 2.5) + C("G", 70, 21 + i * 20, 2.5)),
    "sensor": TURN(-25, R("w", 26, 34, 44, 32, 2) + R("G", 70, 36, 12, 28, 3) + R("w", 40, 28, 8, 44) + P("l", "M52 34v32M57 34v32M62 34v32") + P("l", "M26 50H4", 6)),
    "gauge": C("w", 50, 42, 36) + C("l", 50, 42, 29) + P("l", "M50 42l14-14", 4) + C("G", 50, 42, 4) + P("l", "M30 54l4-3M28 40h5M36 26l4 4M50 20v5M72 40h-5M70 54l-4-3") + R("w", 42, 78, 16, 16),
    "meter": R("w", 12, 12, 76, 76, 4) + R("G", 22, 22, 56, 34, 2) + '<text x="50" y="46" font-family="Arial" font-weight="700" font-size="19" text-anchor="middle" fill="#fff">230 V</text>' + many((30, 43, 57, 70), lambda x: C("w", x, 71, 4.5)),
    "din-rail": P("w", "M4 34h92v8H4zM4 58h92v8H4zM4 42h92v16H4z") + many((14, 34, 54, 74), lambda x: R("G", x, 47, 12, 6, 3)),
    "cooling-unit": R("w", 26, 6, 48, 88, 4) + C("w", 50, 32, 17) + many((0, 120, 240), lambda a: f'<g transform="rotate({a} 50 32)">{P("G", "M50 32c-7-4-6-12 0-13 4 4 4 9 0 13z")}</g>') + P("l", "M34 60h32M34 67h32M34 74h32M34 81h32"),
    "transformer": R("w", 14, 14, 72, 72, 3) + R("w", 34, 28, 32, 44) + P("l", "M14 28h72M14 72h72M34 36h32M34 44h32M34 52h32M34 60h32") + P("l", "M42 14V4M58 14V4", 4),
    "surge": P("w", "M26 6h48v88H26z") + R("w", 34, 28, 32, 40, 2) + P("G", "M54 32 40 50h8l-4 14 16-19h-9z") + C("w", 50, 17, 6) + C("w", 50, 81, 6),
    "lightning-rod": P("G", "M74 4 54 32h12l-6 18 22-26H70l10-20z") + P("l", "M36 20v52", 5) + P("G", "M33 22l3-14 3 14z") + P("w", "M8 72l28-18 28 18v20H8z") + P("l", "M36 72h40v22", 3),
    "earth-clamp": P("l", "M14 50h72", 16) + '<path fill="none" stroke="#fff" style="stroke-width:12" d="M14 50h72"/>' + R("w", 38, 32, 24, 36, 3) + R("w", 43, 12, 14, 20) + P("l", "M43 18h14M43 24h14") + C("G", 50, 80, 5) + P("l", "M50 68v12", 4),
    "pump-panel": R("w", 18, 6, 64, 88, 4) + many((34, 50, 66), lambda x: C("w", x, 22, 5)) + C("G", 36, 46, 7) + C("w", 64, 46, 7) + R("l", 30, 62, 40, 18, 2) + P("l", "M36 71h28"),
}

# Name of the product -> drawing: the first rule that fits wins. (category or None, words in the name, drawing)
RULES = [(c, re.compile(w, re.I), d) for c, w, d in (
    ("adhesives", r"glue|grout", "cement-bag"),
    ("cable-management", r"gland", "cable-gland"), ("cable-management", r"\blug|connectors", "cable-lug"), ("cable-management", r"sleeve", "sleeve"),
    ("cable-management", r"marker", "cable-marker"), ("cable-management", r"cable tie", "cable-tie"), ("cable-management", r"tray", "cat-cable-management"),
    ("cable-management", r"flexible", "flexible-conduit"), ("cable-management", r"saddle", "saddle"), ("cable-management", r"lid", "round-lid"),
    ("cable-management", r"coupler", "coupler"), ("cable-management", r"adaptor|pvc connector", "adaptor"), ("cable-management", r"spring", "spring"),
    ("cable-management", r"wiring box", "junction-box"), ("cable-management", r"pvc box", "junction-box"), ("cable-management", r"tape", "tape"),
    ("cable-management", r"wire connector", "wire-connector"), ("cable-management", r"floor", "floor-box"), ("cable-management", r"support", "strut"), ("cable-management", r"conduit", "pipe"),
    ("earthing", r"lightning", "lightning-rod"), ("earthing", r"", "earth-clamp"),
    ("hardware", r"anchor", "anchor-bolt"), ("hardware", r"wall plug", "wall-plug"), ("hardware", r"tape", "tape"), ("hardware", r"bucket", "bucket"), ("hardware", r"patti", "flat-bar"),
    ("hardware", r"brush", "soft-brush"), ("hardware", r"ladder", "ladder"), ("hardware", r"dori|rope 6|nylon rope", "rope"), ("hardware", r"nail", "nail"), ("hardware", r"thread bar", "threaded-rod"),
    ("hardware", r"washer", "washer"), ("hardware", r"nuts & bolts|gi bolt", "cat-hardware"), ("hardware", r"\bnut\b", "nut"), ("hardware", r"hinge", "hinge"), ("hardware", r"aldrop", "door-bolt"), ("hardware", r"lock", "padlock"),
    ("hardware", r"screw", "screw"), ("hardware", r"level", "spirit-level"), ("hardware", r"tube", "steel-tube"), ("hardware", r"polypropylene|thermocol", "sheet"), ("hardware", r"drum", "drum"), ("hardware", r"bag", "bag"),
    ("hardware", r"polythene|carton", "sheet-roll"), ("hardware", r"hydraulic", "pallet-truck"), ("hardware", r"wheel ?barrow", "wheelbarrow"), ("hardware", r"wire rope", "wire-rope-clip"),
    ("hvac", r"copper", "pipe-coil"), ("hvac", r"fan", "exhaust-fan"), ("hvac", r"control", "thermostat"), ("hvac", r"tape", "tape"), ("hvac", r"sheet", "sheet-roll"), ("hvac", r"insulation", "insulation-tube"), ("hvac", r"gas", "gas-cylinder"),
    ("lighting", r"down", "downlight"), ("lighting", r"strip", "led-strip"), ("lighting", r"linear|batten", "linear-light"), ("lighting", r"track", "track-light"), ("lighting", r"spot", "spotlight"),
    ("painting", r"masking", "tape"), ("painting", r"sheet|canvas", "sheet-roll"), ("painting", r"brush", "brush"), ("painting", r"refill", "roller-refill"), ("painting", r"roller", "cat-painting"),
    ("painting", r"spray", "spray-can"), ("painting", r"thinner|shellac", "bottle"), ("painting", r"putty", "cement-bag"), ("painting", r"filler", "bucket"), ("painting", r"", "paint-can"),
    ("plumbing", r"floor trap", "floor-trap"), ("plumbing", r"tank", "tank"), ("plumbing", r"actuator", "actuator"), ("plumbing", r"valve", "valve"), ("plumbing", r"saddle", "saddle"), ("plumbing", r"lubricant", "bottle"),
    ("plumbing", r"adaptor", "adaptor"), ("plumbing", r"y ?branch|reducer y", "y-branch"), ("plumbing", r"\btee\b", "tee"), ("plumbing", r"elbow.*45|45.*elbow", "elbow-45"), ("plumbing", r"elbow", "elbow"), ("plumbing", r"cap\b", "cap"),
    ("plumbing", r"\br\.? ?socket|bush", "reducer"), ("plumbing", r"socket", "coupler"), ("plumbing", r"pex", "pipe-coil"), ("plumbing", r"", "pipe"),
    ("pumps", r"panel", "pump-panel"),
    ("safety", r"\bear", "ear-muffs"), ("safety", r"glove", "gloves"), ("safety", r"mask", "face-mask"), ("safety", r"goggle", "goggles"), ("safety", r"harness", "harness"), ("safety", r"tape", "tape"), ("safety", r"vest", "vest"), ("safety", r"shoe", "safety-shoes"),
    ("sanitary", r"mirror", "mirror"), ("sanitary", r"sensor", "mixer-tap"), ("sanitary", r"shower", "shower"), ("sanitary", r"cross", "tile-cross"), ("sanitary", r"tile", "tiles"), ("sanitary", r"heater", "water-heater"),
    ("site-equipment", r"hose", "hose"),
    ("switch", r"dimmer", "dimmer"), ("switch", r"smart", "smart-switch"), ("switch", r"isolator", "isolator"), ("switch", r"waterproof", "weatherproof-socket"), ("switch", r"socket", "cat-switch"), ("switch", r"", "wall-switch"),
    ("tools", r"mixer", "mixing-paddle"), ("tools", r"grinder", "grinder"), ("tools", r"crimp", "crimping-tool"), ("tools", r"screw driver bit|star bit", "screw-bit"), ("tools", r"screw ?driver|tightener", "screwdriver"), ("tools", r"drill bit", "drill-bit"),
    ("tools", r"shovel handle", "handle"), ("tools", r"shovel", "shovel"), ("tools", r"mallet", "mallet"), ("tools", r"wrecking", "pry-bar"), ("tools", r"soft brush", "soft-brush"), ("tools", r"rubber", "rubber-block"), ("tools", r"gurumala", "trowel"),
    ("tools", r"hose", "hose"), ("tools", r"jig ?saw", "jigsaw"), ("tools", r"chop saw", "chop-saw"), ("tools", r"hacksaw", "hacksaw-blade"), ("tools", r"hole saw", "hole-saw"), ("tools", r"circular saw", "saw-blade"),
    ("tools", r"nail", "nail-gun"), ("tools", r"reel", "extension-reel"), ("tools", r"router", "router"), ("tools", r"spanner|hand tools", "spanner"), ("tools", r"disc|cutting wheel", "cutting-disc"), ("tools", r"knife", "cutter-knife"),
    ("tools", r"measuring", "measuring-tape"), ("tools", r"tester", "tester"), ("tools", r"label", "label-maker"), ("tools", r"chalk", "chalk-line"), ("tools", r"clamp meter", "clamp-meter"), ("tools", r"tool box", "tool-box"), ("tools", r"accessor", "drill-bit"),
    # panel parts
    ("electrical", r"surge|\bspd\b|arrester", "surge"), ("electrical", r"push button|pushbutton|lamp|indicator|buzzer|tower|pilot", "push-button"), ("electrical", r"\bmccb|\bacb\b|\bvcb\b|air circuit", "breaker-3p"),
    ("electrical", r"\bmcb|rccb|rcbo|rcd|elcb|circuit breaker|smart breaker", "breaker"), ("electrical", r"transformer|reactor|choke", "transformer"), ("electrical", r"capacitor|\bapfc", "capacitor"),
    ("electrical", r"relay|contactor|timer|overload|solid state", "relay"), ("electrical", r"isolator|changeover|cam switch|selector|disconnector", "isolator"), ("electrical", r"ferrule crimp|crimper|crimping|stripper|cutter", "crimping-tool"),
    ("electrical", r"air condition|heat exchanger|cooler|chiller", "cooling-unit"), ("electrical", r"\bfan\b|filter", "exhaust-fan"), ("electrical", r"thermostat|humid|temperature controller", "thermostat"),
    ("electrical", r"sensor|proximity|photoelectric|thermocouple|\brtd\b|encoder", "sensor"), ("electrical", r"pressure|gauge|flow|level", "gauge"), ("electrical", r"\bmeter|analy[sz]er|ammeter|voltmeter|\bhmi\b|display", "meter"),
    ("electrical", r"valve|actuator|positioner", "valve"), ("electrical", r"heat-shrink|tubing|sleeve|insulator|boot", "sleeve"), ("electrical", r"\bgland", "cable-gland"), ("electrical", r"\blug|ferrule|terminal tag", "cable-lug"),
    ("electrical", r"busbar|neutral bar|earth bar|copper bar", "busbar"), ("electrical", r"din rail|din-rail", "din-rail"), ("electrical", r"terminal|connector|plug", "wire-connector"), ("electrical", r"wire set|wire\b|cable\b", "cat-cables"),
    ("electrical", r"earth|ground", "cat-earthing"), ("electrical", r"cable tie", "cable-tie"), ("electrical", r"marker|label", "cable-marker"), ("electrical", r"\bnuts?\b", "nut"), ("electrical", r"screw|stud|bolt", "screw"), ("electrical", r"washer", "washer"),
    ("electrical", r"socket", "cat-switch"), ("electrical", r"tape", "tape"), ("electrical", r"enclosure|cabinet|box\b|console|desk", "enclosure"),
)]

# Stock photos used as a stand-in for many products. Never a picture of the product itself.
GENERAL = {f"prod-{n}.webp" for n in (
    "control-panel panel-acc enclosure isolator capacitor circuit-breaker smart-switch hand-tools upvc-pipe cable-ties grid-switch nuts-bolts cable-gland socket dist-board conduit-pvc hvac-control "
    "hvac-acc insulation tool-acc screws ppr-pipe single-wire valve sw-isolator nails tarpaulin hp-pipe drill miter-saw multicore steel-conduit pex-pipe exterior-paint tiles earthing drainage "
    "antifungal-paint angle-grinder power-tools gloves masking-tape pvc-pipe hi-vis wheelbarrow cable-tray switch-wp emulsion enamel-paint primer wall-putty jigsaw sanitary water-heater sheet-ins "
    "linear-light anchor-bolt ins-tape adhesive-sealant water-tank steel-support floor-dist hdpe-pipe metal-switch interior-paint fenomastic texture-paint impact-wrench router lightning prot-acc "
    "sensor-tap shower safety-shoes harness helmet ear-plug copper-coil refrigerant track-light downlight spotlight led-strip centrifugal-pump transfer-pump booster-pump pump-panel nuts-bolts-photo "
    "wire-rope ladder steel-tube thermocol duct-tape spanner spirit-level line-dori-photo").split()}


def kind(product):
    for cat, words, drawing in RULES:
        if cat == product["category"] and words.search(product["name"]):
            return drawing
    return f"cat-{product['category']}"        # the drawing of the category itself


def use_drawings(products):
    for p in products:
        if p["image"] in GENERAL:
            p["image"] = f"draw-{kind(p)}.webp"
        if p.get("card_image") in GENERAL:
            del p["card_image"]                # the cards then show the product's own image


def svg(name):
    if name.startswith("cat-"):
        import importlib
        icons = importlib.import_module("generate-category-icons")
        (x0, y0, x1, y1), art = icons.ICONS[name[4:]]
    else:
        (x0, y0, x1, y1), art = (0, 0, 100, 100), DRAWINGS[name]
    k = min(66 / (x1 - x0), 66 / (y1 - y0))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="800" height="800"><style>*{{stroke-linejoin:round;stroke-linecap:round;stroke-width:{1.4 / k:.2f}}}'
            f'.w{{fill:#fff;stroke:#111}}.l,.t{{fill:none;stroke:#111}}.t{{stroke-width:{.8 / k:.2f}}}.G{{fill:#111;stroke:#111}}text{{stroke:none}}</style>'
            f'<g transform="translate({50 - k * (x0 + x1) / 2:.2f} {50 - k * (y0 + y1) / 2:.2f}) scale({k:.3f})">{art}</g></svg>')


if __name__ == "__main__":
    import base64, subprocess, tempfile
    from pathlib import Path
    from PIL import Image
    from products_data import PRODUCTS
    names = sorted({p["image"][5:-5] for p in PRODUCTS if p["image"].startswith("draw-")})
    out = Path(__file__).parent / "assets/images/products"
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(0, len(names), 16):              # a page of 16 drawings per screenshot
            part, page, shot = names[i:i + 16], Path(tmp) / "p.html", Path(tmp) / "p.png"
            page.write_text("<body style='margin:0;font-size:0;width:3200px'>" + "".join(
                f"<img width=800 height=800 src='data:image/svg+xml;base64,{base64.b64encode(svg(n).encode()).decode()}'>" for n in part))
            subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars", "--window-size=3200,3200", f"--screenshot={shot}", page.as_uri()], check=True, capture_output=True)
            sheet = Image.open(shot).convert("RGB")
            for j, n in enumerate(part):
                x, y = j % 4 * 800, j // 4 * 800
                sheet.crop((x, y, x + 800, y + 800)).save(out / f"draw-{n}.webp", quality=90)
    print(len(names), "drawings")
