# LandyManual

Workshop documentation set for the **Land Rover Defender 110 2.4 TDI (2011 model year)** — mechanical work, servicing and troubleshooting.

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

## Vehicle at a glance

- **Model:** Land Rover Defender 110, 2011 MY (covered by "Defender MY2007–ON" documentation)
- **Engine:** 2.4L Duratorq-TDCi HPCR "Puma" — high-pressure common-rail diesel
- **Transmission:** 6-speed manual MT82 + transfer case, permanent four-wheel drive

## Important

- Torque wrench settings, fluid capacities and specifications live in the **Specification block of each WSM section**; the guides here tell you exactly which section to read.
- Safety-critical repairs (steering, brakes, suspension, SRS) should be carried out by a Land Rover Dealer — see [docs/05-general-information-and-safety.md](docs/05-general-information-and-safety.md).
