# Wiring diagram images — Defender (LHD) EWD, three applicable editions

The circuit sheets of the Defender (LHD) Electrical Wiring Diagrams are **drawings** — the text
extracts in [07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md) list the component,
fuse and connector labels but cannot reproduce the wire routes. This page indexes a PNG rendering of
**every circuit sheet** of all three LHD EWD editions that cover this vehicle, so each drawing can be
viewed alongside its text extract.

**Applicability.** This vehicle, VIN SALLDHMS8AA790935 (serial **790935**), is inside the VIN range
of all three LHD editions (751063 >, 760595 >, 412051 >). The ranges overlap because each edition
belongs to its own model-year serial sequence; which edition's harness this individual car carries
is settled by the on-car checklist in [16-vehicle-identity.md](16-vehicle-identity.md) §3 — until
then, trace circuits from the 2009 sheets and check the 2011 differences noted at the end of
[07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md).

**Render method.** `pdftoppm -png -r 150` on each edition PDF, circuit sheets only (the front
matter — cover, preface, contents, abbreviations, "using this publication" — is not re-rendered
here; it is already extracted as text in the source dumps). No rendered page exceeded 400 KB, so
the 150 dpi setting was kept for all three editions (largest single PNG ≈ 286 KB).

**Mapping method.** Sheet numbers are the ones *printed on each sheet*: every circuit sheet carries
a footer `(sheet nn / total) page-number`. The mapping PDF page → WSM section + sheet number +
printed page was extracted from the `pdftotext -layout` text dumps of each edition (the existing
dumps for 2009/2011, regenerated here byte-identical; a fresh `pdftotext -layout` run for the 2008
edition, which was downloaded for this task). No sheet number was inferred by counting.

**File naming.** `SECTION_section-name[_subsection]_sheet-nn-of-mm_pPP.png`, where `PP` is the PDF
page number in the source PDF (the printed footer page is in the table below). Example:
`206-09_anti-lock-control_sheet-01-of-02_p09.png` = 2009 edition, WSM section 206-09, sheet 1
of 2, PDF page 9 (printed footer page 5).

**2008 vs 2009 content.** The 2008 and 2009 books have an identical section/sheet structure (same
74 sheets, same printed footer pages 5–78). A text-level diff of the two dumps shows only
sub-character layout offsets on the circuit sheets plus the cover/footer changes (VIN range,
publication number, © year) — no sheet-level wiring change is visible in the text layer.

---

## Edition 2008 — JLR 13 30 21_2E, 08 2008 (2nd edition)

Source PDF: `DEF_JLR-13-30-21-2E-200808_Electrical_Wiring_Diagrams_Defender_LHD_VIN_751063_On.pdf` · printed range: **Defender LHD, VIN 751063 >** · circuit sheets: **74** ·
PDF pages 9–82, printed footer pages 5–78.

Applicable to this car: serial 790935 > 751063.

| WSM section | Sheet | Subsection printed on sheet | Image (relative to `docs/`) | PDF p. | Printed p. |
|---|---|---|---|---|---|
| 206-09 | sheet 01 of 02 | — | [`07a-images/ewd-2008/206-09_anti-lock-control_sheet-01-of-02_p09.png`](07a-images/ewd-2008/206-09_anti-lock-control_sheet-01-of-02_p09.png) | 9 | 5 |
| 206-09 | sheet 02 of 02 | — | [`07a-images/ewd-2008/206-09_anti-lock-control_sheet-02-of-02_p10.png`](07a-images/ewd-2008/206-09_anti-lock-control_sheet-02-of-02_p10.png) | 10 | 6 |
| 303-06 | sheet 01 of 02 | Starting and charging - D4 | [`07a-images/ewd-2008/303-06_starting-system_starting-and-charging-d4_sheet-01-of-02_p11.png`](07a-images/ewd-2008/303-06_starting-system_starting-and-charging-d4_sheet-01-of-02_p11.png) | 11 | 7 |
| 303-06 | sheet 02 of 02 | Starting and charging - D4 | [`07a-images/ewd-2008/303-06_starting-system_starting-and-charging-d4_sheet-02-of-02_p12.png`](07a-images/ewd-2008/303-06_starting-system_starting-and-charging-d4_sheet-02-of-02_p12.png) | 12 | 8 |
| 303-14 | sheet 01 of 04 | D4 | [`07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-01-of-04_p13.png`](07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-01-of-04_p13.png) | 13 | 9 |
| 303-14 | sheet 02 of 04 | D4 | [`07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-02-of-04_p14.png`](07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-02-of-04_p14.png) | 14 | 10 |
| 303-14 | sheet 03 of 04 | D4 | [`07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-03-of-04_p15.png`](07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-03-of-04_p15.png) | 15 | 11 |
| 303-14 | sheet 04 of 04 | D4 | [`07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-04-of-04_p16.png`](07a-images/ewd-2008/303-14_electronic-engine-controls_d4_sheet-04-of-04_p16.png) | 16 | 12 |
| 412-01 | sheet 01 of 02 | — | [`07a-images/ewd-2008/412-01_climate-control_sheet-01-of-02_p17.png`](07a-images/ewd-2008/412-01_climate-control_sheet-01-of-02_p17.png) | 17 | 13 |
| 412-01 | sheet 02 of 02 | — | [`07a-images/ewd-2008/412-01_climate-control_sheet-02-of-02_p18.png`](07a-images/ewd-2008/412-01_climate-control_sheet-02-of-02_p18.png) | 18 | 14 |
| 412-02 | sheet 01 of 01 | Windshield heater | [`07a-images/ewd-2008/412-02_auxiliary-climate-control_windshield-heater_sheet-01-of-01_p19.png`](07a-images/ewd-2008/412-02_auxiliary-climate-control_windshield-heater_sheet-01-of-01_p19.png) | 19 | 15 |
| 412-02 | sheet 01 of 01 | Rear window heater | [`07a-images/ewd-2008/412-02_auxiliary-climate-control_rear-window-heater_sheet-01-of-01_p20.png`](07a-images/ewd-2008/412-02_auxiliary-climate-control_rear-window-heater_sheet-01-of-01_p20.png) | 20 | 16 |
| 412-02 | sheet 01 of 01 | Non air conditioning | [`07a-images/ewd-2008/412-02_auxiliary-climate-control_non-air-conditioning_sheet-01-of-01_p21.png`](07a-images/ewd-2008/412-02_auxiliary-climate-control_non-air-conditioning_sheet-01-of-01_p21.png) | 21 | 17 |
| 413-00 | sheet 01 of 02 | — | [`07a-images/ewd-2008/413-00_instrument-cluster-and-panel-illumination_sheet-01-of-02_p22.png`](07a-images/ewd-2008/413-00_instrument-cluster-and-panel-illumination_sheet-01-of-02_p22.png) | 22 | 18 |
| 413-00 | sheet 02 of 02 | — | [`07a-images/ewd-2008/413-00_instrument-cluster-and-panel-illumination_sheet-02-of-02_p23.png`](07a-images/ewd-2008/413-00_instrument-cluster-and-panel-illumination_sheet-02-of-02_p23.png) | 23 | 19 |
| 413-01 | sheet 01 of 03 | — | [`07a-images/ewd-2008/413-01_instrument-cluster_sheet-01-of-03_p24.png`](07a-images/ewd-2008/413-01_instrument-cluster_sheet-01-of-03_p24.png) | 24 | 20 |
| 413-01 | sheet 02 of 03 | — | [`07a-images/ewd-2008/413-01_instrument-cluster_sheet-02-of-03_p25.png`](07a-images/ewd-2008/413-01_instrument-cluster_sheet-02-of-03_p25.png) | 25 | 21 |
| 413-01 | sheet 03 of 03 | — | [`07a-images/ewd-2008/413-01_instrument-cluster_sheet-03-of-03_p26.png`](07a-images/ewd-2008/413-01_instrument-cluster_sheet-03-of-03_p26.png) | 26 | 22 |
| 413-06 | sheet 01 of 01 | — | [`07a-images/ewd-2008/413-06_horn_sheet-01-of-01_p27.png`](07a-images/ewd-2008/413-06_horn_sheet-01-of-01_p27.png) | 27 | 23 |
| 413-07 | sheet 01 of 01 | — | [`07a-images/ewd-2008/413-07_clock_sheet-01-of-01_p28.png`](07a-images/ewd-2008/413-07_clock_sheet-01-of-01_p28.png) | 28 | 24 |
| 414-01 | sheet 01 of 05 | Header joints | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-01-of-05_p29.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-01-of-05_p29.png) | 29 | 25 |
| 414-01 | sheet 02 of 05 | Header joints | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-02-of-05_p30.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-02-of-05_p30.png) | 30 | 26 |
| 414-01 | sheet 03 of 05 | Header joints | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-03-of-05_p31.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-03-of-05_p31.png) | 31 | 27 |
| 414-01 | sheet 04 of 05 | Header joints | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-04-of-05_p32.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-04-of-05_p32.png) | 32 | 28 |
| 414-01 | sheet 05 of 05 | Header joints | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-05-of-05_p33.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_header-joints_sheet-05-of-05_p33.png) | 33 | 29 |
| 414-01 | sheet 01 of 06 | Battery junction box | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-01-of-06_p34.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-01-of-06_p34.png) | 34 | 30 |
| 414-01 | sheet 02 of 06 | Battery junction box | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-02-of-06_p35.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-02-of-06_p35.png) | 35 | 31 |
| 414-01 | sheet 03 of 06 | Battery junction box | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-03-of-06_p36.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-03-of-06_p36.png) | 36 | 32 |
| 414-01 | sheet 04 of 06 | Battery junction box | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-04-of-06_p37.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-04-of-06_p37.png) | 37 | 33 |
| 414-01 | sheet 05 of 06 | Battery junction box | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-05-of-06_p38.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-05-of-06_p38.png) | 38 | 34 |
| 414-01 | sheet 06 of 06 | Battery junction box | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-06-of-06_p39.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_battery-junction-box_sheet-06-of-06_p39.png) | 39 | 35 |
| 414-01 | sheet 01 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-01-of-08_p40.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-01-of-08_p40.png) | 40 | 36 |
| 414-01 | sheet 02 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-02-of-08_p41.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-02-of-08_p41.png) | 41 | 37 |
| 414-01 | sheet 03 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-03-of-08_p42.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-03-of-08_p42.png) | 42 | 38 |
| 414-01 | sheet 04 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-04-of-08_p43.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-04-of-08_p43.png) | 43 | 39 |
| 414-01 | sheet 05 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-05-of-08_p44.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-05-of-08_p44.png) | 44 | 40 |
| 414-01 | sheet 06 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-06-of-08_p45.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-06-of-08_p45.png) | 45 | 41 |
| 414-01 | sheet 07 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-07-of-08_p46.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-07-of-08_p46.png) | 46 | 42 |
| 414-01 | sheet 08 of 08 | Splices | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-08-of-08_p47.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_splices_sheet-08-of-08_p47.png) | 47 | 43 |
| 414-01 | sheet 01 of 06 | Ground distribution | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-01-of-06_p48.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-01-of-06_p48.png) | 48 | 44 |
| 414-01 | sheet 02 of 06 | Ground distribution | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-02-of-06_p49.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-02-of-06_p49.png) | 49 | 45 |
| 414-01 | sheet 03 of 06 | Ground distribution | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-03-of-06_p50.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-03-of-06_p50.png) | 50 | 46 |
| 414-01 | sheet 04 of 06 | Ground distribution | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-04-of-06_p51.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-04-of-06_p51.png) | 51 | 47 |
| 414-01 | sheet 05 of 06 | Ground distribution | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-05-of-06_p52.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-05-of-06_p52.png) | 52 | 48 |
| 414-01 | sheet 06 of 06 | Ground distribution | [`07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-06-of-06_p53.png`](07a-images/ewd-2008/414-01_battery-mounting-and-cables_ground-distribution_sheet-06-of-06_p53.png) | 53 | 49 |
| 415-00 | sheet 01 of 01 | — | [`07a-images/ewd-2008/415-00_information-and-entertainment-system_sheet-01-of-01_p54.png`](07a-images/ewd-2008/415-00_information-and-entertainment-system_sheet-01-of-01_p54.png) | 54 | 50 |
| 417-01 | sheet 01 of 02 | Rear fog guard lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-01-of-02_p55.png`](07a-images/ewd-2008/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-01-of-02_p55.png) | 55 | 51 |
| 417-01 | sheet 02 of 02 | Rear fog guard lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-02-of-02_p56.png`](07a-images/ewd-2008/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-02-of-02_p56.png) | 56 | 52 |
| 417-01 | sheet 01 of 03 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2008/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-01-of-03_p57.png`](07a-images/ewd-2008/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-01-of-03_p57.png) | 57 | 53 |
| 417-01 | sheet 02 of 03 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2008/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-02-of-03_p58.png`](07a-images/ewd-2008/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-02-of-03_p58.png) | 58 | 54 |
| 417-01 | sheet 03 of 03 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2008/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-03-of-03_p59.png`](07a-images/ewd-2008/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-03-of-03_p59.png) | 59 | 55 |
| 417-01 | sheet 01 of 02 | Trailer socket | [`07a-images/ewd-2008/417-01_exterior-lighting_trailer-socket_sheet-01-of-02_p60.png`](07a-images/ewd-2008/417-01_exterior-lighting_trailer-socket_sheet-01-of-02_p60.png) | 60 | 56 |
| 417-01 | sheet 02 of 02 | Trailer socket | [`07a-images/ewd-2008/417-01_exterior-lighting_trailer-socket_sheet-02-of-02_p61.png`](07a-images/ewd-2008/417-01_exterior-lighting_trailer-socket_sheet-02-of-02_p61.png) | 61 | 57 |
| 417-01 | sheet 01 of 03 | Stop and reverse lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-01-of-03_p62.png`](07a-images/ewd-2008/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-01-of-03_p62.png) | 62 | 58 |
| 417-01 | sheet 02 of 03 | Stop and reverse lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-02-of-03_p63.png`](07a-images/ewd-2008/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-02-of-03_p63.png) | 63 | 59 |
| 417-01 | sheet 03 of 03 | Stop and reverse lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-03-of-03_p64.png`](07a-images/ewd-2008/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-03-of-03_p64.png) | 64 | 60 |
| 417-01 | sheet 01 of 01 | Headlamp levelling | [`07a-images/ewd-2008/417-01_exterior-lighting_headlamp-levelling_sheet-01-of-01_p65.png`](07a-images/ewd-2008/417-01_exterior-lighting_headlamp-levelling_sheet-01-of-01_p65.png) | 65 | 61 |
| 417-01 | sheet 01 of 03 | Head/Side lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_head-side-lamps_sheet-01-of-03_p66.png`](07a-images/ewd-2008/417-01_exterior-lighting_head-side-lamps_sheet-01-of-03_p66.png) | 66 | 62 |
| 417-01 | sheet 02 of 03 | Head/Side lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_head-side-lamps_sheet-02-of-03_p67.png`](07a-images/ewd-2008/417-01_exterior-lighting_head-side-lamps_sheet-02-of-03_p67.png) | 67 | 63 |
| 417-01 | sheet 03 of 03 | Head/Side lamps | [`07a-images/ewd-2008/417-01_exterior-lighting_head-side-lamps_sheet-03-of-03_p68.png`](07a-images/ewd-2008/417-01_exterior-lighting_head-side-lamps_sheet-03-of-03_p68.png) | 68 | 64 |
| 417-02 | sheet 01 of 02 | — | [`07a-images/ewd-2008/417-02_interior-lighting_sheet-01-of-02_p69.png`](07a-images/ewd-2008/417-02_interior-lighting_sheet-01-of-02_p69.png) | 69 | 65 |
| 417-02 | sheet 02 of 02 | — | [`07a-images/ewd-2008/417-02_interior-lighting_sheet-02-of-02_p70.png`](07a-images/ewd-2008/417-02_interior-lighting_sheet-02-of-02_p70.png) | 70 | 66 |
| 418-00 | sheet 01 of 01 | Diagnostic socket | [`07a-images/ewd-2008/418-00_module-communications-network_diagnostic-socket_sheet-01-of-01_p71.png`](07a-images/ewd-2008/418-00_module-communications-network_diagnostic-socket_sheet-01-of-01_p71.png) | 71 | 67 |
| 419-01 | sheet 01 of 03 | Active | [`07a-images/ewd-2008/419-01_anti-theft-system_active_sheet-01-of-03_p72.png`](07a-images/ewd-2008/419-01_anti-theft-system_active_sheet-01-of-03_p72.png) | 72 | 68 |
| 419-01 | sheet 02 of 03 | Active | [`07a-images/ewd-2008/419-01_anti-theft-system_active_sheet-02-of-03_p73.png`](07a-images/ewd-2008/419-01_anti-theft-system_active_sheet-02-of-03_p73.png) | 73 | 69 |
| 419-01 | sheet 03 of 03 | Active | [`07a-images/ewd-2008/419-01_anti-theft-system_active_sheet-03-of-03_p74.png`](07a-images/ewd-2008/419-01_anti-theft-system_active_sheet-03-of-03_p74.png) | 74 | 70 |
| 419-01 | sheet 01 of 01 | Passive | [`07a-images/ewd-2008/419-01_anti-theft-system_passive_sheet-01-of-01_p75.png`](07a-images/ewd-2008/419-01_anti-theft-system_passive_sheet-01-of-01_p75.png) | 75 | 71 |
| 501-10 | sheet 01 of 01 | Heated - front | [`07a-images/ewd-2008/501-10_seating_heated-front_sheet-01-of-01_p76.png`](07a-images/ewd-2008/501-10_seating_heated-front_sheet-01-of-01_p76.png) | 76 | 72 |
| 501-11 | sheet 01 of 01 | Window lift | [`07a-images/ewd-2008/501-11_glass-frames-and-mechanisms_window-lift_sheet-01-of-01_p77.png`](07a-images/ewd-2008/501-11_glass-frames-and-mechanisms_window-lift_sheet-01-of-01_p77.png) | 77 | 73 |
| 501-12 | sheet 01 of 01 | Cigar lighter | [`07a-images/ewd-2008/501-12_instrument-panel-and-console_cigar-lighter_sheet-01-of-01_p78.png`](07a-images/ewd-2008/501-12_instrument-panel-and-console_cigar-lighter_sheet-01-of-01_p78.png) | 78 | 74 |
| 501-12 | sheet 01 of 01 | — | [`07a-images/ewd-2008/501-12_instrument-panel-and-console_sheet-01-of-01_p79.png`](07a-images/ewd-2008/501-12_instrument-panel-and-console_sheet-01-of-01_p79.png) | 79 | 75 |
| 501-16 | sheet 01 of 01 | Rear | [`07a-images/ewd-2008/501-16_wipers-and-washers_rear_sheet-01-of-01_p80.png`](07a-images/ewd-2008/501-16_wipers-and-washers_rear_sheet-01-of-01_p80.png) | 80 | 76 |
| 501-16 | sheet 01 of 02 | Front | [`07a-images/ewd-2008/501-16_wipers-and-washers_front_sheet-01-of-02_p81.png`](07a-images/ewd-2008/501-16_wipers-and-washers_front_sheet-01-of-02_p81.png) | 81 | 77 |
| 501-16 | sheet 02 of 02 | Front | [`07a-images/ewd-2008/501-16_wipers-and-washers_front_sheet-02-of-02_p82.png`](07a-images/ewd-2008/501-16_wipers-and-washers_front_sheet-02-of-02_p82.png) | 82 | 78 |

## Edition 2009 — JLR 14 46 21_1E, 03 2009 (3rd edition)

Source PDF: `DEF_JLR-14-46-21-1E-200903__Electrical_Wiring_Diagrams_LHD_VIN_760595_on_1M.pdf` · printed range: **Defender LHD, VIN 760595 > (1m)** · circuit sheets: **74** ·
PDF pages 9–82, printed footer pages 5–78.

Applicable to this car: serial 790935 > 760595.

| WSM section | Sheet | Subsection printed on sheet | Image (relative to `docs/`) | PDF p. | Printed p. |
|---|---|---|---|---|---|
| 206-09 | sheet 01 of 02 | — | [`07a-images/ewd-2009/206-09_anti-lock-control_sheet-01-of-02_p09.png`](07a-images/ewd-2009/206-09_anti-lock-control_sheet-01-of-02_p09.png) | 9 | 5 |
| 206-09 | sheet 02 of 02 | — | [`07a-images/ewd-2009/206-09_anti-lock-control_sheet-02-of-02_p10.png`](07a-images/ewd-2009/206-09_anti-lock-control_sheet-02-of-02_p10.png) | 10 | 6 |
| 303-06 | sheet 01 of 02 | Starting and charging - D4 | [`07a-images/ewd-2009/303-06_starting-system_starting-and-charging-d4_sheet-01-of-02_p11.png`](07a-images/ewd-2009/303-06_starting-system_starting-and-charging-d4_sheet-01-of-02_p11.png) | 11 | 7 |
| 303-06 | sheet 02 of 02 | Starting and charging - D4 | [`07a-images/ewd-2009/303-06_starting-system_starting-and-charging-d4_sheet-02-of-02_p12.png`](07a-images/ewd-2009/303-06_starting-system_starting-and-charging-d4_sheet-02-of-02_p12.png) | 12 | 8 |
| 303-14 | sheet 01 of 04 | D4 | [`07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-01-of-04_p13.png`](07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-01-of-04_p13.png) | 13 | 9 |
| 303-14 | sheet 02 of 04 | D4 | [`07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-02-of-04_p14.png`](07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-02-of-04_p14.png) | 14 | 10 |
| 303-14 | sheet 03 of 04 | D4 | [`07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-03-of-04_p15.png`](07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-03-of-04_p15.png) | 15 | 11 |
| 303-14 | sheet 04 of 04 | D4 | [`07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-04-of-04_p16.png`](07a-images/ewd-2009/303-14_electronic-engine-controls_d4_sheet-04-of-04_p16.png) | 16 | 12 |
| 412-01 | sheet 01 of 02 | — | [`07a-images/ewd-2009/412-01_climate-control_sheet-01-of-02_p17.png`](07a-images/ewd-2009/412-01_climate-control_sheet-01-of-02_p17.png) | 17 | 13 |
| 412-01 | sheet 02 of 02 | — | [`07a-images/ewd-2009/412-01_climate-control_sheet-02-of-02_p18.png`](07a-images/ewd-2009/412-01_climate-control_sheet-02-of-02_p18.png) | 18 | 14 |
| 412-02 | sheet 01 of 01 | Non air conditioning | [`07a-images/ewd-2009/412-02_auxiliary-climate-control_non-air-conditioning_sheet-01-of-01_p19.png`](07a-images/ewd-2009/412-02_auxiliary-climate-control_non-air-conditioning_sheet-01-of-01_p19.png) | 19 | 15 |
| 412-02 | sheet 01 of 01 | Windshield heater | [`07a-images/ewd-2009/412-02_auxiliary-climate-control_windshield-heater_sheet-01-of-01_p20.png`](07a-images/ewd-2009/412-02_auxiliary-climate-control_windshield-heater_sheet-01-of-01_p20.png) | 20 | 16 |
| 412-02 | sheet 01 of 01 | Rear window heater | [`07a-images/ewd-2009/412-02_auxiliary-climate-control_rear-window-heater_sheet-01-of-01_p21.png`](07a-images/ewd-2009/412-02_auxiliary-climate-control_rear-window-heater_sheet-01-of-01_p21.png) | 21 | 17 |
| 413-00 | sheet 01 of 02 | — | [`07a-images/ewd-2009/413-00_instrument-cluster-and-panel-illumination_sheet-01-of-02_p22.png`](07a-images/ewd-2009/413-00_instrument-cluster-and-panel-illumination_sheet-01-of-02_p22.png) | 22 | 18 |
| 413-00 | sheet 02 of 02 | — | [`07a-images/ewd-2009/413-00_instrument-cluster-and-panel-illumination_sheet-02-of-02_p23.png`](07a-images/ewd-2009/413-00_instrument-cluster-and-panel-illumination_sheet-02-of-02_p23.png) | 23 | 19 |
| 413-01 | sheet 01 of 03 | — | [`07a-images/ewd-2009/413-01_instrument-cluster_sheet-01-of-03_p24.png`](07a-images/ewd-2009/413-01_instrument-cluster_sheet-01-of-03_p24.png) | 24 | 20 |
| 413-01 | sheet 02 of 03 | — | [`07a-images/ewd-2009/413-01_instrument-cluster_sheet-02-of-03_p25.png`](07a-images/ewd-2009/413-01_instrument-cluster_sheet-02-of-03_p25.png) | 25 | 21 |
| 413-01 | sheet 03 of 03 | — | [`07a-images/ewd-2009/413-01_instrument-cluster_sheet-03-of-03_p26.png`](07a-images/ewd-2009/413-01_instrument-cluster_sheet-03-of-03_p26.png) | 26 | 22 |
| 413-06 | sheet 01 of 01 | — | [`07a-images/ewd-2009/413-06_horn_sheet-01-of-01_p27.png`](07a-images/ewd-2009/413-06_horn_sheet-01-of-01_p27.png) | 27 | 23 |
| 413-07 | sheet 01 of 01 | — | [`07a-images/ewd-2009/413-07_clock_sheet-01-of-01_p28.png`](07a-images/ewd-2009/413-07_clock_sheet-01-of-01_p28.png) | 28 | 24 |
| 414-01 | sheet 01 of 06 | Battery junction box | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-01-of-06_p29.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-01-of-06_p29.png) | 29 | 25 |
| 414-01 | sheet 02 of 06 | Battery junction box | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-02-of-06_p30.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-02-of-06_p30.png) | 30 | 26 |
| 414-01 | sheet 03 of 06 | Battery junction box | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-03-of-06_p31.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-03-of-06_p31.png) | 31 | 27 |
| 414-01 | sheet 04 of 06 | Battery junction box | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-04-of-06_p32.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-04-of-06_p32.png) | 32 | 28 |
| 414-01 | sheet 05 of 06 | Battery junction box | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-05-of-06_p33.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-05-of-06_p33.png) | 33 | 29 |
| 414-01 | sheet 06 of 06 | Battery junction box | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-06-of-06_p34.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_battery-junction-box_sheet-06-of-06_p34.png) | 34 | 30 |
| 414-01 | sheet 01 of 05 | Header joints | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-01-of-05_p35.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-01-of-05_p35.png) | 35 | 31 |
| 414-01 | sheet 02 of 05 | Header joints | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-02-of-05_p36.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-02-of-05_p36.png) | 36 | 32 |
| 414-01 | sheet 03 of 05 | Header joints | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-03-of-05_p37.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-03-of-05_p37.png) | 37 | 33 |
| 414-01 | sheet 04 of 05 | Header joints | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-04-of-05_p38.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-04-of-05_p38.png) | 38 | 34 |
| 414-01 | sheet 05 of 05 | Header joints | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-05-of-05_p39.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_header-joints_sheet-05-of-05_p39.png) | 39 | 35 |
| 414-01 | sheet 01 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-01-of-08_p40.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-01-of-08_p40.png) | 40 | 36 |
| 414-01 | sheet 02 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-02-of-08_p41.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-02-of-08_p41.png) | 41 | 37 |
| 414-01 | sheet 03 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-03-of-08_p42.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-03-of-08_p42.png) | 42 | 38 |
| 414-01 | sheet 04 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-04-of-08_p43.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-04-of-08_p43.png) | 43 | 39 |
| 414-01 | sheet 05 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-05-of-08_p44.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-05-of-08_p44.png) | 44 | 40 |
| 414-01 | sheet 06 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-06-of-08_p45.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-06-of-08_p45.png) | 45 | 41 |
| 414-01 | sheet 07 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-07-of-08_p46.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-07-of-08_p46.png) | 46 | 42 |
| 414-01 | sheet 08 of 08 | Splices | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-08-of-08_p47.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_splices_sheet-08-of-08_p47.png) | 47 | 43 |
| 414-01 | sheet 01 of 06 | Ground distribution | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-01-of-06_p48.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-01-of-06_p48.png) | 48 | 44 |
| 414-01 | sheet 02 of 06 | Ground distribution | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-02-of-06_p49.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-02-of-06_p49.png) | 49 | 45 |
| 414-01 | sheet 03 of 06 | Ground distribution | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-03-of-06_p50.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-03-of-06_p50.png) | 50 | 46 |
| 414-01 | sheet 04 of 06 | Ground distribution | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-04-of-06_p51.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-04-of-06_p51.png) | 51 | 47 |
| 414-01 | sheet 05 of 06 | Ground distribution | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-05-of-06_p52.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-05-of-06_p52.png) | 52 | 48 |
| 414-01 | sheet 06 of 06 | Ground distribution | [`07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-06-of-06_p53.png`](07a-images/ewd-2009/414-01_battery-mounting-and-cables_ground-distribution_sheet-06-of-06_p53.png) | 53 | 49 |
| 415-00 | sheet 01 of 01 | — | [`07a-images/ewd-2009/415-00_information-and-entertainment-system_sheet-01-of-01_p54.png`](07a-images/ewd-2009/415-00_information-and-entertainment-system_sheet-01-of-01_p54.png) | 54 | 50 |
| 417-01 | sheet 01 of 01 | Headlamp levelling | [`07a-images/ewd-2009/417-01_exterior-lighting_headlamp-levelling_sheet-01-of-01_p55.png`](07a-images/ewd-2009/417-01_exterior-lighting_headlamp-levelling_sheet-01-of-01_p55.png) | 55 | 51 |
| 417-01 | sheet 01 of 03 | Head/Side lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_head-side-lamps_sheet-01-of-03_p56.png`](07a-images/ewd-2009/417-01_exterior-lighting_head-side-lamps_sheet-01-of-03_p56.png) | 56 | 52 |
| 417-01 | sheet 02 of 03 | Head/Side lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_head-side-lamps_sheet-02-of-03_p57.png`](07a-images/ewd-2009/417-01_exterior-lighting_head-side-lamps_sheet-02-of-03_p57.png) | 57 | 53 |
| 417-01 | sheet 03 of 03 | Head/Side lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_head-side-lamps_sheet-03-of-03_p58.png`](07a-images/ewd-2009/417-01_exterior-lighting_head-side-lamps_sheet-03-of-03_p58.png) | 58 | 54 |
| 417-01 | sheet 01 of 03 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2009/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-01-of-03_p59.png`](07a-images/ewd-2009/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-01-of-03_p59.png) | 59 | 55 |
| 417-01 | sheet 02 of 03 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2009/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-02-of-03_p60.png`](07a-images/ewd-2009/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-02-of-03_p60.png) | 60 | 56 |
| 417-01 | sheet 03 of 03 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2009/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-03-of-03_p61.png`](07a-images/ewd-2009/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-03-of-03_p61.png) | 61 | 57 |
| 417-01 | sheet 01 of 03 | Stop and reverse lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-01-of-03_p62.png`](07a-images/ewd-2009/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-01-of-03_p62.png) | 62 | 58 |
| 417-01 | sheet 02 of 03 | Stop and reverse lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-02-of-03_p63.png`](07a-images/ewd-2009/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-02-of-03_p63.png) | 63 | 59 |
| 417-01 | sheet 03 of 03 | Stop and reverse lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-03-of-03_p64.png`](07a-images/ewd-2009/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-03-of-03_p64.png) | 64 | 60 |
| 417-01 | sheet 01 of 02 | Rear fog guard lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-01-of-02_p65.png`](07a-images/ewd-2009/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-01-of-02_p65.png) | 65 | 61 |
| 417-01 | sheet 02 of 02 | Rear fog guard lamps | [`07a-images/ewd-2009/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-02-of-02_p66.png`](07a-images/ewd-2009/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-02-of-02_p66.png) | 66 | 62 |
| 417-01 | sheet 01 of 02 | Trailer socket | [`07a-images/ewd-2009/417-01_exterior-lighting_trailer-socket_sheet-01-of-02_p67.png`](07a-images/ewd-2009/417-01_exterior-lighting_trailer-socket_sheet-01-of-02_p67.png) | 67 | 63 |
| 417-01 | sheet 02 of 02 | Trailer socket | [`07a-images/ewd-2009/417-01_exterior-lighting_trailer-socket_sheet-02-of-02_p68.png`](07a-images/ewd-2009/417-01_exterior-lighting_trailer-socket_sheet-02-of-02_p68.png) | 68 | 64 |
| 417-02 | sheet 01 of 02 | — | [`07a-images/ewd-2009/417-02_interior-lighting_sheet-01-of-02_p69.png`](07a-images/ewd-2009/417-02_interior-lighting_sheet-01-of-02_p69.png) | 69 | 65 |
| 417-02 | sheet 02 of 02 | — | [`07a-images/ewd-2009/417-02_interior-lighting_sheet-02-of-02_p70.png`](07a-images/ewd-2009/417-02_interior-lighting_sheet-02-of-02_p70.png) | 70 | 66 |
| 418-00 | sheet 01 of 01 | Diagnostic socket | [`07a-images/ewd-2009/418-00_module-communications-network_diagnostic-socket_sheet-01-of-01_p71.png`](07a-images/ewd-2009/418-00_module-communications-network_diagnostic-socket_sheet-01-of-01_p71.png) | 71 | 67 |
| 419-01 | sheet 01 of 01 | Passive | [`07a-images/ewd-2009/419-01_anti-theft-system_passive_sheet-01-of-01_p72.png`](07a-images/ewd-2009/419-01_anti-theft-system_passive_sheet-01-of-01_p72.png) | 72 | 68 |
| 419-01 | sheet 01 of 03 | Active | [`07a-images/ewd-2009/419-01_anti-theft-system_active_sheet-01-of-03_p73.png`](07a-images/ewd-2009/419-01_anti-theft-system_active_sheet-01-of-03_p73.png) | 73 | 69 |
| 419-01 | sheet 02 of 03 | Active | [`07a-images/ewd-2009/419-01_anti-theft-system_active_sheet-02-of-03_p74.png`](07a-images/ewd-2009/419-01_anti-theft-system_active_sheet-02-of-03_p74.png) | 74 | 70 |
| 419-01 | sheet 03 of 03 | Active | [`07a-images/ewd-2009/419-01_anti-theft-system_active_sheet-03-of-03_p75.png`](07a-images/ewd-2009/419-01_anti-theft-system_active_sheet-03-of-03_p75.png) | 75 | 71 |
| 501-10 | sheet 01 of 01 | Heated - front | [`07a-images/ewd-2009/501-10_seating_heated-front_sheet-01-of-01_p76.png`](07a-images/ewd-2009/501-10_seating_heated-front_sheet-01-of-01_p76.png) | 76 | 72 |
| 501-11 | sheet 01 of 01 | Window lift | [`07a-images/ewd-2009/501-11_glass-frames-and-mechanisms_window-lift_sheet-01-of-01_p77.png`](07a-images/ewd-2009/501-11_glass-frames-and-mechanisms_window-lift_sheet-01-of-01_p77.png) | 77 | 73 |
| 501-12 | sheet 01 of 01 | Cigar lighter | [`07a-images/ewd-2009/501-12_instrument-panel-and-console_cigar-lighter_sheet-01-of-01_p78.png`](07a-images/ewd-2009/501-12_instrument-panel-and-console_cigar-lighter_sheet-01-of-01_p78.png) | 78 | 74 |
| 501-12 | sheet 01 of 01 | Accessory socket(s) | [`07a-images/ewd-2009/501-12_instrument-panel-and-console_accessory-socket-s_sheet-01-of-01_p79.png`](07a-images/ewd-2009/501-12_instrument-panel-and-console_accessory-socket-s_sheet-01-of-01_p79.png) | 79 | 75 |
| 501-16 | sheet 01 of 02 | Front | [`07a-images/ewd-2009/501-16_wipers-and-washers_front_sheet-01-of-02_p80.png`](07a-images/ewd-2009/501-16_wipers-and-washers_front_sheet-01-of-02_p80.png) | 80 | 76 |
| 501-16 | sheet 02 of 02 | Front | [`07a-images/ewd-2009/501-16_wipers-and-washers_front_sheet-02-of-02_p81.png`](07a-images/ewd-2009/501-16_wipers-and-washers_front_sheet-02-of-02_p81.png) | 81 | 77 |
| 501-16 | sheet 01 of 01 | Rear | [`07a-images/ewd-2009/501-16_wipers-and-washers_rear_sheet-01-of-01_p82.png`](07a-images/ewd-2009/501-16_wipers-and-washers_rear_sheet-01-of-01_p82.png) | 82 | 78 |

## Edition 2011 — JLR 16 26 21_1E, 10 2011 (4th edition)

Source PDF: `DEF_JLR-16-26-21-1E-2011_Defender_Electric_Wiring_Diagrams_LHD_VIN_412051_On.pdf` · printed range: **Defender LHD, VIN 412051 >** · circuit sheets: **66** ·
PDF pages 9–74, printed footer pages 1–66.

Applicable to this car: serial 790935 > 412051.

| WSM section | Sheet | Subsection printed on sheet | Image (relative to `docs/`) | PDF p. | Printed p. |
|---|---|---|---|---|---|
| 206-09 | sheet 01 of 02 | — | [`07a-images/ewd-2011/206-09_anti-lock-control_sheet-01-of-02_p09.png`](07a-images/ewd-2011/206-09_anti-lock-control_sheet-01-of-02_p09.png) | 9 | 1 |
| 206-09 | sheet 02 of 02 | — | [`07a-images/ewd-2011/206-09_anti-lock-control_sheet-02-of-02_p10.png`](07a-images/ewd-2011/206-09_anti-lock-control_sheet-02-of-02_p10.png) | 10 | 2 |
| 303-06 | sheet 01 of 02 | — | [`07a-images/ewd-2011/303-06_starting-system_sheet-01-of-02_p11.png`](07a-images/ewd-2011/303-06_starting-system_sheet-01-of-02_p11.png) | 11 | 3 |
| 303-06 | sheet 02 of 02 | — | [`07a-images/ewd-2011/303-06_starting-system_sheet-02-of-02_p12.png`](07a-images/ewd-2011/303-06_starting-system_sheet-02-of-02_p12.png) | 12 | 4 |
| 303-14A | sheet 01 of 05 | — | [`07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-01-of-05_p13.png`](07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-01-of-05_p13.png) | 13 | 5 |
| 303-14A | sheet 02 of 05 | — | [`07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-02-of-05_p14.png`](07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-02-of-05_p14.png) | 14 | 6 |
| 303-14A | sheet 03 of 05 | — | [`07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-03-of-05_p15.png`](07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-03-of-05_p15.png) | 15 | 7 |
| 303-14A | sheet 04 of 05 | — | [`07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-04-of-05_p16.png`](07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-04-of-05_p16.png) | 16 | 8 |
| 303-14A | sheet 05 of 05 | — | [`07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-05-of-05_p17.png`](07a-images/ewd-2011/303-14A_electronic-engine-controls-d4_sheet-05-of-05_p17.png) | 17 | 9 |
| 310-01 | sheet 01 of 02 | — | [`07a-images/ewd-2011/310-01_fuel-tank-and-fuel-lines_sheet-01-of-02_p18.png`](07a-images/ewd-2011/310-01_fuel-tank-and-fuel-lines_sheet-01-of-02_p18.png) | 18 | 10 |
| 310-01 | sheet 02 of 02 | — | [`07a-images/ewd-2011/310-01_fuel-tank-and-fuel-lines_sheet-02-of-02_p19.png`](07a-images/ewd-2011/310-01_fuel-tank-and-fuel-lines_sheet-02-of-02_p19.png) | 19 | 11 |
| 412-01 | sheet 01 of 02 | — | [`07a-images/ewd-2011/412-01_climate-control_sheet-01-of-02_p20.png`](07a-images/ewd-2011/412-01_climate-control_sheet-01-of-02_p20.png) | 20 | 12 |
| 412-01 | sheet 02 of 02 | — | [`07a-images/ewd-2011/412-01_climate-control_sheet-02-of-02_p21.png`](07a-images/ewd-2011/412-01_climate-control_sheet-02-of-02_p21.png) | 21 | 13 |
| 412-02 | sheet 01 of 01 | Non air conditioning | [`07a-images/ewd-2011/412-02_auxiliary-climate-control_non-air-conditioning_sheet-01-of-01_p22.png`](07a-images/ewd-2011/412-02_auxiliary-climate-control_non-air-conditioning_sheet-01-of-01_p22.png) | 22 | 14 |
| 412-02 | sheet 01 of 01 | Heated windshield | [`07a-images/ewd-2011/412-02_auxiliary-climate-control_heated-windshield_sheet-01-of-01_p23.png`](07a-images/ewd-2011/412-02_auxiliary-climate-control_heated-windshield_sheet-01-of-01_p23.png) | 23 | 15 |
| 412-02 | sheet 01 of 01 | Heated rear window | [`07a-images/ewd-2011/412-02_auxiliary-climate-control_heated-rear-window_sheet-01-of-01_p24.png`](07a-images/ewd-2011/412-02_auxiliary-climate-control_heated-rear-window_sheet-01-of-01_p24.png) | 24 | 16 |
| 413-00 | sheet 01 of 02 | — | [`07a-images/ewd-2011/413-00_instrument-cluster-and-panel-illumination_sheet-01-of-02_p25.png`](07a-images/ewd-2011/413-00_instrument-cluster-and-panel-illumination_sheet-01-of-02_p25.png) | 25 | 17 |
| 413-00 | sheet 02 of 02 | — | [`07a-images/ewd-2011/413-00_instrument-cluster-and-panel-illumination_sheet-02-of-02_p26.png`](07a-images/ewd-2011/413-00_instrument-cluster-and-panel-illumination_sheet-02-of-02_p26.png) | 26 | 18 |
| 413-01 | sheet 01 of 02 | — | [`07a-images/ewd-2011/413-01_instrument-cluster_sheet-01-of-02_p27.png`](07a-images/ewd-2011/413-01_instrument-cluster_sheet-01-of-02_p27.png) | 27 | 19 |
| 413-01 | sheet 02 of 02 | — | [`07a-images/ewd-2011/413-01_instrument-cluster_sheet-02-of-02_p28.png`](07a-images/ewd-2011/413-01_instrument-cluster_sheet-02-of-02_p28.png) | 28 | 20 |
| 413-06 | sheet 01 of 01 | — | [`07a-images/ewd-2011/413-06_horn_sheet-01-of-01_p29.png`](07a-images/ewd-2011/413-06_horn_sheet-01-of-01_p29.png) | 29 | 21 |
| 413-07 | sheet 01 of 01 | — | [`07a-images/ewd-2011/413-07_clock_sheet-01-of-01_p30.png`](07a-images/ewd-2011/413-07_clock_sheet-01-of-01_p30.png) | 30 | 22 |
| 414-01 | sheet 01 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-01-of-07_p31.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-01-of-07_p31.png) | 31 | 23 |
| 414-01 | sheet 02 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-02-of-07_p32.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-02-of-07_p32.png) | 32 | 24 |
| 414-01 | sheet 03 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-03-of-07_p33.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-03-of-07_p33.png) | 33 | 25 |
| 414-01 | sheet 04 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-04-of-07_p34.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-04-of-07_p34.png) | 34 | 26 |
| 414-01 | sheet 05 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-05-of-07_p35.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-05-of-07_p35.png) | 35 | 27 |
| 414-01 | sheet 06 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-06-of-07_p36.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-06-of-07_p36.png) | 36 | 28 |
| 414-01 | sheet 07 of 07 | Battery junction box | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-07-of-07_p37.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_battery-junction-box_sheet-07-of-07_p37.png) | 37 | 29 |
| 414-01 | sheet 01 of 05 | Header joints | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-01-of-05_p38.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-01-of-05_p38.png) | 38 | 30 |
| 414-01 | sheet 02 of 05 | Header joints | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-02-of-05_p39.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-02-of-05_p39.png) | 39 | 31 |
| 414-01 | sheet 03 of 05 | Header joints | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-03-of-05_p40.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-03-of-05_p40.png) | 40 | 32 |
| 414-01 | sheet 04 of 05 | Header joints | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-04-of-05_p41.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-04-of-05_p41.png) | 41 | 33 |
| 414-01 | sheet 05 of 05 | Header joints | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-05-of-05_p42.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_header-joints_sheet-05-of-05_p42.png) | 42 | 34 |
| 414-01 | sheet 01 of 06 | Ground distribution | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-01-of-06_p43.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-01-of-06_p43.png) | 43 | 35 |
| 414-01 | sheet 02 of 06 | Ground distribution | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-02-of-06_p44.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-02-of-06_p44.png) | 44 | 36 |
| 414-01 | sheet 03 of 06 | Ground distribution | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-03-of-06_p45.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-03-of-06_p45.png) | 45 | 37 |
| 414-01 | sheet 04 of 06 | Ground distribution | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-04-of-06_p46.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-04-of-06_p46.png) | 46 | 38 |
| 414-01 | sheet 05 of 06 | Ground distribution | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-05-of-06_p47.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-05-of-06_p47.png) | 47 | 39 |
| 414-01 | sheet 06 of 06 | Ground distribution | [`07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-06-of-06_p48.png`](07a-images/ewd-2011/414-01_battery-mounting-and-cables_ground-distribution_sheet-06-of-06_p48.png) | 48 | 40 |
| 415-00 | sheet 01 of 01 | — | [`07a-images/ewd-2011/415-00_information-and-entertainment-system_sheet-01-of-01_p49.png`](07a-images/ewd-2011/415-00_information-and-entertainment-system_sheet-01-of-01_p49.png) | 49 | 41 |
| 417-01 | sheet 01 of 03 | Head/Side lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_head-side-lamps_sheet-01-of-03_p50.png`](07a-images/ewd-2011/417-01_exterior-lighting_head-side-lamps_sheet-01-of-03_p50.png) | 50 | 42 |
| 417-01 | sheet 02 of 03 | Head/Side lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_head-side-lamps_sheet-02-of-03_p51.png`](07a-images/ewd-2011/417-01_exterior-lighting_head-side-lamps_sheet-02-of-03_p51.png) | 51 | 43 |
| 417-01 | sheet 03 of 03 | Head/Side lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_head-side-lamps_sheet-03-of-03_p52.png`](07a-images/ewd-2011/417-01_exterior-lighting_head-side-lamps_sheet-03-of-03_p52.png) | 52 | 44 |
| 417-01 | sheet 01 of 01 | Headlamp levelling | [`07a-images/ewd-2011/417-01_exterior-lighting_headlamp-levelling_sheet-01-of-01_p53.png`](07a-images/ewd-2011/417-01_exterior-lighting_headlamp-levelling_sheet-01-of-01_p53.png) | 53 | 45 |
| 417-01 | sheet 01 of 02 | Stop and reverse lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-01-of-02_p54.png`](07a-images/ewd-2011/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-01-of-02_p54.png) | 54 | 46 |
| 417-01 | sheet 02 of 02 | Stop and reverse lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-02-of-02_p55.png`](07a-images/ewd-2011/417-01_exterior-lighting_stop-and-reverse-lamps_sheet-02-of-02_p55.png) | 55 | 47 |
| 417-01 | sheet 01 of 02 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2011/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-01-of-02_p56.png`](07a-images/ewd-2011/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-01-of-02_p56.png) | 56 | 48 |
| 417-01 | sheet 02 of 02 | Turn signal indicators and hazard flashers | [`07a-images/ewd-2011/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-02-of-02_p57.png`](07a-images/ewd-2011/417-01_exterior-lighting_turn-signal-indicators-and-hazard-flashers_sheet-02-of-02_p57.png) | 57 | 49 |
| 417-01 | sheet 01 of 02 | Rear fog guard lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-01-of-02_p58.png`](07a-images/ewd-2011/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-01-of-02_p58.png) | 58 | 50 |
| 417-01 | sheet 02 of 02 | Rear fog guard lamps | [`07a-images/ewd-2011/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-02-of-02_p59.png`](07a-images/ewd-2011/417-01_exterior-lighting_rear-fog-guard-lamps_sheet-02-of-02_p59.png) | 59 | 51 |
| 417-01 | sheet 01 of 02 | Trailer socket | [`07a-images/ewd-2011/417-01_exterior-lighting_trailer-socket_sheet-01-of-02_p60.png`](07a-images/ewd-2011/417-01_exterior-lighting_trailer-socket_sheet-01-of-02_p60.png) | 60 | 52 |
| 417-01 | sheet 02 of 02 | Trailer socket | [`07a-images/ewd-2011/417-01_exterior-lighting_trailer-socket_sheet-02-of-02_p61.png`](07a-images/ewd-2011/417-01_exterior-lighting_trailer-socket_sheet-02-of-02_p61.png) | 61 | 53 |
| 417-02 | sheet 01 of 02 | — | [`07a-images/ewd-2011/417-02_interior-lighting_sheet-01-of-02_p62.png`](07a-images/ewd-2011/417-02_interior-lighting_sheet-01-of-02_p62.png) | 62 | 54 |
| 417-02 | sheet 02 of 02 | — | [`07a-images/ewd-2011/417-02_interior-lighting_sheet-02-of-02_p63.png`](07a-images/ewd-2011/417-02_interior-lighting_sheet-02-of-02_p63.png) | 63 | 55 |
| 418-00 | sheet 01 of 01 | — | [`07a-images/ewd-2011/418-00_module-communications-network_sheet-01-of-01_p64.png`](07a-images/ewd-2011/418-00_module-communications-network_sheet-01-of-01_p64.png) | 64 | 56 |
| 419-01 | sheet 01 of 01 | Passive | [`07a-images/ewd-2011/419-01_anti-theft-system_passive_sheet-01-of-01_p65.png`](07a-images/ewd-2011/419-01_anti-theft-system_passive_sheet-01-of-01_p65.png) | 65 | 57 |
| 419-01 | sheet 01 of 03 | Active | [`07a-images/ewd-2011/419-01_anti-theft-system_active_sheet-01-of-03_p66.png`](07a-images/ewd-2011/419-01_anti-theft-system_active_sheet-01-of-03_p66.png) | 66 | 58 |
| 419-01 | sheet 02 of 03 | Active | [`07a-images/ewd-2011/419-01_anti-theft-system_active_sheet-02-of-03_p67.png`](07a-images/ewd-2011/419-01_anti-theft-system_active_sheet-02-of-03_p67.png) | 67 | 59 |
| 419-01 | sheet 03 of 03 | Active | [`07a-images/ewd-2011/419-01_anti-theft-system_active_sheet-03-of-03_p68.png`](07a-images/ewd-2011/419-01_anti-theft-system_active_sheet-03-of-03_p68.png) | 68 | 60 |
| 501-10 | sheet 01 of 01 | Heated - front | [`07a-images/ewd-2011/501-10_seating_heated-front_sheet-01-of-01_p69.png`](07a-images/ewd-2011/501-10_seating_heated-front_sheet-01-of-01_p69.png) | 69 | 61 |
| 501-11 | sheet 01 of 01 | Window lift | [`07a-images/ewd-2011/501-11_glass-frames-and-mechanisms_window-lift_sheet-01-of-01_p70.png`](07a-images/ewd-2011/501-11_glass-frames-and-mechanisms_window-lift_sheet-01-of-01_p70.png) | 70 | 62 |
| 501-12 | sheet 01 of 01 | Cigar lighter | [`07a-images/ewd-2011/501-12_instrument-panel-and-console_cigar-lighter_sheet-01-of-01_p71.png`](07a-images/ewd-2011/501-12_instrument-panel-and-console_cigar-lighter_sheet-01-of-01_p71.png) | 71 | 63 |
| 501-16 | sheet 01 of 02 | Front | [`07a-images/ewd-2011/501-16_wipers-and-washers_front_sheet-01-of-02_p72.png`](07a-images/ewd-2011/501-16_wipers-and-washers_front_sheet-01-of-02_p72.png) | 72 | 64 |
| 501-16 | sheet 02 of 02 | Front | [`07a-images/ewd-2011/501-16_wipers-and-washers_front_sheet-02-of-02_p73.png`](07a-images/ewd-2011/501-16_wipers-and-washers_front_sheet-02-of-02_p73.png) | 73 | 65 |
| 501-16 | sheet 01 of 01 | Rear | [`07a-images/ewd-2011/501-16_wipers-and-washers_rear_sheet-01-of-01_p74.png`](07a-images/ewd-2011/501-16_wipers-and-washers_rear_sheet-01-of-01_p74.png) | 74 | 66 |

---

**Cross-references.** Per-sheet text extracts:
[07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md) (2009 edition, all 74 sheets,
plus the 2011-edition differences) · connector pin-outs:
[07b-connector-pin-tables.md](07b-connector-pin-tables.md) (2011 ERL) · publication overview:
[07-electrical-wiring.md](07-electrical-wiring.md) · edition determination for this VIN:
[16-vehicle-identity.md](16-vehicle-identity.md) §3.
