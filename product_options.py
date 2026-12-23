"""Choices a customer can make on a product page before asking for a quote on WhatsApp.
slug: [(label, [choices], the choice selected at first)]. Only choices printed in the maker's document. Shown by generate-product-pages.py."""
import re

OPTIONS = {
    "allen-marking-tape-dewa-red-150mm": [],
    "hotace-conduit-hd-20mm": [("Colour", ["White", "Black"], "White")],   # white first: the main picture is the white one
    "hotace-conduit-hd-25mm": [("Colour", ["White", "Black"], "White")],
    "abb-s200-s200m-miniature-circuit-breaker": [
        ("Breaking capacity", ["6 kA (S 200)", "10 kA (S 200 M)"], "6 kA (S 200)"),
        ("Poles", ["1P", "1P+N", "2P", "3P", "3P+N", "4P"], "1P"),
        ("Curve", ["B", "C", "D", "K", "Z"], "C"),
        ("Rated current", ["0.5 A", "1 A", "1.6 A", "2 A", "3 A", "4 A", "6 A", "8 A", "10 A", "13 A", "16 A", "20 A", "25 A", "32 A", "40 A", "50 A", "63 A"], "16 A"),
    ],
}

# slug: {(one choice per dropdown): maker's type code}, every type the maker lists. The page then offers only these combinations.
_AMPS = "0.5 1 1.6 2 3 4 6 8 10 13 16 20 25 32 40 50 63".split()
TYPES = {
    # ABB Electrical installation catalogue 2024 (9AKK107991A8329), pages 38 to 65: 923 types
    "abb-s200-s200m-miniature-circuit-breaker": {
        (capacity, poles, curve, f"{a} A"): f"S20{poles[0]}{m}-{curve}{a}{'NA' if 'N' in poles else ''}"
        for capacity, m in (("6 kA (S 200)", ""), ("10 kA (S 200 M)", "M"))
        for poles in ("1P", "1P+N", "2P", "3P", "3P+N", "4P") for curve in "BCDKZ" for a in _AMPS
        if not (curve == "B" and (float(a) < 6 or a == "8")) and not (curve == "Z" and a == "13")
        and (m, poles, curve, a) != ("", "3P", "C", "0.5")
    },
}

# slug: {(label, choice): image path}. The main picture changes to it when the customer picks that choice.
# Only the maker's real photo of that variant (PRODUCT-PAGE-STANDARD 3.2); a choice without one shows the main picture.
PHOTOS = {f"hotace-conduit-hd-{mm}mm": {("Colour", "Black"): f"assets/images/products/extra/hotace-conduit-hd-{mm}mm-3.webp"} for mm in (20, 25)}

# How the product is counted, only where the unit in the product data is certain. Units such as Box or Tin are often wrong
# there (one paint brush is "Box"), so those pages show "Quantity" without a unit and the customer can set it in the quote list.
UNIT = {"Roll": "roll", "Packet": "pack", "Metre": "m", "KG": "kg", "Length": "length", "Set": "set", "Bundle": "bundle", "Dozen": "dozen"}
UNIT_BY_SLUG = {"furse-copper-tape": "coil",      # each part number is one coil length
                "hotace-conduit-hd-25mm": "length",
                "decoduct-pliable-corrugated-conduit-light-gauge": "", "kedbrooke-kfc-25-pvc-coated-flexible-conduit": ""}


def quote_unit(product, one_product):
    """one_product: the page is about one maker's product, not a range."""
    if product["slug"] in UNIT_BY_SLUG:
        return UNIT_BY_SLUG[product["slug"]]
    if product.get("unit"):
        return UNIT.get(product["unit"], "")
    return "" if not one_product else "m" if product["category"] == "cables" else "pcs"


WORDS = {"Two": "2", "Three": "3", "Four": "4"}
STAR = {"solid": (" (solid)", " (stranded)")}   # what * means in the table note: (starred, not starred)


def _mm2(size, note):
    """'16 (circular)' -> '16 mm² (circular)', '*4' -> '4 mm²'; a star that means solid is written out."""
    starred, plain = next((v for k, v in STAR.items() if f"* {k}" in note), ("", ""))
    number, _, rest = size.replace("*", "").strip().partition(" (")
    tail = f" ({rest}" if rest else (starred if "*" in size else plain)
    number, kind = re.fullmatch(r"([\d.]+) ([RS][EM])", number).groups() if re.fullmatch(r"[\d.]+ [RS][EM]", number) else (number, "")
    return f"{number} mm² {kind}".rstrip() + tail     # Elsewedy: RE round solid, RM round stranded, SM sector stranded


def _from_table(head, rows, note):
    if head[0] == "Conductor":                   # one column per number of pairs
        return [("Conductor", list(dict.fromkeys(r[0] for r in rows))), ("Pairs", [h.removesuffix(" pr") for h in head if h.endswith(" pr")])]
    size = next((i for i, h in enumerate(head) if h.startswith("Size")), None)
    if size is None:
        return []
    cores = head.index("Cores") if "Cores" in head else None
    code = next((i for i, h in enumerate(head) if h.endswith((" code", " part no."))), None)
    choices = []
    for r in rows:
        text = _mm2(r[size], note) if "mm²" in head[size] else f"{r[size]} mm"
        if cores is not None:
            text = f"{WORDS.get(r[cores], r[cores])} x {text}"
        if "Coil (m)" in head:
            text += f", {r[head.index('Coil (m)')]} m coil"
        choices.append(text + (f" ({r[code]})" if code is not None else ""))
    return [("Cores x size" if cores is not None else "Size", list(dict.fromkeys(choices)))]


def _colours(rows):
    """A row that prints a plain list of colour names ("Colours: Black, White")."""
    for label, _, value in (r.partition(": ") for r in rows):
        names = [x.strip().capitalize() for x in value.split(",")]
        if label in ("Colour", "Colours") and all(re.fullmatch(r"[A-Z][a-z/]+", x) for x in names):
            return [("Colour", names)]
    return []


def product_options(slug, rows, extra):
    """The choices of one product: written by hand in OPTIONS ([] = none), else its size table and colours.
    A page without maker data (extra) covers several makers, so no list proves which combinations exist: no choices."""
    if slug in OPTIONS or not extra:
        return OPTIONS.get(slug, [])
    table = extra.get("size_table")
    found = (_from_table(*table, extra.get("size_table_note", "")) if table else []) + _colours(rows)
    return [(label, choices, choices[0]) for label, choices in found if len(choices) > 1]
