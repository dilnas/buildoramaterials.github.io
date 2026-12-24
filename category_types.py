"""Product types shown on each category page: {category: [(type, pattern on the product slug)]}. The first match wins.
A product that matches nothing is shown under "Other products", and the generator prints its name so a type can be added here."""
TYPES = {
    "cables": [
        ("Solar cables", r"solar"),
        ("Data, LAN and coaxial cables", r"coax|co-axial|lan-cable|cat6|telephone|patch|data-fibre"),
        ("Instrumentation cables", r"bs-5308"),
        ("Fire resistant cables", r"fire"),
        ("Control and auxiliary cables", r"control|auxiliary|bms|multicore-industrial"),
        ("Rubber and welding cables", r"rubber|welding"),
        ("Flexible cables", r"flex|vv-f|panel-switchboard|reel"),
        ("Unarmoured power cables", r"unarmoured|cu-(xlpe|pvc)-pvc-cable$|sheathed-cable-bs-7211"),
        ("Armoured power cables", r"armou?rd?|lshf-power|xlpe-insulated"),
        ("Single core wires", r"s-core|single-core-w|single-core-pvc"),
    ],
    "electrical": [
        ("Sensors", r"-sensor"),
        ("Ex signal isolators and barriers", r"pepperl-fuchs-(k|hic)"),
        ("Hazardous area (Ex) equipment", r"^r-stahl"),
        ("UPS systems and batteries", r"-ups(-|$)|battery"),
        ("Energy and power meters", r"meter$|current-transformer"),
        ("RCCB, RCBO and earth leakage", r"rcd|rccb|rcbo|residual"),
        ("Enclosures and distribution boards", r"distribution-board|enclosure|elcb-box|rack-cabinet|switch-box"),
        ("Moulded case circuit breakers (MCCB)", r"mccb|moulded-case"),
        ("Switch disconnectors and isolators", r"disconnector|isolator"),
        ("Miniature circuit breakers (MCB)", r"mcb(-|$)|miniature-circuit|solar-dc-circuit|auxiliary-switch"),
        ("Relays and safety units", r"relay|safety"),
        ("Contactors, drives and motor control", r"contactor|variable-speed-drive|motor-protection|control-transformer|pilot-light"),
        ("Fuses and surge protection", r"fuse|surge"),
        ("Terminal blocks and busbars", r"terminal-block|zap-tw|earth-tags|comb-busbar"),
        ("Plugs, timers, fans and network", r"plug|time|fan|managed-switch|cmc-iii"),
    ],
    "cable-management": [
        ("Cable glands", r"gland|locknut"),
        ("Cable lugs and connectors", r"lug|copper-compression|wire-connecter"),
        ("Floor boxes and underfloor", r"floor|^obo-"),
        ("Cable ties, cleats and markers", r"cable-tie|cable-marker|cleat"),
        ("Flexible conduits", r"flexible|pliable"),
        ("Tapes, sleeves and cable joints", r"tape|sleeve|jointing|heat-shrink"),
        ("Supports and strut channel", r"^mt-|steel-support|channel|threaded-rod"),
        ("Conduit fittings, boxes and springs", r"coupler|coupling|saddle|round-lid|adaptor|pvc-connector|junction|bend|spring|pvc-box|wiring-boxes|conduit-fittings"),
        ("Rigid conduits and ducts", r"conduit|duct-pipe"),
        ("Cable trays, ladders and trunking", r"tray|ladder|trunking"),
    ],
    "plumbing": [
        ("Water tanks", r"tank"),
        ("Copper tube, clamps and accessories", r"bracket|clamp|copper|lubricant"),
        ("PPR pipes and fittings", r"ppr"),
        ("PEX pipes and fittings", r"pex|brass-elbow"),
        ("Drainage, soil and waste", r"soil|drainage|dwv|floor-trap"),
        ("HDPE pipes and fittings", r"hdpe|electrofusion"),
        ("Pressure pipes and fittings", r"(^|-)hp-|high-pressure|pressure-pipes|cpvc"),
        ("Valves", r"valve"),
        ("uPVC pipes and fittings", r"pvc|r-socket"),
    ],
    "switch": [
        ("Floor boxes and pop-up sockets", r"floor-box|pop-up"),
        ("Data, TV and telephone outlets", r"data"),
        ("Fused spurs, cable outlets and shaver sockets", r"fused-spur|cable-outlet|shaver"),
        ("Weatherproof and metal clad", r"waterproof|weatherproof|plexo|metal-clad"),
        ("Isolators, dimmers, smart and grid switches", r"dimmer|smart|isolators|grid"),
        ("Terminals and ferrules", r"^weidmuller"),
        ("Sockets", r"socket"),
        ("Switches", r"switch"),
    ],
    "painting": [
        ("Primers and rust treatment", r"primer|rust-remover"),
        ("Putty and fillers", r"putty|filler"),
        ("Brushes, rollers and covers", r"tape|sheet|brush|roller|refill|canvas"),
        ("Exterior and texture paints", r"exterior|texture|weathercoat"),
        ("Interior and emulsion paints", r"emulsion|fenomastic"),
        ("Enamel, protective and special coatings", r"enamel|spray|shellac|thinner|penguard|jota|^foster|anti-fungal"),
    ],
    "tools": [
        ("Drill bits, discs and blades", r"blade|drill-bit|disc|hole-saw|cutting-wheel|driver-bit|star-bit|tool-accessories"),
        ("Grinders", r"grinder"),
        ("Drills and hammers", r"drill|rotary-hammer|demolition|sds-max|impact-wrench"),
        ("Saws and routers", r"-saw|jigsaw|router"),
        ("Welding and cutting", r"^victor|^esab"),
        ("Measuring, testing and marking", r"measuring|meter|level|chalk|tester|label"),
        ("Crimping and cable tools", r"crimp|cable-shear|stripper"),
        ("Nailers, mixers and other power tools", r"power-tools|nail|gun(-|$)|hilti-systems|extension-reel|mixer|dispenser"),
        ("Hand tools", r"hand|shovel|spanner|knife|mallet|screw|wrecking|brush|gurumala|tool-box"),
        ("Rubber supports", r"rubber"),
    ],
    "earthing": [
        ("Earth rods, plates and bars", r"earth-rod|earth-plate|earth-point|earth-bar|earthing-systems"),
        ("Surge protection", r"surge|protection-accessories"),
        ("Copper tape, braid and clips", r"tape|braid"),
        ("Lightning protection", r"lightning|air-terminal"),
    ],
    "sanitary": [
        ("Water heaters", r"heater"),
        ("Tiles and tiling", r"tile"),
        ("Taps and mixers", r"tap|faucet"),
        ("Sanitary ware and mirrors", r"sanitary|mirror"),
    ],
    "safety": [
        ("Fire safety", r"^naffco"),
        ("Warning tapes", r"tape"),
        ("Gloves, shoes and workwear", r"glove|shoe|coverall"),
        ("Head, eye, ear and face protection", r"helmet|ear-plug|mask|goggle"),
        ("Fall protection", r"harness"),
    ],
    "hvac": [
        ("Aluminium tapes", r"tape"),
        ("Insulation", r"insulation|xlpe|rubber-support"),
        ("Copper tube, refrigerant and compressors", r"copper|refrigerant|compressor"),
        ("Fans, controls and accessories", r"fan|controls|accessories"),
    ],
    "lighting": [
        ("Hazardous area (Ex) lights", r"^r-stahl"),
        ("Emergency and exit lights", r"emergency|exit"),
        ("Floodlights and highbays", r"flood|highbay"),
        ("Downlights, spot and track lights", r"down-?light|spot|track"),
        ("Panel lights", r"panel"),
        ("Battens, linear and waterproof lights", r"batten|linear|strip|waterproof|bulkhead"),
        ("Motion and presence detectors", r"detector"),
    ],
    "pumps": [
        ("Submersible, borehole and drainage pumps", r"submersible|borehole|waste-water|sewage"),
        ("Pressure sets, boosters and control panels", r"pressure-kit|booster|control-panels"),
        ("Centrifugal and multistage pumps", r"pump"),
    ],
    "hardware": [
        ("Anchors, plugs and fixings", r"anchor|plug|^fischer|concrete-pins"),
        ("Screws", r"screw"),
        ("Nails", r"nail"),
        ("Bolts, nuts, washers and threaded bar", r"bolt|nut|washer|thread-bar"),
        ("Aluminium and steel sections", r"aluminium|tube"),
        ("Door hardware and locks", r"door|pad-lock"),
        ("Sheets, bags and packing", r"sheet|-roll-|bag|duct-tape"),
        ("Ladders, trolleys and site items", r"ladder|wheel|trolley|bucket|rope|line-dori|brush|drum|manhole"),
    ],
    "audio": [
        ("Speaker cable", r"speaker-cable"),
        ("Speakers", r"speaker"),
        ("Microphones and stands", r"mic"),
        ("Amplifiers", r"amplifier"),
    ],
    "seals": [("PTFE O-rings", r"ptfe"), ("NBR O-rings", r"nbr"), ("Viton (FKM) O-rings", r"viton")],
    "drywall": [
        ("Boards", r"board"),
        ("Joint compounds, plaster and tapes", r"compound|tape|skim"),
        ("Beads, mesh and lath", r"bead|mesh|lath|corner"),
        ("Studs, tracks and channels", r"track|stud|channel|wall-angle|grid"),
    ],
    "adhesives": [
        ("Applicator guns", r"-gun"),
        ("Injection mortars and grouts", r"re-?500|injection|epoxy-mortar|conbextra"),
        ("Tile adhesives and grouts", r"tile|keraflex"),
        ("Waterproofing and bitumen", r"polybit|sikalastic|waterproof|sikatop"),
        ("Silicone, sealants and firestop", r"silicon|sealant|sikaflex"),
        ("PVC and CPVC cement", r"pvc|dd-glue"),
        ("General adhesives, foam and tape", r"glue|adhesive|kit|foam|tape"),
    ],
    "site-equipment": [
        ("Concrete equipment and testing", r"concrete|power-float|slump"),
        ("Compactors", r"compactor"),
        ("Breakers and air compressors", r"jack-hammer|compressor"),
        ("Steel bar machines", r"^steel-"),
        ("Hoses", r"hose"),
    ],
    "formwork": [("Scaffolding connections", r"^metar"), ("Rebar couplers", r"coupler"), ("Formwork sheets", r"sheet")],
    "timber": [("Plywood", r"plywood"), ("Timber", r"wood")],
}

# Types shown first on the page. The others follow, most products first.
FRONT = {
    "cables": ["Single core wires",
               "Armoured power cables",
               "Unarmoured power cables",
               "Flexible cables",
               "Control and auxiliary cables",
               "Fire resistant cables",
               "Data, LAN and coaxial cables",
               "Solar cables",
               "Instrumentation cables",
               "Rubber and welding cables"],
    "electrical": ["Miniature circuit breakers (MCB)", "Moulded case circuit breakers (MCCB)", "RCCB, RCBO and earth leakage", "Switch disconnectors and isolators",
                   "Enclosures and distribution boards", "Contactors, drives and motor control", "Relays and safety units", "Energy and power meters", "Sensors",
                   "UPS systems and batteries", "Fuses and surge protection", "Terminal blocks and busbars"],
    "cable-management": ["Cable trays, ladders and trunking", "Rigid conduits and ducts", "Flexible conduits", "Conduit fittings, boxes and springs", "Cable glands"],
    "plumbing": ["uPVC pipes and fittings", "PPR pipes and fittings", "PEX pipes and fittings", "HDPE pipes and fittings", "Drainage, soil and waste"],
    "switch": ["Switches", "Sockets"],
    "tools": ["Drills and hammers", "Grinders", "Saws and routers", "Hand tools"],
    "lighting": ["Downlights, spot and track lights", "Panel lights", "Battens, linear and waterproof lights", "Floodlights and highbays"],
}

# The product whose picture stands for its type. Without one, the first product with a picture of its own is used.
PHOTOS = {
    "gewiss-90-am-switch-disconnector",  # Switch disconnectors and isolators
    "schneider-altivar-ath200-hvac-variable-speed-drive",  # Contactors, drives and motor control
    "omron-g6d-f4pu-g3dz-f4pu-terminal-relay",  # Relays and safety units
    "barton-galvanised-steel-conduit-class-4",  # Rigid conduits and ducts
    "uniduct-pvc-conduit-fittings",  # Conduit fittings, boxes and springs
    "bicon-aluminium-cable-cleat-370-series",  # Cable ties, cleats and markers
    "unitech-threaded-rod",  # Supports and strut channel
    "ducab-connect-copper-compression-terminal",  # Cable lugs and connectors
    "obo-bettermann-dug-350-v-movable-mounting-lid",  # Floor boxes and underfloor
    "shield-hdpe-water-pipes-fittings",  # HDPE pipes and fittings
    "mpi-atlas-upvc-pressure-pipes-fittings",  # Pressure pipes and fittings
    "unitech-sfsp-pipe-clamps-hangers",  # Copper tube, clamps and accessories
    "berger-royale-matt-emulsion-base-w-18ltr-rai9010",  # Interior and emulsion paints
    "paint-brush-2",  # Brushes, rollers and covers
    "wall-putty",  # Putty and fillers
    "bosch-gst-680-jigsaw",  # Saws and routers
    "bosch-metal-cutting-discs",  # Drill bits, discs and blades
    "spit-pulsa-40p-plus-cordless-nailer",  # Nailers, mixers and other power tools
    "cimco-106000-crimping-tool-with-3-die-sets",  # Crimping and cable tools
    "furse-lightning-test-clamp",  # Lightning protection
    "furse-esp-240t1l-surge-protection-device",  # Surge protection
    "jaquar-opal-prime-sensor-faucet-snr-chr-15019pmpk",  # Taps and mixers
    "3m-g3000-safety-helmet",  # Head, eye, ear and face protection
    "safety-shoes",  # Gloves, shoes and workwear
    "naffco-fire-hose-reel",  # Fire safety
    "kdk-40kaqa-industrial-ventilating-fan",  # Fans, controls and accessories
    "frater-dls2-led-downlight",  # Downlights, spot and track lights
    "frater-caliber-plus-weatherproof-led-batten",  # Battens, linear and waterproof lights
    "spit-pulsa-c6-concrete-pins",  # Anchors, plugs and fixings
    "ladders",  # Ladders, trolleys and site items
    "gulf-extrusions-aluminium-tubes",  # Aluminium and steel sections
    "mapei-keraflex-maxi-s1",  # Tile adhesives and grouts
    "elsewedy-h1z2z2-k-solar-pv-cable",
    "elsewedy-cat6-lan-cable",
    "ducab-bs-5308-part-1-instrumentation-cable-type-2-1",
    "alfanar-fire-resistant-cable-bs-7846-f2",
    "ducab-control-cable-cu-xlpe-swa-pvc-armoured-bs-5467",
    "top-cable-xtrem-h07rn-f-rubber-cable",
    "ducab-duflex-h05vv-f-ordinary-duty-pvc-flexible-cord",
    "ducab-multicore-xlpe-pvc-unarmoured-copper-cable",
    "ducab-4-core-xlpe-swa-pvc-armoured-copper-cable",
    "ducab-6491x-single-core-pvc-insulated-wiring-cable-bs-6004",
}

