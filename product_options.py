"""Choices a customer can make on a product page before asking for a quote on WhatsApp.
slug: [(label, [choices], the choice selected at first)]. Only choices printed in the maker's document. Shown by generate-product-pages.py."""
OPTIONS = {
    "abb-s200-s200m-miniature-circuit-breaker": [
        ("Breaking capacity", ["6 kA (S 200)", "10 kA (S 200 M)"], "6 kA (S 200)"),
        ("Poles", ["1P", "1P+N", "2P", "3P", "3P+N", "4P"], "1P"),
        ("Curve", ["B (from 6 A)", "C", "D", "K", "Z"], "C"),
        ("Rated current", ["0.5 A", "1 A", "1.6 A", "2 A", "3 A", "4 A", "6 A", "8 A", "10 A", "13 A", "16 A", "20 A", "25 A", "32 A", "40 A", "50 A", "63 A"], "16 A"),
    ],
}
