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
            ["12.5 x 1.5", "TC005", "100", "0.17"],
            ["12.5 x 3", "TC010", "100", "0.33"],
            ["20 x 1.5", "TC015", "100", "0.27"],
            ["20 x 3", "TC020", "50", "0.53"],
            ["20 x 3", "TC020/100", "100", "0.53"],
            ["25 x 1.5", "TC025", "100", "0.33"],
            ["25 x 2", "TC026", "50", "0.49"],
            ["25 x 3", "TC030", "25", "0.67"],
            ["25 x 3", "TC030/50", "50", "0.67"],
            ["1 x 1/8 inch (UL)", "TC030-UL", "25", "0.67"],
            ["25 x 4", "TC035", "50", "0.89"],
            ["25 x 6", "TC040", "40", "1.33"],
            ["1 x 1/4 inch (UL)", "TC040-UL", "40", "1.33"],
            ["30 x 2", "TC039", "50", "0.53"],
            ["30 x 3", "TC042", "50", "0.80"],
            ["30 x 4", "TC044", "40", "1.07"],
            ["30 x 5", "TC043", "40", "1.33"],
            ["31 x 3", "TC045", "50", "0.83"],
            ["31.5 x 4", "TC048", "40", "1.13"],
            ["31 x 6", "TC050", "30", "1.65"],
            ["38 x 3", "TC055", "50", "1.01"],
            ["38 x 5", "TC060-FU", "30", "1.69"],
            ["38 x 6", "TC065", "25", "2.02"],
            ["40 x 3", "TC067", "40", "1.06"],
            ["40 x 4", "TC066", "30", "1.42"],
            ["40 x 5", "TC071", "25", "1.78"],
            ["40 x 6", "TC068", "25", "2.16"],
            ["40 x 6.3", "TC069", "25", "2.24"],
            ["50 x 3", "TC070", "40", "1.33"],
            ["50 x 4", "TC075", "30", "1.78"],
            ["50 x 5", "TC078", "20", "2.22"],
            ["50 x 6", "TC080", "20", "2.68"],
            ["50 x 6.3", "TC082", "20", "2.80"],
            ["50 x 7", "TC090", "320", "3.08"],
            ["50 x 8", "TC092", "20", "3.56"],
            ["50 x 10", "TC094", "10", "4.44"],
            ["60 x 10", "TC096", "10", "5.32"],
            ["80 x 6", "TC098", "10", "4.32"],
            ["100 x 6", "TC099", "10", "5.36"],
        ]),
        "standards": ["BS EN 13601", "IEC/BS EN 62561-2"],
    },
    "elsewedy-s-core-cable-2-5mm": {
        "submittal": "/assets/submittals/elsewedy-450-750v-single-core-pvc-copper-wire-technical-submittal.pdf",
        "submittal_docs": "the Elsewedy catalogue pages for this wire",
    },
    "elsewedy-s-core-cable-4mm": {
        "submittal": "/assets/submittals/elsewedy-450-750v-single-core-pvc-copper-wire-technical-submittal.pdf",
        "submittal_docs": "the Elsewedy catalogue pages for this wire",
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
# Range pages: the PDF covers one of the makers on the page.
ENRICHMENT["hdpe-pipes-fittings"] = {"submittal": "/assets/submittals/cosmoplast-hdpe-water-pipes-fittings-technical-submittal.pdf",
    "submittal_docs": "the maker's catalogue pages. This PDF covers the Cosmoplast range"}
ENRICHMENT["upvc-pipes-fittings"] = {"submittal": "/assets/submittals/cosmoplast-upvc-pressure-pipes-fittings-technical-submittal.pdf",
    "submittal_docs": "the maker's catalogue pages. This PDF covers the Cosmoplast range"}
ENRICHMENT["ppr-pipes-fittings"] = {"submittal": "/assets/submittals/raktherm-ppr-pipes-fittings-technical-submittal.pdf",
    "submittal_docs": "the maker's catalogue pages. This PDF covers the RAKtherm range"}
ENRICHMENT["drainage-pipes-systems"] = {"submittal": "/assets/submittals/wavin-hepworth-soil-waste-pipes-fittings-technical-submittal.pdf",
    "submittal_docs": "the maker's catalogue pages. This PDF covers the Wavin Hepworth range"}
# Batch brand1225: the PDF covers one product of the range on the page.
ENRICHMENT["angle-grinders"] = {"submittal": "/assets/submittals/bosch-gws-700-angle-grinder-115-mm-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Bosch GWS 700 angle grinder, 115 mm"}
ENRICHMENT["jig-saws"] = {"submittal": "/assets/submittals/bosch-gst-680-jigsaw-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Bosch GST 680 jigsaw"}
ENRICHMENT["drills-hammer-drills"] = {"submittal": "/assets/submittals/makita-hr2630t-rotary-hammer-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Makita HR2630T rotary hammer"}
ENRICHMENT["tool-accessories"] = {"submittal": "/assets/submittals/bosch-sds-plus-3-hammer-drill-bits-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Bosch SDS plus-3 hammer drill bits"}
ENRICHMENT["hilti-systems"] = {"submittal": "/assets/submittals/hilti-hst3-expansion-anchor-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Hilti HST3 expansion anchor"}
ENRICHMENT["valves-fittings"] = {"submittal": "/assets/submittals/pegler-1065-1068-brass-gate-valves-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Pegler 1065 and 1068 brass gate valves"}
ENRICHMENT["pipe-insulation-aerofoam"] = {"submittal": "/assets/submittals/aerofoam-nbr-insulation-tubes-rolls-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Aerofoam NBR insulation tubes and rolls"}
ENRICHMENT["refrigerant-gas"] = {"submittal": "/assets/submittals/refron-r410a-refrigerant-11-3kg-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Refron R410A, 11.3 kg cylinder"}
ENRICHMENT["submersible-pumps"] = {"submittal": "/assets/submittals/espa-acuaria-submersible-pump-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers ESPA Acuaria submersible pumps"}
ENRICHMENT["earthing-systems"] = {"submittal": "/assets/submittals/furse-copperbond-earth-rod-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Furse Copperbond earth rods"}
ENRICHMENT["lightning-protection-systems"] = {"submittal": "/assets/submittals/furse-air-terminals-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Furse conventional air rods and bases"}
ENRICHMENT["protection-accessories"] = {"submittal": "/assets/submittals/furse-lightning-test-clamp-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Furse test clamps"}
ENRICHMENT["interior-emulsion"] = {"submittal": "/assets/submittals/fenomastic-paint-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Jotun Fenomastic Pure Colours"}
ENRICHMENT["emulsion-paint"] = {"submittal": "/assets/submittals/national-paints-matt-emulsion-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers National Matt Emulsion"}
ENRICHMENT["primers-undercoats"] = {"submittal": "/assets/submittals/national-pva-primer-18ltr-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers National PVA Primer"}
ENRICHMENT["panel-lights"] = {"submittal": "/assets/submittals/philips-greenperform-direct-panel-rc099v-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Philips GreenPerform RC099V panel"}
ENRICHMENT["down-lights"] = {"submittal": "/assets/submittals/philips-greenspace-power-led-downlight-dn284b-dn285b-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Philips GreenSpace Power DN284B and DN285B"}
ENRICHMENT["pvc-conduit-trunking-systems"] = {"submittal": "/assets/submittals/decoduct-heavy-grade-conduit-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Decoduct heavy grade round conduit"}
ENRICHMENT["cable-jointing-systems"] = {"submittal": "/assets/submittals/cellpack-smha4-heat-shrink-cable-joint-armoured-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Cellpack SMHA4 heat shrink joint, 0.6/1 kV"}
ENRICHMENT["data-fibre-optic-instrumentation-cables"] = {"submittal": "/assets/submittals/belden-7965e-cat6-u-utp-pvc-cable-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Belden 7965E Cat6 U/UTP cable"}
ENRICHMENT["single-core-wires"] = {"submittal": "/assets/submittals/ducab-6491x-single-core-pvc-insulated-wiring-cable-bs-6004-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Ducab 6491X single core PVC wire to BS 6004"}
ENRICHMENT["xlpe-insulated-cables"] = {"submittal": "/assets/submittals/ducab-4-core-xlpe-swa-pvc-armoured-copper-cable-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Ducab 4 core XLPE/SWA/PVC copper cable, 0.6/1 kV"}
ENRICHMENT["panel-switchboard-battery-cables"] = {"submittal": "/assets/submittals/ducab-duflex-h07v-k-single-core-flexible-pvc-cable-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Ducab DuFlex H07V-K panel wire"}
ENRICHMENT["ducab-flexible-cable-2-5mmx3c"] = {"submittal": "/assets/submittals/ducab-duflex-h05vv-f-ordinary-duty-pvc-flexible-cord-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Ducab DuFlex H05VV-F cord"}
ENRICHMENT["pop-up-switches"] = {"submittal": "/assets/submittals/legrand-054022-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the Legrand 054022 pop-up floor box"}
ENRICHMENT["switch-sockets-standard"] = {"submittal": "/assets/submittals/mk-mv2747dpwhi-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers the MK MV2747DPWHI double-pole twin socket"}
ENRICHMENT["dd-conduit-25mm"] = {"submittal": "/assets/submittals/decoduct-heavy-grade-conduit-technical-submittal.pdf",
    "submittal_docs": "the maker's pages. This PDF covers Decoduct heavy grade conduit, code DCV 3 for 25 mm"}

# Weight and volume are arithmetic on the sizes and densities listed on the page.
# EN 13163 types, softening point and fire behaviour: EUMEPS EPS White Book (2011), sections 2.5.2, 2.5.3.9, 2.13 and 4.3.2.
# Solvents and storage: Caparol TI 164 (polystyrene insulation board).
ENRICHMENT["thermocol-sheets"] = {
    "size_table": (["Sheet (mm)", "Thickness (mm)", "Sheets per m³", "Weight (kg)"], [
        [f"{w} x {h}", str(t), f"{1000 / (a * t):.1f}", f"{a * t * 0.012:.2f} to {a * t * 0.024:.2f}"]
        for w, h in ((1200, 600), (2400, 1200)) for t in (25, 50, 75, 100) for a in [w * h / 1e6]]),
    "size_table_note": "Weight is per sheet, from 12 to 24 kg/m³ density. Both columns are calculated from the sheet size. "
                       "Tell us if you need another thickness between 25 and 100 mm.",
    "applications": [
        "Roof and wall insulation, where the project specification accepts EPS.",
        "Void fill: a light block to take up depth, or to form a recess or box-out before concrete is poured.",
        "Packaging: padding and corner protection for tiles, glass, fittings and equipment in transport.",
    ],
    "notes": [
        "Thermocol is the everyday name in the UAE and India for EPS, expanded polystyrene. It is a white closed-cell foam made from fused beads.",
        "Density: a denser sheet is stronger in compression and heavier. Choose the lower densities for packaging and void fill, and ask for a higher density where the sheet carries load.",
        "EPS types: in EN 13163 the number in EPS 50, EPS 70 or EPS 100 is the compressive stress in kPa at 10% deformation. It is not the density. If your specification names a type, send it with the enquiry.",
        "How many sheets: 100 m² needs 139 sheets of 1200 x 600 mm or 35 sheets of 2400 x 1200 mm, before cutting waste.",
        "Heat: EPS softens and shrinks from about 80 °C. Keep it away from hot pipes, welding and hot-applied bitumen.",
        "Fire: EPS is combustible. Standard grade catches fire from a small flame; flame-retardant grade is a separate product and must be asked for. For use in a building, get the fire test report and check it with the project consultant and Civil Defence before ordering.",
        "Adhesives: keep EPS away from aromatic solvents. Use an adhesive whose maker states it is suitable for polystyrene.",
        "Storage: keep sheets dry, out of direct sun and weighted down against wind.",
        "For a quote, send the sheet size, thickness, density, number of sheets, standard or flame-retardant grade, and delivery location.",
    ],
    "see_also": [("sheet-insulation", "Flexible insulation in 6 to 50 mm thickness")],
}
