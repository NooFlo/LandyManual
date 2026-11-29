# Coverage audit — Defender 110 Station Wagon 2.4 TDI (2010 MY)

System-by-system map of what this documentation set covers, its source, and what is still outstanding. Goal: full documentation of all systems, parts and assemblies.

Legend: ✅ documented · 🔶 indexed/mapped to the official source but detail not extracted · ❌ gap

## System coverage

| System | WSM section | Documented in | Status |
|---|---|---|---|
| Manual conventions, safety, workshop practices | 100-00 | 05-general-information-and-safety.md | ✅ |
| Identification codes / VIN | 100-01 + parts catalogue | 08-parts-catalogues.md (full VIN decode) | ✅ |
| Jacking, lifting, recovery | 100-02 | 05-general-information-and-safety.md (full procedure) | ✅ |
| Maintenance schedules | 100-03 + JLR12 63 10_1E | 02-maintenance-schedule.md | ✅ (intervals, A/B, arduous rules) |
| Suspension (front/rear, toe adjustment) | 204 | 01, 03, 04, **11**, **26 (full procedures)** | ✅ |
| Driveline (driveshafts, axles, diffs) | 205 | 01, 04, **11**, **26 (full procedures)** | ✅ |
| Brakes incl. ABS/traction | 206 | 01, 02 (4-yr renewal), 03 (guide E), 04, 07 (ABS circuit/pins), **11 (fluid spec, wear limits, torques)** | ✅ |
| Steering | 211 | 01, 03, 04, **11**, **25 (full procedures incl. gear overhaul)** | ✅ |
| Engine 2.4 Duratorq-TDCi (mechanical) | 303-00/01 | 01, 03 (guide A), 04, **11 (full torque tables, staged sequences, gasket selection, oil pressure)** | ✅ specs |
| Cooling | 303-03 | 01, 03 (guide D), 04, **11 (coolant spec/capacity)** | ✅ specs |
| Fuel charging/injectors/turbo | 303-04A/04B | 01, 04, **11 (injector/HP-line torque sequences, fuel pressures)** | ✅ specs |
| Accessory drive, starting, glow plugs | 303-05/06/07 | 01, 03 (guides H, I), 04 | ✅ at guide level |
| Emission control (EGR) | 303-08 | 01, 04, **11 (torques)** | ✅ specs |
| Intake/air filtering, charge air cooler | 303-12 | 01, 03 (guide C), **11 (torques)** | ✅ specs |
| Electronic engine controls (ECM/sensors) | 303-14 | 01, 04, 07 (ECM connectors/pins), **13 (sensor→PID map, 5-digit DTC cross-reference from all WSM DTC indices)** | ✅ at wiring level |
| Clutch, MT82 gearbox, transfer case | 308 | 01, 03 (guides F, G), 04, **11 (oil capacities/specs, ratios, full torque tables)**, **14 (full overhaul depth: disassembly/assembly, in-vehicle repairs, wear limits)** | ✅ |
| Four-wheel drive systems/indicators | 308-07B | 01, 04, **27 (indicator switch procedures)** | ✅ |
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
| Instrument panel/console | 501-12 | 01, **29 (full procedures)** | ✅ |
| Locks/latches/entry | 501-14 | 01, 04, **29 (17 procedures)** | ✅ |
| Safety belts | 501-20 | 01, **11 (torque table)** | ✅ specs |
| Body repairs, corrosion, water leaks, panels | 501-25–30 | 01, **04 (501-25C diagnosis)**, **11 (dimensions)**, **30 (full repair procedures + corrosion materials)** | ✅ |
| Wiring harnesses/connectors/colours | — (separate pubs) | 07-electrical-wiring.md, **07a (EWD circuit extracts)**, **07b (full ERL pin-out tables)** | ✅ |
| Parts/assemblies with part numbers | — (parts catalogue) | 08, **parts-harvest/ (19 category tables)**, **17 (VIN-filtered for AA790935)**, **33 (supersessions)** | ✅ |
| Battery care/drains | — (JLR 13 65 10_1E) | 09-battery-care.md | ✅ |

## Remaining gaps (with the plan for each)

1. **Torque wrench settings & fluid capacities** — ✅ **CLOSED.** The complete WSM-8935 PDF was supplied locally and every Specification block (torque tables with staged sequences, fluid capacities and specifications, wear limits) is extracted into [11-torques-and-capacities.md](11-torques-and-capacities.md), page-cited. The WSM states no engine oil fill quantity anywhere (fill to dipstick); that figure remains Owner's Handbook data (see gap 5).
2. **Full wire colour↔pin↔circuit tables** — ✅ **CLOSED.** The EWD and ERL PDFs were supplied locally and fully extracted: **07a-wiring-circuit-extracts.md** (all 74 circuit sheets of the LHD EWD JLR 14 46 21_1E with components, fuses/links, grounds, wire colours; plus the 2011-edition differences) and **07b-connector-pin-tables.md** (all 303 ERL connectors, 1,687 pin-out rows — cavity, terminal part number, CSA, colour, circuit, destination — cross-verified between both printings of every ERL page, plus the 72-entry circuit-code index). Limits noted honestly: circuit connectivity is graphic (read the diagrams); 6 index-listed connectors are image-only; per-connector repair-kit tables do not text-extract reliably.
3. **Exploded-view drawings** — ✅ **CLOSED.** A full harvest of the JLR Classic Parts (L316) catalogue now exists locally at `../jlr-classic-parts/`: **559 exploded drawings, including 552 official SVG vector files**, 19 category part tables, and the structured `l316-parts-harvest.json` (drawings, callouts, part numbers, variants, prices, URLs). The official drawings are therefore harvested and preserved locally; a VIN-filtered parts list for this car (A790935) is produced as `docs/17-vin-filtered-parts.md`.
4. **Parts tables for the remaining assemblies** (brakes, suspension, steering, clutch, transmission, cooling, HVAC, engine internals) — ✅ **CLOSED** via the same local harvest: `../jlr-classic-parts/` contains 19 category part tables with every drawing's callout IDs, part numbers, variants and prices, and a VIN-filtered parts list for A790935 is produced as `docs/17-vin-filtered-parts.md`. The QuickFinder PDF remains integrated above for service/consumable assemblies.
5. **Owner-level technical data** — ✅ **CLOSED.** The Owner's Handbook (LRL 10 02 51 801) was downloaded from the corrected mirror URL and fully mined into [19-owners-handbook-data.md](19-owners-handbook-data.md): engine oil fill quantity (7.0 L with filter change — absent from the WSM), complete fuse charts, bulb chart, tyre sizes/pressures, weights, dimensions, engine data, towing, jacking — every table page-cited, with handbook-vs-WSM discrepancies flagged and the 2007-edition caveat recorded.
6. **Water ingress manual** — ✅ **CLOSED.** A scanned copy was supplied locally and OCR'd: the full **Water Ingress Rectification service manual** (hose-test technique, sealant specification, leak-path table, all 25 rectification processes) is extracted into [12-water-ingress-rectification.md](12-water-ingress-rectification.md). The WSM 501-25C diagnosis procedure remains in [04-troubleshooting-guide.md](04-troubleshooting-guide.md).
7. **Dedicated MT82/LT230 overhaul depth** — ✅ **CLOSED.** The full WSM-8935 §308-03 (MT82 gearbox, pp. 644–730) and §308-07A (LT230 transfer case, pp. 730–778) are extracted into [14-mt82-lt230-overhaul.md](14-mt82-lt230-overhaul.md): every Specification block (lubricants, capacities, torque tables with Loctite/Hylomar/new-nut footnotes, the complete LT230 wear-limit/shim data), the component-by-component description and operation, draining/filling, all seven LT230 in-vehicle repairs, the high/low selector rod adjustment, and the complete removal → disassembly (49 steps incl. synchronizers) → assembly (with the hot-air-gun bearing fitting and the 1.2 Nm torque-to-turn check) → installation sequences, with every special tool number and page citation. Illegible spots in the text extraction are flagged in place rather than guessed, and each flagged spot (plus the two procedure-vs-Specification torque discrepancies) is shown as an image extract cropped from the source PDF in the doc's "Flagged source spots" section. (A Ford/Getrag-brand MT82 service document remains outside Land Rover workshop-documentation scope; the WSM procedures above are the official overhaul data for this vehicle.)
8. **Accessories fitting instructions** — out of scope of the workshop documentation for this vehicle (official accessory fitment data lives with JLR Classic Parts).

## Source documents not yet mined to full depth

| Document | Size | Status |
|---|---|---|
| Workshop Manual WSM-8935 full PDF | 80 MB | ✅ supplied locally; Specification blocks fully extracted → docs/11 (remote copy at fuddymuckers blocked to automated access) |
| 2011 ERL JLR 16 25 21_1E | 53 MB | ✅ supplied locally; all 303 connector pin-out tables extracted and cross-verified → 07b |
| LHD/RHD EWD PDFs | 2.4–2.6 MB | LHD 2009 + 2011 supplied locally; 2009 fully extracted → 07a (RHD still remote-blocked; supply for RHD-specific circuits) |
| Owner's Handbook LRL 10 02 51 801 | 7.5 MB | ✅ downloaded (corrected mirror URL, verified 2026-11-29) and fully extracted → docs/19 (gap 5 closed) |
| Battery Care Manual JLR 13 65 10_1E | 191 KB | fully extracted → docs/09 |
| Rimmer QuickFinder Defender 2007-on | PDF | first ~25 pages extracted → docs/08; for full assembly coverage superseded by the JLR Classic Parts harvest below |
| JLR Classic Parts catalogue (L316) | 559 drawings / 552 SVGs | ✅ fully harvested locally → `../jlr-classic-parts/` (19 category part tables + `l316-parts-harvest.json`); VIN-filtered parts list for A790935 → `docs/17-vin-filtered-parts.md` |

## Session-3 update (full-fleet extraction, 2026-11-29)

The remaining extraction depth was closed by parallel agents. Added: **16** (vehicle identity/VIN anchor for SALLDHMS8AA790935), **17** (VIN-filtered parts list, 326/559 drawings apply), **18** (build-record routes), **19** (Owner's Handbook data — gap 5), **20** (complete DTC pinpoint tests, 160 unique codes across all 11 WSM DTC indices), **21–30** (every remaining WSM procedure range at doc-14 depth: engine, engine-aux, fuel/exhaust, brakes, steering, suspension/axles, clutch, HVAC, body/interior, body repair), **31** (83 special tools), **32** (ERL Service Repair Kit tables — 194 connectors), **33** (live supersession chains), **07c** (all 214 EWD circuit sheets of the 2008/2009/2011 LHD editions as indexed images), plus the water-ingress manual's 35 illustrations referenced per process in doc 12, and the parts-harvest tables mirrored into this repo.

Remaining open items — all require the physical car or materials outside Land Rover's publications:
1. **On-car checks** (10-minute, checklist in doc 16): which EWD edition printing matches the harness; which option circuits (Cct codes) the car carries.
2. **Official build record**: obtainable via the British Motor Museum heritage certificate or dealer (routes and links in doc 18). lrworkshop.com is CAPTCHA-blocked to automated access — manual link recorded.
3. **WSM source defects (not extraction failures)**: no crownwheel & pinion setup content exists in §205 despite its TOC headings; the Air Cleaner Element procedure is absent from §303-12's printed body; the Steering Column Lock procedure named in §211-05's TOC is not printed; the Rear Crossmember Panel procedure named in §501-30's contents is missing. All flagged in docs 21–30 — a factory service bulletin or later WSM revision would be needed to fill these.
4. **ERL repair-kit tables** for the 6 image-only connectors (C0007L/R, C0008, C0009, C0011, C0029R) remain PDF-only.
5. **RHD EWD**: dropped as a gap — this vehicle is LHD (VIN position 9 = 8); only LHD publications apply.
