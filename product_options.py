"""Choices a customer can make on a product page before asking for a quote on WhatsApp.
slug: [(label, [choices], the choice selected at first)]. Only choices printed in the maker's document. Shown by generate-product-pages.py."""
import re

OPTIONS = {
    "allen-marking-tape-dewa-red-150mm": [],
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
PHOTOS = {}

# How the product is counted: the unit in the product data, as the quote list writes it.
UNIT = {"Box": "box", "Roll": "roll", "Packet": "pack", "Metre": "m", "KG": "kg", "Litre": "litre", "Length": "length", "Drum": "drum",
        "Set": "set", "Gallon": "gallon", "Bundle": "bundle", "Tin": "tin", "Dozen": "dozen"}


def quote_unit(product):
    if product["slug"] == "furse-copper-tape":   # sold by the coil: each part number is one coil length
        return "coil"
    return UNIT.get(product.get("unit"), "m" if product["category"] == "cables" and not product.get("unit") else "pcs")


# Spec rows that name something the customer chooses, when the row prints a plain list ("1 L, 4 L, 18 L").
CHOICE_LABELS = ("Type", "Size", "Sizes", "Pack size", "Colour", "Colours", "Finish", "Material", "Mounting", "Poles", "Cores", "Armour")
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


def _from_rows(rows, labels):
    found = []
    for label, _, value in (r.partition(": ") for r in rows):
        items = [x.strip() for x in re.split(r",\s(?![^(]*\))", value)]
        plain = all(0 < len(x) <= 34 and not re.search(r"^(and|or|with|for)\b|\bor\b|\band\b|\bto\b|[–;·]", x) for x in items)
        if label in labels and len(items) > 1 and plain:
            found.append((label.replace("Colours", "Colour").replace("Sizes", "Size"), [x[0].upper() + x[1:] for x in items]))
    return found


def product_options(slug, rows, extra, brands):
    """The dropdowns of one product: written by hand in OPTIONS ([] = none), else read from its size table and spec rows."""
    if slug in OPTIONS:
        return OPTIONS[slug]
    table = extra.get("size_table")
    found = _from_table(*table, extra.get("size_table_note", "")) if table else []
    if extra:      # one maker's product: its rows describe it; only a list of plain colour names is a choice
        found += [(k, c) for k, c in _from_rows(rows, ("Colour", "Colours")) if all(re.fullmatch(r"[A-Z][a-z/]+", x) for x in c)]
    else:          # a range page
        found += _from_rows(rows, CHOICE_LABELS)
    if len(brands) > 1:
        found.append(("Brand", ["Any available brand", *brands]))
    return [(label, choices, choices[0]) for label, choices in found if len(choices) > 1]
