# LandyManual

Workshop documentation set for the **Land Rover Defender 110 Station Wagon (5-door) 2.4 TDI, 2010 model year** — VIN **SALLDHMS8AA790935**, LHD — mechanical work, servicing and troubleshooting.

All content is derived exclusively from the official Land Rover workshop documentation for this vehicle (see [docs/00-sources.md](docs/00-sources.md)). Nothing here is sourced from forums or third-party guides.

## Documentation index

| Document | Contents |
|---|---|
| [00 — Sources](docs/00-sources.md) | The official workshop documents used, publication references, and extraction/honesty notes |
| [01 — Workshop Manual Index](docs/01-workshop-manual-index.md) | Complete section/procedure index of Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06) — find any job in the source manual |
| [02 — Maintenance Schedule](docs/02-maintenance-schedule.md) | Official service intervals (Main Service A/B, 12,000 miles/12 months), arduous-use schedules, brake 4-year renewal, oil change limits under high-sulphur fuel, roller-test warning |
| [03 — Step-by-Step Service Guides](docs/03-step-by-step-service-guides.md) | Task-by-task service procedures (oil, fuel filter, air cleaner, cooling, brakes, clutch, oils, belt, glow plugs, steering, battery, wading follow-up) mapped to the exact WSM sections |
| [04 — Troubleshooting Guide](docs/04-troubleshooting-guide.md) | Symptom → system → WSM Diagnosis and Testing map: engine, fuel, cooling, electrics, clutch/gearbox, transfer case, brakes, steering, axles, HVAC/body |
| [05 — General Information & Safety](docs/05-general-information-and-safety.md) | Manual conventions, Warnings/Cautions/Notes, workshop practices, T4 diagnostics, genuine parts and torque policy, battery and dynamometer cautions |
| [06 — References](docs/06-references.md) | LR Workshop links (servicing schedule, manuals), source document mirrors, diagnostic equipment references |
| [07 — Electrical Wiring](docs/07-electrical-wiring.md) | Official wiring diagram publications (LHD/RHD), wire colour codes, connector/pin notation, circuit section map, ECM/ABS/cluster connector pin functions |
| [08 — Parts Catalogues](docs/08-parts-catalogues.md) | JLR Classic Parts (L316) catalogue, VIN decoding and change points, extracted genuine part numbers by assembly, older PDF parts catalogues |
| [09 — Battery Care](docs/09-battery-care.md) | Official Battery Care Manual content: lead-calcium battery, OCV thresholds, charging system test, quiescent drain testing (<21 mA / 30 min) |
| [10 — Coverage Audit](docs/10-coverage-audit.md) | System-by-system coverage map and remaining gaps with the plan to close them |
| [11 — Torques and Capacities](docs/11-torques-and-capacities.md) | Every Specification-block value from the WSM: torque wrench settings (with staged sequences), fluid capacities and specifications (coolant, MT82, transfer case, diffs, fuel tanks, A/C), wear limits — page-cited to WSM-8935 |
| [07a — Wiring Circuit Extracts](docs/07a-wiring-circuit-extracts.md) | All 74 circuit sheets of the LHD EWD (JLR 14 46 21_1E): components, fuses/links, grounds, splices, wire colour/CSA per circuit — plus the 2011-edition differences |
| [07b — Connector Pin-out Tables](docs/07b-connector-pin-tables.md) | Every connector of the 2011 ERL (JLR 16 25 21_1E): 303 connectors, 1,687 wire-chart rows (cavity, terminal part no., CSA, colour, circuit, destination) + circuit-code index |
| [12 — Water Ingress Rectification](docs/12-water-ingress-rectification.md) | Official Land Rover Water Ingress service manual: hose-test detection technique, sealant specification, leak-path table, all 25 rectification processes |
| [13 — OBD Port & UltraGauge Setup](docs/13-obd-port-and-ultragauge.md) | Diagnostic (OBD) socket location and pin-out (C0040, EWD 418-00), what data the port carries, the 5-digit DTC cross-reference for generic scan tools, a tailored UltraGauge EM Plus configuration (pages, calibration, WSM-sourced alarm thresholds), and Bluetooth vs wired adapter comparison |
| [15 — OBD Capture & Context-Join Pipeline](docs/15-obd-capture-pipeline.md) | Wired USB-adapter capture pipeline (`scripts/obd/`): python-OBD capture of live PIDs/DTCs, and a join tool that maps codes and readings onto this library — WSM descriptions, ERL sensor connector locations, pinpoint-test pointers, out-of-spec thresholds |
| [14 — MT82 & LT230 Overhaul](docs/14-mt82-lt230-overhaul.md) | Full unit-depth extraction of WSM §308-03 (MT82 6-speed gearbox) and §308-07A (LT230 transfer case): specifications and wear limits, component-by-component description, draining/filling, in-vehicle seal repairs, removal, complete disassembly/assembly incl. synchronizers, selector-rod adjustment — every step and special tool page-cited, with image extracts of the source PDF for every illegible/flagged spot |
| [07c — Wiring Diagram Images](docs/07c-wiring-diagram-images.md) | All 214 circuit sheets of the three applicable LHD EWD editions (2008/2009/2011) rendered as PNG images with a per-sheet index — the graphic circuits the 07a text extracts cannot replace |
| [16 — Vehicle Identity](docs/16-vehicle-identity.md) | The anchor for VIN SALLDHMS8AA790935: character-by-character decode (2010 MY Defender 110 5-door Station Wagon, LHD, 2.4 Puma), publication applicability for this exact car, the EWD-edition on-car determination checklist, the option-circuit (Cct) tick list, and change-point position |
| [17 — VIN-Filtered Parts List](docs/17-vin-filtered-parts.md) | The JLR Classic Parts catalogue filtered to this exact VIN (AA790935): 326 of 559 drawings apply, ~4,343 applicable part lines per category, exclusions reasoned (`scripts/vin_parts_A790935.json`, `scripts/vin_filter.py`) |
| [18 — Build Record](docs/18-build-record.md) | What the VIN alone establishes, what needs the official build record, and how to obtain it (British Motor Museum heritage certificate, DVLA, dealer Microcat) — lrworkshop.com link included |
| [19 — Owner's Handbook Data](docs/19-owners-handbook-data.md) | Owner-level data from LRL 10 02 51 801: **engine oil fill 7.0 L with filter change**, full fuse charts, bulb chart, tyre sizes/pressures, weights, dimensions, engine data, towing — every table page-cited, handbook-vs-WSM discrepancies flagged |
| [20 — DTC Pinpoint Tests](docs/20-dtc-pinpoint-tests.md) | The complete per-code diagnostic data behind doc 13's code list: 160 unique 7-digit DTCs across all 11 WSM DTC indices — description, possible causes, pinpoint action, page-cited |
| [21 — Engine In-Vehicle Procedures](docs/21-engine-in-vehicle-procedures.md) | WSM §303-00/§303-01 at overhaul depth: all 20 inspection methods, oil drain/fill, all 18 in-vehicle repairs, and engine removal/disassembly/assembly/installation step sequences |
| [22 — Cooling & Engine Auxiliary](docs/22-cooling-and-engine-auxiliary-procedures.md) | WSM §303-03/05/06/07/08/12: cooling drain/fill/bleed + vacuum fill, component R&I (radiator, pump, thermostat), accessory belt, starter, glow plugs, EGR, intake/charge air cooler |
| [23 — Fuel & Exhaust](docs/23-fuel-and-exhaust-procedures.md) | WSM §303-04A/04B, §309, §310: the 1600 bar HPCR system with its safety warnings verbatim, injectors/pump/rail, turbocharger (VGT), exhaust, tank/filter/lines, LP bleeding |
| [24 — Brakes](docs/24-brakes-procedures.md) | WSM §206 complete: manual/pressure bleeding, discs/pads/calipers (incl. in-situ overhaul), parking brake, master cylinder, booster/vacuum pump, ABS incl. its full 66-code DTC index |
| [25 — Steering](docs/25-steering-procedures.md) | WSM §211 complete: fill/bleed/flush, gear adjustment/centralization, lock stops, pump, the full 47+49-step Adwest steering gear overhaul, linkage, column, switches |
| [26 — Suspension & Axles](docs/26-suspension-axles-procedures.md) | WSM §204/§205 complete: front toe adjustment, springs/shocks/arms/hubs, wheels/tyres, driveshafts/universal joints, differentials, swivel pin housing rebuild incl. preload setting |
| [27 — Clutch](docs/27-clutch-procedures.md) | WSM §308-00/01/02/06/07B: clutch bleeding and pedal freeplay, disc/pressure plate/pilot bearing, slave cylinder, gearshift lever, 4WD indicator switches |
| [28 — HVAC](docs/28-hvac-procedures.md) | WSM §412 complete: recovery/evacuation/charging, refrigerant tests, heater and A/C component R&I, compressor oil renewal quantities per component |
| [29 — Body & Interior](docs/29-body-interior-procedures.md) | WSM §501-02…501-20: ~60 procedures — panels, doors/taildoor, trim, seats, glazing/regulators, instrument panel, locks/latches, wipers/washers, safety belts |
| [30 — Body Repair](docs/30-body-repair-procedures.md) | WSM §501-25A/B/26/27–30: repair methods, the complete approved corrosion-protection materials tables, sealing charts, sheet-metal panel replacements (110 SW-based) |
| [31 — Special Tools](docs/31-special-tools.md) | All 83 Land Rover special tools with the SPX ordering data and a per-system job index — every tool cross-referenced to the procedures that need it |
| [32 — ERL Service Repair Kits](docs/32-erl-service-repair-kits.md) | The per-connector Service Repair Kit tables from the ERL (geometry-extracted, OCR-validated): 194 connectors with kits, 107 kit-less connectors listed, repair method and kit-item legend |
| [33 — Parts Supersessions](docs/33-parts-supersessions.md) | Live supersession chains from JLR Classic Parts for this car's parts (e.g. oil filter LR004459→LR030778, sump plug 1013938→LR073675), the 26-row link table per service assembly, and dealer guidance |
| [Parts harvest (tables)](parts-harvest/) | Mirror of the JLR Classic Parts L316 category part tables + full harvest JSON (the 552 official SVG exploded drawings remain local-only — see ../MANIFEST.md) |

## Vehicle at a glance

- **Model:** Land Rover Defender 110 Station Wagon (5-door), 2010 MY (VIN model-year code A), LHD (VIN position 9 = 8 = LHD 6-speed manual), covered by "Defender MY2007–ON" documentation
- **VIN:** SALLDHMS8AA790935 — engine code S (2.4 EU4)
- **Engine:** 2.4L Duratorq-TDCi HPCR "Puma" — high-pressure common-rail diesel
- **Transmission:** 6-speed manual MT82 + transfer case, permanent four-wheel drive

## Important

- Torque wrench settings, fluid capacities and specifications live in the **Specification block of each WSM section**; the guides here tell you exactly which section to read.
- Safety-critical repairs (steering, brakes, suspension, SRS) should be carried out by a Land Rover Dealer — see [docs/05-general-information-and-safety.md](docs/05-general-information-and-safety.md).
