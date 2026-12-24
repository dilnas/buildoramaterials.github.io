"""One small black and white drawing per category for products.html: one object a buyer knows without reading the name.
Writes assets/images/categories/<slug>.svg.
  python3 generate-category-icons.py
Classes: w = white with a black outline, l = black line, G = solid black. Each entry: (box the drawing fills: x0, y0, x1, y1), drawing.
"""
from pathlib import Path

OUT = Path(__file__).parent / "assets/images/categories"
W, H, BOX_W, BOX_H = 150, 72, 76, 50                    # picture size, and the largest size of the drawing in it
many = lambda xs, f: "".join(f(x) for x in xs)
ICONS = {
    # distribution board with breakers
    "electrical": ((16, 10, 88, 92), '<rect class="w" x="16" y="10" width="72" height="82" rx="4"/><rect class="w" x="23" y="26" width="58" height="36" rx="2"/>'
        + many((27, 40, 53, 66), lambda x: f'<rect class="w" x="{x}" y="31" width="11" height="26" rx="1"/><rect class="G" x="{x + 3.5}" y="38" width="4" height="8"/>') + '<path class="l" d="M30 18h20M30 72h44M30 80h44"/>'),
    # cable ladder carrying cables
    "cable-management": ((14, 12, 136, 93), '<path class="w" d="M14 58 92 12v11L14 69z"/><path class="l" d="M20 66l37 20M36 57l37 19M52 48l38 18M68 39l38 18M84 30l38 17"/>'
        '<path class="l" style="stroke-width:5" d="M26 75 104 28M38 81 116 34"/><path class="w" d="M50 82 136 34v11L50 93z"/>'),
    # cable drum
    "cables": ((14, 12, 98, 90), '<rect class="w" x="24" y="24" width="46" height="54"/><path class="l" d="M32 24v54M40 24v54M48 24v54M56 24v54M63 24v54"/>'
        '<rect class="w" x="14" y="12" width="10" height="78" rx="3"/><path class="l" style="stroke-width:5" d="M66 74c6 14 18 14 32 12"/><rect class="w" x="70" y="12" width="10" height="78" rx="3"/>'),
    # tap with a drop
    "plumbing": ((14, 11, 97, 94), '<path class="w" d="M24 38h48a22 22 0 0 1 22 22v6H76v-4a6 6 0 0 0-6-6H24z"/><rect class="w" x="14" y="32" width="10" height="30" rx="2"/><rect class="w" x="73" y="66" width="24" height="7" rx="2"/>'
        '<rect class="w" x="46" y="26" width="16" height="12"/><path class="l" d="M54 26v-8"/><rect class="G" x="36" y="11" width="36" height="7" rx="3.500"/><path class="G" d="M85 78c4 5 5 7 5 10a5 5 0 0 1-10 0c0-3 1-5 5-10z"/>'),
    # three-pin socket with its switch
    "switch": ((24, 20, 126, 82), '<rect class="w" x="24" y="20" width="102" height="62" rx="6"/><rect class="w" x="35" y="34" width="20" height="34" rx="2"/><path class="l" d="M35 51h20M45 39v6"/>'
        '<rect class="G" x="89" y="31" width="6" height="14"/><rect class="G" x="72" y="56" width="14" height="6"/><rect class="G" x="98" y="56" width="14" height="6"/>'),
    # paint roller
    "painting": ((76, 12, 135, 90), '<rect class="w" x="76" y="12" width="50" height="22" rx="4"/><path class="l" style="stroke-width:3.500" d="M126 23h9v24h-34v10"/><rect class="G" x="95" y="56" width="12" height="34" rx="5"/>'),
    # cordless drill
    "tools": ((14, 18, 98, 85), '<path class="w" d="M32 42h20l4 28H34z"/><rect class="w" x="14" y="18" width="52" height="26" rx="7"/><rect class="G" x="26" y="70" width="36" height="15" rx="3"/>'
        '<path class="w" d="M66 23h12l5 4v8l-5 4H66z"/><path class="l" style="stroke-width:3.500" d="M83 31h15"/><path class="l" d="M22 27h20M22 34h20M53 48l5 8"/>'),
    # earth sign
    "earthing": ((10, 10, 90, 90), '<circle class="w" cx="50" cy="50" r="40"/><path class="l" style="stroke-width:5" d="M50 22v28M28 50h44M36 62h28M44 74h12"/>'),
    # toilet
    "sanitary": ((14, 14, 83, 92), '<rect class="w" x="14" y="14" width="22" height="36" rx="3"/><path class="l" d="M20 22h9"/><path class="w" d="M34 50h46c0 16-9 24-21 26l3 16H34l2-16z"/><rect class="w" x="32" y="43" width="51" height="8" rx="4"/>'),
    # helmet
    "safety": ((11, 14, 87, 53), '<path class="w" d="M20 46a29 29 0 0 1 58 0z"/><path class="l" d="M42 18v18M56 18v18"/><rect class="G" x="11" y="46" width="76" height="7" rx="3.500"/>'),
    # split air conditioner blowing cold air
    "hvac": ((12, 10, 104, 74), '<rect class="w" x="12" y="10" width="92" height="32" rx="6"/><path class="l" d="M20 33h76M84 19h10M34 50c-6 8 6 12 0 22M82 50c-6 8 6 12 0 22M58 52v22M48 57l20 12M68 57l-20 12"/>'),
    # glowing bulb
    "lighting": ((14, 8, 86, 91), '<path class="w" d="M50 22a22 22 0 0 0-12 40c3 3 4 6 4 9h16c0-3 1-6 4-9a22 22 0 0 0-12-40z"/><path class="l" style="stroke-width:3.500" d="M42 77h16M44 83h12M47 89h6"/><path class="l" d="M50 60V48l-6-6M50 48l6-6"/>'
        '<path class="l" style="stroke-width:3" d="M50 8v6M22 17l5 4M78 17l-5 4M14 44h7M79 44h7M23 69l5-4M77 69l-5-4"/>'),
    # water pump with motor
    "pumps": ((21, 12, 129, 91), '<path class="w" d="M36 38V20h20v20"/><rect class="G" x="30" y="12" width="32" height="8" rx="2"/><circle class="w" cx="46" cy="58" r="25"/><circle class="w" cx="46" cy="58" r="10"/>'
        '<rect class="w" x="70" y="42" width="50" height="34" rx="3"/><path class="l" d="M78 50h34M78 59h34M78 68h34M88 76v8M106 76v8"/><rect class="G" x="120" y="46" width="9" height="26" rx="3"/><path class="G" d="M24 84h104v7H24z"/>'),
    # bolt with its nut
    "hardware": ((14, 12, 84, 86), '<path class="w" d="M14 12h32v13H14zM22 25h16v56l-3 5H25l-3-5z"/><path class="l" d="M25 12v13M35 12v13M22 41l16 5M22 50l16 5M22 59l16 5M22 68l16 5"/><path class="w" d="M52 44l16-9 16 9v18l-16 9-16-9z"/><circle class="w" cx="68" cy="53" r="8"/>'),
    # loudspeaker
    "audio": ((14, 8, 62, 94), '<rect class="w" x="14" y="8" width="48" height="86" rx="5"/><circle class="w" cx="38" cy="26" r="9"/><circle class="G" cx="38" cy="26" r="2.500"/><circle class="w" cx="38" cy="63" r="19"/><circle class="G" cx="38" cy="63" r="7"/>'),
    # rubber ring
    "seals": ((11, 12, 89, 90), '<circle class="l" style="stroke-width:12" cx="50" cy="51" r="33"/><path fill="none" stroke="#fff" d="M23 38a30 30 0 0 1 15-14"/>'),
    # gypsum board on a metal frame
    "drywall": ((12, 8, 138, 94), many((14, 100, 126), lambda x: f'<rect class="w" x="{x}" y="14" width="9" height="74"/>') + '<rect class="w" x="12" y="8" width="126" height="8"/><rect class="w" x="12" y="86" width="126" height="8"/>'
        '<path class="w" d="M12 8h74v86H12z"/><path class="l" d="M49 8v86"/>' + many((20, 41, 57, 78), lambda x: "".join(f'<circle class="G" cx="{x}" cy="{y}" r="1.300"/>' for y in (22, 51, 80)))),
    # sealant gun
    "adhesives": ((12, 17, 134, 88), '<path class="l" style="stroke-width:3.500" d="M12 32h30M12 32v10"/><path class="w" d="M34 18h7v28h-7z"/><rect class="w" x="41" y="21" width="62" height="22" rx="2"/><path class="G" d="M54 21h30v22H54z"/><path class="w" d="M103 17h5v30h-5zM108 26l26 14-2 4-24-6z"/>'
        '<path class="l" d="M34 46h72"/><path class="w" d="M34 46h17l-5 42H33z"/><path class="l" style="stroke-width:3.500" d="M55 48c0 10 4 14 9 20"/>'),
    # jack hammer
    "site-equipment": ((100, 14, 148, 90), '<path class="l" style="stroke-width:4" d="M108 14h32"/><rect class="w" x="115" y="14" width="18" height="38" rx="3"/><path class="l" d="M120 24h8M120 31h8M120 38h8"/><path class="G" d="M121 52h6v24l-3 9-3-9z"/>'
        '<path class="l" style="stroke-width:3" d="M100 90l12-6 5 6M148 90l-12-6-5 6"/>'),
    # scaffolding
    "formwork": ((16, 8, 133, 94), '<path class="l" d="M27 40 71 65M71 40 27 65M79 65l44-25M79 40l44 25M23 17h104"/>' + many((20, 72, 124), lambda x: f'<rect class="G" x="{x}" y="8" width="5" height="82"/><path class="l" style="stroke-width:4" d="M{x - 4} 92h13"/>')
        + '<rect class="w" x="12" y="33" width="126" height="7"/><rect class="w" x="12" y="65" width="126" height="7"/>'),
    # planks
    "timber": ((14, 42, 136, 92), '<path class="w" d="M14 58l28-16h94l-28 16z"/>' + many((58, 70, 82), lambda y: f'<path class="w" d="M14 {y}h94v10H14zM108 {y}l28-16v10l-28 16z"/><path class="l" d="M22 {y + 5}h26M58 {y + 5}h38"/>') + '<path class="l" d="M42 53h30M78 48h34"/>'),
}


def svg(box, art):
    x0, y0, x1, y1 = box
    k = min(BOX_W / (x1 - x0), BOX_H / (y1 - y0))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="600" height="288"><style>*{{stroke-linejoin:round;stroke-linecap:round;stroke-width:{1.5 / k:.2f}}}'
            '.w{fill:#fff;stroke:#111}.l{fill:none;stroke:#111}.G{fill:#111;stroke:#111}</style>'
            f'<g transform="translate({W / 2 - k * (x0 + x1) / 2:.2f} {H / 2 - k * (y0 + y1) / 2:.2f}) scale({k:.3f})">{art}</g></svg>\n')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for slug, (box, art) in ICONS.items():
        (OUT / f"{slug}.svg").write_text(svg(box, art), encoding="utf-8")
