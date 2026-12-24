"""
Search title and description written by hand for the product pages with the most Google impressions
(Search Console, 25 Nov to 22 Dec 2026). slug: (title, description).

Every size, rating and brand here is already on that product's page. Change both together.
Pages with their own maker-data title (submittal pages) are left out on purpose.
"""

SEO_TOP_PAGES = {
    # Plumbing
    "upvc-pipes-fittings": ('UPVC Pipes & Fittings 50mm to 8" Supplier UAE | Buildora', 'UPVC pipes and fittings from 50 mm to 8" by RAK, Atlas, GF and Cosmoplast: elbows, tees, sockets, reducers and floor traps. Quote from Buildora, Ajman.'),
    "hdpe-pipes-fittings": ("HDPE Pipes and Fittings 20 to 630mm, PE100 | Buildora UAE", "PE100 HDPE pipes and fittings, 20 to 630 mm, PN6 to PN16, for butt fusion or electrofusion. Prime and Cosmoplast. Get a quote from Buildora, Ajman, UAE."),
    "drainage-pipes-systems": ("Drainage Pipes & Underground Fittings UAE | Buildora", "UPVC drainage pipes: soil and waste 32 to 160 mm, underground 110 to 400 mm, bends, junctions, gullies. Terrain, Hepworth. Quote from Buildora, Ajman."),
    "ppr-pipes-fittings": ("PPR Pipes and Fittings 20 to 110mm Supplier UAE | Buildora", "PPR pipes and fittings for hot and cold water, 20 to 110 mm, PN10 to PN25: elbows, tees, couplers, unions. RAKtherm, Novatherm. Quote from Buildora, Ajman."),
    "cosmoplast-pex-pipe-16mm-white": ("Cosmoplast 16mm PEX Pipe, White Roll, UAE | Buildora", "Cosmoplast 16 mm PEX pipe in white, sold by the roll for water supply pipework in homes and commercial buildings. Get a quote from Buildora, Ajman, UAE."),
    "rak-pex-pipe-16mm-white": ("RAK 16mm PEX Pipe, White Roll, UAE | Buildora", "RAK PEX pipe, 16 mm, white, priced per roll. For domestic and commercial water supply installations. Ask Buildora in Ajman for a quote and UAE delivery."),
    "high-pressure-pipes": ("High Pressure Pipes PN16 to PN25, 25-300mm | Buildora UAE", "High pressure pipes for industrial water supply and pump lines: 25 to 300 mm, PN16 to PN25, threaded, flanged or grooved. Quote from Buildora, Ajman."),
    "rak-upvc-pipe-6-x-6mtr": ('RAK 6 Inch UPVC Pipe, 6m Length, UAE | Buildora', 'RAK UPVC pipe, 6 inch diameter in a 6 m length, priced per piece. For drainage and water pipework on UAE projects. Get a quote from Buildora, Ajman.'),
    "rak-upvc-pipe-50-mm-x-4-mtr": ("RAK 50mm UPVC Pipe, 4m Length, UAE | Buildora", "RAK UPVC pipe, 50 mm diameter in a 4 m length, priced per piece. For new-build and maintenance plumbing work. Get a quote from Buildora, Ajman, UAE."),
    "rak-upvc-pipe-4-x-6-mtr": ("RAK 4 Inch UPVC Pipe, 6m Length, UAE | Buildora", "RAK UPVC pipe, 4 inch diameter in a 6 m length, priced per piece. Send your quantity for a project quote from Buildora Materials in Ajman, UAE."),
    "rak-upvc-pipe-8-x-6-mtr": ("RAK 8 Inch UPVC Pipe, 6m Length, UAE | Buildora", "RAK UPVC pipe, 8 inch diameter in a 6 m length, for larger drainage and distribution runs. Priced per piece. Request a quote from Buildora, Ajman, UAE."),
    "rak-upvc-access-cap-4-push": ("RAK UPVC Access Cap 4 Inch, Push Type | Buildora UAE", "RAK 4 inch UPVC access cap, push type, for UPVC pipework in new-build and maintenance jobs. Priced per piece. Get a quote from Buildora, Ajman, UAE."),
    "atlas-upvc-reducer-y-4-x-3": ('Atlas UPVC Reducer Y 4" x 3" Fitting UAE | Buildora', 'Atlas UPVC reducer Y fitting, 4" x 3", to join a 3 inch branch to a 4 inch pipe. Priced per piece. Get a quote from Buildora Materials, Ajman, UAE.'),
    "gf-upvc-reducer-y-6-x-4-push": ('GF UPVC Reducer Y 6" x 4" Push Fit UAE | Buildora', 'GF UPVC reducer Y fitting, 6" x 4", push type, to join a 4 inch branch to a 6 inch pipe. Priced per piece. Get a quote from Buildora, Ajman, UAE.'),
    "gf-upvc-socket-6-push": ('GF UPVC Socket 6 Inch, Push Type | Buildora UAE', 'GF UPVC socket, 6 inch, push type, for joining 6 inch UPVC pipe. Priced per piece for plumbing contractors. Get a quote from Buildora, Ajman, UAE.'),
    "atlas-pvc-elbow-50-mm-x-90": ("Atlas 50mm PVC Elbow 90 Degree UAE | Buildora", "Atlas PVC elbow, 50 mm, 90 degree, for turning 50 mm pipe runs in plumbing work. Priced per piece. Send your list to Buildora, Ajman, for a quote."),
    "atlas-pvc-socket-50-mm": ("Atlas 50mm PVC Socket Pipe Fitting UAE | Buildora", "Atlas PVC socket, 50 mm, for joining two lengths of 50 mm pipe. Priced per piece. Send your fittings list to Buildora Materials, Ajman, for a quote."),
    "cosmo-ppr-pipe-40mmx4mtr": ("Cosmo PPR Pipe 40mm x 4m Length UAE | Buildora", "Cosmo PPR pipe, 40 mm diameter in a 4 m length, for water supply pipework. Priced per length. Get a project quote from Buildora Materials, Ajman, UAE."),
    "hp-pipe-2-6mtr": ('HP Pipe 2 Inch x 6m Length Supplier UAE | Buildora', 'HP pipe, 2 inch diameter in a 6 m length, for water supply and distribution pipework. Priced per piece. Get a quote from Buildora Materials, Ajman.'),
    # Drywall and support channel
    "gi-angle-bead-50mmx50mmx3mtr": ("GI Angle Bead 50 x 50mm, 3m Length UAE | Buildora", "GI angle bead, 50 x 50 mm in 3 m lengths, for gypsum partitions, bulkheads and suspended ceilings. Priced per piece. Get a quote from Buildora, Ajman."),
    "gi-c-channel-41x21": ("GI C Channel 41 x 21mm Supplier UAE | Buildora", "GI C channel, 41 x 21 size, for partition, bulkhead and suspended ceiling framing on UAE fit-out projects. Get a quote from Buildora Materials, Ajman."),
    "gi-slotted-channel-41x41-2-5mm": ("GI Slotted Channel 41 x 41 x 2.5mm UAE | Buildora", "GI slotted channel, 41 x 41 mm in 2.5 mm thickness, for ceiling and partition framing. Priced per piece. Get a quote from Buildora Materials, Ajman."),
    "gi-coil-lath-200mmx30mtr": ("GI Coil Lath 200mm x 30m Roll UAE | Buildora", "GI coil lath in a roll 200 mm wide and 30 m long, for partition and ceiling work on fit-out projects. Priced per roll. Get a quote from Buildora, Ajman."),
    "gi-stud-70mm": ("GI Stud 70mm for Gypsum Partitions UAE | Buildora", "GI stud, 70 mm, the upright member for gypsum board partitions and bulkheads. Send your quantity to Buildora Materials, Ajman, for a quote in the UAE."),
    "gi-track-72mm": ("GI Track 72mm for Gypsum Partitions UAE | Buildora", "GI track, 72 mm, the floor and ceiling runner for gypsum board partition framing. Send your quantity to Buildora Materials, Ajman, for a UAE quote."),
    "gi-furring-channel": ("GI Furring Channel for Gypsum Ceilings UAE | Buildora", "GI furring channel for fixing gypsum board in suspended ceilings, bulkheads and partitions. Supplied to UAE fit-out contractors by Buildora, Ajman."),
    "gi-wall-angle-3mtr": ("GI Wall Angle 3m for Suspended Ceilings UAE | Buildora", "GI wall angle in 3 m lengths, the perimeter trim for gypsum and suspended ceilings. Send your quantity to Buildora Materials, Ajman, for a quote."),
    "steel-support-systems": ("Steel Support Channel, Brackets & Clamps UAE | Buildora", "Steel support channel 41 x 21 and 41 x 41 mm in 2, 3 and 6 m lengths, with brackets, cantilever arms and cable clamps. Get a quote from Buildora, Ajman."),
    # Cable management
    "cable-trays-ladders": ("Cable Tray and Cable Ladder Supplier UAE | Buildora", "Cable ladders, perforated and solid bottom cable trays, 50 to 900 mm wide, pre-galvanized or hot-dip galvanized. Caparo, Delta. Quote from Buildora, Ajman."),
    "gi-cable-tray-100x50mm": ("GI Cable Tray 100 x 50mm Supplier UAE | Buildora", "GI cable tray, 100 mm wide x 50 mm deep, for routing power and ELV cables in UAE buildings. Send your quantity to Buildora, Ajman, for a project quote."),
    "gi-flexible-conduit-20mm": ("20mm GI Flexible Conduit Roll UAE | Buildora", "GI flexible conduit, 20 mm, sold by the roll, to protect electrical cables at equipment and fittings. Get a quote from Buildora Materials, Ajman, UAE."),
    "gi-flexible-conduit-25mm": ("25mm GI Flexible Conduit Roll UAE | Buildora", "GI flexible conduit, 25 mm, priced per roll, for protecting electrical and ELV cables. Tell us how many rolls you need: Buildora Materials, Ajman, UAE."),
    "cable-marker-0-to-8": ("Cable Marker Numbers 0 to 8 for Wires UAE | Buildora", "Cable markers numbered 0 to 8 for identifying wires in panels, conduit and trunking. For electrical and ELV works. Get a quote from Buildora, Ajman, UAE."),
    "cable-marker-r-y-b": ("Cable Marker R-Y-B Phase Identification UAE | Buildora", "R-Y-B cable markers for identifying red, yellow and blue phase cables during termination. For UAE electrical works. Get a quote from Buildora, Ajman."),
    "gi-saddle-clip-3-4": ('GI Saddle Clip 3/4" for Conduit UAE | Buildora', 'GI saddle clip, 3/4 inch, for fixing conduit to walls and ceilings in electrical works. Priced per piece. Get a quote from Buildora Materials, Ajman.'),
    "gi-saddle-clip-1": ('GI Saddle Clip 1" for Conduit UAE | Buildora', 'GI saddle clip, 1 inch, to secure conduit runs in electrical and ELV installations. Priced per piece. Send your quantity to Buildora, Ajman, UAE.'),
    "pvc-connector-10mm": ("PVC Connector 10mm, Sold by the Packet UAE | Buildora", "PVC connector, 10 mm, priced per packet, for electrical and ELV cable work. Send the number of packets you need to Buildora Materials, Ajman, UAE."),
    "pvc-connector-16mm": ("PVC Connector 16mm, Sold by the Packet UAE | Buildora", "PVC connector, 16 mm, priced per packet, for terminating and securing electrical cables. Get a quote for your quantity from Buildora, Ajman, UAE."),
    "pvc-conduit-trunking-systems": ("PVC Conduit and PVC Trunking Supplier UAE | Buildora", "Heavy gauge PVC conduit 16 to 50 mm and trunking 16 x 16 to 100 x 50 mm in 3 m lengths, with bends and boxes. Decoduct, Unitech. Quote from Buildora."),
    "giffex-pvc-box-300mmx220mmx120": ("Giffex PVC Box 300 x 220 x 120mm UAE | Buildora", "Giffex PVC box, 300 x 220 x 120 mm, to protect cable terminations in electrical and ELV works. Priced per piece. Get a quote from Buildora, Ajman, UAE."),
    "dd-conduit-25mm": ("DD Conduit 25mm for Electrical Wiring UAE | Buildora", "DD conduit, 25 mm, for protecting and routing electrical cables in walls, slabs and surface runs. Priced per piece. Get a quote from Buildora, Ajman."),
    "dd-coupler-25mm": ("DD Coupler 25mm for Conduit Joints UAE | Buildora", "DD coupler, 25 mm, for joining lengths of 25 mm electrical conduit. Priced per piece. Order it with your conduit: quote from Buildora, Ajman, UAE."),
    # Hardware
    "thermocol-sheets": ("Thermocol Sheet (EPS) 25 to 100mm Supplier UAE | Buildora", "Thermocol (EPS) sheets, 25 to 100 mm thick, 1200 x 600 and 2400 x 1200 mm, for insulation, void fill and packaging. Get a quote from Buildora, Ajman."),
    "nuts-bolts": ("Bolts and Nuts Supplier UAE, M6 to M24 | Buildora", "Bolts and nuts M6 to M24, 20 to 300 mm long, grade 4.6, 8.8 and 10.9, in zinc plated, galvanized or stainless A2/A4. Get a quote from Buildora, Ajman."),
    "cartoon-roll-10kg": ("Carton Roll 10kg Packing Roll Supplier UAE | Buildora", "Carton roll, 10 kg, for site protection and packing during construction, fit-out and maintenance work. Get a quote from Buildora Materials, Ajman, UAE."),
    "line-dori": ("Line Dori String for Masonry Work UAE | Buildora", "Line dori, the string used to set straight lines in block, plaster and tile work. Supplied to UAE contractors. Get a quote from Buildora, Ajman."),
    "monkey-screw-6mm-x-1-2": ('Monkey Screw 6mm x 1/2" Box Supplier UAE | Buildora', 'Monkey screw, 6 mm x 1/2 inch, sold by the box for fit-out and maintenance work. Send the number of boxes to Buildora Materials, Ajman, for a quote.'),
    "wire-nail-2-5x20kg": ("Wire Nails 2.5, 20kg Pack Supplier UAE | Buildora", "Wire nails, size 2.5, in a 20 kg pack for general construction and fit-out work. Ask Buildora Materials in Ajman for a price and UAE delivery."),
    "steel-nail-1-5mm-13kg": ("Steel Nails 1.5mm, 13kg Pack Supplier UAE | Buildora", "Steel nails, size 1.5 mm, in a 13 kg pack for construction, fit-out and maintenance jobs. Send your quantity to Buildora, Ajman, for a UAE quote."),
    "steel-nail-1": ('Steel Nails 1 Inch, Sold by the Box UAE | Buildora', 'Steel nails, 1 inch, priced per box, for site, fit-out and maintenance work. Send the number of boxes you need to Buildora Materials, Ajman, UAE.'),
    "gi-thread-bar-10mm": ("GI Thread Bar 10mm (Threaded Rod) UAE | Buildora", "GI thread bar, 10 mm, the threaded rod used to hang services and fix supports on site. Priced per piece. Get a quote from Buildora Materials, Ajman."),
    "gi-washer-10mm": ("GI Washer 10mm, Sold by the kg UAE | Buildora", "GI washer, 10 mm, priced per kg, for use with 10 mm bolts and thread bar in construction work. Send your quantity to Buildora Materials, Ajman, UAE."),
    "aluminium-patti-6-mtr": ("Aluminium Patti 3m and 6m Lengths Supplier UAE | Buildora", "Aluminium patti (strip) in 3 m and 6 m lengths for construction, fit-out and maintenance work. Choose your length and get a quote from Buildora, Ajman."),
    # Painting
    "exterior-emulsion": ("Exterior Emulsion Paint for Walls UAE | Buildora", "Exterior emulsion paint for facades, matt or silk, in 1 to 20 L packs, covering about 10 to 12 sq.m per litre. Jotun, National. Quote from Buildora."),
    "emulsion-paint": ("Emulsion Paint, Matt or Silk, 1 to 20L UAE | Buildora", "Emulsion paint in matt or silk, 1, 4 and 20 L packs, covering about 10 to 12 sq.m per litre per coat. National, Asian Paints. Quote from Buildora, Ajman."),
    "wall-putty": ("Wall Putty, White Cement, 5 to 40kg UAE | Buildora", "Asian Paints white cement wall putty in 5, 20 and 40 kg bags, for a smooth base before painting plaster and masonry. Get a quote from Buildora, Ajman."),
    "primers-undercoats": ("Wall Primer, Sealer and Undercoat Supplier UAE | Buildora", "Alkali resistant wall primer, sealer and metal undercoat in 1, 4 and 20 L packs, recoat in 4 to 6 hours. Jotun, National. Quote from Buildora, Ajman."),
    "anti-fungal-anti-bacterial-paint": ("Anti-Bacterial & Anti-Fungal Wall Paint UAE | Buildora", "Anti-bacterial and anti-fungal wall paint for bathrooms, kitchens and hospitals, in matt, silk or semi-gloss, 1 to 20 L. Get a quote from Buildora, Ajman."),
    "stucco-filler-drum": ("Stucco Filler Drum for Wall Preparation UAE | Buildora", "Stucco filler in a drum, for surface preparation before interior and exterior painting. For painting contractors. Get a quote from Buildora, Ajman, UAE."),
    # Site equipment
    "roller-compactor": ("Roller Compactor Machine for Sale UAE | Buildora", "Roller compactor for compaction work on civil and infrastructure sites in the UAE. Ask Buildora Materials, Ajman, for the model, price and delivery."),
    "power-float": ("Power Float Machine for Concrete UAE | Buildora", "Power float machine for finishing concrete floors and slabs on construction sites. Ask Buildora Materials, Ajman, for the model, price and UAE delivery."),
    "air-compressor-with-hose": ("Construction Air Compressor with Hose UAE | Buildora", "Air compressor supplied with hose, for construction and earthworks sites in the UAE. Ask Buildora Materials, Ajman, for the model, price and delivery."),
    # Safety, HVAC, adhesives, sanitary
    "underground-cable-warning-tape-yellow-150mm": ("Yellow Cable Warning Tape 150mm x 250m UAE | Buildora", "Yellow underground cable warning tape, 150 mm x 250 m roll, printed in English and Arabic, laid above buried power cables. Quote from Buildora, Ajman."),
    "sheet-insulation": ("Gulf-O-Flex Rubber Insulation Sheet UAE | Buildora", "Gulf-O-Flex closed cell rubber insulation sheet, 6 to 50 mm thick, plain or self-adhesive, for ducts and tanks. Get a quote from Buildora, Ajman, UAE."),
    "refrigerant-gas": ("Refrigerant Gas Supplier UAE: R22, R32, R410A | Buildora", "Refrigerant gas R22, R32, R410A and R404A in cylinders from 800 g to 13.6 kg. Refron and Mafron. Ask Buildora Materials, Ajman, UAE, for a quote."),
    "copper-coils-tubes": ('AC Copper Pipe Coils 1/4" to 1-3/8" UAE | Buildora', 'ACR copper pipe and coils to ASTM B280, 1/4" to 1-3/8", in 15, 30 and 50 m coils for air conditioning. Maksal, Mueller. Quote from Buildora, Ajman.'),
    "z700-pvc-glue": ("Z700 PVC Glue Supplier UAE | Buildora Materials", "Z700 PVC glue for bonding joints in plumbing and general construction work. Priced per piece. Get a quote for your quantity from Buildora, Ajman, UAE."),
    "ceramics-tiles": ("RAK Ceramics Floor and Wall Tiles Ajman, UAE | Buildora", "RAK Ceramics porcelain and ceramic tiles, 300 x 300 to 600 x 1200 mm, matt, polished or anti-slip, for floors and walls. Get a quote from Buildora, Ajman."),
    # Electrical, cables, lighting
    "fire-performance-cables": ("Fire Resistant Cable, LSZH, 120 Minute UAE | Buildora", "Fire resistant LSZH cables for fire alarm and emergency lighting, 1.5 mm² up to 300 mm², 120 minute circuit integrity. Get a quote from Buildora, Ajman."),
    "multicore-industrial-cables": ("Multicore Control Cable, 2 to 61 Core UAE | Buildora", "Multicore control cables, 2 to 61 core, 0.5 to 2.5 mm², screened or unscreened, PVC or LSZH sheath. Belden, Oman Cables. Quote from Buildora, Ajman."),
    "oman-s-core-cable-2-5mm-red": ("Oman Cables 2.5mm Single Core Wire, Red UAE | Buildora", "Oman Cables single core wire, 2.5 mm², red, priced per roll, for final circuits and equipment connections. Get a quote from Buildora Materials, Ajman."),
    "schneider-mcb-6a-sp-6ka-ez9f56106": ("Schneider EZ9F56106 MCB, 6A Single Pole 6kA | Buildora", "Schneider EZ9F56106 miniature circuit breaker: 6 A, single pole, 6 kA, for final circuits and distribution boards. Quote from Buildora Materials, Ajman."),
    "switch-sockets-standard": ("Switches and 13A Sockets, MK and Crabtree UAE | Buildora", "MK and Crabtree switches, 1, 2 and 3 gang, and 13A sockets, in white, brushed steel or chrome. Send your list to Buildora, Ajman, for a UAE quote."),
    "grid-switches-modules": ("Grid Switch Plates and Modules, MK, Legrand | Buildora UAE", "Grid switches from MK and Legrand: plates up to 12 modules with switch, dimmer, socket, data and blank modules. Get a quote from Buildora, Ajman, UAE."),
    "mk-essential-13a-2g-switched-socket-mv2747-white": ("MK Essential 13A 2G Switched Socket MV2747 White | Buildora", "MK MV2747 twin 13A switched socket in white, single pole. For Dubai and the Northern Emirates choose the double-pole version. Quote from Buildora, Ajman."),
    "led-strips-profiles": ("LED Strip Light and Profile Supplier UAE | Buildora", "LED strip lights, 60 to 240 LEDs per metre, IP20 or IP65, with surface, recessed and corner aluminium profiles. Philips, LGL. Quote from Buildora, Ajman."),
    "linear-lights": ("LED Linear Lights, Suspended or Recessed UAE | Buildora", "LED linear lights for offices, 600 to 1500 mm or continuous run, 20 to 60 W, suspended, surface or recessed. OSRAM, Selex. Quote from Buildora, Ajman."),
    "panel-lights": ("LED Panel Light 600x600 and 1200x600 UAE | Buildora", "LED panel lights 600 x 600, 1200 x 600 and 300 x 1200 mm, 18 to 72 W, back-lit or edge-lit, 3000 to 6500 K. Philips, LGL. Quote from Buildora, Ajman."),
    # Earthing
    "furse-copper-tape": ("Furse Copper Tape 25x3, 25x4, 40x4mm UAE | Buildora", "Furse bare copper tape, 25 x 3, 25 x 4 and 40 x 4 mm, in full coils of 25 to 50 m, with part numbers and weights. Get a quote from Buildora, Ajman."),
    "earthing-systems": ("Earth Rods, Earth Plates & Earthing Materials | Buildora UAE", "Earthing materials: earth rods 12.5 to 17.2 mm, copper or GI earth plates 600 and 900 mm, and chemical electrodes. Get a quote from Buildora, Ajman."),
    "lightning-protection-systems": ("Lightning Protection Materials Supplier UAE | Buildora", "Lightning protection materials: air terminals, 1 to 6 m rods, copper tape down conductors and complete kits. Furse. Get a quote from Buildora, Ajman."),
    # Pumps
    "control-panels-for-pumps": ("Pump Control Panels: DOL, Star-Delta, VFD UAE | Buildora", "Pump control panels up to 30 kW: DOL, star-delta, soft start or VFD, for single, duty/standby and multi-pump sets. Get a quote from Buildora, Ajman."),
    "transfer-pumps": ("Transfer Pumps 0.37 to 2.2kW Supplier UAE | Buildora", "Portable water transfer pumps, 0.37 to 2.2 kW, up to 200 litres per minute and 40 m head. Vespa and ESPA. Get a quote from Buildora, Ajman, UAE."),
    "pressure-kit-pressure-sets": ("Water Pressure Pump Sets with Tank UAE | Buildora", "Water pressure sets with pump, 24 to 100 L tank and controls, 0.37 to 1.5 kW, adjustable 1.5 to 4 bar. ESPA, Grundfos. Quote from Buildora, Ajman."),
    # Timber, tools
    "white-wood-3x3-3-8mtr": ('White Wood 3x3 Inch, 3.8m Length UAE | Buildora', 'White wood timber, 3 x 3 inch in 3.8 m lengths, for shuttering, carpentry and general construction. Priced per piece. Get a quote from Buildora, Ajman.'),
    "white-wood-2x2-3-8mtr": ('White Wood 2x2 Inch, 3.8m Length UAE | Buildora', 'White wood timber, 2 x 2 inch in 3.8 m lengths, for formwork, joinery and furniture backing. Send your quantity to Buildora, Ajman, for a UAE quote.'),
    "uken-steel-gurumala-12-wooden-handle": ('Uken Steel Gurumala 12" with Wooden Handle UAE | Buildora', 'Uken steel gurumala, 12 inch, with wooden handle, a hand tool for site and fit-out work. Priced per piece. Get a quote from Buildora, Ajman, UAE.'),
}
