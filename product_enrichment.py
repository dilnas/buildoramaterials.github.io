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
    # Source: Furse UK catalogue (June 2015), PDF p. 28.
    "furse-copper-tape": {
        "size_table": (["Size (mm)", "Furse part no.", "Coil (m)", "Weight (kg/m)"], [
            ["25 x 3", "TC030", "25", "0.67"],
            ["25 x 3", "TC030/50", "50", "0.67"],
            ["25 x 4", "TC035", "50", "0.89"],
            ["40 x 4", "TC066", "30", "1.42"],
        ]),
        "standards": ["BS EN 13601", "IEC/BS EN 62561-2"],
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

# Hotace uPVC heavy gauge conduit with a technical submittal (see submittals_hotace.py).
from submittals_hotace import hotace_boxes_enrichment, hotace_enrichment, hotace_fittings_enrichment  # noqa: E402
ENRICHMENT.update(hotace_enrichment())
ENRICHMENT.update(hotace_fittings_enrichment())
ENRICHMENT.update(hotace_boxes_enrichment())

# Elsewedy cables (see submittals_elsewedy.py).
from submittals_elsewedy import elsewedy_enrichment, stocked_wire_links  # noqa: E402
ENRICHMENT.update(elsewedy_enrichment())
for _slug, _extra in stocked_wire_links().items():
    ENRICHMENT.setdefault(_slug, {}).update(_extra)

# Ducab wiring, Smokemaster, DuFlex, instrumentation and control cables (see submittals_ducab_more.py).
from submittals_ducab_more import ducab_more_enrichment  # noqa: E402
ENRICHMENT.update(ducab_more_enrichment())

# MK Essentials single-pole sockets: say where they do not comply and name the double-pole version
# (DEWA 2017 [p.42], DBC G.4.13.2, FEWA 2020 [p.55]; compliance gate rule bs1363-socket-switching).
for _slug, _dp in (("mk-essential-13a-1g-switched-socket-mv2757-white", "MV2757DPWHI"),
                   ("mk-essential-13a-2g-switched-socket-mv2747-white", "MV2747DPWHI")):
    ENRICHMENT.setdefault(_slug, {})["notes"] = [
        "Single-pole switched socket. Dubai and the Northern Emirates require double-pole switched BS 1363 sockets "
        "(DEWA 2017; Dubai Building Code G.4.13.2; FEWA 2020), so this socket does not comply there. It suits Abu Dhabi "
        "(DoE EWR 2020 cl. 7.1.1: BS 1363 with switch).",
        f"For Dubai and the Northern Emirates use the double-pole version, MK {_dp}, which has its own technical submittal.",
    ]

# Products with an approved technical submittal, 23 Dec 2026 (see submittals_pages.py).
from submittals_pages import page_enrichment  # noqa: E402
ENRICHMENT.update(page_enrichment())
