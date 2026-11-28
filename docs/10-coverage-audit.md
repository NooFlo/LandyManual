# Coverage audit — Defender 110 2.4 TDI (2011)

System-by-system map of what this documentation set covers, its source, and what is still outstanding. Goal: full documentation of all systems, parts and assemblies.

Legend: ✅ documented · 🔶 indexed/mapped to the official source but detail not extracted · ❌ gap

## System coverage

| System | WSM section | Documented in | Status |
|---|---|---|---|
| Manual conventions, safety, workshop practices | 100-00 | 05-general-information-and-safety.md | ✅ |
| Identification codes / VIN | 100-01 + parts catalogue | 08-parts-catalogues.md (full VIN decode) | ✅ |
| Jacking, lifting, recovery | 100-02 | 01-workshop-manual-index.md | 🔶 (in WSM) |
| Maintenance schedules | 100-03 + JLR12 63 10_1E | 02-maintenance-schedule.md | ✅ (intervals, A/B, arduous rules) |
| Suspension (front/rear, toe adjustment) | 204 | 01 (index), 03 (task refs), 04 (troubleshooting) | 🔶 (procedures in WSM) |
| Driveline (driveshafts, axles, diffs) | 205 | 01, 04 | 🔶 |
| Brakes incl. ABS/traction | 206 | 01, 02 (4-yr renewal), 03 (guide E), 04, 07 (ABS circuit/pins) | ✅ at guide level; 🔶 torque specs |
| Steering | 211 | 01, 03 (guide J), 04 | 🔶 |
| Engine 2.4 Duratorq-TDCi (mechanical) | 303-00/01 | 01, 03 (guide A), 04 | 🔶 (specs in WSM 303-01) |
| Cooling | 303-03 | 01, 03 (guide D), 04 | 🔶 (capacity in WSM spec) |
| Fuel charging/injectors/turbo | 303-04A/04B | 01, 04 | 🔶 |
| Accessory drive, starting, glow plugs | 303-05/06/07 | 01, 03 (guides H, I), 04 | ✅ at guide level |
| Emission control (EGR) | 303-08 | 01, 04 | 🔶 |
| Intake/air filtering, charge air cooler | 303-12 | 01, 03 (guide C) | 🔶 |
| Electronic engine controls (ECM/sensors) | 303-14 | 01, 04, 07 (ECM connectors/pins) | ✅ at wiring level |
| Clutch, MT82 gearbox, transfer case | 308 | 01, 03 (guides F, G), 04 | ✅ at guide level; 🔶 overhaul depth |
| Four-wheel drive systems/indicators | 308-07B | 01, 04 | 🔶 |
| Exhaust | 309 | 01, 04 | 🔶 |
| Fuel tank/lines/filter | 310 | 01, 03 (guide B), 04 | 🔶 |
| HVAC / A/C | 412 | 01, 04, 07 (circuits) | 🔶 |
| Instruments, horn, clock | 413 | 01, 04, 07 (cluster pins) | 🔶 |
| Battery, charging, generator | 414 | 03 (guide K), 04, 05, **09-battery-care.md** | ✅ |
| Audio/nav/antenna/speakers | 415 | 01, 07 (415-00 circuit) | 🔶 |
| Lighting (exterior/interior) | 417 | 01, 04, 07 (417 circuits incl. trailer socket) | 🔶 |
| Module communications (CAN, diagnostic socket) | 418-00 | 07 (418-00 circuit) | 🔶 |
| Anti-theft (active/passive, PATS) | 419 | 01, 04, 07 | 🔶 |
| Body closures, trim, seats, glazing | 501-03/05/09/10/11 | 01, 04 | 🔶 |
| Wipers/washers | 501-16 | 01, **08 (part numbers)**, 07 (circuit) | ✅ |
| Instrument panel/console | 501-12 | 01 | 🔶 |
| Locks/latches/entry | 501-14 | 01, 04 | 🔶 |
| Safety belts | 501-20 | 01 | 🔶 |
| Body repairs, corrosion, water leaks, panels | 501-25–30 | 01, 04 | 🔶 |
| Wiring harnesses/connectors/colours | — (separate pubs) | 07-electrical-wiring.md | ✅ (notation, colour codes, key pins; full pin-tables in EWD PDFs) |
| Parts/assemblies with part numbers | — (parts catalogue) | 08-parts-catalogues.md | ✅ framework + first assemblies; 🔶 remaining assemblies |
| Battery care/drains | — (JLR 13 65 10_1E) | 09-battery-care.md | ✅ |

## Remaining gaps (with the plan for each)

1. **Torque wrench settings & fluid capacities** (❌ the most important gap for mechanical work). They live only in the per-section **Specification blocks of WSM-8935**. The hosted full WSM PDF (68 MB) and the 2011 ERL (53 MB) exceed the text-extraction size limit, and the preview mirrors only expose the first ~24 pages. **Fix:** supply the WSM PDF in the repo (or split per-section PDFs) and I will extract every Specification block into a dedicated torque/capacities document.
2. **Full wire colour↔pin↔circuit tables** (🔶). The LHD/RHD EWD PDFs are extractable, but each fetch returns only the first ~25 pages. **Fix:** targeted follow-ups per circuit on request (e.g. "lighting", "engine controls"), or supply the PDFs for full extraction.
3. **Exploded-view drawings** (🔶). The drawings are images in JLR Classic Parts (L316) / Microcat — catalogued and linked in 08, but not reproducible as text. Every assembly's callout IDs and part numbers are reachable there.
4. **Parts tables for the remaining assemblies** (brakes, suspension, steering, clutch, transmission, cooling, HVAC, engine internals) — 🔶. The QuickFinder PDF extraction limit currently reaches the wipers/washers section. Targeted continuation possible.
5. **Owner-level technical data** — engine power/torque figures, weights, dimensions, fuse specification chart, bulb chart (🔶). These are in the Owner's Handbook (LRL 10 02 51 801) chapters "Technical specifications" (pp. 94, 116, 126–128) and "Fuse specification chart" (p. 118) — beyond the current extraction window; the handbook is hosted and linked in 06-references.
6. **Water ingress manual** (❌ remote copy blocked) — however, WSM 501-25C *Body Repairs — Water Leaks* covers leak diagnosis and is indexed in 01.
7. **Dedicated MT82/LT230 overhaul depth** (🔶) — the WSM covers MT82 R&I, in-vehicle repair and full disassembly/assembly incl. synchronizers (308-03) and the LT230-style transfer case (308-07A). If deeper unit overhaul data is wanted, the MT82 is a Getrag unit shared with the Ford Transit; dedicated Ford overhaul literature exists but is outside the Land Rover workshop documentation.
8. **Accessories fitting instructions** — out of scope of the workshop documentation for this vehicle (official accessory fitment data lives with JLR Classic Parts).

## Source documents not yet mined to full depth

| Document | Size | Status |
|---|---|---|
| Workshop Manual WSM-8935 full PDF (fuddymuckers MY12 copy) | 68 MB | exceeds extraction limit |
| 2011 ERL JLR 16 25 21_1E | 53 MB | exceeds extraction limit |
| LHD/RHD EWD PDFs | 2.4–2.6 MB | partially extracted (first ~25 pages each) |
| Owner's Handbook LRL 10 02 51 801 | 7.2 MB | TOC + first chapters extracted |
| Battery Care Manual JLR 13 65 10_1E | 191 KB | fully extracted → docs/09 |
| Rimmer QuickFinder Defender 2007-on | PDF | first ~25 pages extracted → docs/08 |
