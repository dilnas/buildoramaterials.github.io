"""
Optional extra facts for the top product pages. The generator renders
whatever is filled in here and skips the rest, so an empty field adds nothing.

Template (copy for each product, slug = products_data slug):

    "<slug>": {
        "applications": ["where it is used, one line each"],     # from a datasheet, catalogue or the owner
        "standards": ["real standard or approval, e.g. BS 4568"], # leave out unless confirmed
        "datasheet": "/assets/datasheets/<file>.pdf",           # file must exist in the repo
    },

Rules: no fact without a source in the repo or from the owner. Never add an
approval (ESMA, DEWA, ECAS), a certificate or a brand relationship from memory.
"""

ENRICHMENT = {
    # Source: blog/cable-trays-ladders.html (tray types and where each is used).
    "cable-trays-ladders": {
        "applications": [
            "Perforated tray: general power and control cabling where ventilation and cable visibility matter.",
            "Ladder tray: heavier cable loads and longer support spans, such as industrial plants and basement service risers.",
            "Solid bottom tray: cables that need screening from dust, drips or falling debris, such as car parks, kitchens and exposed external routes.",
            "Bends, tees and reducers are available in both the Caparo and Delta ranges, so a full containment run can come from one system.",
        ],
    },
}

# Legrand items with a technical submittal (see submittals_data.py).
from submittals_data import legrand_enrichment  # noqa: E402
ENRICHMENT.update(legrand_enrichment())

# Ducab XLPE cable families with a technical submittal (see submittals_ducab.py).
from submittals_ducab import ducab_enrichment  # noqa: E402
ENRICHMENT.update(ducab_enrichment())

# MK Essentials items with a technical submittal (see submittals_mk.py).
from submittals_mk import mk_enrichment  # noqa: E402
ENRICHMENT.update(mk_enrichment())
