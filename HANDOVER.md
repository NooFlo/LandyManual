# Handover — Defender 110 Station Wagon 2.4 TDI (2010 MY) documentation, gap-closure session

This document hands the project to a local session whose goal is to close every gap listed in [docs/10-coverage-audit.md](docs/10-coverage-audit.md), starting with Gap 1 (torque wrench settings and fluid capacities).

## 1. Project context and rules

- **Vehicle:** Land Rover Defender 110 Station Wagon (5-door), **2010 model year**, LHD, VIN **SALLDHMS8AA790935** — model-year code `A` (2010), engine code `S` (2.4 EU4), VIN position 9 = `8` = LHD 6-speed manual; 2.4L Duratorq-TDCi HPCR "Puma", 6-speed MT82, permanent 4WD — see [docs/08-parts-catalogues.md](docs/08-parts-catalogues.md).
- **Sourcing rule (hard):** all vehicle information must come from the official Land Rover workshop documentation (the publications in [docs/00-sources.md](docs/00-sources.md) plus the wiring/battery/parts publications listed below). No forums, no third-party guides, no model memory.
- **Honesty rule (hard):** never invent a torque value, capacity, pin assignment or part number. If it can't be extracted, write "refer to WSM section X Specification" and say so in the doc. Every extracted fact should be traceable to a publication.
- **Repo:** `NooFlo/LandyManual`, GitHub delivery via existing draft **PR #1** on branch `vibe/defender-24-tdi-docs-382c66`. Continue committing and pushing to that same branch (update the PR in place; never delete the branch). `gh` CLI is authenticated. No PR template in the repo.

## 2. Current state (17 docs)

| File | Content |
|---|---|
| README.md | Documentation index |
| docs/00-sources.md | Source publications + extraction/honesty notes |
| docs/01-workshop-manual-index.md | Complete WSM-8935 section/procedure index |
| docs/02-maintenance-schedule.md | Official service intervals (JLR12 63 10_1E) |
| docs/03-step-by-step-service-guides.md | Task guides mapped to WSM sections |
| docs/04-troubleshooting-guide.md | Symptom → system → WSM Diagnosis map |
| docs/05-general-information-and-safety.md | WSM 100-00 extraction |
| docs/06-references.md | External references incl. lrworkshop.com (blocked) |
| docs/07-electrical-wiring.md | EWD publications, colour codes, connector/pin notation, key pins |
| docs/08-parts-catalogues.md | JLR Classic Parts L316, VIN decode, extracted part numbers |
| docs/09-battery-care.md | Battery Care Manual (JLR 13 65 10_1E) full extraction |
| docs/10-coverage-audit.md | System coverage map + the gap list (target of this session) |
| docs/11-torques-and-capacities.md | **NEW (gap-closure session):** every WSM-8935 Specification block — torque tables with staged sequences, fluid capacities/specifications, wear limits, page-cited |
| docs/07a-wiring-circuit-extracts.md | **NEW (gap-2 session):** all 74 circuit sheets of the LHD EWD 2009 + 2011-edition differences |
| docs/07b-connector-pin-tables.md | **NEW (gap-2 session):** all 303 ERL connectors, 1,687 pin-out rows, circuit-code index; cross-verified between both printings of every page |
| docs/12-water-ingress-rectification.md | **NEW (gap-2 session):** the dedicated Water Ingress service manual (OCR'd), 25 rectification processes |
| docs/13-obd-port-and-ultragauge.md | OBD port pin-out, scan-tool data, DTC cross-reference, UltraGauge setup |
| docs/14-mt82-lt230-overhaul.md | **NEW (gap-7 session):** full WSM §308-03 (MT82) + §308-07A (LT230) unit-depth extraction — specs, wear limits, component descriptions, all in-vehicle repairs, removal/disassembly/assembly incl. synchronizers, special tools, page-cited |

**Gap-closure session update:** the complete WSM-8935 PDF (80 MB, 1212 pages) was supplied locally and text-extracted. Gap 1 is CLOSED (docs/11); the WSM 501-25C water-leak diagnosis (Gap 6) is extracted into docs/04; WSM 100-02 jacking/lifting/recovery is extracted into docs/05.

**Gap-2 session update:** the two LHD EWDs and the 2011 ERL were supplied locally. Gap 2 is CLOSED (docs/07a + 07b, independent verification applied); Gap 6 is now fully closed with the dedicated Water Ingress manual (docs/12, OCR'd from the scanned copy). Remaining blocked: Gap 3 (exploded parts drawings — JLR Classic Parts remains the source; no parts-catalogue PDF supplied), Gap 4 (remaining parts tables — QuickFinder/Rimmer PDF still remote-blocked), Gap 5 (Owner's Handbook — supply the PDF locally to close). The RHD EWD is also still remote-blocked (LHD used here).
| docs/.vibe tool-results | (if present) OCR/extraction working data — do not commit |

## 3. Master source list (verified reachable, with extraction behaviour)

Web tooling in the sandbox: `web_fetch` (HTML→markdown; works on many PDFs, returns roughly the first 20–25 pages of a PDF before truncating; cannot paginate or offset into a PDF) and `web_search`. Bash/curl and the code-interpreter have **no internet**. Sites behind Cloudflare CAPTCHAs (lrworkshop.com, scribd, slideshare, defender2.net gallery, amicale-lr.ch, landroverweb PDFs) are blocked — do not retry them.

| Publication | Hosted at | Extraction status |
|---|---|---|
| **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)** — primary source for Gap 1 | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_MY12_Workshop_Manual.pdf` (68 MB) | **Fails: exceeds size limit.** Text mirror `https://pdfcoffee.com/land-rover-24l-td4-puma-duratorq-3-pdf-free.html` extracts but only pages ~20–24 (TOC + general info) |
| EWD RHD JLR 13 30 10_2E (VIN 751063>) | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-13-30-10-2E-200808_Defender_RHD_Electrical_Wiring_Diagrams.pdf` | Extracts; first ~22 pages mined (ABS, starting, engine controls, climate, cluster, horn) |
| EWD LHD JLR 14 46 21_1E (VIN 760595>) | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-14-46-21-1E-200903__Electrical_Wiring_Diagrams_LHD_VIN_760595_on_1M.pdf` | Extracts; similar depth |
| EWD LHD 2011 JLR 16 26 21_1E (VIN 412051>) | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-16-26-21-1E-2011_Defender_Electric_Wiring_Diagrams_LHD_VIN_412051_On.pdf` | Not yet attempted (2.5 MB — should extract) |
| **ERL 2011 JLR 16 25 21_1E** (connector views/pin layouts/repair kits) | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-16-25-21-1E-2011_Defender_VIN_412051_On_Electrical_Reference_Library_1a.pdf` (53 MB) | **Fails: exceeds size limit** |
| Owner's Handbook LRL 10 02 51 801 (2007) | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_LRL-10-02-51-801_Defender_Owner's_Handbook.pdf` (7.2 MB) | Extracts; TOC + chapters to ~p. 21 mined. **Specs live pp. 39 (bulbs), 64 (transmission), 71 (fuel), 94 (fluids), 116 (tyres), 118 (fuses), 126–128 (engine/weights/dimensions)** |
| Battery Care Manual JLR 13 65 10_1E | `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR13-65-10-1E-2008_Battery_Care_Manuel__Edition_1.pdf` | Fully extracted → docs/09 |
| Rimmer QuickFinder Defender 2007-on Ed. 2.1 (parts) | `https://rimmerbros.com/images/PDFs/Defender_07_Catalogue_2018_new.pdf` | Extracts; first ~25 pages mined (service kits, filtration, wipers, washers) |
| Full fuddymuckers document index | `https://www.fuddymuckers.co.uk/rtfm/Defender/` | Fetched (see docs/08 for other catalogues hosted there) |
| JLR Classic Parts (L316 exploded diagrams) | `https://parts.jaguarlandroverclassic.com/parts/index/hierarchy/id/10/brand/land-rover/` | Fetchable (text hierarchy); diagrams are images |
| Older WSM 1997 / 1993, 300Tdi etc. | fuddymuckers index | Only for cross-reference; NOT valid for Puma-specific parts |

## 4. Task 1 (primary) — close Gap 1: torque settings and fluid capacities

**Goal:** a new `docs/11-torques-and-capacities.md` containing, per WSM section, the Specification-block values: torque wrench settings (with stages/angles where staged), fluid capacities, fluid specifications, and key wear limits.

**Problem:** the authoritative WSM-8935 PDF (68 MB) cannot be text-extracted by `web_fetch` (size limit), and mirrors expose only the first ~24 pages.

**Approach, in order of preference:**
1. **If the full WSM PDF is present locally in the repo/workspace (ask the user, or check `/workspace` for supplied files):** use the `ocr_document` tool on it (or on per-section PDF splits) and mine every Specification block. This is the reliable path.
2. **Else try alternative text mirrors of WSM-8935** — search for and attempt hosts of the same manual (e.g. other "Defender MY07 workshop manual complete" text mirrors). Any mirror that exposes deep pages works; note new working URLs in docs/00-sources.md.
3. **Else mine the Owner's Handbook extraction window:** `web_fetch` on the handbook reaches roughly pages 1–21 per call. The needed chapters (94, 116, 118, 126–128) are deeper — try fetching and observe how far the window reaches; if unreachable, record it as blocked.
4. **Fallback (honest):** leave `docs/11-torques-and-capacities.md` as a scaffold that names, for every job, the exact WSM section holding its Specification block (this list already exists across docs/03), and clearly state that values must be read from the WSM.

**Do not** under any circumstances populate torque or capacity numbers from memory, other vehicles, or non-official sources.

**Suggested section ordering for the torques doc:** 204 (suspension/steering fasteners), 205 (axle/driveline), 206 (brakes — including wheel nut torque), 211 (steering), 303-01 (engine, oil capacity, head bolts staged sequence), 303-03 (cooling, coolant capacity/spec), 303-04A/B (fuel/turbo), 303-05 (belt tension), 308-01/02/03 (clutch, MT82 oil capacity/spec), 308-07A (transfer case oil), 310 (fuel tank capacity), 414 (battery), 204-04 (tyres).

## 5. Tasks 2–8 — remaining gaps

- **Gap 2 (EWD pin/colour tables):** the needed free downloadable PDFs are confirmed: RHD EWD `DEF_JLR-13-30-10-2E-200808_...pdf`, LHD EWD `DEF_JLR-14-46-21-1E-200903_...pdf` and the **2011 LHD EWD `DEF_JLR-16-26-21-1E-2011_...pdf` — verified extractable and the richest: it prints per-wire colour, cross-section AND length** (format `colour,CSA,length`, e.g. `W,4.0D,140`), plus updated 2011 content (glow plug ECU D140, EGT sensors, junction boxes C3766/C3767, ECM C0872 with 50+ pins). Extraction window reached p. 16 of ~67 in one fetch; deeper circuits (414-01 power/ground distribution, lighting, anti-theft, window lift, wipers, seats) lie beyond the window. Do targeted per-circuit follow-ups; the dokumen.tips text mirror is bot-blocked (do not retry). Extend `docs/07-electrical-wiring.md` or add `docs/07a-wiring-circuit-extracts.md`.
- **Gap 3 (exploded drawings): investigated — there is NO freely downloadable official PDF parts catalogue for the L316 Puma Defender.** The official exploded drawings live in Microcat-based JLR Classic Parts as interactive diagrams. Closure strategy recorded in docs/08 §4a: (1) crawl the JLR Classic Parts assembly tree per category — the hierarchy pages ARE fetchable (URL pattern `.../parts/index/hierarchy/id/<model.category[.subcat]>/brand/land-rover/`; verified: Axles & Suspension `10.55838`, Front Axle `10.55838.56333`, Body & Chassis `10.55839`, Chassis `…56339`; each page lists the exploded-drawing groups with VIN markers, e.g. Front Axle → Case Assembly, CWP 2/4-pin, Differential, Drive Shafts, Axle Assembly 90/110/130, Hub, Swivel Pin Housing — the per-part tables are JS-rendered, so the local session with a real browser/JS rendering should harvest them); (2) free downloadable PDFs: Rimmer QuickFinder (integrated), landrover-club.net id=518 "defender 90 110 parts catalogue" 33.6 MB tagged L316 (bot-blocked, works in a human browser — verify contents on download), Rovers North 2016 Parts Guide (NAS-era caveat). Do not retry the bot-blocked URLs from the sandbox.
- **Gap 4 (parts tables):** the QuickFinder PDF truncates after ~25 pages. Attempt the older edition at `https://rimmerbros.com/images/PDFs/Defender_07_Catalogue_2018_new.pdf` alternatives (e.g. `Defender.pdf` on rimmerbros for pre-2007 — not valid for Puma-specific parts) and other open PDF parts sources for the Puma (search "Defender Puma parts list pdf"); extend `docs/08` tables only with genuine Land Rover part numbers.
- **Gap 5 (owner-level data):** try to reach the Owner's Handbook chapters listed above; if the window is too shallow, mark blocked and rely on Gap 1's WSM data instead (prefer workshop documentation anyway).
- **Gap 6 (water ingress):** remote copy blocked; WSM 501-25C covers diagnosis — attempt alternative hosted copies of the Defender Water Ingress Manual; if none reachable, close as "covered by WSM 501-25C reference".
- **Gap 7 (MT82/LT230 overhaul): ✅ CLOSED (gap-7 session).** The full WSM §308-03 (MT82, pp. 644–730) and §308-07A (LT230, pp. 730–778) are extracted into `docs/14-mt82-lt230-overhaul.md` — specs, wear limits, component descriptions, every procedure and special tool, page-cited. A Ford/Getrag-brand MT82 service document remains outside Land Rover workshop-documentation scope; the WSM procedures are the official overhaul data for this vehicle.
- **Gap 8 (accessories):** out of scope; no action.

When done, update `docs/10-coverage-audit.md` statuses (✅/🔶/❌) and this HANDOVER's "Current state" table.

## 6. Workflow conventions for this session

1. Branch: continue on `vibe/defender-24-tdi-docs-382c66` (PR #1). `git -C /workspace/github__NooFlo__LandyManual` for all commands. Commit per completed gap; push; PR updates automatically.
2. New docs numbered `docs/11-…` onward; update `README.md` index table and, where relevant, `docs/00-sources.md` and `docs/10-coverage-audit.md`.
3. Cite the source publication for every extracted table (e.g. "WSM-8935 §303-01 Specification").
4. Keep the same tone/format: Markdown tables, `##` headings, WSM section references as the primary navigation key.
5. Safety-critical caveat stays in the README and torques doc: dealer work for steering/brakes/suspension/SRS; torque wrench settings must be adhered to.
6. If a fetch fails with "site blocked automated access… Do not retry this URL", respect it and move to another source.

## 7. Definition of done for this session

- `docs/11-torques-and-capacities.md` exists, populated from extracted WSM data (or, if extraction is impossible, an honest scaffold + a clear request to the user for the WSM PDF).
- Gaps 2–6 either closed with extracted content or explicitly closed-out with the blocker recorded in `docs/10-coverage-audit.md`.
- All changes pushed to the PR branch; PR #1 updated; user informed of what closed and what remains blocked.

## 8. Session-3 update (full-fleet extraction, 2026-11-29)

Vehicle re-anchored to the actual car: **2010 MY Defender 110 5-door Station Wagon, LHD, VIN SALLDHMS8AA790935** (was mislabelled 2011). Parallel agents closed every remaining extraction gap: docs 16 (vehicle identity), 17 (VIN-filtered parts, 326/559 drawings), 18 (build-record routes), 19 (Owner's Handbook — gap 5 closed, engine oil fill 7.0 L), 20 (all DTC pinpoint tests), 21–30 (every remaining WSM procedure range at doc-14 depth), 31 (special tools), 32 (ERL repair kits), 33 (live supersession chains), 07c (214 EWD sheet images), water-ingress illustrations referenced in doc 12, parts-harvest/ mirrored into the repo. Remaining open items are listed in docs/10 §"Session-3 update" — all need the physical car or non-LR sources. The RHD EWD "gap" is dropped: the car is LHD.
