"""Choices a customer can make on a product page before asking for a quote on WhatsApp.
slug: [(label, [choices], the choice selected at first)]. Only choices printed in the maker's document. Shown by generate-product-pages.py."""
import re

from maker_types import MAKER_TYPES

OPTIONS = {
    "aluminium-patti-6-mtr": [("Length", ["3 m", "6 m"], "6 m")],
    "allen-marking-tape-dewa-red-150mm": [],
    "thermocol-sheets": [("Sheet size", ["1200 x 600 mm", "2400 x 1200 mm"], "2400 x 1200 mm")],
    "abb-s200mt-uc-dc-ac-miniature-circuit-breaker": [
        ("Poles", ["1P", "2P", "3P", "4P"], "2P"), ("Curve", ["B", "C", "K", "Z"], "C"),
        ("Rated current", [f"{a} A" for a in "0.2 0.3 0.5 0.75 1 1.6 2 3 4 5 6 8 10 13 15 16 20 25 30 32 35 40 50 60 63".split()], "16 A")],
    "abb-sace-tmax-xt-50c-rated-mccb": [
        ("Breaker", ["XT1C, 25 kA", "XT1N, 36 kA", "XT2N, 36 kA", "XT2S, 50 kA", "XT3C, 25 kA", "XT3N, 36 kA", "XT3S, 50 kA"], "XT1N, 36 kA"),
        ("Poles", ["3P", "4P"], "3P"),
        ("Rated current", [f"{a} A" for a in (16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 150, 160, 200, 250)], "100 A")],
    "abb-tmax-xt1d-xt3d-xt4d-switch-disconnector": [
        ("Type", ["XT1D, 160 A", "XT3D, 250 A", "XT4D, 250 A"], "XT1D, 160 A"), ("Poles", ["3P", "4P"], "3P")],
    "abb-ncg-m-multi-hole-nylon-cable-gland": [
        ("Thread", ["1/2 NPT, cables 4 to 6 mm", "3/4 NPT, cables 4.6 to 6.6 mm"], "1/2 NPT, cables 4 to 6 mm"),
        ("Number of cables", ["2", "3", "4"], "2"), ("Colour", ["Black", "Grey", "Light grey"], "Black")],
    "abb-kse340tpn-kse363tpn-enclosed-switch-disconnectors": [("Type", ["KSE340TPN, 40 A", "KSE363TPN, 63 A"], "KSE340TPN, 40 A")],
    "abb-protecta-mcb-distribution-board-250a": [
        ("Version", ["Standard", "With isolator kit"], "Standard"), ("Ways", ["4", "6", "8", "12", "16", "20", "24"], "12")],
    "gulf-o-flex-nbr-insulation": [("Finish", ["Plain", "Aluglass", "Aluclad"], "Plain")],
    "mueller-streamline-copper-tube": [("Type", ["K", "L", "M", "DWV, drainage only", "ACR, refrigerant"], "ACR, refrigerant")],
    "knauf-fire-resistant-gypsum-board-fr-15mm": [("Board and thickness", ["Regular GW-R, 12.7 mm", "Regular GW-R, 15.9 mm", "Moisture resistant MR, 12.5 mm", "Moisture resistant MR, 15 mm", "Fire resistant FR, 12.5 mm", "Fire resistant FR, 15 mm", "Fire and moisture FM, 12.5 mm", "Fire and moisture FM, 15 mm"], "Fire resistant FR, 15 mm"), ("Length", ["2400 mm", "3000 mm"], "2400 mm")],
    "gyproc-gypfine-skim-plaster": [("Plaster", ["Board Skim", "Multi Skim"], "Multi Skim")],
    "promat-supalux-fire-protection-board": [("Thickness", ["9 mm", "12 mm", "15 mm", "20 mm", "25 mm"], "12 mm")],
    "besgrade-marine-plywood-wbp": [("Thickness", ["9 mm", "12 mm", "15 mm", "18 mm", "25 mm"], "18 mm")],
    "esab-ok-48-60-welding-electrode-e7018": [("Size", ["2.5 x 350 mm", "3.2 x 350 mm", "3.2 x 450 mm", "4.0 x 350 mm", "4.0 x 450 mm", "5.0 x 450 mm"], "3.2 x 350 mm")],
    "asian-paints-apcolite-premium-emulsion": [('Finish', ['Matt', 'Smooth'], 'Matt')],
    "berger-supreme-acrylic-emulsion": [('Finish', ['Matt', 'Smooth'], 'Matt')],
    "berger-weathercoat-ultra-elastomeric-coating": [('Finish', ['Matt', 'Silk'], 'Matt')],
    "berger-royale-matt-emulsion-base-w-18ltr-rai9010": [('Pack', ['1 litre', '3.6 litre', '16.5 litre', '18 litre'], '18 litre')],
    "national-pva-primer-18ltr": [('Primer', ['White', 'Clear sealer'], 'White')],
    "terraco-handycoat-interior-stucco-putty": [('Pack', ['1 kg cup', '5 kg pail', '18 litre pail'], '18 litre pail')],
    "jotun-jota-qd-topcoat": [('Pack', ['5 litre', '20 litre'], '20 litre')],
    "foster-sealfas-30-36-insulation-coating": [('Type', ['30-36AF, fungus resistant', '30-36 HF, halogen-free'], '30-36AF, fungus resistant')],
    "sika-sikaflex-11-fc-plus": [('Pack', ['300 ml cartridge', '600 ml foil pack'], '300 ml cartridge')],
    "mapei-keraflex-maxi-s1": [('Colour', ['Grey', 'White'], 'Grey')],
    "henkel-polybit-bitustick-membrane": [('Roll', ['1.5 mm, 1 x 10 m', '1.5 mm, 1 x 20 m', '2.0 mm, 1 x 10 m', '2.0 mm, 1 x 15 m'], '1.5 mm, 1 x 20 m')],
    "henkel-polybit-polyflex-s-waterproofing": [('Colour', ['Grey', 'Off white'], 'Grey')],
    "henkel-polybit-polyprime-wb-primer": [('Pack', ['20 litre pail', '200 litre drum'], '20 litre pail')],
    "henkel-polybit-polythane-p-coating": [('Colour', ['Grey', 'White', 'Black'], 'Grey')],
    "henkel-polybit-polyboard-joint-filler": [('Thickness', ['12 mm', '19 mm', '25 mm'], '12 mm')],
    "henkel-polybit-polycoat-bitumen-coating": [('Pack', ['15 litre pail', '200 litre drum'], '15 litre pail')],
    "hilti-cp-606-firestop-sealant": [('Colour', ['Red', 'White', 'Grey'], 'Red')],
    "hilti-hit-re-500-v4-injection-mortar": [('Foil pack', ['330 ml', '500 ml', '1400 ml'], '500 ml')],
    "asmaco-weldfix-pvc-cpvc-solvent-cement": [('Cement and pack', ['uPVC P 917, clear, 118 ml can', 'uPVC P 917, clear, 476 ml can', 'uPVC P 917, clear, 946 ml can', 'uPVC P 917, grey, 118 ml can', 'uPVC P 917, grey, 476 ml can', 'uPVC P 917, grey, 946 ml can', 'uPVC P 917, orange, 118 ml can', 'uPVC P 917, orange, 476 ml can', 'uPVC P 917, orange, 946 ml can', 'uPVC P 917, 50 g tube', 'uPVC P 917, 125 g tube', 'CPVC C 914, orange, 118 ml can', 'CPVC C 914, orange, 476 ml can', 'CPVC C 914, orange, 946 ml can'], 'uPVC P 917, clear, 476 ml can')],
    "asmaco-masking-tape-general-purpose-yellow": [('Grade', ['General purpose', 'Yellow, higher temperature'], 'General purpose'), ('Width', ['48 mm', '72 mm', '96 mm'], '48 mm'), ('Length', ['20 yards', '25 yards', '30 yards'], '25 yards')],
    "dolphin-500-neutraseal-silicone-sealant": [('Pack', ['280 ml cartridge', '600 ml sausage', '200 litre drum'], '280 ml cartridge'), ('Colour', ['Clear', 'White', 'Black', 'Grey'], 'Clear')],
    "dolphin-power-bond-mdf-kit": [('Kit', ['400 ml + 100 g', '200 ml + 50 g', '155 ml + 30 g'], '400 ml + 100 g')],
    "hira-flexicell-xlpe-insulation": [('Form', ['Tube', 'Sheet 1.2 x 2.4 m', 'Roll 20 m'], 'Tube')],
    "unitech-threaded-rod": [('Size and length', ['M6, 2 m', 'M6, 3 m', 'M8, 2 m', 'M8, 3 m', 'M10, 2 m', 'M10, 3 m', 'M12, 2 m', 'M12, 3 m', 'M16, 2 m', 'M16, 3 m', 'M18, 2 m', 'M20, 2 m'], 'M10, 3 m'), ('Finish', ['Zinc-plated', 'Stainless steel'], 'Zinc-plated')],
    "uniduct-heavy-gauge-pvc-conduit": [('Size', ['16 mm', '20 mm', '25 mm', '32 mm', '38 mm', '40 mm', '50 mm'], '20 mm'), ('Colour', ['Black', 'White'], 'White')],
    "mpi-atlas-upvc-duct-pipe": [('Standard, size and class', ['DIN 8062, 25 mm, PN 10', 'DIN 8062, 32 mm, PN 10', 'DIN 8062, 40 mm, PN 10', 'DIN 8062, 40 mm, PN 6', 'DIN 8062, 50 mm, PN 10', 'DIN 8062, 50 mm, PN 6', 'DIN 8062, 63 mm, PN 10', 'DIN 8062, 63 mm, PN 6', 'DIN 8062, 75 mm, PN 10', 'DIN 8062, 75 mm, PN 6', 'DIN 8062, 75 mm, PN 4', 'DIN 8062, 90 mm, PN 10', 'DIN 8062, 90 mm, PN 6', 'DIN 8062, 90 mm, PN 4', 'DIN 8062, 110 mm, PN 10', 'DIN 8062, 110 mm, PN 6', 'DIN 8062, 110 mm, PN 4', 'DIN 8062, 160 mm, PN 10', 'DIN 8062, 160 mm, PN 6', 'DIN 8062, 160 mm, PN 4', 'DIN 8062, 200 mm, PN 10', 'DIN 8062, 200 mm, PN 6', 'DIN 8062, 200 mm, PN 4', 'DIN 8062, 250 mm, PN 10', 'DIN 8062, 250 mm, PN 6', 'DIN 8062, 250 mm, PN 4', 'DIN 8062, 315 mm, PN 10', 'DIN 8062, 315 mm, PN 6', 'DIN 8062, 315 mm, PN 4', 'BS 3506, 1¼ inch, PN 12 (Class D)', 'BS 3506, 1½ inch, PN 12 (Class D)', 'BS 3506, 2 inch, PN 12 (Class D)', 'BS 3506, 2 inch, PN 9 (Class C)', 'BS 3506, 2½ inch, PN 12 (Class D)', 'BS 3506, 2½ inch, PN 9 (Class C)', 'BS 3506, 3 inch, PN 12 (Class D)', 'BS 3506, 3 inch, PN 9 (Class C)', 'BS 3506, 3 inch, PN 6 (Class B)', 'BS 3506, 4 inch, PN 12 (Class D)', 'BS 3506, 4 inch, PN 9 (Class C)', 'BS 3506, 4 inch, PN 6 (Class B)', 'BS 3506, 6 inch, PN 12 (Class D)', 'BS 3506, 6 inch, PN 9 (Class C)', 'BS 3506, 6 inch, PN 6 (Class B)', 'BS 3506, 8 inch, PN 12 (Class D)', 'BS 3506, 8 inch, PN 9 (Class C)', 'BS 3506, 8 inch, PN 6 (Class B)', 'BS 3506, 10 inch, PN 12 (Class D)', 'BS 3506, 10 inch, PN 9 (Class C)', 'BS 3506, 10 inch, PN 6 (Class B)', 'BS 3506, 12 inch, PN 12 (Class D)', 'BS 3506, 12 inch, PN 9 (Class C)', 'BS 3506, 12 inch, PN 6 (Class B)'], 'DIN 8062, 110 mm, PN 6')],
    "marshall-tufflex-heavy-gauge-pvcu-conduit": [('Size', ['20 mm', '25 mm', '32 mm', '38 mm', '50 mm'], '20 mm')],
    "shield-gi-conduit-bs-4568-heavy-gauge-class-4": [('Size', ['16 mm', '20 mm', '25 mm', '32 mm', '40 mm', '50 mm'], '20 mm')],
    "hilti-hst3-expansion-anchor": [('Version and size', ['HST3, M8', 'HST3, M10', 'HST3, M12', 'HST3, M16', 'HST3, M20', 'HST3, M24', 'HST3-R, M8', 'HST3-R, M10', 'HST3-R, M12', 'HST3-R, M16', 'HST3-R, M20', 'HST3-R, M24', 'HST3 BW, M8', 'HST3 BW, M10', 'HST3 BW, M12', 'HST3 BW, M16', 'HST3 BW, M20', 'HST3 BW, M24', 'HST3-R BW, M8', 'HST3-R BW, M10', 'HST3-R BW, M12', 'HST3-R BW, M16', 'HST3-R BW, M20', 'HST3-R BW, M24', 'HST3 DN, M8', 'HST3 DN, M10', 'HST3 DN, M12', 'HST3 DN, M16', 'HST3-R DN, M8', 'HST3-R DN, M10', 'HST3-R DN, M12', 'HST3-R DN, M16'], 'HST3, M12')],
    "mpi-atlas-cpvc-hot-cold-water-pipes-fittings": [('Pipe size', ['20 mm', '25 mm', '32 mm', '40 mm', '50 mm', '63 mm', '75 mm', '90 mm', '110 mm', '160 mm'], '25 mm'), ('Pipe class', ['PN 16', 'PN 20', 'PN 25'], 'PN 20')],
    "mpi-atlas-upvc-ball-check-butterfly-valves": [('Valve and size', ['Double union ball valve, 3/8 inch', 'Double union ball valve, 1/2 inch', 'Double union ball valve, 3/4 inch', 'Double union ball valve, 1 inch', 'Double union ball valve, 1 1/4 inch', 'Double union ball valve, 1 1/2 inch', 'Double union ball valve, 2 inch', 'Double union ball valve, 2 1/2 inch', 'Double union ball valve, 3 inch', 'Double union ball valve, 4 inch', 'Single union ball valve, 1/2 inch', 'Single union ball valve, 3/4 inch', 'Single union ball valve, 1 inch', 'Single union ball valve, 1 1/4 inch', 'Single union ball valve, 1 1/2 inch', 'Single union ball valve, 2 inch', 'Single union ball valve, 2 1/2 inch', 'Single union ball valve, 3 inch', 'Single union ball valve, 4 inch', 'Spring check valve, 3/8 inch', 'Spring check valve, 1/2 inch', 'Spring check valve, 3/4 inch', 'Spring check valve, 1 inch', 'Spring check valve, 1 1/4 inch', 'Spring check valve, 1 1/2 inch', 'Spring check valve, 2 inch', 'Spring check valve, 2 1/2 inch', 'Spring check valve, 3 inch', 'Spring check valve, 4 inch', 'Ball check valve, 3/8 inch', 'Ball check valve, 1/2 inch', 'Ball check valve, 3/4 inch', 'Ball check valve, 1 inch', 'Ball check valve, 1 1/4 inch', 'Ball check valve, 1 1/2 inch', 'Ball check valve, 2 inch', 'Foot check valve, 3/8 inch', 'Foot check valve, 1/2 inch', 'Foot check valve, 3/4 inch', 'Foot check valve, 1 inch', 'Foot check valve, 1 1/4 inch', 'Foot check valve, 1 1/2 inch', 'Foot check valve, 2 inch', 'Foot check valve, 2 1/2 inch', 'Foot check valve, 3 inch', 'Foot check valve, 4 inch', 'Wafer check valve, 63 mm', 'Wafer check valve, 75 mm', 'Wafer check valve, 90 mm', 'Wafer check valve, 110 mm', 'Wafer check valve, 125 mm', 'Wafer check valve, 140 mm', 'Wafer check valve, 160 mm', 'Wafer check valve, 200 mm', 'Wafer check valve, 225 mm', 'Wafer check valve, 250 mm', 'Wafer check valve, 315 mm', 'Wafer check valve, 400 mm', 'Butterfly valve, 63 mm', 'Butterfly valve, 75 mm', 'Butterfly valve, 90 mm', 'Butterfly valve, 110 mm', 'Butterfly valve, 125 mm', 'Butterfly valve, 140 mm', 'Butterfly valve, 160 mm', 'Butterfly valve, 200 mm', 'Butterfly valve, 225 mm', 'Butterfly valve, 250 mm', 'Butterfly valve, 280 mm', 'Butterfly valve, 315 mm'], 'Double union ball valve, 1 inch')],
    "cosmoplast-upvc-soil-waste-pipes-fittings": [('Pipe', ['BS EN 1329-1, 32 mm', 'BS EN 1329-1, 36 mm', 'BS EN 1329-1, 40 mm', 'BS EN 1329-1, 43 mm', 'BS EN 1329-1, 50 mm', 'BS EN 1329-1, 56 mm', 'BS EN 1329-1, 75 mm', 'BS EN 1329-1, 82 mm', 'BS EN 1329-1, 110 mm', 'BS EN 1329-1, 160 mm', 'BS EN 1329-1, 200 mm', 'BS EN 1329-1, 250 mm', 'BS EN 1329-1, 315 mm', 'BS 5255 waste pipe, 36 mm', 'BS 5255 waste pipe, 43 mm', 'BS 5255 waste pipe, 56 mm', 'DIN 19531-10 thin pipe, 50 mm', 'DIN 19531-10 thin pipe, 75 mm'], 'BS EN 1329-1, 110 mm')],
    "cosmoplast-upvc-underground-drainage-pipes-fittings": [('Pipe', ['SN 4, 110 mm', 'SN 4, 125 mm', 'SN 4, 160 mm', 'SN 4, 200 mm', 'SN 4, 250 mm', 'SN 4, 315 mm', 'SN 4, 355 mm', 'SN 4, 400 mm', 'SN 4, 450 mm', 'SN 4, 500 mm', 'SN 4, 630 mm', 'SN 4, 710 mm', 'SN 4, 800 mm', 'SN 4, 900 mm', 'SN 4, 1000 mm', 'SN 8, 110 mm', 'SN 8, 125 mm', 'SN 8, 160 mm', 'SN 8, 200 mm', 'SN 8, 250 mm', 'SN 8, 315 mm', 'SN 8, 355 mm', 'SN 8, 400 mm', 'SN 8, 450 mm', 'SN 8, 500 mm', 'SN 8, 630 mm', 'SN 2, 160 mm', 'SN 2, 200 mm', 'SN 2, 250 mm', 'SN 2, 315 mm', 'SN 2, 355 mm', 'SN 2, 400 mm', 'SN 2, 450 mm', 'SN 2, 500 mm', 'SN 2, 630 mm', 'SN 2, 710 mm', 'SN 2, 800 mm', 'SN 2, 900 mm', 'SN 2, 1000 mm'], 'SN 4, 110 mm')],
    "solico-grp-panel-water-tanks": [('Insulation', ['Not insulated', '25 mm', '50 mm'], '25 mm')],
    "jaquar-kubix-prime-high-neck-sensor-faucet-snr-chr-35017pmpk": [('Finish', ['Chrome (CHR)', 'Antique bronze (ABR)', 'Antique copper (ACR)', 'Black chrome (BCH)', 'Black matt (BLM)', 'Graphite (GRF)', 'Stainless steel (SSF)'], 'Chrome (CHR)'), ('Flow regulator', ['None, 11.90 LPM', 'G, 2.5 LPM', 'GA, 6.0 LPM', 'GB, 8.0 LPM', 'GD, 3.8 LPM', 'GE, 1.3 LPM'], 'GD, 3.8 LPM')],
    "oman-s-core-cable-2-5mm-red": [('Type and size', ['Stranded H07V-R, 1.5 mm²', 'Stranded H07V-R, 2.5 mm²', 'Stranded H07V-R, 4 mm²', 'Stranded H07V-R, 6 mm²', 'Stranded H07V-R, 10 mm²', 'Stranded H07V-R, 16 mm²', 'Stranded H07V-R, 25 mm²', 'Stranded H07V-R, 35 mm²', 'Stranded H07V-R, 50 mm²', 'Stranded H07V-R, 70 mm²', 'Stranded H07V-R, 95 mm²', 'Stranded H07V-R, 120 mm²', 'Stranded H07V-R, 150 mm²', 'Stranded H07V-R, 185 mm²', 'Stranded H07V-R, 240 mm²', 'Stranded H07V-R, 300 mm²', 'Stranded H07V-R, 400 mm²', 'Stranded H07V-R, 500 mm²', 'Stranded H07V-R, 630 mm²', 'Stranded H07V-R, 800 mm²', 'Stranded H07V-R, 1000 mm²', 'Solid H07V-U, 1.5 mm²', 'Solid H07V-U, 2.5 mm²', 'Solid H07V-U, 4 mm²', 'Solid H07V-U, 6 mm²', 'Solid H07V-U, 10 mm²', 'Flexible H07V-K, 1.5 mm²', 'Flexible H07V-K, 2.5 mm²', 'Flexible H07V-K, 4 mm²', 'Flexible H07V-K, 6 mm²', 'Flexible H07V-K, 10 mm²'], 'Stranded H07V-R, 2.5 mm²'), ('Colour', ['Red', 'Yellow', 'Blue', 'Black', 'Green and yellow'], 'Red')],
    "oman-cables-lszh-single-core-wire-h07z": [('Type and size', ['Stranded H07Z-R, 1.5 mm²', 'Stranded H07Z-R, 2.5 mm²', 'Stranded H07Z-R, 4 mm²', 'Stranded H07Z-R, 6 mm²', 'Stranded H07Z-R, 10 mm²', 'Stranded H07Z-R, 16 mm²', 'Stranded H07Z-R, 25 mm²', 'Stranded H07Z-R, 35 mm²', 'Stranded H07Z-R, 50 mm²', 'Stranded H07Z-R, 70 mm²', 'Stranded H07Z-R, 95 mm²', 'Stranded H07Z-R, 120 mm²', 'Stranded H07Z-R, 150 mm²', 'Stranded H07Z-R, 185 mm²', 'Stranded H07Z-R, 240 mm²', 'Stranded H07Z-R, 300 mm²', 'Stranded H07Z-R, 400 mm²', 'Stranded H07Z-R, 500 mm²', 'Stranded H07Z-R, 630 mm²', 'Solid H07Z-U, 1.5 mm²', 'Solid H07Z-U, 2.5 mm²', 'Solid H07Z-U, 4 mm²', 'Solid H07Z-U, 6 mm²', 'Solid H07Z-U, 10 mm²', 'Flexible H07Z-K, 1.5 mm²', 'Flexible H07Z-K, 2.5 mm²', 'Flexible H07Z-K, 4 mm²', 'Flexible H07Z-K, 6 mm²', 'Flexible H07Z-K, 10 mm²'], 'Stranded H07Z-R, 2.5 mm²'), ('Colour', ['Red', 'Yellow', 'Blue', 'Black', 'Green and yellow'], 'Red')],
    "nci-s-core-wire-2-5mm-red-100yrd": [('Type and size', ['Stranded H07V-R, 1.5 mm²', 'Stranded H07V-R, 2.5 mm²', 'Stranded H07V-R, 4 mm²', 'Stranded H07V-R, 6 mm²', 'Stranded H07V-R, 10 mm²', 'Stranded H07V-R, 16 mm²', 'Stranded H07V-R, 25 mm²', 'Stranded H07V-R, 35 mm²', 'Stranded H07V-R, 50 mm²', 'Stranded H07V-R, 70 mm²', 'Stranded H07V-R, 95 mm²', 'Stranded H07V-R, 120 mm²', 'Stranded H07V-R, 150 mm²', 'Stranded H07V-R, 185 mm²', 'Stranded H07V-R, 240 mm²', 'Stranded H07V-R, 300 mm²', 'Stranded H07V-R, 400 mm²', 'Stranded H07V-R, 500 mm²', 'Stranded H07V-R, 630 mm²', 'Solid H07V-U, 1.5 mm²', 'Solid H07V-U, 2.5 mm²', 'Solid H07V-U, 4 mm²', 'Solid H07V-U, 6 mm²', 'Solid H07V-U, 10 mm²', 'Flexible H07V-K, 1.5 mm²', 'Flexible H07V-K, 2.5 mm²', 'Flexible H07V-K, 4 mm²', 'Flexible H07V-K, 6 mm²', 'Flexible H07V-K, 10 mm²', 'Flexible H07V-K, 16 mm²', 'Flexible H07V-K, 25 mm²', 'Flexible H07V-K, 35 mm²', 'Flexible H07V-K, 50 mm²', 'Flexible H07V-K, 70 mm²', 'Flexible H07V-K, 95 mm²', 'Flexible H07V-K, 120 mm²', 'Flexible H07V-K, 150 mm²', 'Flexible H07V-K, 185 mm²', 'Flexible H07V-K, 240 mm²', 'Flexible H07V-K, 300 mm²'], 'Stranded H07V-R, 2.5 mm²'), ('Colour', ['Red', 'Yellow', 'Blue', 'Black', 'Green and yellow'], 'Red')],
    "nci-lszh-single-core-wire-h07z": [('Type and size', ['Stranded H07Z-R, 1.5 mm²', 'Stranded H07Z-R, 2.5 mm²', 'Stranded H07Z-R, 4 mm²', 'Stranded H07Z-R, 6 mm²', 'Stranded H07Z-R, 10 mm²', 'Stranded H07Z-R, 16 mm²', 'Stranded H07Z-R, 25 mm²', 'Stranded H07Z-R, 35 mm²', 'Stranded H07Z-R, 50 mm²', 'Stranded H07Z-R, 70 mm²', 'Stranded H07Z-R, 95 mm²', 'Stranded H07Z-R, 120 mm²', 'Stranded H07Z-R, 150 mm²', 'Stranded H07Z-R, 185 mm²', 'Stranded H07Z-R, 240 mm²', 'Stranded H07Z-R, 300 mm²', 'Stranded H07Z-R, 400 mm²', 'Stranded H07Z-R, 500 mm²', 'Stranded H07Z-R, 630 mm²', 'Solid H07Z-U, 1.5 mm²', 'Solid H07Z-U, 2.5 mm²', 'Solid H07Z-U, 4 mm²', 'Solid H07Z-U, 6 mm²', 'Solid H07Z-U, 10 mm²', 'Flexible H07Z-K, 1.5 mm²', 'Flexible H07Z-K, 2.5 mm²', 'Flexible H07Z-K, 4 mm²', 'Flexible H07Z-K, 6 mm²', 'Flexible H07Z-K, 10 mm²', 'Flexible H07Z-K, 16 mm²', 'Flexible H07Z-K, 25 mm²', 'Flexible H07Z-K, 35 mm²', 'Flexible H07Z-K, 50 mm²', 'Flexible H07Z-K, 70 mm²', 'Flexible H07Z-K, 95 mm²', 'Flexible H07Z-K, 120 mm²', 'Flexible H07Z-K, 150 mm²', 'Flexible H07Z-K, 185 mm²', 'Flexible H07Z-K, 240 mm²', 'Flexible H07Z-K, 300 mm²'], 'Stranded H07Z-R, 2.5 mm²'), ('Colour', ['Red', 'Yellow', 'Blue', 'Black', 'Green and yellow'], 'Red')],
    "oman-cables-lszh-sheathed-cable-bs-7211": [('Insulation and size', ['XLPE insulated, stranded, 1.5 mm²', 'XLPE insulated, stranded, 2.5 mm²', 'XLPE insulated, stranded, 4 mm²', 'XLPE insulated, stranded, 6 mm²', 'XLPE insulated, stranded, 10 mm²', 'XLPE insulated, stranded, 16 mm²', 'XLPE insulated, stranded, 25 mm²', 'XLPE insulated, stranded, 35 mm²', 'LSZH insulated, stranded, 1.5 mm²', 'LSZH insulated, stranded, 2.5 mm²', 'LSZH insulated, stranded, 4 mm²', 'LSZH insulated, stranded, 6 mm²', 'LSZH insulated, stranded, 10 mm²', 'LSZH insulated, stranded, 16 mm²', 'LSZH insulated, stranded, 25 mm²', 'LSZH insulated, stranded, 35 mm²'], 'XLPE insulated, stranded, 2.5 mm²')],
    "oman-cables-prysun-solar-cable-h1z2z2-k": [('Size', ['4 mm²', '6 mm²', '10 mm²'], '6 mm²'), ('Sheath colour', ['Black', 'Red, on request'], 'Black')],
    "oman-armoured-cable-50mmx4c": [('Cores and size', ['1 core, AWA, 10 mm²', '1 core, AWA, 16 mm²', '1 core, AWA, 25 mm²', '1 core, AWA, 35 mm²', '1 core, AWA, 50 mm²', '1 core, AWA, 70 mm²', '1 core, AWA, 95 mm²', '1 core, AWA, 120 mm²', '1 core, AWA, 150 mm²', '1 core, AWA, 185 mm²', '1 core, AWA, 240 mm²', '1 core, AWA, 300 mm²', '1 core, AWA, 400 mm²', '1 core, AWA, 500 mm²', '1 core, AWA, 630 mm²', '1 core, AWA, 800 mm²', '1 core, AWA, 1000 mm²', '2 core, 1.5 mm²', '2 core, 2.5 mm²', '2 core, 4 mm²', '2 core, 6 mm²', '2 core, 10 mm²', '2 core, 16 mm²', '2 core, 25 mm²', '2 core, 35 mm²', '2 core, 50 mm²', '2 core, 70 mm²', '2 core, 95 mm²', '2 core, 120 mm²', '2 core, 150 mm²', '2 core, 185 mm²', '2 core, 240 mm²', '2 core, 300 mm²', '2 core, 400 mm²', '3 core, 1.5 mm²', '3 core, 2.5 mm²', '3 core, 4 mm²', '3 core, 6 mm²', '3 core, 10 mm²', '3 core, 16 mm²', '3 core, 25 mm²', '3 core, 35 mm²', '3 core, 50 mm²', '3 core, 70 mm²', '3 core, 95 mm²', '3 core, 120 mm²', '3 core, 150 mm²', '3 core, 185 mm²', '3 core, 240 mm²', '3 core, 300 mm²', '3 core, 400 mm²', '4 core, 1.5 mm²', '4 core, 2.5 mm²', '4 core, 4 mm²', '4 core, 6 mm²', '4 core, 10 mm²', '4 core, 16 mm²', '4 core, 25 mm²', '4 core, 35 mm²', '4 core, 50 mm²', '4 core, 70 mm²', '4 core, 95 mm²', '4 core, 120 mm²', '4 core, 150 mm²', '4 core, 185 mm²', '4 core, 240 mm²', '4 core, 300 mm²', '4 core, 400 mm²', '5 core, 1.5 mm²', '5 core, 2.5 mm²', '5 core, 4 mm²', '5 core, 6 mm²', '5 core, 10 mm²', '5 core, 16 mm²', '5 core, 25 mm²', '5 core, 35 mm²', '5 core, 50 mm²', '5 core, 70 mm²'], '4 core, 50 mm²')],
    "nci-armoured-cable-bs-5467-bs-6724": [('Standard, cores and size', ['BS 5467, PVC sheath, 1 core, 50 mm²', 'BS 5467, PVC sheath, 1 core, 70 mm²', 'BS 5467, PVC sheath, 1 core, 95 mm²', 'BS 5467, PVC sheath, 1 core, 120 mm²', 'BS 5467, PVC sheath, 1 core, 150 mm²', 'BS 5467, PVC sheath, 1 core, 185 mm²', 'BS 5467, PVC sheath, 1 core, 240 mm²', 'BS 5467, PVC sheath, 1 core, 300 mm²', 'BS 5467, PVC sheath, 1 core, 400 mm²', 'BS 5467, PVC sheath, 1 core, 500 mm²', 'BS 5467, PVC sheath, 1 core, 630 mm²', 'BS 5467, PVC sheath, 1 core, 800 mm²', 'BS 5467, PVC sheath, 1 core, 1000 mm²', 'BS 5467, PVC sheath, 2 core, 1.5 mm²', 'BS 5467, PVC sheath, 2 core, 2.5 mm²', 'BS 5467, PVC sheath, 2 core, 4 mm²', 'BS 5467, PVC sheath, 2 core, 6 mm²', 'BS 5467, PVC sheath, 2 core, 10 mm²', 'BS 5467, PVC sheath, 2 core, 16 mm²', 'BS 5467, PVC sheath, 2 core, 25 mm²', 'BS 5467, PVC sheath, 2 core, 35 mm²', 'BS 5467, PVC sheath, 3 core, 1.5 mm²', 'BS 5467, PVC sheath, 3 core, 2.5 mm²', 'BS 5467, PVC sheath, 3 core, 4 mm²', 'BS 5467, PVC sheath, 3 core, 6 mm²', 'BS 5467, PVC sheath, 3 core, 10 mm²', 'BS 5467, PVC sheath, 3 core, 16 mm²', 'BS 5467, PVC sheath, 3 core, 25 mm²', 'BS 5467, PVC sheath, 3 core, 35 mm²', 'BS 5467, PVC sheath, 3 core, 50 mm²', 'BS 5467, PVC sheath, 3 core, 70 mm²', 'BS 5467, PVC sheath, 3 core, 95 mm²', 'BS 5467, PVC sheath, 3 core, 120 mm²', 'BS 5467, PVC sheath, 3 core, 150 mm²', 'BS 5467, PVC sheath, 3 core, 185 mm²', 'BS 5467, PVC sheath, 3 core, 240 mm²', 'BS 5467, PVC sheath, 3 core, 300 mm²', 'BS 5467, PVC sheath, 3 core, 400 mm²', 'BS 5467, PVC sheath, 4 core, 1.5 mm²', 'BS 5467, PVC sheath, 4 core, 2.5 mm²', 'BS 5467, PVC sheath, 4 core, 4 mm²', 'BS 5467, PVC sheath, 4 core, 6 mm²', 'BS 5467, PVC sheath, 4 core, 10 mm²', 'BS 5467, PVC sheath, 4 core, 16 mm²', 'BS 5467, PVC sheath, 4 core, 25 mm²', 'BS 5467, PVC sheath, 4 core, 35 mm²', 'BS 5467, PVC sheath, 4 core, 50 mm²', 'BS 5467, PVC sheath, 4 core, 70 mm²', 'BS 5467, PVC sheath, 4 core, 95 mm²', 'BS 5467, PVC sheath, 4 core, 120 mm²', 'BS 5467, PVC sheath, 4 core, 150 mm²', 'BS 5467, PVC sheath, 4 core, 185 mm²', 'BS 5467, PVC sheath, 4 core, 240 mm²', 'BS 5467, PVC sheath, 4 core, 300 mm²', 'BS 5467, PVC sheath, 4 core, 400 mm²', 'BS 5467, PVC sheath, 5 core, 1.5 mm²', 'BS 5467, PVC sheath, 5 core, 2.5 mm²', 'BS 5467, PVC sheath, 5 core, 4 mm²', 'BS 5467, PVC sheath, 5 core, 6 mm²', 'BS 5467, PVC sheath, 5 core, 10 mm²', 'BS 5467, PVC sheath, 5 core, 16 mm²', 'BS 5467, PVC sheath, 5 core, 25 mm²', 'BS 5467, PVC sheath, 5 core, 35 mm²', 'BS 5467, PVC sheath, 5 core, 50 mm²', 'BS 5467, PVC sheath, 5 core, 70 mm²', 'BS 6724, LSF sheath, 1 core, 50 mm²', 'BS 6724, LSF sheath, 1 core, 70 mm²', 'BS 6724, LSF sheath, 1 core, 95 mm²', 'BS 6724, LSF sheath, 1 core, 120 mm²', 'BS 6724, LSF sheath, 1 core, 150 mm²', 'BS 6724, LSF sheath, 1 core, 185 mm²', 'BS 6724, LSF sheath, 1 core, 240 mm²', 'BS 6724, LSF sheath, 1 core, 300 mm²', 'BS 6724, LSF sheath, 1 core, 400 mm²', 'BS 6724, LSF sheath, 1 core, 500 mm²', 'BS 6724, LSF sheath, 1 core, 630 mm²', 'BS 6724, LSF sheath, 1 core, 800 mm²', 'BS 6724, LSF sheath, 1 core, 1000 mm²', 'BS 6724, LSF sheath, 2 core, 1.5 mm²', 'BS 6724, LSF sheath, 2 core, 2.5 mm²', 'BS 6724, LSF sheath, 2 core, 4 mm²', 'BS 6724, LSF sheath, 2 core, 6 mm²', 'BS 6724, LSF sheath, 2 core, 10 mm²', 'BS 6724, LSF sheath, 2 core, 16 mm²', 'BS 6724, LSF sheath, 2 core, 25 mm²', 'BS 6724, LSF sheath, 2 core, 35 mm²', 'BS 6724, LSF sheath, 3 core, 1.5 mm²', 'BS 6724, LSF sheath, 3 core, 2.5 mm²', 'BS 6724, LSF sheath, 3 core, 4 mm²', 'BS 6724, LSF sheath, 3 core, 6 mm²', 'BS 6724, LSF sheath, 3 core, 10 mm²', 'BS 6724, LSF sheath, 3 core, 16 mm²', 'BS 6724, LSF sheath, 3 core, 25 mm²', 'BS 6724, LSF sheath, 3 core, 35 mm²', 'BS 6724, LSF sheath, 3 core, 50 mm²', 'BS 6724, LSF sheath, 3 core, 70 mm²', 'BS 6724, LSF sheath, 3 core, 95 mm²', 'BS 6724, LSF sheath, 3 core, 120 mm²', 'BS 6724, LSF sheath, 3 core, 150 mm²', 'BS 6724, LSF sheath, 3 core, 185 mm²', 'BS 6724, LSF sheath, 3 core, 240 mm²', 'BS 6724, LSF sheath, 3 core, 300 mm²', 'BS 6724, LSF sheath, 3 core, 400 mm²', 'BS 6724, LSF sheath, 4 core, 1.5 mm²', 'BS 6724, LSF sheath, 4 core, 2.5 mm²', 'BS 6724, LSF sheath, 4 core, 4 mm²', 'BS 6724, LSF sheath, 4 core, 6 mm²', 'BS 6724, LSF sheath, 4 core, 10 mm²', 'BS 6724, LSF sheath, 4 core, 16 mm²', 'BS 6724, LSF sheath, 4 core, 25 mm²', 'BS 6724, LSF sheath, 4 core, 35 mm²', 'BS 6724, LSF sheath, 4 core, 50 mm²', 'BS 6724, LSF sheath, 4 core, 70 mm²', 'BS 6724, LSF sheath, 4 core, 95 mm²', 'BS 6724, LSF sheath, 4 core, 120 mm²', 'BS 6724, LSF sheath, 4 core, 150 mm²', 'BS 6724, LSF sheath, 4 core, 185 mm²', 'BS 6724, LSF sheath, 4 core, 240 mm²', 'BS 6724, LSF sheath, 4 core, 300 mm²', 'BS 6724, LSF sheath, 4 core, 400 mm²', 'BS 6724, LSF sheath, 5 core, 1.5 mm²', 'BS 6724, LSF sheath, 5 core, 2.5 mm²', 'BS 6724, LSF sheath, 5 core, 4 mm²', 'BS 6724, LSF sheath, 5 core, 6 mm²', 'BS 6724, LSF sheath, 5 core, 10 mm²', 'BS 6724, LSF sheath, 5 core, 16 mm²', 'BS 6724, LSF sheath, 5 core, 25 mm²', 'BS 6724, LSF sheath, 5 core, 35 mm²', 'BS 6724, LSF sheath, 5 core, 50 mm²', 'BS 6724, LSF sheath, 5 core, 70 mm²'], 'BS 5467, PVC sheath, 4 core, 16 mm²')],
    "alfanar-fire-resistant-cable-bs-7846-f2": [('Cores and colours', ['2 core, red and black', '3 core, red, yellow, blue', '4 core, red, yellow, blue, black'], '4 core, red, yellow, blue, black'), ('Size', ['2.5 mm²', '4 mm²', '6 mm²', '10 mm²', '16 mm²', '25 mm²', '35 mm²', '50 mm²', '70 mm²', '95 mm²', '120 mm²', '150 mm²', '185 mm²', '240 mm²', '300 mm²', '400 mm²'], '16 mm²')],
    "texture-paint": [("Type", ["Tex Fine", "Tex Medium", "Tex Ultra"], "Tex Medium"), ("Pack", ["4 litre", "18 litre"], "18 litre")],
    "fenomastic-paint": [("Type", ["Emulsion Matt", "Enamel Matt"], "Emulsion Matt"), ("Pack", ["1 litre", "4 litre", "18 litre"], "18 litre")],
    "3m-g3000-safety-helmet": [("Shell", ["G3000, ventilated", "G3001, not ventilated"], "G3000, ventilated")],
    "asmaco-firestop-silicone-sealant": [("Colour", ["White", "Black", "Grey"], "White")],
    "asmaco-intumescent-acrylic-sealant": [("Colour", ["Red", "Grey"], "Red")],
    "hotace-conduit-hd-20mm": [("Colour", ["White", "Black"], "White")],   # white first: the main picture is the white one
    "hotace-conduit-hd-25mm": [("Colour", ["White", "Black"], "White")],
    "barton-galvanised-steel-conduit-class-4": [("Outside diameter", ["20 mm", "25 mm"], "20 mm")],
    **{f"elsewedy-{c}-coaxial-cable": [("Jacket", ["PVC", "LSZH"], "PVC")] for c in ("rg-58", "rg-59", "rg-6", "rg-8", "rg-11", "rg-213", "c-80", "cf-160")},
    "abb-s200-s200m-miniature-circuit-breaker": [
        ("Breaking capacity", ["6 kA (S 200)", "10 kA (S 200 M)"], "6 kA (S 200)"),
        ("Poles", ["1P", "1P+N", "2P", "3P", "3P+N", "4P"], "1P"),
        ("Curve", ["B", "C", "D", "K", "Z"], "C"),
        ("Rated current", ["0.5 A", "1 A", "1.6 A", "2 A", "3 A", "4 A", "6 A", "8 A", "10 A", "13 A", "16 A", "20 A", "25 A", "32 A", "40 A", "50 A", "63 A"], "16 A"),
    ],
}

# ABB WavePro Series Busway leaflet (1SXH3432025_EN REV A 04-2022), pages 5 and 6. The leaflet prints no order codes, so no TYPES entry.
OPTIONS["abb-wavepro-ii-copper-busway-400a-6300a"] = [
    ("Rated current", [f"{a} A" for a in (400, 630, 800, 1000, 1250, 1600, 2000, 2500, 3200, 4000, 5000, 6300)], "1000 A"),
    ("Conductor arrangement", ["3L+50%PE, housing PE", "3L+N+50%PE, housing PE", "3L+N+50%PE, internal PE", "3L+2N+50%PE, internal PE"],
     "3L+N+50%PE, internal PE"),
    ("Feeder protection", ["IP41", "IP54", "IP65"], "IP54")]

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
    # ABB data sheet S 200 MT UC (2CDC002175D0201), ordering data: 292 types
    "abb-s200mt-uc-dc-ac-miniature-circuit-breaker": {
        (poles, curve, f"{a} A"): f"S20{poles[0]}MT-{curve}{a}UC"
        for poles in ("1P", "2P", "3P", "4P") for curve, amps in {
            "B": "6 10 13 16 20 25 32 40 50 63", "C": "0.5 1 1.6 2 3 4 6 8 10 13 16 20 25 32 40 50 63",
            "K": "0.2 0.3 0.5 0.75 1 1.6 2 3 4 5 6 8 10 13 15 16 20 25 30 32 35 40 50 60 63",
            "Z": "0.5 1 1.6 2 3 4 5 6 8 10 15 16 20 25 30 32 35 40 50 60 63"}.items() for a in amps.split()
    },
    # ABB catalogue Tmax XT 50 °C (1SDC210064D0201), pages 6 and 7: (breaker, first code 3P, first code 4P, currents), codes run on by one
    "abb-sace-tmax-xt-50c-rated-mccb": {
        (breaker, poles, f"{a} A"): f"{breaker[:4]}, 1SDA{first + i:06d}R1"
        for breaker, p3, p4, amps in (
            ("XT1C, 25 kA", 70083, 70092, "25 32 40 50 63 80 100 125 150"), ("XT1N, 36 kA", 70101, 70109, "32 40 50 63 80 100 125 150"),
            ("XT2N, 36 kA", 70117, 70127, "16 20 25 32 40 50 63 80 100 125"), ("XT2S, 50 kA", 70137, 70147, "16 20 25 32 40 50 63 80 100 125"),
            ("XT3C, 25 kA", 81814, None, "100 125 160 200 250"), ("XT3N, 36 kA", 70157, 70164, "63 80 100 125 160 200 250"),
            ("XT3S, 50 kA", 70171, 70178, "63 80 100 125 160 200 250"))
        for poles, first in (("3P", p3), ("4P", p4)) if first for i, a in enumerate(amps.split())
    },
    # Same catalogue, page 8: fixed, front terminals
    "abb-tmax-xt1d-xt3d-xt4d-switch-disconnector": {
        (t, poles): f"{t[:4]}, 1SDA{code + i:06d}R1"
        for t, code in (("XT1D, 160 A", 68208), ("XT3D, 250 A", 68210), ("XT4D, 250 A", 68212)) for i, poles in enumerate(("3P", "4P"))
    },
    # ABB data sheet NCG-M (TDS000029), product selection
    "abb-ncg-m-multi-hole-nylon-cable-gland": {
        (thread, n, colour): f"NCG-{size}{letter}-{n}x{dia}"
        for thread, size, dia, counts in (("1/2 NPT, cables 4 to 6 mm", "050", "6", "23"), ("3/4 NPT, cables 4.6 to 6.6 mm", "075", "6.6", "234"))
        for n in counts for colour, letter in (("Black", "B"), ("Grey", "G"), ("Light grey", "LG"))
    },
    # ABB catalogue Protecta (SKC802015C0205), page 7
    "abb-protecta-mcb-distribution-board-250a": {
        (version, ways): f"EPB25-3{int(ways):02d} {code}"
        for version, code in (("Standard", "C"), ("With isolator kit", "CM2")) for ways in ("4", "6", "8", "12", "16", "20", "24")
    },
}

def _amps(choice):                               # "13 A" goes between 10 A and 16 A; other choices keep the maker's order
    m = re.fullmatch(r"([\d.]+) A", choice)
    return float(m[1]) if m else 0


for _slug, (_labels, _types, _first) in MAKER_TYPES.items():
    _start = next(combo for combo, code in _types.items() if code == _first)
    TYPES[_slug] = _types
    OPTIONS[_slug] = [(label, sorted({c[i] for c in _types}, key=lambda x, i=i: (_amps(x), [c[i] for c in _types].index(x))), _start[i]) for i, label in enumerate(_labels)]

# slug: {(label, choice): image path}. The main picture changes to it when the customer picks that choice.
# Only the maker's real photo of that variant (PRODUCT-PAGE-STANDARD 3.2); a choice without one shows the main picture.
PHOTOS = {f"hotace-conduit-hd-{mm}mm": {("Colour", "Black"): f"assets/images/products/extra/hotace-conduit-hd-{mm}mm-3.webp"} for mm in (20, 25)}
# Philips photos of BVP158
PHOTOS["philips-smartbright-all-in-led-floodlight-bvp158"] = {('Version', 'Wide beam, 110°'): 'assets/images/products/extra/philips-smartbright-all-in-led-floodlight-bvp158-bvp158-t5.webp', ('Version', 'Asymmetric, 92° x 52°'): 'assets/images/products/extra/philips-smartbright-all-in-led-floodlight-bvp158-bvp158-t11.webp', ('Version', 'Wide beam with sensor'): 'assets/images/products/extra/philips-smartbright-all-in-led-floodlight-bvp158-bvp158-t18.webp'}
# Philips photos of BY120P-G5
PHOTOS["philips-coreline-highbay-gen5-by120p-by122x"] = {('Control', 'On/off'): 'assets/images/products/extra/philips-coreline-highbay-gen5-by120p-by122x-by-coreline-g5-t1.webp', ('Control', 'DALI'): 'assets/images/products/extra/philips-coreline-highbay-gen5-by120p-by122x-by-coreline-g5-t1.webp', ('Control', 'Wireless with sensor'): 'assets/images/products/extra/philips-coreline-highbay-gen5-by120p-by122x-by-coreline-g5-t3.webp'}
# Philips photos of RS782B
PHOTOS["philips-luxspace-accent-performance-elbow-spot-rs782b"] = {('Type', '39S, 2700 K, NB 16°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '39S, 3000 K, MB 24°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '39S, 3000 K, HMB 24°, DALI, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '39S, 3000 K, MB 24°, wireless, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '39S, 4000 K, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '39S, 3000 K CRI 90, WB 36°, on/off, black'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t1.webp', ('Type', '39S, 3000 K PW930, HWB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '27S, Rosé 2200 K, HWB 36°, front glass, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '27S, Fresh meat 3000 K, HWB 36°, front glass, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '39S, Champagne 2700 K, HWB 36°, front glass, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '49S, 2700 K, VWB 60°, on/off, silver'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t2.webp', ('Type', '49S, 3000 K, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '49S, 4000 K, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '49S, 3000 K CRI 90, OVL-H 20° x 68°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp', ('Type', '49S, 3000 K PW930, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-elbow-spot-rs782b-rs782b-t0.webp'}
# Philips photos of RS781B
PHOTOS["philips-luxspace-accent-performance-adjustable-spot-rs781b"] = {('Type', '39S, 2700 K, NB 16°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '39S, 3000 K, MB 24°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '39S, 3000 K, HMB 24°, DALI, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '39S, 3000 K, MB 24°, wireless, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '39S, 4000 K, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '39S, 3000 K CRI 90, WB 36°, on/off, black'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t1.webp', ('Type', '39S, 3000 K PW930, HWB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '27S, Rosé 2200 K, HWB 36°, front glass, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '27S, Fresh meat 3000 K, HWB 36°, front glass, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '39S, Champagne 2700 K, HWB 36°, front glass, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '49S, 2700 K, VWB 60°, on/off, silver'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t2.webp', ('Type', '49S, 3000 K, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '49S, 4000 K, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '49S, 3000 K CRI 90, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '49S, 3000 K PW930, WB 36°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '60S, 2700 K, HMB 24°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '60S, 3000 K, HMB 24°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp', ('Type', '60S, 4000 K, HMB 24°, on/off, white'): 'assets/images/products/extra/philips-luxspace-accent-performance-adjustable-spot-rs781b-rs781b-t0.webp'}
# Philips photos of DN610C
PHOTOS["philips-luxspace-compact-cylinder-downlight-dn610c-dn610p"] = {('Mounting and housing', 'Surface, white'): 'assets/images/products/extra/philips-luxspace-compact-cylinder-downlight-dn610c-dn610p-dn610c-t0.webp', ('Mounting and housing', 'Surface, black'): 'assets/images/products/extra/philips-luxspace-compact-cylinder-downlight-dn610c-dn610p-dn610c-t2.webp', ('Mounting and housing', 'Suspended, white'): 'assets/images/products/extra/philips-luxspace-compact-cylinder-downlight-dn610c-dn610p-dn610c-t5.webp', ('Mounting and housing', 'Suspended, black'): 'assets/images/products/extra/philips-luxspace-compact-cylinder-downlight-dn610c-dn610p-dn610c-t8.webp', ('Mounting and housing', 'Suspended, grey'): 'assets/images/products/extra/philips-luxspace-compact-cylinder-downlight-dn610c-dn610p-dn610c-t10.webp'}
# Philips photos of SM386
PHOTOS["philips-greenspace-linear-accent-rs386b-sm386c"] = {('Type', 'RS386B recessed, 575 lm, white'): 'assets/images/products/extra/philips-greenspace-linear-accent-rs386b-sm386c-sm386-t0.webp', ('Type', 'RS386B recessed, 575 lm, black'): 'assets/images/products/extra/philips-greenspace-linear-accent-rs386b-sm386c-sm386-t1.webp', ('Type', 'RS386B recessed, 1150 lm, white'): 'assets/images/products/extra/philips-greenspace-linear-accent-rs386b-sm386c-sm386-t2.webp', ('Type', 'RS386B recessed, 1150 lm, black'): 'assets/images/products/extra/philips-greenspace-linear-accent-rs386b-sm386c-sm386-t3.webp', ('Type', 'SM386C surface, 1150 lm, white'): 'assets/images/products/extra/philips-greenspace-linear-accent-rs386b-sm386c-sm386-t4.webp', ('Type', 'SM386C surface, 1150 lm, black'): 'assets/images/products/extra/philips-greenspace-linear-accent-rs386b-sm386c-sm386-t5.webp'}
# Philips photos of ESS-SUS
PHOTOS["philips-essential-suspended-round-led-pendant-tcbrlp-tcbrmp"] = {('Size', '580 mm, 34.5 W'): 'assets/images/products/extra/philips-essential-suspended-round-led-pendant-tcbrlp-tcbrmp-essential-suspended-t0.webp', ('Size', '390 mm, 15.4 W'): 'assets/images/products/extra/philips-essential-suspended-round-led-pendant-tcbrlp-tcbrmp-essential-suspended-t1.webp'}
# Philips photos of DN560B
PHOTOS["philips-luxspace-mini-recessed-downlight-dn560b-dn561b"] = {('Type', 'DN560B LED12S'): 'assets/images/products/extra/philips-luxspace-mini-recessed-downlight-dn560b-dn561b-dn560b-t0.webp', ('Type', 'DN561B LED12S, UGR 19'): 'assets/images/products/extra/philips-luxspace-mini-recessed-downlight-dn560b-dn561b-dn560b-t1.webp'}
# Philips photos of GD350B
PHOTOS["philips-greenspace-accent-gridlight-gen2-gd351b-gd352b"] = {('Housing', '1 spot, white'): 'assets/images/products/extra/philips-greenspace-accent-gridlight-gen2-gd351b-gd352b-gd350b-t0.webp', ('Housing', '1 spot, black'): 'assets/images/products/extra/philips-greenspace-accent-gridlight-gen2-gd351b-gd352b-gd350b-t1.webp', ('Housing', '2 spots, white'): 'assets/images/products/extra/philips-greenspace-accent-gridlight-gen2-gd351b-gd352b-gd350b-t2.webp', ('Housing', '2 spots, black'): 'assets/images/products/extra/philips-greenspace-accent-gridlight-gen2-gd351b-gd352b-gd350b-t3.webp'}
# Philips photos of SM155C
PHOTOS["philips-coreline-fastset-led-batten-sm155c"] = {('Length', '1160 mm'): 'assets/images/products/extra/philips-coreline-fastset-led-batten-sm155c-sm155c-t1.webp', ('Length', '1440 mm'): 'assets/images/products/extra/philips-coreline-fastset-led-batten-sm155c-sm155c-t2.webp', ('Length', '602 mm'): 'assets/images/products/extra/philips-coreline-fastset-led-batten-sm155c-sm155c-t3.webp'}
# Philips photos of BVP151
PHOTOS["philips-smartbright-g3-led-floodlight-bvp151"] = {('Power', '10 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t2.webp', ('Power', '20 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t3.webp', ('Power', '30 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t4.webp', ('Power', '50 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t5.webp', ('Power', '70 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t6.webp', ('Power', '100 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t7.webp', ('Power', '150 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t8.webp', ('Power', '200 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t9.webp', ('Power', '250 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t0.webp', ('Power', '300 W'): 'assets/images/products/extra/philips-smartbright-g3-led-floodlight-bvp151-bvp151-g3-t1.webp'}
# Philips photos of CR467B
PHOTOS["philips-greenperform-cleanroom-led-panel-cr467b-cr468b"] = {('Size', '600 x 600 mm'): 'assets/images/products/extra/philips-greenperform-cleanroom-led-panel-cr467b-cr468b-cr467b-t0.webp', ('Size', '300 x 1200 mm'): 'assets/images/products/extra/philips-greenperform-cleanroom-led-panel-cr467b-cr468b-cr467b-t1.webp'}
# Philips photos of BRP49X
PHOTOS["philips-roadflair-gen2-led-street-light-brp491-brp494"] = {('Power', '70 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t1.webp', ('Power', '80 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t1.webp', ('Power', '90 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t1.webp', ('Power', '100 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t1.webp', ('Power', '150 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t2.webp', ('Power', '200 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t0.webp', ('Power', '250 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t0.webp', ('Power', '300 W'): 'assets/images/products/extra/philips-roadflair-gen2-led-street-light-brp491-brp494-brp49x-t3.webp'}
# Philips photos of BWC110
PHOTOS["philips-fwc-led-wall-light-bwc110-bwc120"] = {('Colour', 'White'): 'assets/images/products/extra/philips-fwc-led-wall-light-bwc110-bwc120-bwc110-t0.webp', ('Colour', 'Black'): 'assets/images/products/extra/philips-fwc-led-wall-light-bwc110-bwc120-bwc110-t1.webp'}
# Philips photos of BVP231
PHOTOS["philips-smartbright-led-floodlight-max-bvp231-bvp233"] = {('Type', 'BVP231, 300 W, 36000 lm'): 'assets/images/products/extra/philips-smartbright-led-floodlight-max-bvp231-bvp233-bvp231-t0.webp', ('Type', 'BVP232, 400 W, 48000 lm'): 'assets/images/products/extra/philips-smartbright-led-floodlight-max-bvp231-bvp233-bvp231-t1.webp', ('Type', 'BVP233, 500 W, 60000 lm'): 'assets/images/products/extra/philips-smartbright-led-floodlight-max-bvp231-bvp233-bvp231-t2.webp'}
# Philips photos of BWP420
PHOTOS["philips-uni-wall-mount-led-wall-light-bwp420-bwp421"] = {('Power', '20 W'): 'assets/images/products/extra/philips-uni-wall-mount-led-wall-light-bwp420-bwp421-bwp420-t0.webp', ('Power', '40 W'): 'assets/images/products/extra/philips-uni-wall-mount-led-wall-light-bwp420-bwp421-bwp420-t1.webp', ('Power', '60 W'): 'assets/images/products/extra/philips-uni-wall-mount-led-wall-light-bwp420-bwp421-bwp420-t1.webp'}
# Philips photos of RC360B
PHOTOS["philips-powerbalance-gen2-recessed-rc360b-rc362b"] = {('Size', '597 x 597 mm'): 'assets/images/products/extra/philips-powerbalance-gen2-recessed-rc360b-rc362b-rc360b-t0.webp', ('Size', '622 x 622 mm'): 'assets/images/products/extra/philips-powerbalance-gen2-recessed-rc360b-rc362b-rc360b-t0.webp', ('Size', '297 x 1197 mm'): 'assets/images/products/extra/philips-powerbalance-gen2-recessed-rc360b-rc362b-rc360b-t1.webp', ('Size', '310 x 1247 mm'): 'assets/images/products/extra/philips-powerbalance-gen2-recessed-rc360b-rc362b-rc360b-t1.webp'}
# Philips photos of DN570B
PHOTOS["philips-luxspace-recessed-downlight-dn570b-dn571b"] = {('Type', 'LED24S, 2600 lm, 4000 K'): 'assets/images/products/extra/philips-luxspace-recessed-downlight-dn570b-dn571b-dn570b-t0.webp', ('Type', 'LED40S, 4400 lm, 4000 K'): 'assets/images/products/extra/philips-luxspace-recessed-downlight-dn570b-dn571b-dn570b-t0.webp', ('Type', 'LED40S, 3100 lm, tunable white, DALI'): 'assets/images/products/extra/philips-luxspace-recessed-downlight-dn570b-dn571b-dn570b-t0.webp', ('Type', 'LED60S, 6200 lm, 4000 K'): 'assets/images/products/extra/philips-luxspace-recessed-downlight-dn570b-dn571b-dn570b-t1.webp'}
# Philips photos of BRP490
PHOTOS["philips-roadflair-eco-led-street-light-brp490"] = {('Power', 'BRP490L, 80 W'): 'assets/images/products/extra/philips-roadflair-eco-led-street-light-brp490-brp490l.webp', ('Power', 'BRP490L, 100 W'): 'assets/images/products/extra/philips-roadflair-eco-led-street-light-brp490-brp490l.webp', ('Power', 'BRP490L, 120 W'): 'assets/images/products/extra/philips-roadflair-eco-led-street-light-brp490-brp490l.webp'}
# Philips photos of BWP352
PHOTOS["philips-flowbase-g2-tunnel-light-bwp352"] = {('Power', '40 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t0.webp', ('Power', '50 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t0.webp', ('Power', '60 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t0.webp', ('Power', '80 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t1.webp', ('Power', '90 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t1.webp', ('Power', '100 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t1.webp', ('Power', '120 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t1.webp', ('Power', '150 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t2.webp', ('Power', '180 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t2.webp', ('Power', '220 W'): 'assets/images/products/extra/philips-flowbase-g2-tunnel-light-bwp352-bwp352-t3.webp'}
# Philips photos of BGP285
PHOTOS["philips-tunlite-led-gen2-tunnel-light-bgp285-bgp287"] = {('Type', 'BGP285, 86 W'): 'assets/images/products/extra/philips-tunlite-led-gen2-tunnel-light-bgp285-bgp287-bgp285-m.webp', ('Type', 'BGP286, 172 W'): 'assets/images/products/extra/philips-tunlite-led-gen2-tunnel-light-bgp285-bgp287-bgp286.webp', ('Type', 'BGP287, 230 W'): 'assets/images/products/extra/philips-tunlite-led-gen2-tunnel-light-bgp285-bgp287-bgp285.webp', ('Type', 'BGP287, 315 W'): 'assets/images/products/extra/philips-tunlite-led-gen2-tunnel-light-bgp285-bgp287-bgp285.webp'}
# Philips photos of BGP235
PHOTOS["philips-tubepoint-gen2-tunnel-light-bgp235-bgp236"] = {('Type', 'LED30, 18.8 W'): 'assets/images/products/extra/philips-tubepoint-gen2-tunnel-light-bgp235-bgp236-bgp235-t0.webp', ('Type', 'LED50, 31.5 W'): 'assets/images/products/extra/philips-tubepoint-gen2-tunnel-light-bgp235-bgp236-bgp235-t0.webp', ('Type', 'LED90, 53 W'): 'assets/images/products/extra/philips-tubepoint-gen2-tunnel-light-bgp235-bgp236-bgp235-t0.webp', ('Type', 'LED120, 73 W'): 'assets/images/products/extra/philips-tubepoint-gen2-tunnel-light-bgp235-bgp236-bgp235-t0.webp', ('Type', 'LED180, 104 W'): 'assets/images/products/extra/philips-tubepoint-gen2-tunnel-light-bgp235-bgp236-bgp235-t0.webp', ('Type', 'LED360, 210 W'): 'assets/images/products/extra/philips-tubepoint-gen2-tunnel-light-bgp235-bgp236-bgp235-t1.webp'}
# Philips photos of WT158C
PHOTOS["philips-greenup-waterproof-wt158c"] = {('Type', '600 mm, 15 W'): 'assets/images/products/extra/philips-greenup-waterproof-wt158c-wt158c-t0.webp', ('Type', '1200 mm, 30 W'): 'assets/images/products/extra/philips-greenup-waterproof-wt158c-wt158c-t1.webp', ('Type', '1500 mm, 46 W'): 'assets/images/products/extra/philips-greenup-waterproof-wt158c-wt158c-t2.webp'}
# Philips photos of WT178C
PHOTOS["philips-greenperform-waterproof-5-wt178c"] = {('Type', '600 mm, 15 W'): 'assets/images/products/extra/philips-greenperform-waterproof-5-wt178c-wt178c-t0.webp', ('Type', '600 mm, 17.5 W'): 'assets/images/products/extra/philips-greenperform-waterproof-5-wt178c-wt178c-t0.webp', ('Type', '1200 mm, 28.5 W'): 'assets/images/products/extra/philips-greenperform-waterproof-5-wt178c-wt178c-t1.webp', ('Type', '1200 mm, 35 W'): 'assets/images/products/extra/philips-greenperform-waterproof-5-wt178c-wt178c-t1.webp', ('Type', '1500 mm, 42 W'): 'assets/images/products/extra/philips-greenperform-waterproof-5-wt178c-wt178c-t2.webp', ('Type', '1500 mm, 56.5 W'): 'assets/images/products/extra/philips-greenperform-waterproof-5-wt178c-wt178c-t2.webp'}
# Philips photos of WT228G2
PHOTOS["philips-greenperform-waterproof-tubular-g2-wt228c-wt238c"] = {('Length', '1200 mm'): 'assets/images/products/extra/philips-greenperform-waterproof-tubular-g2-wt228c-wt238c-wt228g2-t0.webp', ('Length', '1500 mm'): 'assets/images/products/extra/philips-greenperform-waterproof-tubular-g2-wt228c-wt238c-wt228g2-t1.webp'}
# Philips photos of CR350B
PHOTOS["philips-cleanroom-cr350b-cr352b"] = {('Size', 'CR350B, W30L120'): 'assets/images/products/extra/philips-cleanroom-cr350b-cr352b-cr350b-t0.webp', ('Size', 'CR350B, W60L60'): 'assets/images/products/extra/philips-cleanroom-cr350b-cr352b-cr350b-t1.webp', ('Size', 'CR352B, W31L125'): 'assets/images/products/extra/philips-cleanroom-cr350b-cr352b-cr350b-t0.webp', ('Size', 'CR352B, W62L62'): 'assets/images/products/extra/philips-cleanroom-cr350b-cr352b-cr350b-t1.webp'}
# Philips photos of SM250C
PHOTOS["philips-truecircle-surface-suspended-sm250c"] = {('Finish', 'White'): 'assets/images/products/extra/philips-truecircle-surface-suspended-sm250c-sm250c-t1.webp', ('Finish', 'Black'): 'assets/images/products/extra/philips-truecircle-surface-suspended-sm250c-sm250c-t0.webp'}
# Philips photos of RC250B
PHOTOS["philips-truecircle-recessed-rc250b"] = {('Size', '380 mm, 2000 lm'): 'assets/images/products/extra/philips-truecircle-recessed-rc250b-rc250b-t0.webp', ('Size', '500 mm, 3700 lm'): 'assets/images/products/extra/philips-truecircle-recessed-rc250b-rc250b-t1.webp'}
# Philips photos of DN150G2
PHOTOS["philips-greenspace-slim-downlight-g2-dn150b-dn150x"] = {('Light output', '715 lm'): 'assets/images/products/extra/philips-greenspace-slim-downlight-g2-dn150b-dn150x-dn150g2-t0.webp', ('Light output', '1150 lm'): 'assets/images/products/extra/philips-greenspace-slim-downlight-g2-dn150b-dn150x-dn150g2-t1.webp', ('Light output', '2100 lm'): 'assets/images/products/extra/philips-greenspace-slim-downlight-g2-dn150b-dn150x-dn150g2-t2.webp'}
# Philips photos of BN016C
PHOTOS["philips-essential-smartbright-t8-batten-bn016c-g2"] = {('Length', '600 mm, 8 W'): 'assets/images/products/extra/philips-essential-smartbright-t8-batten-bn016c-g2-bn016c-t0.webp', ('Length', '1200 mm, 16 W'): 'assets/images/products/extra/philips-essential-smartbright-t8-batten-bn016c-g2-bn016c-t1.webp'}
# Philips photos of BN005C
PHOTOS["philips-essential-smartbright-wide-batten-bn005c"] = {('Length', '600 mm, 20 W'): 'assets/images/products/extra/philips-essential-smartbright-wide-batten-bn005c-bn005c-t0.webp', ('Length', '1200 mm, 40 W'): 'assets/images/products/extra/philips-essential-smartbright-wide-batten-bn005c-bn005c-t1.webp'}
# Philips photos of WT045C
PHOTOS["philips-essential-smartbright-bulkhead-wt045c"] = {('Power', '12 W'): 'assets/images/products/extra/philips-essential-smartbright-bulkhead-wt045c-wt045c-12w.webp', ('Power', '20 W'): 'assets/images/products/extra/philips-essential-smartbright-bulkhead-wt045c-wt045c-20w.webp'}
# Philips photos of LL500X
PHOTOS["philips-maxos-fusion-led-trunking-light-ll512x-ll523x"] = {('Model', 'LL512X, 1138 mm, IP20'): 'assets/images/products/extra/philips-maxos-fusion-led-trunking-light-ll512x-ll523x-ll512.webp', ('Model', 'LL515X, 1517 mm, IP20'): 'assets/images/products/extra/philips-maxos-fusion-led-trunking-light-ll512x-ll523x-ll515.webp', ('Model', 'LL612X, 1257 mm, IP54'): 'assets/images/products/extra/philips-maxos-fusion-led-trunking-light-ll512x-ll523x-ll612.webp', ('Model', 'LL623X, 2395 mm, IP54'): 'assets/images/products/extra/philips-maxos-fusion-led-trunking-light-ll512x-ll523x-ll623.webp'}
# Philips photos of SM530C
PHOTOS["philips-trueline-surface-linear-light-sm530c-sm531c-sm534c"] = {('Finish', 'White'): 'assets/images/products/extra/philips-trueline-surface-linear-light-sm530c-sm531c-sm534c-sm530-wh.webp', ('Finish', 'Black'): 'assets/images/products/extra/philips-trueline-surface-linear-light-sm530c-sm531c-sm534c-sm530-bk.webp'}
# Philips photos of BDP100
PHOTOS["philips-townguide-performer-post-top-light-bdp100-bdp104"] = {('Model', 'BDP101 Bowl'): 'assets/images/products/extra/philips-townguide-performer-post-top-light-bdp100-bdp104-bdp101.webp', ('Model', 'BDP102 Classic Cone'): 'assets/images/products/extra/philips-townguide-performer-post-top-light-bdp100-bdp104-bdp102.webp', ('Model', 'BDP103 Classic T'): 'assets/images/products/extra/philips-townguide-performer-post-top-light-bdp100-bdp104-bdp103.webp', ('Model', 'BDP104 T'): 'assets/images/products/extra/philips-townguide-performer-post-top-light-bdp100-bdp104-bdp104.webp'}
# Philips photos of BGP701
PHOTOS["philips-luma-gen2-led-street-light-bgp701-bgp705"] = {('Model', 'BGP701'): 'assets/images/products/extra/philips-luma-gen2-led-street-light-bgp701-bgp705-bgp701.webp', ('Model', 'BGP702'): 'assets/images/products/extra/philips-luma-gen2-led-street-light-bgp701-bgp705-bgp702.webp', ('Model', 'BGP704'): 'assets/images/products/extra/philips-luma-gen2-led-street-light-bgp701-bgp705-bgp704.webp', ('Model', 'BGP705'): 'assets/images/products/extra/philips-luma-gen2-led-street-light-bgp701-bgp705-bgp705.webp', ('Model', 'BGP713'): 'assets/images/products/extra/philips-luma-gen2-led-street-light-bgp701-bgp705-bgp713.webp'}
# Philips photos of BRP101
PHOTOS["philips-coreline-malaga-led-street-light-brp101-brp102"] = {('Model', 'BRP101, 333 mm'): 'assets/images/products/extra/philips-coreline-malaga-led-street-light-brp101-brp102-brp101.webp'}
# Philips photos of SM350C
PHOTOS["philips-keyline-sm350c-sm351c-sm350x"] = {('Model', 'SM350C straight, white'): 'assets/images/products/extra/philips-keyline-sm350c-sm351c-sm350x-sm350-wh.webp', ('Model', 'SM350C straight, black'): 'assets/images/products/extra/philips-keyline-sm350c-sm351c-sm350x-sm350-bk.webp', ('Model', 'SM351C asymmetric, white'): 'assets/images/products/extra/philips-keyline-sm350c-sm351c-sm350x-sm351-wh.webp', ('Model', 'SM350X L-corner, aluminium'): 'assets/images/products/extra/philips-keyline-sm350c-sm351c-sm350x-sm350x-alu.webp', ('Model', 'SM350X L-corner, white'): 'assets/images/products/extra/philips-keyline-sm350c-sm351c-sm350x-sm350x-wh.webp', ('Model', 'SM350X L-corner, black'): 'assets/images/products/extra/philips-keyline-sm350c-sm351c-sm350x-sm350x-bk.webp'}
# Philips photos of ST700T
PHOTOS["philips-truefashion-track-spot-st704t-st715t"] = {('Model', 'ST705T, black'): 'assets/images/products/extra/philips-truefashion-track-spot-st704t-st715t-st705-bk.webp', ('Model', 'ST705T, white'): 'assets/images/products/extra/philips-truefashion-track-spot-st704t-st715t-st705-wh.webp', ('Model', 'ST704T, black'): 'assets/images/products/extra/philips-truefashion-track-spot-st704t-st715t-st704-bk.webp', ('Model', 'ST704T, white'): 'assets/images/products/extra/philips-truefashion-track-spot-st704t-st715t-st704-wh.webp'}
# Philips photos of RC132V
PHOTOS["philips-coreline-panel-rc132v-g6"] = {('Size', '60 x 120 cm'): 'assets/images/products/extra/philips-coreline-panel-rc132v-g6-rc132v-60120.webp'}
# Philips photos of RS150B
PHOTOS["philips-coreline-recessed-spot-rs150b-rs156b"] = {('Type', 'Adjustable, white, IP44'): 'assets/images/products/extra/philips-coreline-recessed-spot-rs150b-rs156b-rs150-adj-wh.webp', ('Type', 'Fixed, aluminium, IP65'): 'assets/images/products/extra/philips-coreline-recessed-spot-rs150b-rs156b-rs150-fix-alu.webp', ('Type', 'Adjustable, aluminium, IP44'): 'assets/images/products/extra/philips-coreline-recessed-spot-rs150b-rs156b-rs150-adj-alu.webp'}
# Philips photos of DN142B
PHOTOS["philips-coreline-downlight-dn142b-g5"] = {('Reflector', 'Aluminium, UGR 19'): 'assets/images/products/extra/philips-coreline-downlight-dn142b-g5-dn142b-ugr19.webp'}
# Philips photos of DN145B
PHOTOS["philips-coreline-slimdownlight-dn145b-dn145c"] = {('Mounting', 'Surface (DN145C)'): 'assets/images/products/extra/philips-coreline-slimdownlight-dn145b-dn145c-dn145c.webp'}
# Philips photos of RC136B
PHOTOS["philips-coreline-recessed-rc136b-g4"] = {('Size', '30 x 120 cm'): 'assets/images/products/extra/philips-coreline-recessed-rc136b-g4-rc136b-30120.webp'}
# Philips photos of BVP085
PHOTOS["philips-ledinaire-solar-floodlight-bvp085"] = {('Power', '6.5 W'): 'assets/images/products/extra/philips-ledinaire-solar-floodlight-bvp085-bvp085-900.webp'}
# Philips photos of DN065B
PHOTOS["philips-ledinaire-slimdownlight-dn065b-g4"] = {('Type and size', 'Surface round 175 mm, 12 W'): 'assets/images/products/extra/philips-ledinaire-slimdownlight-dn065b-g4-dn065b-surface.webp', ('Type and size', 'Surface round 225 mm, 19 W'): 'assets/images/products/extra/philips-ledinaire-slimdownlight-dn065b-g4-dn065b-surface.webp'}
# Philips photos of BY020P
PHOTOS["philips-ledinaire-high-bay-by020p-by030p"] = {('Type', '20,000 lm, 133 W (BY021P)'): 'assets/images/products/extra/philips-ledinaire-high-bay-by020p-by030p-by021p.webp', ('Type', '28,000 lm, 185 W (BY022P)'): 'assets/images/products/extra/philips-ledinaire-high-bay-by020p-by030p-by021p.webp', ('Type', '15,000 to 28,000 lm, set on site (BY030P)'): 'assets/images/products/extra/philips-ledinaire-high-bay-by020p-by030p-by030p.webp'}
# Philips photos of RC048B
PHOTOS["philips-smartbright-direct-lit-panel-rc048b-g3"] = {('Size', '300 x 1200 mm'): 'assets/images/products/extra/philips-smartbright-direct-lit-panel-rc048b-g3-rc048b-30120.webp'}
# Philips photos of DN068B
PHOTOS["philips-smartbright-pro-downlight-dn068b-g2"] = {('Size and power', '75 mm, 3.8 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d75.webp', ('Size and power', '100 mm, 5.5 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d100.webp', ('Size and power', '100 mm, 8 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d100.webp', ('Size and power', '125 mm, 8 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d125.webp', ('Size and power', '125 mm, 12 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d125.webp', ('Size and power', '150 mm, 11 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d150.webp', ('Size and power', '150 mm, 15 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d150.webp', ('Size and power', '175 mm, 14 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d175.webp', ('Size and power', '200 mm, 18 W'): 'assets/images/products/extra/philips-smartbright-pro-downlight-dn068b-g2-dn068b-d200.webp'}
# Philips photos of BVP152
PHOTOS["philips-essential-led-floodlight-bvp152-bvp153-g3"] = {('Power', '100 W'): 'assets/images/products/extra/philips-essential-led-floodlight-bvp152-bvp153-g3-bvp153.webp', ('Power', '150 W'): 'assets/images/products/extra/philips-essential-led-floodlight-bvp152-bvp153-g3-bvp153.webp', ('Power', '200 W'): 'assets/images/products/extra/philips-essential-led-floodlight-bvp152-bvp153-g3-bvp153.webp'}
# Philips photos of WL070V
PHOTOS["philips-ledinaire-wall-mounted-wl070v-wl060v"] = {('Model', 'WL060V, IP44, 300 mm'): 'assets/images/products/extra/philips-ledinaire-wall-mounted-wl070v-wl060v-wl060v.webp', ('Model', 'WL060V, IP44, 350 mm'): 'assets/images/products/extra/philips-ledinaire-wall-mounted-wl070v-wl060v-wl060v.webp'}
# Philips photo of the black ST151T
PHOTOS["philips-coreline-projector-st151t-track-light"] = {("Colour", "Black"): "assets/images/products/extra/philips-st151t-black.webp"}
# Grundfos CM booklet photo of the cast iron version
PHOTOS["grundfos-cm-horizontal-multistage-pump"] = {("Material", "Cast iron (CM-A)"): "assets/images/products/extra/grundfos-cm-cast-iron.webp"}
# Decoduct catalogue photos of the second type
PHOTOS["abb-kse340tpn-kse363tpn-enclosed-switch-disconnectors"] = {("Type", "KSE363TPN, 63 A"): "assets/images/products/abb-kse363tpn.webp"}
PHOTOS["dd-coupler-25mm"] = {("Type", "Expansion coupler"): "assets/images/products/extra/decoduct-expansion-coupler.webp"}
PHOTOS["dd-saddle-clip-25mm"] = {("Type", "Round spring clip"): "assets/images/products/extra/decoduct-round-spring-clip.webp"}
# RAKtherm catalogue photos of each colour
_RAK = {'rak-upvc-elbow-50mm-x-90': 'elbow',
        'rak-upvc-elbow-3-x-90': 'elbow',
        'rak-upvc-elbow-4-x-90': 'elbow',
        'rak-upvc-elbow-6-x-90': 'elbow',
        'rak-upvc-elbow-50mm-x-45': 'elbow45',
        'rak-upvc-elbow-3-x-45': 'elbow45',
        'rak-upvc-elbow-4-x-45': 'elbow45',
        'rak-upvc-elbow-6-x-45-push': 'elbow45',
        'rak-upvc-tee-3': 'tee',
        'rak-upvc-tee-6-push': 'tee',
        'rak-upvc-socket-50mm': 'socket',
        'rak-upvc-socket-3': 'socket',
        'rak-upvc-y-branch-6-push': 'y',
        'rak-upvc-r-bush-4-x-3': 'bush',
        'rak-upvc-floor-trap-110-x-75-x-50': 'trap',
        'rak-upvc-access-cap-4-push': 'access',
        'rak-upvc-pipe-50-mm-x-4-mtr': 'pipe',
        'rak-upvc-pipe-3-x-6-mtr': 'pipe',
        'rak-upvc-pipe-4-x-6-mtr': 'pipe',
        'rak-upvc-pipe-6-x-6mtr': 'pipe'}
for _slug, _k in _RAK.items():
    for _choice in dict.fromkeys(k[0] for k in MAKER_TYPES[_slug][1]):
        _c = _choice.split(",")[0].lower()
        if _c != "grey":                          # the main picture is the grey one
            PHOTOS.setdefault(_slug, {})[("Colour" if _k == "access" else "Colour and joint", _choice)] = f"assets/images/products/extra/raktherm-upvc-{_k}-{_c}.webp"

# How the product is counted, only where the unit in the product data is certain. Units such as Box or Tin are often wrong
# there (one paint brush is "Box"), so those pages show "Quantity" without a unit and the customer can set it in the quote list.
UNIT = {"Roll": "roll", "Packet": "pack", "Metre": "m", "KG": "kg", "Length": "length", "Set": "set", "Bundle": "bundle", "Dozen": "dozen"}
UNIT_BY_SLUG = {"furse-copper-tape": "coil",      # each part number is one coil length
                "furse-pvc-covered-copper-tape": "coil", "furse-flexible-copper-braid": "m", "himel-nylon-cable-ties": "pack", "texture-paint": "", "fenomastic-paint": "", "pex-pipes": "m",
                **dict.fromkeys(('oman-s-core-cable-2-5mm-red', 'oman-cables-lszh-single-core-wire-h07z', 'rr-s-core-2-5mm-red', 'rr-kabel-lszh-single-core-wire-6491b', 'rr-kabel-h05vv-f-flexible-cable', 'riyadh-lsf-s-core-4mm-red', 'nci-s-core-wire-2-5mm-red-100yrd', 'nci-lszh-single-core-wire-h07z', 'mesc-s-core-cable-2-5mm-red', 'alfanar-pvc-single-core-wire-h07v'), "roll"), "d-link-cat6-utp-cable-and-patch-cords": "", "schneider-altivar-atv320-3kw-variable-speed-drive": "pcs",
                **dict.fromkeys(('mpi-atlas-cpvc-hot-cold-water-pipes-fittings', 'mpi-atlas-upvc-pressure-pipes-fittings', 'flowtech-upvc-soil-waste-pipes-fittings', 'flowtech-upvc-underground-drainage-pipes-fittings', 'wavin-hepworth-soil-waste-pipes-fittings', 'wavin-hepworth-underground-drainage-pipes-fittings', 'raktherm-white-reinforced-upvc-dwv-pipes-fittings', 'raktherm-grey-upvc-soil-waste-pipes-fittings', 'raktherm-orange-upvc-underground-drainage-pipes-fittings', 'raktherm-ppr-pipes-fittings', 'cosmoplast-upvc-soil-waste-pipes-fittings', 'cosmoplast-upvc-underground-drainage-pipes-fittings', 'shield-hdpe-water-pipes-fittings', 'gf-pvc-u-pressure-pipes-fittings-valves'), ""),   # pipes and fittings together
                "spit-pulsa-c6-concrete-pins": "box", "fischer-hammerfix-n": "pack", "bosch-sds-plus-3-hammer-drill-bits": "pack",
                **dict.fromkeys(('unitech-c-channel-strut', 'unitech-threaded-rod', 'unitech-gi-cable-tray-100x50x1mm', 'unitech-cable-ladder', 'unitech-cable-trunking', 'uniduct-heavy-gauge-pvc-conduit', 'mpi-atlas-upvc-duct-pipe', 'hager-ba7a-slotted-panel-trunking', 'marshall-tufflex-heavy-gauge-pvcu-conduit', 'marshall-tufflex-mini-and-cornice-trunking', 'shield-gi-conduit-bs-4568-heavy-gauge-class-4'), "length"), **dict.fromkeys(('cellpack-heat-shrink-tube-sr1f-sr2-srh2', 'barton-flexible-conduit-and-fittings', 'weidmuller-ts35-din-rail-end-plate-bracket', 'unitech-underfloor-trunking'), ""),
                **dict.fromkeys(('bicc-components-armoured-cable-gland-bw-cw-e1w', 'bicc-components-a2-cable-gland-unarmoured', 'cellpack-smha4-heat-shrink-cable-joint-armoured'), "set"), "cellpack-no-128-pvc-insulation-tape": "roll",
                **dict.fromkeys(('sika-sikalastic-152-ae', 'sika-sikatop-107-seal-ae', 'henkel-polybit-polyflex-s-waterproofing', 'dolphin-power-bond-mdf-kit'), "set"),
                **dict.fromkeys(('asian-paints-apcolite-premium-emulsion', 'berger-tuff-exterior-emulsion-silk', 'berger-supreme-acrylic-emulsion', 'berger-weathercoat-ultra-elastomeric-coating', 'berger-royale-matt-emulsion-base-w-18ltr-rai9010', 'national-paints-matt-emulsion', 'national-pva-primer-18ltr', 'terraco-handycoat-interior-stucco-putty', 'jotun-jota-qd-topcoat', 'foster-sealfas-30-36-insulation-coating', 'sika-sikaflex-11-fc-plus', 'sika-monotop-109-waterproofing-ae', 'mapei-keraflex-maxi-s1', 'henkel-polybit-bitustick-membrane', 'henkel-polybit-polyprime-wb-primer', 'henkel-polybit-polyproof-ultra-membrane', 'henkel-polybit-polythane-p-coating', 'henkel-polybit-polyboard-joint-filler', 'henkel-polybit-polycoat-bitumen-coating', 'hilti-cp-606-firestop-sealant', 'hilti-hit-re-500-v4-injection-mortar', 'asmaco-777-rubber-adhesive', 'asmaco-asmacoat-wp-900-waterproofing', 'asmaco-weldfix-pvc-cpvc-solvent-cement', 'asmaco-masking-tape-general-purpose-yellow', 'ami-200-aluminium-foil-tape', 'dolphin-500-neutraseal-silicone-sealant', 'hira-flexicell-xlpe-insulation'), ""),   # paints: litres, bags or rolls, stated in the choice
                **dict.fromkeys(("knauf-fire-resistant-gypsum-board-fr-15mm", "promat-supalux-fire-protection-board", "besgrade-marine-plywood-wbp", "doka-dokaply-birch-formwork-sheet", "tmi-expanded-metal-lath", "gyproc-gypfine-skim-plaster", "usg-me-solidrock-fibreglass-drywall-tape", "esab-ok-48-60-welding-electrode-e7018"), ""),
                **dict.fromkeys(("gulf-extrusions-aluminium-angles", "gulf-extrusions-aluminium-tubes", "gti-drywall-metal-studs-and-tracks", "gti-furring-and-main-ceiling-channels", "tmi-plaster-beads-and-stops"), "length"),
                "aerofoam-nbr-insulation-tubes-rolls": "", "armacell-af-armaflex-evo-insulation": "", "gulf-o-flex-nbr-insulation": "", "mueller-streamline-copper-tube": "",
                "hotace-conduit-hd-25mm": "length",
                "decoduct-pliable-corrugated-conduit-light-gauge": "", "kedbrooke-kfc-25-pvc-coated-flexible-conduit": ""}


def quote_unit(product, one_product):
    """one_product: the page is about one maker's product, not a range."""
    if product["slug"] in UNIT_BY_SLUG:
        return UNIT_BY_SLUG[product["slug"]]
    if product.get("unit"):
        return UNIT.get(product["unit"], "")
    return "" if not one_product else "m" if product["category"] == "cables" else "pcs"

UNIT_BY_SLUG["thermocol-sheets"] = "sheet"
UNIT_BY_SLUG["abb-wavepro-ii-copper-busway-400a-6300a"] = "m"   # busway runs are quoted by length; weights are per metre (ABB leaflet p. 6)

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
