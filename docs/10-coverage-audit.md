# Coverage audit — Defender 110 2.4 TDI (2011)

System-by-system map of what this documentation set covers, its source, and what is still outstanding. Goal: full documentation of all systems, parts and assemblies.

Legend: ✅ documented · 🔶 indexed/mapped to the official source but detail not extracted · ❌ gap

## System coverage

| System | WSM section | Documented in | Status |
|---|---|---|---|
| Manual conventions, safety, workshop practices | 100-00 | 05-general-information-and-safety.md | ✅ |
| Identification codes / VIN | 100-01 + parts catalogue | 08-parts-catalogues.md (full VIN decode) | ✅ |
| Jacking, lifting, recovery | 100-02 | 05-general-information-and-safety.md (full procedure) | ✅ |
| Maintenance schedules | 100-03 + JLR12 63 10_1E | 02-maintenance-schedule.md | ✅ (intervals, A/B, arduous rules) |
| Suspension (front/rear, toe adjustment) | 204 | 01 (index), 03 (task refs), 04, **11 (torques, springs, hub specs)** | ✅ specs; 🔶 procedures in WSM |
| Driveline (driveshafts, axles, diffs) | 205 | 01, 04, **11 (oil capacities, torques, preload)** | ✅ specs; 🔶 procedures in WSM |
| Brakes incl. ABS/traction | 206 | 01, 02 (4-yr renewal), 03 (guide E), 04, 07 (ABS circuit/pins), **11 (fluid spec, wear limits, torques)** | ✅ |
| Steering | 211 | 01, 03 (guide J), 04, **11 (geometry, fluid capacities, torques)** | ✅ specs; 🔶 procedures in WSM |
| Engine 2.4 Duratorq-TDCi (mechanical) | 303-00/01 | 01, 03 (guide A), 04, **11 (full torque tables, staged sequences, gasket selection, oil pressure)** | ✅ specs |
| Cooling | 303-03 | 01, 03 (guide D), 04, **11 (coolant spec/capacity)** | ✅ specs |
| Fuel charging/injectors/turbo | 303-04A/04B | 01, 04, **11 (injector/HP-line torque sequences, fuel pressures)** | ✅ specs |
| Accessory drive, starting, glow plugs | 303-05/06/07 | 01, 03 (guides H, I), 04 | ✅ at guide level |
| Emission control (EGR) | 303-08 | 01, 04, **11 (torques)** | ✅ specs |
| Intake/air filtering, charge air cooler | 303-12 | 01, 03 (guide C), **11 (torques)** | ✅ specs |
| Electronic engine controls (ECM/sensors) | 303-14 | 01, 04, 07 (ECM connectors/pins), **13 (sensor→PID map, 5-digit DTC cross-reference from all WSM DTC indices)** | ✅ at wiring level |
| Clutch, MT82 gearbox, transfer case | 308 | 01, 03 (guides F, G), 04, **11 (oil capacities/specs, ratios, full torque tables)**, **14 (full overhaul depth: disassembly/assembly, in-vehicle repairs, wear limits)** | ✅ |
| Four-wheel drive systems/indicators | 308-07B | 01, 04 | 🔶 |
| Exhaust | 309 | 01, 04, **11 (torques, dimensional specs)** | ✅ specs |
| Fuel tank/lines/filter | 310 | 01, 03 (guide B), 04, **11 (tank capacities, fuel system data)** | ✅ specs |
| HVAC / A/C | 412 | 01, 04, 07 (circuits), **11 (refrigerant/oil capacities, performance data)** | ✅ specs |
| Instruments, horn, clock | 413 | 01, 04, 07 (cluster pins), **11 (torques, gauge data)** | ✅ specs |
| Battery, charging, generator | 414 | 03 (guide K), 04, 05, **09-battery-care.md** | ✅ |
| Audio/nav/antenna/speakers | 415 | 01, 07, **07a (415-00 sheet)**, **07b (audio/aerial connectors)** | ✅ specs/wiring data |
| Lighting (exterior/interior) | 417 | 01, 04, 07, **07a (417-01/02 sheets)**, **07b (lamp connectors)** | ✅ specs/wiring data |
| Module communications (CAN, diagnostic socket) | 418-00 | 07, **07a (418-00 circuit sheet)**, **07b (diagnostic socket C0040L pins)**, **13 (OBD port, pin-out, scan-tool data, DTC cross-reference)**, **15 + scripts/obd (capture pipeline & context join)** | ✅ specs/wiring/data-pipeline |
| Anti-theft (active/passive, PATS) | 419 | 01, 04, 07, **07a (419-01 sheets)**, **07b (alarm connectors incl. relay C0731L/R)** | ✅ specs/wiring data |
| Body closures, trim, seats, glazing | 501-03/05/09/10/11 | 01, 04, **11 (torques, adjustments)** | ✅ specs |
| Wipers/washers | 501-16 | 01, **08 (part numbers)**, 07 (circuit) | ✅ |
| Instrument panel/console | 501-12 | 01 | 🔶 |
| Locks/latches/entry | 501-14 | 01, 04 | 🔶 |
| Safety belts | 501-20 | 01, **11 (torque table)** | ✅ specs |
| Body repairs, corrosion, water leaks, panels | 501-25–30 | 01, **04 (full 501-25C water-leak diagnosis)**, **11 (alignment dimensions, panel tolerances)** | ✅ water-leak diagnosis + body specs; 🔶 remaining repair procedures in WSM |
| Wiring harnesses/connectors/colours | — (separate pubs) | 07-electrical-wiring.md, **07a (EWD circuit extracts)**, **07b (full ERL pin-out tables)** | ✅ |
| Parts/assemblies with part numbers | — (parts catalogue) | 08-parts-catalogues.md | ✅ framework + first assemblies; 🔶 remaining assemblies |
| Battery care/drains | — (JLR 13 65 10_1E) | 09-battery-care.md | ✅ |

## Remaining gaps (with the plan for each)

1. **Torque wrench settings & fluid capacities** — ✅ **CLOSED.** The complete WSM-8935 PDF was supplied locally and every Specification block (torque tables with staged sequences, fluid capacities and specifications, wear limits) is extracted into [11-torques-and-capacities.md](11-torques-and-capacities.md), page-cited. The WSM states no engine oil fill quantity anywhere (fill to dipstick); that figure remains Owner's Handbook data (see gap 5).
2. **Full wire colour↔pin↔circuit tables** — ✅ **CLOSED.** The EWD and ERL PDFs were supplied locally and fully extracted: **07a-wiring-circuit-extracts.md** (all 74 circuit sheets of the LHD EWD JLR 14 46 21_1E with components, fuses/links, grounds, wire colours; plus the 2011-edition differences) and **07b-connector-pin-tables.md** (all 303 ERL connectors, 1,687 pin-out rows — cavity, terminal part number, CSA, colour, circuit, destination — cross-verified between both printings of every ERL page, plus the 72-entry circuit-code index). Limits noted honestly: circuit connectivity is graphic (read the diagrams); 6 index-listed connectors are image-only; per-connector repair-kit tables do not text-extract reliably.
3. **Exploded-view drawings** (🔶). The drawings are images in JLR Classic Parts (L316) / Microcat — catalogued and linked in 08, but not reproducible as text. Every assembly's callout IDs and part numbers are reachable there.
4. **Parts tables for the remaining assemblies** (brakes, suspension, steering, clutch, transmission, cooling, HVAC, engine internals) — 🔶. The QuickFinder PDF extraction limit currently reaches the wipers/washers section. Targeted continuation possible.
5. **Owner-level technical data** — engine power/torque figures, weights, dimensions, fuse specification chart, bulb chart (❌). These are in the Owner's Handbook (LRL 10 02 51 801) chapters "Technical specifications" (pp. 94, 116, 126–128) and "Fuse specification chart" (p. 118). The handbook host (fuddymuckers.co.uk) blocked automated access from this session; the handbook PDF would need to be supplied locally, as the WSM was. Note: the WSM itself contains no engine oil fill quantity and no fuse/bulb charts.
6. **Water ingress manual** — ✅ **CLOSED.** A scanned copy was supplied locally and OCR'd: the full **Water Ingress Rectification service manual** (hose-test technique, sealant specification, leak-path table, all 25 rectification processes) is extracted into [12-water-ingress-rectification.md](12-water-ingress-rectification.md). The WSM 501-25C diagnosis procedure remains in [04-troubleshooting-guide.md](04-troubleshooting-guide.md).
7. **Dedicated MT82/LT230 overhaul depth** — ✅ **CLOSED.** The full WSM-8935 §308-03 (MT82 gearbox, pp. 644–730) and §308-07A (LT230 transfer case, pp. 730–778) are extracted into [14-mt82-lt230-overhaul.md](14-mt82-lt230-overhaul.md): every Specification block (lubricants, capacities, torque tables with Loctite/Hylomar/new-nut footnotes, the complete LT230 wear-limit/shim data), the component-by-component description and operation, draining/filling, all seven LT230 in-vehicle repairs, the high/low selector rod adjustment, and the complete removal → disassembly (49 steps incl. synchronizers) → assembly (with the hot-air-gun bearing fitting and the 1.2 Nm torque-to-turn check) → installation sequences, with every special tool number and page citation. Illegible spots in the text extraction are flagged in place rather than guessed, and each flagged spot (plus the two procedure-vs-Specification torque discrepancies) is shown as an image extract cropped from the source PDF in the doc's "Flagged source spots" section. (A Ford/Getrag-brand MT82 service document remains outside Land Rover workshop-documentation scope; the WSM procedures above are the official overhaul data for this vehicle.)
8. **Accessories fitting instructions** — out of scope of the workshop documentation for this vehicle (official accessory fitment data lives with JLR Classic Parts).

## Source documents not yet mined to full depth

| Document | Size | Status |
|---|---|---|
| Workshop Manual WSM-8935 full PDF | 80 MB | ✅ supplied locally; Specification blocks fully extracted → docs/11 (remote copy at fuddymuckers blocked to automated access) |
| 2011 ERL JLR 16 25 21_1E | 53 MB | ✅ supplied locally; all 303 connector pin-out tables extracted and cross-verified → 07b |
| LHD/RHD EWD PDFs | 2.4–2.6 MB | LHD 2009 + 2011 supplied locally; 2009 fully extracted → 07a (RHD still remote-blocked; supply for RHD-specific circuits) |
| Owner's Handbook LRL 10 02 51 801 | 7.2 MB | ❌ host blocked automated access this session; TOC + first chapters only (earlier session). Supply the PDF locally to close gap 5 |
| Battery Care Manual JLR 13 65 10_1E | 191 KB | fully extracted → docs/09 |
| Rimmer QuickFinder Defender 2007-on | PDF | first ~25 pages extracted → docs/08 |
