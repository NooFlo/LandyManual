# EWD circuit extracts — Defender (LHD), publication JLR 14 46 21_1E (03 2009, VIN 760595 >)

Per-circuit extracts from the `pdftotext -layout` dump of the 2009 LHD Electrical Wiring Diagrams
(`DEF_JLR-14-46-21-1E-200903__Electrical_Wiring_Diagrams_LHD_VIN_760595_on_1M.txt`, 5,071 lines).
All 74 circuit sheets (footer pages 5–78) are covered, one block per sheet.

**Honesty rule / method.** Only text that is actually printed in the dump is transcribed — no pin-to-pin
connectivity is inferred, because in the source PDF the wiring is drawn graphically. In particular:

- *Component table*: the "connector(s) seen" column lists connector refs printed on the same or an
  immediately adjacent text line within a few character columns of the component label — a positional
  co-occurrence only, **not** inferred wiring. An empty cell means no connector ref is printed close to
  that label.
- *Fuses/links*: the connector column lists connector refs printed on the same text line as the
  fuse/link symbol.
- *Wire colours*: the distinct `COLOUR,CSA` labels printed on the sheet (trailing wire-length numbers,
  e.g. `WG,0.5D,420`, are dropped; the `COLOUR,CSA` part is kept exactly as printed, `D` suffix included).
- Component names are assembled from label text printed across consecutive lines (the dump splits many
  labels, e.g. `Engine control-` / `module (ECM) (D131)`); a `×n` marks how often the ref is printed on
  the sheet.
- Token legend as printed: components `Name (X###)`, connectors `C####-#`, fuses `FUSE n` + amperage,
  links `LINK n` + amperage, splices `A###`/`B###` (plus `SJ#` joints), grounds `GND`, cross-sheet
  headers `Header (K109)` / `Header-Earth (K108)`.

**Note on section 310-01 (fuel tank):** no `310-01` circuit sheet exists in this 2009 dump — the section
first appears in the 2011 edition (see the comparison at the end). In the 2009 book the fuel-level
content is printed under 413-01 sheet 3 (`Unit-Fuel Tank (D179)`, `Sensor-Fuel level (J111)`).

---

### 206-09 — ANTI-LOCK CONTROL

2 sheet(s), pp. 5–6 of the dump.

#### 206-09 — ANTI-LOCK CONTROL (EWD sheet 01 of 02, p. 5)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Relay-ABS-Return pump (R173) | C0508-1, C0508-3 |
| Pump-Return-ABS (M152) | C0507L-1, C0507L-2, C0550-2 |
| Junction box-Battery (P147) | C0571-2, C0632-1 |
| ABS module (D125) | C0504-8, C0506-15 |
| Modulator-ABS (D124) | C0500L-1, C0501L-1 |
| Switch-Ignition (S176) | — |
| Engine control-module (ECM) (D131) | C0872-B1 |
| Junction box-Central (P101) | C0580L-1, C0580L-4 |
| Diagnostic socket (V100) | C0040L-7 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 1 | 30.0 Amps | C0573-4 |
| FUSE 9 | 10.0 Amps | C0580L-1, C0580L-4 |
| LINK 1 | 100.0 Amps | C0632-1, C0571-2 |
| LINK 4 | 30.0 Amps | C0632-1, C0571-2 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: GND; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A462, A501, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.5D` · `B,3.0D` · `B,40.0D` · `GO,1.0D` · `K,0.5D` · `N,10.0D` · `NR,1.5D` · `NR,4.0D` · `NW,2.5D` · `NW,4.0D` · `RB,1.0D` · `SG,1.0D` · `SK,1.0D` · `SN,1.0D` · `SP,0.5D` · `SP,1.0D` · `SR,1.0D` · `SU,1.0D` · `SW,1.0D` · `SY,1.0D` · `W,4.0D` · `WO,0.5D` · `YK,0.5D`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0040L-7` · `C0045-1` · `C0094L-1` · `C0192-1` · `C0289-4` · `C0289-5` · `C0362-1` · `C0434-1` · `C0500L-1` · `C0501L-1` · `C0501L-10` · `C0501L-11` · `C0501L-12` · `C0501L-13` · `C0501L-2` · `C0501L-4` · `C0501L-5` · `C0501L-8` · `C0501L-9` · `C0504-1` · `C0504-10` · `C0504-11` · `C0504-12` · `C0504-2` · `C0504-5` · `C0504-8` · `C0506-1` · `C0506-10` · `C0506-11` · `C0506-15` · `C0506-2` · `C0506-3` · `C0506-4` · `C0506-5` · `C0506-6` · `C0506-7` · `C0506-8` · `C0507L-1` · `C0507L-2` · `C0508-1` · `C0508-2` · `C0508-3` · `C0508-4` · `C0550-1` · `C0550-2` · `C0570-2` · `C0571-2` · `C0573-4` · `C0580L-1` · `C0580L-4` · `C0632-1` · `C0872-B1` · `C0872-K1` · `C1661-1`

#### 206-09 — ANTI-LOCK CONTROL (EWD sheet 02 of 02, p. 6)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Wheel speed Sensor-Front-LH (T150) | C0505-1, C0505-4, C0516-1 |
| ABS module (D125) | C0505-1, C0505-4, C0517-1 |
| Wheel speed Sensor-Front-RH (T149) | C0505-4, C0517-1 |
| Wheel speed Sensor-Rear-LH (T152) | C0502-1, C0505-3, C0505-7 |
| Wheel speed Sensor-Rear-RH (T151) | C0503-1, C0505-3 |
| Instrument cluster (J100) | C1040L-15 |
| Switch-Brake-fluid level (S212) | C0026L-1, C0288-17, C0288-18, C0288-19, C0288-20 |
| Switch-Handbrake (S213) | C0091-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`BW,0.5D` · `G,0.5D` · `RS,0.5D` · `W,0.5D` · `WY,0.5D` · `YS,0.5D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0026L-1` · `C0091-1` · `C0288-17` · `C0288-18` · `C0288-19` · `C0288-20` · `C0502-1` · `C0502-2` · `C0503-1` · `C0503-2` · `C0504-17` · `C0504-18` · `C0504-9` · `C0505-1` · `C0505-2` · `C0505-3` · `C0505-4` · `C0505-5` · `C0505-6` · `C0505-7` · `C0505-8` · `C0516-1` · `C0516-2` · `C0517-1` · `C0517-2` · `C1040L-11` · `C1040L-12` · `C1040L-15`

---

### 303-06 — STARTING SYSTEM

2 sheet(s), pp. 7–8 of the dump.

#### 303-06 — Starting and charging - D4 (EWD sheet 01 of 02, p. 7)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1 |
| Junction box-Battery (P147) | C0622-1, C0632-1 |
| Relay-Starter (R102) | C0151-87, C0448-M |
| ECU-Alarm (D111) | C0057L-10 |
| Relay-main (R100) | C0063-30, C0063-86 |
| Engine control-module (ECM) (D131) | C0872-G1 |
| Switch-Ignition (S176) | C0090L-1 |
| Instrument cluster (J100) | — |
| Glow plug indicator (J119) | C1040L-16 |
| Junction box-Central (P101) | C0285-3, C0580L-16, C0580L-9 |
| Ignition/no charge warning indicator (J114) | C1040L-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| MEGA FUSE | 400.0 Amps | C1641-1 |
| FUSE 5 | 30.0 Amps | C0574-3 |
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 30 | 10.0 Amps | C0583L-1, C0583L-6 |
| LINK 1 | 100.0 Amps | C0632-1, C0622-1 |
| LINK 5 | 60.0 Amps | C0570-2 |
| LINK 2 | 60.0 Amps | C0570-1 |

**Grounds**: GND

**Splices/joints printed**: A110, A462, A724, SJ3, SJ5, SJ6, SJ8

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,40.0D` · `BO,1.0D` · `GB,0.5D` · `N,10.0D` · `N,6.0D` · `NG,2.5` · `NK,4.0D` · `NLG,1.5D` · `NO,2.5D` · `NR,2.5D` · `NW,4.0D` · `PN,0.5D` · `R,40.0D` · `UB,0.5D` · `UR,0.5D` · `W,4.0D` · `WG,0.5D` · `WR,4.0D`

**Cross-sheet headers**: Header (K109) ×3.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2, C→Sheet2, D→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0057L-10` · `C0063-30` · `C0063-85` · `C0063-86` · `C0063-87` · `C0090L-1` · `C0094L-1` · `C0151-30` · `C0151-85` · `C0151-86` · `C0151-87` · `C0162-M` · `C0192-1` · `C0285-1` · `C0285-3` · `C0287-12` · `C0287-14` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-16` · `C0448-M` · `C0570-1` · `C0570-2` · `C0574-3` · `C0580L-16` · `C0580L-9` · `C0583L-1` · `C0583L-6` · `C0622-1` · `C0632-1` · `C0872-G1` · `C1040L-1` · `C1040L-16` · `C1040L-17` · `C1040L-2` · `C1040L-32` · `C1398-1` · `C1641-1` · `C1661-1`

#### 303-06 — Starting and charging - D4 (EWD sheet 02 of 02, p. 8)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Relay-Glow-plug (R114) | C0215-1, C0215-3 |
| Glow plug (T171) ×4 | C0476-1, C3355-1 |
| Earth via-fixings (E110) ×6 | C0476-1 |
| Engine control-module (ECM) (D131) | C0872-C1, C2518-D1 |
| Generator (M100) | C0053-2 |
| Starter motor (M101) | C0178-1 |
| C0178-1 motor (N100) | C0178-1, C0823-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: SJ1, SJ2

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`G,0.75` · `GU,0.75D` · `N,6.0D` · `NG,2.5` · `NO,2.0D` · `NO,2.5D` · `NU,6.0` · `PW,0.5` · `R,25.0` · `R,40.0D` · `R,6.0` · `YB,6.0D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, C→Sheet1, D→Sheet1

**All connector refs seen on this sheet**:

`C0034-1` · `C0053-1` · `C0053-2` · `C0178-1` · `C0179-1` · `C0203-1` · `C0215-1` · `C0215-2` · `C0215-3` · `C0215-4` · `C0476-1` · `C0477-1` · `C0478-1` · `C0479-1` · `C0823-1` · `C0872-C1` · `C1039-1` · `C2518-D1` · `C2518-E2` · `C3355-1`

---

### 303-14 — ELECTRONIC ENGINE CONTROLS

4 sheet(s), pp. 9–12 of the dump.

#### 303-14 — D4 (EWD sheet 01 of 04, p. 9)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Glow plug (T171) | C0476-1, C3355-1 |
| Junction box-Battery (P147) | C0622-1, C0632-1 |
| Relay-Glow-plug (R114) | C0215-1, C0215-3 |
| Engine control-module (ECM) (D131) | C0872-C1 |
| Relay-main (R100) | C0063-30, C0063-87 |
| Switch-Ignition (S176) | — |
| Holder-Fuse (P110) | C0602-1, C0602-2 |
| Junction box-Central (P101) | C0582L-7, C0582L-8 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 5 | 30.0 Amps | C0574-3 |
| FUSE 41 | 5.0 Amps | C0582L-7, C0582L-8 |
| FUSE 39 | 5.0 Amps | C0582L-3, C0582L-4 |
| FUSE 38 | 10.0 Amps | C0582L-1, C0582L-2 |
| FUSE 13 | 10.0 Amps | C0580L-9, C0580L-12 |
| LINK 1 | 100.0 Amps | C0632-1, C0622-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A110, A462, A594, SJ1, SJ2, SJ3, SJ8

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,40.0D` · `GO,0.5D` · `GO,1.0D` · `GO,1.5D` · `GU,0.75D` · `N,1.5D` · `N,10.0D` · `N,6.0D` · `NLG,1.5D` · `NO,1.5D` · `NO,2.0D` · `NO,2.5D` · `NU,6.0` · `NW,4.0D` · `R,6.0` · `RG,0.5D` · `RG,1.5D` · `SP,0.5` · `UR,0.5D` · `W,1.5D` · `W,4.0D` · `YB,6.0D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet3, B→Sheet4, C→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0063-30` · `C0063-85` · `C0063-86` · `C0063-87` · `C0094L-1` · `C0162-H` · `C0192-1` · `C0203-1` · `C0215-1` · `C0215-2` · `C0215-3` · `C0215-4` · `C0448-H` · `C0476-1` · `C0570-2` · `C0574-3` · `C0580L-12` · `C0580L-9` · `C0582L-1` · `C0582L-2` · `C0582L-3` · `C0582L-4` · `C0582L-7` · `C0582L-8` · `C0602-1` · `C0602-2` · `C0622-1` · `C0632-1` · `C0872-C1` · `C0872-G1` · `C0872-G2` · `C0872-L3` · `C1039-1` · `C1661-1` · `C3355-1`

#### 303-14 — D4 (EWD sheet 02 of 04, p. 10)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Relay-Cooling-fan (R117) | C0019-86, C0872-C2 |
| Engine control-module (ECM) (D131) | C0872-A1, C0872-C2, C1589-B |
| Sensor-Position-Accelerator pedal (T113) | C1589-B |
| Switch-Trinary (S188) | C0279-1, C0872-F2 |
| Stop lamp switch (S215) ×2 | C0029L-2 |
| ABS module (D125) | C0504-10, C0872-B1 |
| Relay-Compressor clutch-Air conditioning (A/C) (R181) | C0712-86 |
| Instrument cluster (J100) | C1040L-4 |
| Switch-Clutch pedal-position (S258) | C0667L-1, C0667L-2, C0872-G3 |

**Fuses/links**

None printed on this sheet.

**Grounds**: GND, GND2

**Splices/joints printed**: A710, SJ11, SJ5, SJ6, SJ7

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,0.75` · `B,0.75D` · `B,1.0D` · `B,1.5D` · `B,2.5D` · `BR,0.5D` · `BS,0.75D` · `BW,0.5D` · `BY,0.75` · `GB,0.5D` · `GO,0.5D` · `GP,0.75D` · `GP,1.5D` · `LGS,0.5D` · `PN,0.5D` · `PW,0.75D` · `R,0.75D` · `RG,0.5D` · `SP,0.5D` · `UB,0.5D` · `UB,0.75D` · `WG,0.5D` · `WS,0.5D` · `YK,0.5D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: C→Sheet1, D→Sheet4

**All connector refs seen on this sheet**:

`C0019-86` · `C0029L-2` · `C0075L-2` · `C0162-A` · `C0162-B` · `C0162-D` · `C0279-1` · `C0279-3` · `C0288-11` · `C0288-13` · `C0288-14` · `C0288-16` · `C0288-5` · `C0288-7` · `C0411-G1` · `C0448-A` · `C0448-B` · `C0448-D` · `C0504-10` · `C0504-11` · `C0667L-1` · `C0667L-2` · `C0712-86` · `C0807-1` · `C0872-A1` · `C0872-A4` · `C0872-B1` · `C0872-B2` · `C0872-B3` · `C0872-B4` · `C0872-C2` · `C0872-C4` · `C0872-D1` · `C0872-D2` · `C0872-D3` · `C0872-E3` · `C0872-F2` · `C0872-F3` · `C0872-F4` · `C0872-G3` · `C0872-G4` · `C0872-J3` · `C0872-K1` · `C0872-K3` · `C0872-L4` · `C0872-M1` · `C0872-M3` · `C0872-M4` · `C1040L-4` · `C1398-1` · `C1589-B` · `C1589-D` · `C1589-F` · `C1589-G` · `C1589-J` · `C1589-K` · `C1947-1` · `C1964-1` · `C2518-H1`

#### 303-14 — D4 (EWD sheet 03 of 04, p. 11)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Engine control-module (ECM) (D131) | C0411-A4, C0411-B3 |
| Sensor-Crankshaft-position (CKP) (T102) | C0168-1 |
| Sensor-Pressure-Fuel rail (T264) | C2467-1 |
| Cylinder head temperature Sensor (T326) | C0411-C4, C2256-1 |
| Sensor-Oil temperature-level (T335) | C2257-1 |
| Switch-Oil pressure (S216) | C0187-1, C0411-D4 |
| Fuel injector-No.2 (T173) | C0523-1 |
| Fuel injector-No.3 (T174) | C0524-2 |
| Fuel injector-No.1 (T172) | C0522-1 |
| Fuel injector-No.4 (T175) | C0525-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A703, SJ2, SJ3, SJ6

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GN,0.5` · `GP,0.75` · `GU,1.5` · `N,1.5D` · `NU,0.75` · `NY,0.75` · `OS,0.75` · `OU,0.75` · `OW,0.75` · `PS,1.5` · `S,0.5` · `SY,1.5` · `UN,0.75` · `UO,1.5` · `US,0.75` · `UW,1.5` · `YO,1.5` · `YP,0.5` · `YU,1.5`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet1

**All connector refs seen on this sheet**:

`C0162-C` · `C0162-J` · `C0168-1` · `C0168-2` · `C0187-1` · `C0411-A3` · `C0411-A4` · `C0411-B2` · `C0411-B3` · `C0411-B4` · `C0411-C1` · `C0411-C3` · `C0411-C4` · `C0411-D1` · `C0411-D4` · `C0411-E2` · `C0411-E4` · `C0411-G2` · `C0411-G3` · `C0411-G4` · `C0411-H1` · `C0411-H2` · `C0411-H3` · `C0411-H4` · `C0448-C` · `C0448-J` · `C0522-1` · `C0522-2` · `C0523-1` · `C0523-2` · `C0524-1` · `C0524-2` · `C0525-1` · `C0525-2` · `C2256-1` · `C2256-2` · `C2257-1` · `C2257-2` · `C2257-3` · `C2467-1` · `C2467-2` · `C2467-3` · `C2518-H2`

#### 303-14 — D4 (EWD sheet 04 of 04, p. 12)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Sensor-Vehicle speed (T248) | C0195-1, C0195-2, C2518-B3 |
| Engine control-module (ECM) (D131) | C2518-B3, C2518-C4, C3356-1 |
| Valve-Control-Fuel volume (N168) | C2518-C4, C3356-1 |
| Sensor-Camshaft-position (CMP) (T107) | C0176-1 |
| Sensor-MAF/IAT (T317) | C0149-3, C0149-4, C2518-B1 |
| Sensor-Temperature-Fuel rail (T125) | C2251-1, C2251-2, C2518-F2 |
| Generator (M100) | C0053-1, C2518-D1 |
| Throttle-EGR-Inlet (Y160) | C0272-1, C0272-2, C2518-G4 |
| Actuator-Vane VGT (D363) | C2519-1, C2519-3 |
| Sensor-Temperature and Manifold-Absolute Pressure (TMAP) (T260) | C1558-1, C1558-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: SJ1, SJ4, SJ5

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.75` · `G,0.5` · `G,0.75` · `GN,0.5` · `GP,0.5` · `GW,0.5` · `NU,0.5` · `O,0.5` · `O,0.75` · `OG,0.75` · `ON,0.75` · `ON,1.5` · `OW,1.5` · `OY,0.5` · `OY,0.75` · `PS,0.5` · `PW,0.5` · `SP,0.5` · `SU,0.5` · `U,0.5` · `UG,0.5` · `WP,1.0` · `YP,0.5` · `YU,0.5` · `YU,1.0`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: B→Sheet1, D→Sheet2

**All connector refs seen on this sheet**:

`C0053-1` · `C0053-2` · `C0149-2` · `C0149-3` · `C0149-4` · `C0149-5` · `C0176-1` · `C0176-2` · `C0176-3` · `C0195-1` · `C0195-2` · `C0272-1` · `C0272-2` · `C0272-4` · `C0272-5` · `C0272-6` · `C0411-A1` · `C0411-A2` · `C0411-B1` · `C1558-1` · `C1558-2` · `C1558-3` · `C1558-4` · `C2251-1` · `C2251-2` · `C2518-B1` · `C2518-B2` · `C2518-B3` · `C2518-B4` · `C2518-C3` · `C2518-C4` · `C2518-D1` · `C2518-D2` · `C2518-D3` · `C2518-D4` · `C2518-E1` · `C2518-E2` · `C2518-E4` · `C2518-F1` · `C2518-F2` · `C2518-F3` · `C2518-G1` · `C2518-G2` · `C2518-G3` · `C2518-G4` · `C2519-1` · `C2519-2` · `C2519-3` · `C2519-4` · `C2519-5` · `C3356-1` · `C3356-2`

---

### 412-01 — CLIMATE CONTROL

2 sheet(s), pp. 13–14 of the dump.

#### 412-01 — CLIMATE CONTROL (EWD sheet 01 of 02, p. 13)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Relay-Compressor clutch-Air conditioning (A/C) (R181) | C0712-30, C0712-87 |
| Junction box-Battery (P147) | C0574-3, C0632-1 |
| Relay-main (R100) | C0063-30, C0063-87 |
| Relay-Cooling-fan (R117) | C0019-30, C0019-87 |
| Relay-Blower (R176) | C1269-87, C1269-87A |
| Switch-Ignition (S176) | C0099L-1 |
| Switch pack-Air-conditioning (A/C) (S194) | C0275-1, C0275-4 |
| Junction box-Central (P101) | C0583L-1, C0583L-4 |
| Motor-Blower-Front (M132) | C0056L-1, C0056L-2 |
| Switch-Trinary (S188) | — |
| Switch-Thermostatic (S203) | C1671-1, C1671-2 |
| Engine control-module (ECM) (D131) | C0872-G1 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 5 | 30.0 Amps | C0632-1, C0574-3 |
| FUSE 29 | 20.0 Amps | C0583L-1, C0583L-4 |
| FUSE 42 | 10.0 Amps | C0582L-7, C0582L-10 |
| FUSE 45 | 30.0 Amps | C0582L-11, C0582L-16 |
| LINK 1 | 100.0 Amps | C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A110, A207, A300, A462, A529, A552, SJ1, SJ14, SJ3, SJ8

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,40.0D` · `BG,1.5D` · `BN,2.0D` · `BS,0.5D` · `BS,0.75D` · `BS,1.0D` · `N,10.0D` · `NK,4.0D` · `NLG,1.5D` · `NO,2.0D` · `NO,2.5D` · `NR,2.5D` · `NS,2.5D` · `NW,4.0D` · `O,2.5D` · `PW,0.75D` · `U,1.0D` · `UB,0.5D` · `UB,0.75D` · `UR,0.5D` · `W,1.5D` · `W,4.0D` · `WG,1.0D` · `WO,4.0D` · `YB,1.0D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2, C→Sheet2, D→Sheet2, E→Sheet2, G→Sheet2, H→Sheet2

**All connector refs seen on this sheet**:

`C0019-30` · `C0019-85` · `C0019-86` · `C0019-87` · `C0028L-1` · `C0045-1` · `C0056L-1` · `C0056L-2` · `C0063-30` · `C0063-85` · `C0063-86` · `C0063-87` · `C0094L-1` · `C0099L-1` · `C0192-1` · `C0275-1` · `C0275-4` · `C0275-5` · `C0279-1` · `C0279-2` · `C0279-3` · `C0279-4` · `C0570-1` · `C0570-2` · `C0574-3` · `C0582L-10` · `C0582L-11` · `C0582L-16` · `C0582L-7` · `C0583L-1` · `C0583L-4` · `C0632-1` · `C0712-30` · `C0712-85` · `C0712-86` · `C0712-87` · `C0872-F2` · `C0872-G1` · `C0872-M3` · `C1269-30` · `C1269-85` · `C1269-86` · `C1269-87` · `C1269-87A` · `C1661-1` · `C1671-1` · `C1671-2` · `C1671-3`

#### 412-01 — CLIMATE CONTROL (EWD sheet 02 of 02, p. 14)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Resistor-Blower-motor (G105) | C0068L-2, C0068L-3 |
| Switch-Blower motor (S184) | C0058-4, C0058-5 |
| Fan-Condenser (M137) | C0280-1, C0280-2 |
| Clutch-Compressor-Air-conditioning (A/C) (D149) | C0127-1, C0127-2, C0162-G, C0448-G |
| Engine control-module (ECM) (D131) | C0872-B2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A491, A494, SJ11, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,2.0D` · `BG,1.0` · `BG,1.5D` · `BN,1.5D` · `BN,2.0D` · `NR,1.5D` · `NR,2.5D` · `PW,0.75D` · `U,1.0D` · `UB,0.5D` · `UN,1.0`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, C→Sheet1, D→Sheet1, E→Sheet1, G→Sheet1, H→Sheet1

**All connector refs seen on this sheet**:

`C0058-1` · `C0058-2` · `C0058-4` · `C0058-5` · `C0068L-1` · `C0068L-2` · `C0068L-3` · `C0127-1` · `C0127-2` · `C0162-G` · `C0162-L` · `C0280-1` · `C0280-2` · `C0288-11` · `C0288-13` · `C0288-14` · `C0288-16` · `C0448-G` · `C0448-L` · `C0550-10` · `C0550-8` · `C0550-9` · `C0872-B2` · `C0872-C2` · `C1398-1`

---

### 412-02 — AUXILIARY CLIMATE CONTROL

3 sheet(s), pp. 15–17 of the dump.

#### 412-02 — Non air conditioning (EWD sheet 01 of 01, p. 15)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-2, C0632-1 |
| Switch-Ignition (S176) | C0099L-1 |
| Junction box-Central (P101) | C0056L-2, C0582L-11, C0582L-16 |
| Motor-Blower-Front (M132) | C0056L-1, C0056L-2 |
| Switch-Blower motor (S184) | C0058-1, C0058-5 |
| Resistor-Blower-motor (G105) | C0068L-1, C0068L-3 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 45 | 30.0 Amps | C0582L-11, C0582L-16 |
| LINK 5 | 60.0 Amps | C0632-1, C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A462, A491, A494, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,2.0D` · `B,40.0D` · `BN,1.5D` · `N,10.0D` · `NR,1.5D` · `NR,2.5D` · `NW,4.0D` · `O,2.5D` · `U,1.0D` · `WO,4.0D`

**Cross-sheet headers**: Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0056L-1` · `C0056L-2` · `C0058-1` · `C0058-2` · `C0058-4` · `C0058-5` · `C0068L-1` · `C0068L-2` · `C0068L-3` · `C0099L-1` · `C0192-1` · `C0550-8` · `C0570-2` · `C0582L-11` · `C0582L-16` · `C0632-1` · `C1661-1`

#### 412-02 — Windshield heater (EWD sheet 01 of 01, p. 16)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-2, C0632-1 |
| Relay-Heated front-screen (R208) | C0994-30, C0994-87 |
| Unit-Timer-Heated-front screen (D247) | C1624-2, C1624-8 |
| Instrument cluster (J100) | C1040L-14 |
| Switch-Ignition (S176) | — |
| Junction box-Central (P101) | C0580L-16, C0580L-9 |
| Heated screen-Front (H110) | C0247-1, C2006-1 |
| Switch-Heated-front screen (S261) | — |
| Tell Tale (Y249) | C0131-1, C0131-5 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 36 | 30.0 Amps | C0583L-17, C0583L-18 |
| LINK 5 | 60.0 Amps | C0632-1, C0570-2 |
| LINK 1 | 100.0 Amps | C0575-1 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A299, A462, A632, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.5D` · `B,2.5D` · `B,40.0D` · `KO,0.5D` · `N,10.0D` · `NO,6.0D` · `NP,2.5D` · `NW,4.0D` · `PS,0.5D` · `PS,2.5D` · `PY,0.5D` · `W,4.0D` · `WG,0.5D` · `WN,0.5D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0131-1` · `C0131-4` · `C0131-5` · `C0192-1` · `C0247-1` · `C0285-3` · `C0285-4` · `C0285-5` · `C0285-7` · `C0289-4` · `C0289-7` · `C0289-8` · `C0550-1` · `C0570-2` · `C0575-1` · `C0580L-16` · `C0580L-9` · `C0583L-17` · `C0583L-18` · `C0632-1` · `C0809-1` · `C0994-30` · `C0994-85` · `C0994-86` · `C0994-87` · `C1040L-14` · `C1624-2` · `C1624-4` · `C1624-5` · `C1624-6` · `C1624-8` · `C1661-1` · `C2006-1`

#### 412-02 — Rear window heater (EWD sheet 01 of 01, p. 17)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Rear window heater element (H100) | C0381-1, C0382-1 |
| Junction box-Battery (P147) | C0570-1, C0632-1 |
| Relay-Heated-rear screen (R138) | C0044L-30, C0044L-87 |
| Switch-Ignition (S176) | — |
| Junction box-Central (P101) | C0583L-1, C0583L-2 |
| Instrument cluster (J100) | C1040L-19 |
| Switch-Heated-rear screen (S120) | C0072-4 |
| Tell Tale (Y249) | C0072-1, C0072-5 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 28 | 20.0 Amps | C0583L-1, C0583L-2 |
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| LINK 1 | 100.0 Amps | C0632-1, C0570-1 |
| LINK 2 | 60.0 Amps | C0632-1, C0570-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A17, A4, A462, SJ13, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.0D` · `B,4.0D` · `B,40.0D` · `N,10.0D` · `NK,4.0D` · `NO,1.5D` · `NW,4.0D` · `W,4.0D` · `WB,0.5D` · `WB,1.5D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0044L-30` · `C0044L-85` · `C0044L-86` · `C0044L-87` · `C0045-1` · `C0072-1` · `C0072-4` · `C0072-5` · `C0094L-1` · `C0192-1` · `C0285-13` · `C0285-14` · `C0285-15` · `C0285-2` · `C0285-3` · `C0376-12` · `C0381-1` · `C0382-1` · `C0390-12` · `C0550-5` · `C0550-8` · `C0557-1` · `C0565-1` · `C0570-1` · `C0570-2` · `C0580L-16` · `C0580L-9` · `C0583L-1` · `C0583L-2` · `C0632-1` · `C0704-1` · `C0704-6` · `C1040L-19` · `C1102-1` · `C1102-6` · `C1661-1` · `C1759-12`

---

### 413-00 — INSTRUMENT CLUSTER AND PANEL ILLUMINATION

2 sheet(s), pp. 18–19 of the dump.

#### 413-00 — INSTRUMENT CLUSTER AND PANEL ILLUMINATION (EWD sheet 01 of 02, p. 18)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0574-1, C0632-1 |
| ECU-Alarm (D111) | C0061L-16, C0061L-25 |
| Junction box-Central (P101) | C0583L-1, C0583L-6 |
| Lamp-Interior-Front (B100) | C0355-1, C0355-3 |
| Lamp-Interior-Rear (B104) ×2 | C0356-1, C0356-3 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 7 | 20.0 Amps | C0632-1, C0574-1 |
| FUSE 30 | 10.0 Amps | C0583L-1, C0583L-6 |
| LINK 1 | 10.0 Amps | C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A1, A13, A15, A17, A3, A5, A724, A79, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,2.0D` · `B,40.0D` · `N,10.0D` · `NK,4.0D` · `PN,0.5D` · `PN,1.0D` · `PN,1.5D` · `PU,0.5D` · `PW,0.5D` · `PW,1.0D` · `SW,0.5D`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2

**All connector refs seen on this sheet**:

`C0045-1` · `C0061L-1` · `C0061L-16` · `C0061L-25` · `C0061L-5` · `C0192-1` · `C0259-1` · `C0259-2` · `C0259-3` · `C0287-11` · `C0287-14` · `C0355-1` · `C0355-3` · `C0356-1` · `C0356-3` · `C0357-1` · `C0357-3` · `C0488-1` · `C0488-2` · `C0488-3` · `C0550-8` · `C0570-1` · `C0574-1` · `C0583L-1` · `C0583L-6` · `C0632-1` · `C1209-1` · `C1210-1` · `C1661-1` · `C1991-1`

#### 413-00 — INSTRUMENT CLUSTER AND PANEL ILLUMINATION (EWD sheet 02 of 02, p. 19)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Boot-tail door (S181) ×4 | C1993-1 |
| Earth via-fixings (E110) ×8 | C1993-1 |
| Switch-Door-RH (S127) | C2007-1 |
| Switch-Door-Rear-RH (S129) | C0108-1 |
| Switch-Door-Rear-LH (S130) | C0104-1 |
| Switch-Door-LH (S128) | C0266-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A1, A440

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`PU,0.5D` · `PU,0.75D` · `PU,1.0D` · `SW,0.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1

**All connector refs seen on this sheet**:

`C0104-1` · `C0108-1` · `C0259-4` · `C0266-1` · `C0488-4` · `C0615-1` · `C1992-1` · `C1993-1` · `C1994-1` · `C2004-2` · `C2005-2` · `C2007-1`

---

### 413-01 — INSTRUMENT CLUSTER

3 sheet(s), pp. 20–22 of the dump.

#### 413-01 — INSTRUMENT CLUSTER (EWD sheet 01 of 03, p. 20)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Instrument cluster (J100) | C1040L-14, C1624-6 |
| Unit-Timer-Heated-front screen (D247) | C1624-6 |
| Junction box-Battery (P147) | C0570-2, C0632-1 |
| ECU-Alarm (D111) | C0057L-4 |
| Switch-Transmision-High-Low (S235) | C0685-1 |
| Switch-Ignition (S176) | — |
| Speed transducer (T142) | C0195-3 |
| Junction box-Central (P101) | — |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 30 | 5.0 Amps | C0583L-1, C0583L-6 |
| LINK 5 | 60.0 Amps | C0570-2 |
| LINK 1 | 100.0 Amps | C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |

**Grounds**: GND

**Splices/joints printed**: A462, A724, SJ3, SJ5, SJ6

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,40.0D` · `BR,0.5D` · `GB,0.5D` · `GO,0.75D` · `K,0.5D` · `LGS,0.5D` · `N,10.0D` · `NK,4.0D` · `NW,4.0D` · `PN,0.5D` · `UB,0.5D` · `W,4.0D` · `WB,0.5D` · `WG,0.5D` · `WN,0.5D` · `YP,0.75D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: A→Sheet3, B→Sheet3

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0057L-4` · `C0061L-14` · `C0094L-1` · `C0192-1` · `C0195-3` · `C0285-1` · `C0285-3` · `C0287-12` · `C0287-14` · `C0570-1` · `C0570-2` · `C0580L-16` · `C0580L-9` · `C0583L-1` · `C0583L-6` · `C0632-1` · `C0685-1` · `C1040L-1` · `C1040L-13` · `C1040L-14` · `C1040L-16` · `C1040L-2` · `C1040L-28` · `C1040L-3` · `C1040L-30` · `C1040L-31` · `C1040L-32` · `C1040L-8` · `C1624-6` · `C1661-1`

#### 413-01 — INSTRUMENT CLUSTER (EWD sheet 02 of 03, p. 21)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Instrument cluster (J100) | C1040L-26, C1040L-27 |
| Switch-Reverse-lamp (S103) | C0162-E, C0163-1 |
| Junction box-Central (P101) | C0581L-16, C1040L-27 |
| Main beam indicator (J126) | C0504-18, C1040L-11 |
| ABS module (D125) | C0504-18 |
| Switch-Brake-fluid level (S212) | C0026L-1, C0031L-1 |
| Switch-Hazard-warning (S121) | C0096-8, C1040L-21 |
| Switch-Handbrake (S213) | C0091-1 |
| Earth via-fixings (E110) | C0091-1 |
| Warning lamp-Side lamp (J125) | C0289-18 |
| Relay-Hazard-warning (R141) | C0536L-2, C1040L-24 |
| Engine control-module (ECM) (D131) | C0872-G4, C1040L-4 |
| Switch-Fog guard-lamp-Rear (S111) | C0064-5, C1040L-20 |
| Switch-Buckle-Driver (S394) | C0100-1 |
| Differential lock unit (D150) | C0306-1, C0306-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: GND; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A591, A721, B388, SJ11

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `BR,0.5D` · `BU,0.5D` · `BW,0.5D` · `GN,0.5D` · `GN,1.0D` · `GR,0.5D` · `GW,0.5D` · `LGP,0.5D` · `LGS,0.5D` · `OS,0.75` · `RB,0.5D` · `RS,0.5D` · `RY,0.5D` · `US,0.5D` · `US,1.5D` · `WB,0.5D` · `WP,0.5D` · `WY,0.5D` · `YS,0.5D`

**Cross-sheet headers**: Header (K109) ×5; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0026L-1` · `C0031L-1` · `C0064-5` · `C0091-1` · `C0096-8` · `C0100-1` · `C0162-E` · `C0163-1` · `C0285-13` · `C0287-17` · `C0287-3` · `C0288-11` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-16` · `C0288-17` · `C0288-18` · `C0288-2` · `C0288-20` · `C0289-18` · `C0289-20` · `C0306-1` · `C0306-2` · `C0448-E` · `C0504-17` · `C0504-18` · `C0536L-2` · `C0550-4` · `C0581L-16` · `C0872-G4` · `C1040L-11` · `C1040L-12` · `C1040L-15` · `C1040L-17` · `C1040L-18` · `C1040L-19` · `C1040L-20` · `C1040L-21` · `C1040L-22` · `C1040L-23` · `C1040L-24` · `C1040L-25` · `C1040L-26` · `C1040L-27` · `C1040L-29` · `C1040L-4` · `C1398-1`

#### 413-01 — INSTRUMENT CLUSTER (EWD sheet 03 of 03, p. 22)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Unit-Fuel Tank (D179) ×2 | — |
| Sensor-Fuel level (J111) ×2 | C0114-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GO,0.75D` · `YP,0.75D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1

**All connector refs seen on this sheet**:

`C0114-1` · `C0114-2` · `C0115-1` · `C0115-2` · `C0376-10` · `C0376-11` · `C0390-10` · `C0390-11` · `C1759-10` · `C1759-11` · `C1763-10` · `C1763-11`

---

### 413-06 — HORN

1 sheet(s), pp. 23–23 of the dump.

#### 413-06 — HORN (EWD sheet 01 of 01, p. 23)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | — |
| Switch-Column (S123) | — |
| Switch-Horn (S104) | C1739-7, C1739-8 |
| Horn-RH (L103) | C0004-1, C0004-2, C1267-6 |
| Horn-LH (L102) | C0003-1, C0003-2, C1265-6 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 3 | 20.0 Amps | C0572-1 |
| LINK 1 | 100.0 Amps | C0632-1, C0572-1 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A126, A203, B130

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.75D` · `B,1.5D` · `B,40.0D` · `N,10.0D` · `NP,1.5D` · `PB,0.75D` · `PB,1.5D`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0003-1` · `C0003-2` · `C0004-1` · `C0004-2` · `C0045-1` · `C0192-1` · `C0287-10` · `C0287-7` · `C0287-9` · `C0550-6` · `C0550-7` · `C0572-1` · `C0632-1` · `C1264-3` · `C1264-6` · `C1265-3` · `C1265-6` · `C1266-3` · `C1266-6` · `C1267-3` · `C1267-6` · `C1661-1` · `C1739-7` · `C1739-8`

---

### 413-07 — CLOCK

1 sheet(s), pp. 24–24 of the dump.

#### 413-07 — CLOCK (EWD sheet 01 of 01, p. 24)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-1, C0632-1 |
| Junction box-Central (P101) | C0583L-1, C0583L-6 |
| Clock-Analogue (J107) | C0232-5, C0232-6, C0550-8 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 30 | 10.0 Amps | C0583L-1, C0583L-6 |
| LINK 1 | 100.0 Amps | C0632-1, C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A724, A79, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,2.0D` · `B,40.0D` · `N,10.0D` · `NK,4.0D` · `PN,0.5D`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0045-1` · `C0192-1` · `C0232-5` · `C0232-6` · `C0287-11` · `C0287-14` · `C0550-8` · `C0570-1` · `C0583L-1` · `C0583L-6` · `C0632-1` · `C1661-1`

---

### 414-01 — BATTERY, MOUNTING AND CABLES

25 sheet(s), pp. 25–49 of the dump.

#### 414-01 — Battery junction box (EWD sheet 01 of 06, p. 25)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1 |
| Starter motor (M101) | C0178-1, C0823-1 |
| Generator (M100) | C0034-1 |
| Relay-Glow-plug (R114) | C0215-1 |
| Junction box-Battery (P147) | C0622-1, C0632-1 |
| Switch-Column (S123) | C1739-7 |
| Relay-Window-lift (R143) | C3416L-30 |
| ABS module (D125) | C0504-1 |
| Switch-Ignition (S176) | C0099L-1 |
| Relay-ABS-Return pump (R173) | C0508-3 |
| Relay-Starter (R102) | C0151-30, C0151-86 |
| Relay-main (R100) | C0063-30 |
| Lighting control switch (S100) | C1082-1 |
| ECU-Alarm (D111) | C0061L-25 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| MEGA FUSE | 400.0 Amps | C1641-1 |
| FUSE 3 | 20.0 Amps | C0572-1 |
| FUSE 2 | 20.0 Amps | C0573-3 |
| FUSE 1 | 30.0 Amps | C0573-4 |
| FUSE 4 | 20.0 Amps | C0573-1 |
| FUSE 5 | 30.0 Amps | C0574-3 |
| FUSE 7 | 20.0 Amps | C0574-1 |
| FUSE 6 | 15.0 Amps | C0574-2 |
| LINK 1 | 100.0 Amps | C0632-1, C0622-1 |
| LINK 2 | 60.0 Amps | C0570-1 |
| LINK 3 | 60.0 Amps | C0571-1 |
| LINK 4 | 30.0 Amps | C0571-2 |
| LINK 5 | 60.0 Amps | C0570-2 |
| LINK 6 | 30.0 Amps | C0571-3 |

**Grounds**: none printed

**Splices/joints printed**: A462, SJ8
**NOT USED (V101) markers**: ×1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,40.0D` · `N,10.0D` · `N,6.0D` · `NK,4.0D` · `NLG,1.5D` · `NO,2.5D` · `NO,6.0D` · `NP,1.5D` · `NR,4.0D` · `NS,4.0D` · `NU,3.0D` · `NW,2.5D` · `NW,4.0D` · `P,3.0D` · `PN,1.5D` · `R,25.0` · `R,40.0D` · `W,4.0D` · `WO,4.0D` · `WR,4.0D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet5, B→Sheet5, D→Sheet5, E→Sheet6, F→Sheet4, G→Sheet2, L→Sheet5, M→Sheet6, Z→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0034-1` · `C0045-1` · `C0061L-25` · `C0063-30` · `C0063-85` · `C0063-87` · `C0090L-1` · `C0094L-1` · `C0099L-1` · `C0151-30` · `C0151-86` · `C0178-1` · `C0192-1` · `C0215-1` · `C0504-1` · `C0508-3` · `C0570-1` · `C0570-2` · `C0571-1` · `C0571-2` · `C0571-3` · `C0572-1` · `C0573-1` · `C0573-3` · `C0573-4` · `C0574-1` · `C0574-2` · `C0574-3` · `C0575-1` · `C0622-1` · `C0632-1` · `C0823-1` · `C1082-1` · `C1641-1` · `C1661-1` · `C1739-7` · `C3416L-30` · `C3416L-87`

#### 414-01 — Battery junction box (EWD sheet 02 of 06, p. 26)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Central (P101) | C0580L-1, C0580L-2 |
| ABS module (D125) | C0504-2 |
| Switch-Washer-Rear screen (S114) | C0073-1 |
| ECU-Delay-Windscreen-wiper (D113) | C0303L-8 |
| Speed transducer (T142) | C0195-1 |
| Switch-Brake-1 (S334) | C0075L-1 |
| Switch-Clutch pedal-position (S258) | C0667L-2 |
| Switch-Brake-2 (S335) | C0029L-1 |
| Switch-Reverse-lamp (S103) | C0162-F, C0163-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 8 | 10.0 Amps | C0580L-1, C0580L-2 |
| FUSE 9 | 10.0 Amps | C0580L-4 |
| FUSE 10 | 10.0 Amps | C0580L-5, C0580L-6 |
| FUSE 11 | 15.0 Amps | C0580L-8 |
| FUSE 12 | 10.0 Amps | C0580L-9, C0580L-10 |
| FUSE 13 | 10.0 Amps | C0580L-12 |
| FUSE 14 | 10.0 Amps | C0580L-14 |
| FUSE 15 | 5.0 Amps | C0580L-16 |

**Grounds**: none printed

**Splices/joints printed**: A368, A594, A7, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GO,0.5D` · `GO,1.0D` · `GO,1.5D` · `LGP,1.0D` · `NS,4.0D` · `R,0.75` · `W,1.5D` · `W,4.0D` · `WG,0.5D` · `WG,1.0D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: G→Sheet1, H→Sheet3, J→Sheet6, K→Sheet4, Y→Sheet5, Z→Sheet1

**All connector refs seen on this sheet**:

`C0029L-1` · `C0073-1` · `C0075L-1` · `C0162-F` · `C0163-2` · `C0195-1` · `C0285-10` · `C0285-3` · `C0303L-8` · `C0448-F` · `C0504-2` · `C0580L-1` · `C0580L-10` · `C0580L-12` · `C0580L-14` · `C0580L-16` · `C0580L-2` · `C0580L-4` · `C0580L-5` · `C0580L-6` · `C0580L-8` · `C0580L-9` · `C0667L-2`

#### 414-01 — Battery junction box (EWD sheet 03 of 06, p. 27)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Central (P101) | C0288-2, C0581L-1, C0581L-2 |
| Lighting control switch (S100) | C1082-2 |
| Lamp-Side-Front-LH (A113) | C0538-2, C1265-5 |
| Lamp-Side-Front-RH (A112) | C0537-2, C1267-5 |
| Switch-Hazard-warning (S121) | C0096-1 |
| Switch-Column (S123) ×2 | C0581L-9, C1739-6 |
| Headlamp-RH (A100) ×2 | C0011-2 |
| Headlamp-LH (A101) ×2 | C0009-2 |
| Relay-Headlamp (R123) | C0282L-87, C0581L-17 |
| ECU-Lamp-Fog-guard-Rear (D155) | C0543-2 |
| Relay-Sounder-Alarm (R200) | C0731L-87A |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 18 | 10.0 Amps | C0581L-1, C0581L-2 |
| FUSE 19 | 10.0 Amps | C0581L-4 |
| FUSE 20 | 10.0 Amps | C0581L-6 |
| FUSE 21 | 10.0 Amps | C0581L-7, C0581L-8 |
| FUSE 22 | 10.0 Amps | C0581L-9, C0581L-10 |
| FUSE 23 | 10.0 Amps | C0581L-12 |
| FUSE 24 | 10.0 Amps | C0581L-13, C0581L-14 |
| FUSE 25 | 10.0 Amps | C0581L-16 |
| FUSE 26 | 10.0 Amps | C0581L-17, C0581L-18 |
| FUSE 27 | 10.0 Amps | C0581L-19, C0581L-20 |

**Grounds**: none printed

**Splices/joints printed**: A305, A700, A721

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`OR,1.0D` · `PB,1.5D` · `R,1.5D` · `RB,0.5D` · `RB,1.0D` · `RO,0.5D` · `RO,1.0D` · `U,2.0D` · `UB,1.5D` · `UK,1.5D` · `UO,1.5D` · `UP,1.0D` · `UR,1.5D` · `US,1.5D` · `UW,2.0D` · `W,4.0D` · `WG,1.0D`

**Cross-sheet headers**: Header (K109) ×3.
**Header letter → continuation sheet, as printed**: H→Sheet2

**All connector refs seen on this sheet**:

`C0009-1` · `C0009-2` · `C0011-1` · `C0011-2` · `C0096-1` · `C0282L-87` · `C0286-1` · `C0287-8` · `C0288-1` · `C0288-2` · `C0537-2` · `C0538-2` · `C0543-2` · `C0581L-1` · `C0581L-10` · `C0581L-12` · `C0581L-13` · `C0581L-14` · `C0581L-16` · `C0581L-17` · `C0581L-18` · `C0581L-19` · `C0581L-2` · `C0581L-20` · `C0581L-4` · `C0581L-6` · `C0581L-7` · `C0581L-8` · `C0581L-9` · `C0731L-87A` · `C1082-2` · `C1264-1` · `C1264-2` · `C1264-5` · `C1265-1` · `C1265-2` · `C1265-5` · `C1266-1` · `C1266-2` · `C1266-5` · `C1267-1` · `C1267-2` · `C1267-5` · `C1739-5` · `C1739-6`

#### 414-01 — Battery junction box (EWD sheet 04 of 06, p. 28)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Relay-Glow-plug (R114) | C0215-3 |
| Glow plug (T171) | C0476-1 |
| Junction box-Central (P101) | C0582L-1, C0582L-2 |
| Engine control-module (ECM) (D131) ×2 | C0872-L3 |
| Relay-Cooling-fan (R117) | C0019-85 |
| Sensor-MAF/IAT (T317) | C0149-3 |
| Relay-Compressor clutch-Air conditioning (A/C) (R181) | C0582L-3, C0712-85 |
| Switch pack-Air-conditioning (A/C) (S194) | C0275-1 |
| Cigar lighter-Front (J112) | C0089-2 |
| Radio/cassette-player (F100) | C0098-7 |
| Motor-Blower-Front (M132) | C0056L-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 38 | 10.0 Amps | C0582L-1, C0582L-2 |
| FUSE 39 | 5.0 Amps | C0582L-3, C0582L-4 |
| FUSE 41 | 5.0 Amps | C0582L-7, C0582L-8 |
| FUSE 42 | 10.0 Amps | C0582L-10 |
| FUSE 43 | 20.0 Amps | C0582L-11, C0582L-12 |
| FUSE 44 | 5.0 Amps | C0582L-14 |
| FUSE 45 | 30.0 Amps | C0582L-16 |

**Grounds**: none printed

**Splices/joints printed**: SJ1, SJ2

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GO,1.0D` · `NO,1.5D` · `NO,2.0D` · `NO,2.5D` · `NU,6.0` · `O,2.5D` · `PG,1.0D` · `R,6.0` · `RG,0.5D` · `RG,1.5D` · `SP,0.5` · `W,1.5D` · `WG,1.0D` · `WO,0.5D` · `WO,4.0D` · `YB,6.0D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: F→Sheet1, K→Sheet2, N→Sheet5

**All connector refs seen on this sheet**:

`C0019-85` · `C0056L-2` · `C0089-2` · `C0098-7` · `C0149-3` · `C0162-H` · `C0203-1` · `C0215-2` · `C0215-3` · `C0275-1` · `C0448-H` · `C0476-1` · `C0582L-1` · `C0582L-10` · `C0582L-11` · `C0582L-12` · `C0582L-14` · `C0582L-16` · `C0582L-2` · `C0582L-3` · `C0582L-4` · `C0582L-7` · `C0582L-8` · `C0712-85` · `C0872-G2` · `C0872-L3` · `C1039-1` · `C3355-1`

#### 414-01 — Battery junction box (EWD sheet 05 of 06, p. 29)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Central (P101) | C0583L-1, C0583L-2 |
| Relay-Heated-rear screen (R138) | C0044L-87 |
| Relay-Cooling-fan (R117) | C0019-30 |
| Radio/cassette-player (F100) | C0098-4 |
| Switch-Hazard-warning (S121) | C0096-2 |
| Switch-Heater-Seat-LH (S162) | C0250-1 |
| Switch-Window-Front-RH (S138) | C0242-2 |
| Switch-Window-Front-LH (S139) | C0321-2 |
| Relay-Heated front-screen (R208) | C0994-30 |
| Holder-Fuse (P110) | C0602-1, C0602-2 |
| Engine control-module (ECM) (D131) | C0411-H1 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 28 | 20.0 Amps | C0583L-1, C0583L-2 |
| FUSE 29 | 20.0 Amps | C0583L-4 |
| FUSE 30 | 10.0 Amps | C0583L-6 |
| FUSE 31 | 15.0 Amps | C0583L-8 |
| FUSE 33 | 20.0 Amps | C0583L-11, C0583L-12 |
| FUSE 34 | 20.0 Amps | C0583L-14 |
| FUSE 35 | 20.0 Amps | C0583L-16 |
| FUSE 36 | 30.0 Amps | C0583L-17, C0583L-18 |

**Grounds**: none printed

**Splices/joints printed**: A110, A207, A325, A703, A724, SJ16

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`LGW,1.0D` · `N,1.5D` · `NK,4.0D` · `NO,1.5D` · `NO,2.0D` · `NO,2.5D` · `NO,6.0D` · `NP,2.5D` · `NS,2.5D` · `NS,4.0D` · `PN,0.5D` · `PN,1.0D` · `RG,1.5D` · `SO,1.5D` · `UW,1.5`

**Cross-sheet headers**: Header (K109).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, D→Sheet1, L→Sheet1, N→Sheet4, Y→Sheet2

**All connector refs seen on this sheet**:

`C0019-30` · `C0044L-87` · `C0096-2` · `C0098-4` · `C0162-C` · `C0162-J` · `C0242-2` · `C0250-1` · `C0287-14` · `C0321-2` · `C0411-H1` · `C0448-C` · `C0448-J` · `C0583L-1` · `C0583L-11` · `C0583L-12` · `C0583L-14` · `C0583L-16` · `C0583L-17` · `C0583L-18` · `C0583L-2` · `C0583L-4` · `C0583L-6` · `C0583L-8` · `C0602-1` · `C0602-2` · `C0994-30` · `C2518-H2`

#### 414-01 — Battery junction box (EWD sheet 06 of 06, p. 30)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Socket-Accessory (V103) ×2 | C0350-1 |
| Relay-Rear-wiper (R137) | C0124-8 |
| Sounder-Battery backed (D154) | C0666-2 |
| ECU-Alarm (D111) | C0057L-8 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A1, A103, A15, A26, A295, A91

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `K,0.3` · `P,3.0D` · `PN,1.0D` · `PN,1.5D` · `WG,1.0D`

**Cross-sheet headers**: Header (K109).
**Header letter → continuation sheet, as printed**: E→Sheet1, J→Sheet2, M→Sheet1

**All connector refs seen on this sheet**:

`C0057L-8` · `C0124-8` · `C0288-8` · `C0288-9` · `C0350-1` · `C0376-13` · `C0378-1` · `C0390-13` · `C0392-1` · `C0666-2` · `C0704-4` · `C0929-6` · `C1102-4` · `C1260-6` · `C1264-9` · `C1265-9` · `C1305-6` · `C1759-13` · `C1761-1` · `C1765-1`

#### 414-01 — Header joints (EWD sheet 01 of 05, p. 31)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Central (P101) ×2 | C0285-10, C0580L-2 |
| ECU-Alarm (D111) | C0061L-10 |
| Sounder-Battery backed (D154) | C0666-1 |
| Instrument cluster (J100) ×2 | C0285-13, C1040L-19 |
| Relay-Heated-rear screen (R138) | C0044L-86 |
| Switch-Heated-rear screen (S120) ×2 | C0072-4 |
| Switch-Wash/wipe-Windscreen (S117) | C0285-18, C1740-2 |
| Pump-Washer-Windscreen (M153) | C0008-2 |
| ECU-Delay-Windscreen-wiper (D113) | C0303L-6 |
| Unit-Timer-Heated-front screen (D247) | C1624-4 |
| Relay-Window-lift (R143) | C3416L-85 |
| Relay-Headlamp (R123) | C0282L-86 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**NOT USED (V101) markers**: ×3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `LGB,0.5D` · `WB,0.5D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0008-2` · `C0044L-86` · `C0061L-10` · `C0072-1` · `C0072-4` · `C0282L-86` · `C0285-1` · `C0285-10` · `C0285-11` · `C0285-12` · `C0285-13` · `C0285-14` · `C0285-15` · `C0285-16` · `C0285-17` · `C0285-18` · `C0285-19` · `C0285-2` · `C0285-20` · `C0285-3` · `C0285-4` · `C0285-5` · `C0285-6` · `C0285-7` · `C0285-8` · `C0285-9` · `C0303L-6` · `C0580L-16` · `C0580L-2` · `C0666-1` · `C1040L-19` · `C1040L-2` · `C1264-10` · `C1264-12` · `C1265-10` · `C1265-12` · `C1624-4` · `C1740-2` · `C3416L-85`

#### 414-01 — Header joints (EWD sheet 02 of 05, p. 32)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Hazard-warning (S121) | C0096-7, C0287-2 |
| Turn signal indicator/hazard flasher lamp-Rear-LH (A119) | C0928-2 |
| Instrument cluster (J100) | C0287-3, C1040L-22 |
| Trailer pick-up (P124) | C0499-1 |
| Switch-Column (S123) | C0287-4, C1739-4 |
| Lamp-Side repeater-Front-LH (A121) | C0013-1 |
| ECU-Alarm (D111) | C0057L-6, C0287-5 |
| Turn signal indicator/hazard warning lamp-Front LH (A117) | C0001-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A101, A104

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GR,0.5D` · `GR,0.75D` · `GR,1.0D` · `GR,1.5` · `GR,1.5D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0001-2` · `C0013-1` · `C0057L-6` · `C0096-7` · `C0287-1` · `C0287-2` · `C0287-3` · `C0287-4` · `C0287-5` · `C0287-6` · `C0376-4` · `C0390-4` · `C0499-1` · `C0718-1` · `C0928-2` · `C0929-1` · `C1040L-22` · `C1264-4` · `C1265-4` · `C1739-4`

#### 414-01 — Header joints (EWD sheet 03 of 05, p. 33)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Column (S123) ×2 | C1739-8 |
| Horn-RH (L103) | C0003-2 |
| Junction box-Central (P101) ×2 | C0581L-19 |
| Horn-LH (L102) | C0004-2 |
| Lamp-Interior-Front (B100) | C0259-3, C0355-3, C0488-3 |
| Clock-Analogue (J107) | C0232-6 |
| Radio/cassette-player (F100) | C0098-4 |
| Diagnostic socket (V100) | C0040L-16 |
| Instrument cluster (J100) ×2 | C1040L-1 |
| Switch-Hazard-warning (S121) | C0096-9 |
| ECU-Alarm (D111) | C0057L-1 |
| Turn signal indicator/hazard flasher lamp-Rear-RH (A118) | C0376-5, C0390-5, C0837-2 |
| Lamp-Side repeater-Front-RH (A120) | C0012-1 |
| Trailer pick-up (P124) | C0499-4, C0718-3 |
| Turn signal indicator/hazard warning lamp-Front RH (A116) | C0002-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A204, A724, A79, A98

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GW,0.5D` · `GW,0.75D` · `GW,1.0D` · `GW,1.5` · `GW,1.5D` · `PB,0.75D` · `PB,1.5D` · `PN,0.5D` · `PN,1.0D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0002-2` · `C0003-2` · `C0004-2` · `C0012-1` · `C0040L-16` · `C0057L-1` · `C0096-9` · `C0098-4` · `C0232-6` · `C0259-3` · `C0287-10` · `C0287-11` · `C0287-12` · `C0287-13` · `C0287-14` · `C0287-15` · `C0287-16` · `C0287-17` · `C0287-18` · `C0287-19` · `C0287-20` · `C0287-7` · `C0287-8` · `C0287-9` · `C0355-3` · `C0376-5` · `C0390-5` · `C0488-3` · `C0499-4` · `C0581L-19` · `C0583L-6` · `C0718-3` · `C0837-2` · `C0929-3` · `C1040L-1` · `C1040L-23` · `C1264-6` · `C1265-6` · `C1266-4` · `C1266-6` · `C1267-4` · `C1267-6` · `C1739-2` · `C1739-8`

#### 414-01 — Header joints (EWD sheet 04 of 05, p. 34)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Battery (P147) | C0574-2 |
| Relay-Sounder-Alarm (R200) | C0731L-85 |
| Sounder-Battery backed (D154) | C0666-2, C1264-9, C1265-9 |
| ECU-Alarm (D111) | C0057L-8 |
| Stop lamp switch (S215) | C0075L-2 |
| Tail lamp unit-LH (A139) ×2 | C0121-2 |
| Engine control-module (ECM) (D131) | C0872-E3 |
| Tail lamp unit-RH (A140) | C0125-2 |
| Trailer pick-up (P124) ×2 | C0499-6 |
| Switch-Handbrake (S213) | C0091-1 |
| ABS module (D125) | C0504-9 |
| Instrument cluster (J100) ×2 | C1040L-12 |
| Switch-Brake-fluid level (S212) | C0026L-1 |
| Junction box-Central (P101) | C0581L-2 |
| License plate lamp (A136) | C0138-1 |
| Lamp-Side-Front-LH (A113) | C0538-2, C1264-5, C1265-5 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A102, A221, A295, A659, A80

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `BW,0.5D` · `GP,0.75D` · `GP,1.0D` · `GP,1.5` · `GP,1.5D` · `PN,1.0D` · `PN,1.5D` · `RB,0.5D` · `RB,1.0D` · `RB,1.5` · `RB,1.5D` · `WY,0.5D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0026L-1` · `C0057L-8` · `C0075L-2` · `C0091-1` · `C0121-2` · `C0121-3` · `C0125-2` · `C0138-1` · `C0288-1` · `C0288-10` · `C0288-17` · `C0288-18` · `C0288-19` · `C0288-2` · `C0288-20` · `C0288-3` · `C0288-4` · `C0288-5` · `C0288-6` · `C0288-7` · `C0288-8` · `C0288-9` · `C0376-2` · `C0376-6` · `C0390-2` · `C0390-6` · `C0499-6` · `C0499-7` · `C0504-9` · `C0538-2` · `C0574-2` · `C0581L-2` · `C0666-2` · `C0718-2` · `C0718-5` · `C0731L-85` · `C0731L-87` · `C0872-E3` · `C0929-2` · `C0929-5` · `C1040L-12` · `C1040L-25` · `C1264-5` · `C1264-9` · `C1265-5` · `C1265-9`

#### 414-01 — Header joints (EWD sheet 05 of 05, p. 35)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| ECU-Alarm (D111) | C0057L-5 |
| Relay-Sounder-Alarm (R200) | C0731L-86 |
| Sounder-Battery backed (D154) | C0666-3 |
| Junction box-Central (P101) | C0286-1, C0581L-6 |
| Motor-Headlamp-levelling-RH (M129) | C0070-3 |
| Switch-Window-Front-RH (S138) | C0242-6 |
| Switch-Fog guard-lamp-Rear (S111) | C0064-2 |
| Switch-Window-Front-LH (S139) | C0321-6 |
| Switch-Hazard-warning (S121) | C0096-4 |
| Cigar lighter-Front (J112) | C0074-1, C0286-4 |
| Switch-Washer-Rear screen (S114) | C0073-5 |
| Clock-Analogue (J107) | C0232-2 |
| Switch-Heater-Seat-RH (S161) | C0249-2 |
| Switch-Headlamp-levelling (S109) | C0093-4 |
| Switch-Heater-Seat-LH (S162) | C0250-2 |
| Switch pack-Air-conditioning (A/C) (S194) | C0275-2 |
| Motor-Headlamp-levelling-LH (M130) | C0071-3, C1264-7, C1265-7 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A546, A616, A621

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `OW,0.5D` · `RO,0.5D` · `RO,1.0D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0057L-5` · `C0064-2` · `C0070-3` · `C0071-3` · `C0073-5` · `C0074-1` · `C0093-4` · `C0093-5` · `C0096-4` · `C0232-2` · `C0242-6` · `C0249-2` · `C0250-2` · `C0275-2` · `C0286-1` · `C0286-10` · `C0286-11` · `C0286-13` · `C0286-14` · `C0286-15` · `C0286-16` · `C0286-17` · `C0286-18` · `C0286-2` · `C0286-3` · `C0286-4` · `C0286-5` · `C0286-6` · `C0286-7` · `C0286-8` · `C0286-9` · `C0321-6` · `C0581L-6` · `C0666-3` · `C0731L-86` · `C1264-11` · `C1264-7` · `C1265-11` · `C1265-7` · `C1266-7` · `C1267-7`

#### 414-01 — Splices (EWD sheet 01 of 08, p. 36)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Central (P101) ×2 | C0582L-3 |
| Relay-main (R100) | C0063-87 |
| Relay-Glow-plug (R114) | C0215-2 |
| Holder-Fuse (P110) | C0602-1 |
| Relay-Cooling-fan (R117) ×2 | C0019-85 |
| Relay-Compressor clutch-Air conditioning (A/C) (R181) ×2 | C0712-85 |
| Switch-Headlamp-levelling (S109) | C0093-2 |
| Motor-Headlamp-levelling-LH (M130) | C0071-1 |
| Motor-Headlamp-levelling-RH (M129) | C0070-1 |
| Junction box-Battery (P147) | C0574-2 |
| Sounder-Battery backed (D154) | C0666-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A110, A147, A207, A295, SJ1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `NO,1.5D` · `NO,2.0D` · `NO,2.5D` · `NS,2.5D` · `PN,1.5D` · `UY,0.5D` · `UY,1.0D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0019-30` · `C0019-85` · `C0063-87` · `C0070-1` · `C0071-1` · `C0093-2` · `C0215-2` · `C0288-8` · `C0574-2` · `C0582L-3` · `C0583L-4` · `C0602-1` · `C0666-2` · `C0712-30` · `C0712-85` · `C1264-14` · `C1264-9` · `C1265-14` · `C1265-9` · `C1266-8` · `C1267-8`

#### 414-01 — Splices (EWD sheet 02 of 08, p. 37)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| ECU-Alarm (D111) ×2 | C0057L-3 |
| Motor-Lock-Tail door (M114) ×2 | C0617-2 |
| Motor-Central door-locking-Rear-LH (M167) ×2 | C1996-2 |
| Motor-Central door-locking-Rear-RH (M166) ×2 | C1996-2 |
| Motor-Central door-locking-Passenger (M237) ×2 | C0327-1 |
| Motor-Central door-locking-Driver (M236) ×2 | C0342-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A334, A360, A5, A6

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`K,0.75D` · `K,1.0D` · `K,1.5D` · `O,0.75D` · `O,1.0D` · `O,1.5D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0057L-2` · `C0057L-3` · `C0259-5` · `C0259-6` · `C0327-1` · `C0327-2` · `C0336-1` · `C0336-2` · `C0338-1` · `C0338-2` · `C0342-1` · `C0342-2` · `C0459-1` · `C0459-2` · `C0462-1` · `C0462-2` · `C0488-5` · `C0488-6` · `C0617-1` · `C0617-2` · `C0806-1` · `C0806-2` · `C1984-1` · `C1984-2` · `C1986-1` · `C1986-2` · `C1987-1` · `C1987-2` · `C1988-1` · `C1988-2` · `C1989-1` · `C1989-2` · `C1990-1` · `C1990-2` · `C1996-1` · `C1996-2` · `C2004-1` · `C2004-3` · `C2005-1` · `C2005-3` · `C2008-1` · `C2008-2`

#### 414-01 — Splices (EWD sheet 03 of 08, p. 38)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Wash/wipe-Windscreen (S117) | C1510-4, C1740-6 |
| Motor-Wiper-Windscreen (M105) | C0030-4 |
| ECU-Delay-Windscreen-wiper (D113) | C0303L-8 |
| Junction box-Central (P101) ×2 | C0580L-8 |
| Switch-Column (S123) | C1739-3 |
| Relay-Hazard-warning (R141) | C0536L-8 |
| Switch-Hazard-warning (S121) | C0096-6 |
| Relay-Heated front-screen (R208) | C0994-87 |
| Heated screen-Front (H110) | C0247-1 |
| Switch-Heated-front screen (S261) | C0131-5 |
| Switch-Heater-Seat-LH (S162) | C0250-1 |
| Switch-Heater-Seat-RH (S161) | C0249-1 |
| Switch-Ignition (S176) | C0028L-1 |
| Junction box-Battery (P147) | C0570-2 |
| Relay-Starter (R102) | C0151-30 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A325, A368, A376, A428, A462

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`LGN,1.5D` · `LGW,1.0D` · `NW,4.0D` · `PS,0.5D` · `PS,2.5D` · `WG,1.0D` · `WG,1.5D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0028L-1` · `C0030-4` · `C0096-6` · `C0131-5` · `C0151-30` · `C0247-1` · `C0249-1` · `C0250-1` · `C0303L-8` · `C0536L-8` · `C0570-2` · `C0580L-8` · `C0583L-12` · `C0994-87` · `C1510-4` · `C1511-4` · `C1739-3` · `C1740-6`

#### 414-01 — Splices (EWD sheet 04 of 08, p. 39)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| ECU-Lamp-Fog-guard-Rear (D155) | C0543-3 |
| Instrument cluster (J100) | C1040L-20 |
| Switch-Fog guard-lamp-Rear (S111) | C0064-5 |
| Diode (G126) | C0439-1, C0718-8 |
| Lamp-Fog-Rear-LH (A111) ×2 | C2122-2 |
| Motor-Blower-Front (M132) | C0056L-1 |
| Switch-Blower motor (S184) ×2 | C0058-5, C0508-1 |
| Relay-ABS-Return pump (R173) | C0508-1 |
| Pump-Return-ABS (M152) | C0507L-1 |
| Resistor-Blower-motor (G105) ×2 | C0068L-3 |
| ABS module (D125) | C0504-8 |
| Switch-Thermostatic (S203) | C0275-4, C1671-3 |
| Switch pack-Air-conditioning (A/C) (S194) | C0275-4 |
| Relay-Blower (R176) ×2 | C1269-30 |
| Cigar lighter-Front (J112) | C0074-1 |
| Relay-Headlamp (R123) | C0282L-87 |
| Switch-Column (S123) | C0723-4, C1739-1 |
| Clock-Analogue (J107) | C0232-2 |
| Junction box-Central (P101) | C0581L-17 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A305, A388, A491, A494, A501, A529, A546, A552, B388

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`BS,0.5D` · `BS,1.0D` · `NR,1.5D` · `NR,2.5D` · `NR,4.0D` · `RO,0.5D` · `RY,0.5D` · `RY,1.0D` · `RY,1.5` · `RY,1.5D` · `U,1.0D` · `U,2.0D` · `W,1.5D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0056L-1` · `C0058-2` · `C0058-5` · `C0064-5` · `C0068L-1` · `C0068L-3` · `C0074-1` · `C0232-2` · `C0275-4` · `C0282L-87` · `C0376-3` · `C0376-8` · `C0390-3` · `C0390-8` · `C0439-1` · `C0504-8` · `C0507L-1` · `C0508-1` · `C0543-3` · `C0581L-17` · `C0718-8` · `C0723-4` · `C0929-8` · `C1040L-20` · `C1269-30` · `C1269-85` · `C1269-87A` · `C1305-8` · `C1671-3` · `C1739-1` · `C1759-3` · `C1759-8` · `C1763-3` · `C1763-8` · `C2121-2` · `C2122-2`

#### 414-01 — Splices (EWD sheet 05 of 08, p. 40)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Boot-tail door (S181) ×4 | C0615-1 |
| ECU-Alarm (D111) | C0061L-16 |
| Switch-Door-RH (S127) | C2007-1 |
| Switch-Door-Rear-RH (S129) | C0108-1 |
| Switch-Door-Rear-LH (S130) | C0104-1 |
| Instrument cluster (J100) | C1040L-26 |
| Diode (G126) | C0595-1, C0718-7 |
| Switch-Reverse-lamp (S103) | C0162-E, C0163-1, C0448-E |
| Lamp-Reverse-RH (A129) ×2 | C2119-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A1, A440, A591

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GN,0.5D` · `GN,1.0D` · `GN,1.5` · `GN,1.5D` · `OS,0.75` · `PU,0.5D` · `PU,0.75D` · `PU,1.0D` · `S,1.5D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0061L-16` · `C0104-1` · `C0108-1` · `C0162-E` · `C0163-1` · `C0259-4` · `C0376-7` · `C0376-9` · `C0390-7` · `C0390-9` · `C0448-E` · `C0488-4` · `C0595-1` · `C0615-1` · `C0718-7` · `C0929-7` · `C1040L-26` · `C1305-7` · `C1759-7` · `C1759-9` · `C1763-7` · `C1763-9` · `C1992-1` · `C1993-1` · `C1994-1` · `C2004-2` · `C2005-2` · `C2007-1` · `C2119-2` · `C2120-2`

#### 414-01 — Splices (EWD sheet 06 of 08, p. 41)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction-box engine (P108) | C0580L-12 |
| Switch-Brake-1 (S334) | C0075L-1 |
| Switch-Brake-2 (S335) | C0029L-1 |
| Switch-Clutch pedal-position (S258) | C0667L-2 |
| Switch-Heater-Seat-LH (S162) | C0250-2 |
| Switch-Heated-front screen (S261) | C0131-2 |
| Switch-Heater-Seat-RH (S161) | C0249-2 |
| Switch-Blower motor (S184) | C0051-2 |
| Switch-Washer-Rear screen (S114) | C0073-5 |
| Switch-Hazard-warning (S121) | C0096-4 |
| Switch-Heated-rear screen (S120) | C0072-2 |
| Radio/cassette-player (F100) | C0098-6 |
| Switch-Wiper-Rear (S116) | C0079-2 |
| Relay-Window-lift (R143) | C3416L-87 |
| Junction box-Central (P101) ×2 | C0580L-5 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A594, A616, A621, SJ16

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GO,0.5D` · `GO,1.5D` · `NS,4.0D` · `RO,0.5D`

**Cross-sheet headers**: Header (K109) ×2.

**All connector refs seen on this sheet**:

`C0029L-1` · `C0051-2` · `C0072-2` · `C0073-5` · `C0075L-1` · `C0079-2` · `C0096-4` · `C0098-6` · `C0131-2` · `C0249-2` · `C0250-2` · `C0286-16` · `C0286-17` · `C0580L-12` · `C0580L-5` · `C0583L-11` · `C0667L-2` · `C3416L-87`

#### 414-01 — Splices (EWD sheet 07 of 08, p. 42)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Junction box-Central (P101) ×5 | C0376-13, C0580L-6 |
| Relay-Rear-wiper (R137) | C0124-6 |
| Switch-Washer-Rear screen (S114) | C0073-1 |
| Motor-Wiper-Rear screen (M106) | C1105-2 |
| Lamp-Side-Front-RH (A112) | C0537-2 |
| Trailer pick-up (P124) | C0499-5 |
| Tail lamp unit-RH (A140) ×2 | C0125-3 |
| Radio/cassette-player (F100) | C0098-4 |
| Switch-Ignition (S176) | C0094L-1 |
| Relay-Glow-plug (R114) | C0215-3 |
| Glow plug (T171) | C1039-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A1, A53, A7, A700, A724, A97, SJ2, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`PN,0.5D` · `RO,0.5D` · `RO,1.0D` · `RO,1.5` · `RO,1.5D` · `W,4.0D` · `WG,0.5D` · `WG,1.0D` · `YB,6.0D`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0073-1` · `C0094L-1` · `C0098-4` · `C0124-6` · `C0124-8` · `C0125-3` · `C0215-3` · `C0287-14` · `C0376-1` · `C0376-13` · `C0390-1` · `C0390-13` · `C0489-3` · `C0499-5` · `C0537-2` · `C0580L-1` · `C0580L-6` · `C0580L-9` · `C0581L-4` · `C0581L-7` · `C0582L-1` · `C0583L-6` · `C0704-4` · `C0718-4` · `C0929-4` · `C1039-1` · `C1102-4` · `C1105-2` · `C1266-5` · `C1267-5` · `C1305-4` · `C1759-1` · `C1759-13` · `C1763-1`

#### 414-01 — Splices (EWD sheet 08 of 08, p. 43)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Holder-Fuse (P110) | C0602-2 |
| Engine control-module (ECM) (D131) ×3 | C0411-H1 |
| Junction box-Central (P101) | C0581L-16 |
| Headlamp-LH (A101) | C0009-1 |
| Instrument cluster (J100) ×3 | C1040L-27 |
| Lamp-Interior-Front (B100) ×3 | C0355-3 |
| Clock-Analogue (J107) | C0232-6 |
| Junction box-Battery (P147) | C0574-3 |
| Relay-main (R100) | C0063-30 |
| Diagnostic socket (V100) ×2 | C0040L-14 |
| Relay-Sounder-Alarm (R200) | C0731L-85 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A17, A5, A659, A703, A721, A79, SJ5, SJ6, SJ8

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`GB,0.5D` · `N,1.5D` · `NLG,1.5D` · `PN,0.5D` · `PN,1.0D` · `PN,1.5D` · `UB,0.5D` · `US,0.5D` · `US,1.5D` · `UW,1.5`

**Cross-sheet headers**: Header (K109) ×2.

**All connector refs seen on this sheet**:

`C0009-1` · `C0040L-14` · `C0040L-6` · `C0063-30` · `C0063-85` · `C0162-C` · `C0162-J` · `C0232-6` · `C0259-3` · `C0287-11` · `C0288-10` · `C0355-3` · `C0356-3` · `C0357-3` · `C0411-H1` · `C0448-C` · `C0448-J` · `C0488-3` · `C0574-3` · `C0581L-16` · `C0602-2` · `C0731L-85` · `C0731L-87` · `C0872-A4` · `C0872-B4` · `C1040L-16` · `C1040L-27` · `C1040L-32` · `C1264-1` · `C1265-1` · `C2518-H2`

#### 414-01 — Ground distribution (EWD sheet 01 of 06, p. 44)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Blower motor (S184) | C0058-1 |
| Pump-Return-ABS (M152) | C0507L-2, C0550-2 |
| Switch-Bonnet (S224) | C0007L-1 |
| Fan-Condenser (M137) | C0280-2, C0550-10 |
| Switch-Washer-Rear screen (S114) | C0073-2 |
| Relay-Heated-rear screen (R138) | C0044L-85, C0550-5 |
| Switch-Transmision-High-Low (S235) | C0685-3 |
| Switch pack-Air-conditioning (A/C) (S194) | C0275-5 |
| Clock-Analogue (J107) | C0232-5 |
| Switch-Thermostatic (S203) | C1671-1 |
| Switch-Heated-rear screen (S120) | C0072-5 |
| Relay-Blower (R176) | C1269-87 |
| Switch-Hazard-warning (S121) | C0096-5 |
| Switch-Wiper-Rear (S116) | C0079-4 |
| Switch-Trinary (S188) | C0279-2 |
| Lamp-Interior-Front (B100) ×2 | C1210-1 |
| Radio/cassette-player (F100) | C0098-8 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A1, A300, SJ13, SJ14

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.0D` · `B,3.0D`

**Cross-sheet headers**: Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet4, B→Sheet4, C→Sheet4, D→Sheet3, E→Sheet3

**All connector refs seen on this sheet**:

`C0007L-1` · `C0044L-85` · `C0051-1` · `C0058-1` · `C0072-5` · `C0073-2` · `C0079-4` · `C0096-5` · `C0098-8` · `C0232-5` · `C0259-1` · `C0275-5` · `C0279-2` · `C0280-2` · `C0361-1` · `C0488-1` · `C0507L-2` · `C0550-1` · `C0550-10` · `C0550-2` · `C0550-3` · `C0550-4` · `C0550-5` · `C0550-6` · `C0550-7` · `C0550-8` · `C0550-9` · `C0685-3` · `C1210-1` · `C1269-86` · `C1269-87` · `C1671-1` · `C1991-1`

#### 414-01 — Ground distribution (EWD sheet 02 of 06, p. 45)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Sensor-Ultrasonic (T232) ×2 | C0359-2 |
| Diagnostic socket (V100) | C0040L-4 |
| Instrument cluster (J100) | C1040L-17 |
| Speed transducer (T142) | C0195-2 |
| ECU-Lamp-Fog-guard-Rear (D155) | C0543-1 |
| Differential lock unit (D150) | C0306-2 |
| Clutch-Compressor-Air-conditioning (A/C) (D149) | C0127-2, C0162-G, C0448-G |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A525, SJ11

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `BG,1.0`

**Cross-sheet headers**: Header (K109).

**All connector refs seen on this sheet**:

`C0040L-4` · `C0040L-5` · `C0127-2` · `C0162-G` · `C0195-2` · `C0259-9` · `C0288-11` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-15` · `C0288-16` · `C0306-2` · `C0359-2` · `C0448-G` · `C0488-9` · `C0543-1` · `C0719-2` · `C1040L-17` · `C1398-1`

#### 414-01 — Ground distribution (EWD sheet 03 of 06, p. 46)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Pump-Washer-Windscreen (M153) | C0008-1 |
| Motor-Headlamp-levelling-LH (M130) | C0071-2 |
| Pump-Washer-Rear screen (M154) | C0021-1 |
| Headlamp-LH (A101) | C0009-3 |
| Lamp-Side-Front-LH (A113) | C0538-1 |
| Horn-LH (L102) | C0003-1 |
| Turn signal indicator/hazard warning lamp-Front LH (A117) | C0001-1 |
| Lamp-Side repeater-Front-LH (A121) | C0013-2 |
| Sounder-Battery backed (D154) | C0666-4 |
| Unit-Sounder-Alarm (D110) | C0520-1 |
| Headlamp-RH (A100) | C0011-3 |
| Lamp-Side-Front-RH (A112) | C0537-1 |
| Lamp-Side repeater-Front-RH (A120) | C0012-2 |
| Turn signal indicator/hazard warning lamp-Front RH (A116) | C0002-1 |
| Horn-RH (L103) | C0004-1 |
| Motor-Headlamp-levelling-RH (M129) | C0070-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A126, A203, B130

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,0.75D` · `B,1.0D` · `B,1.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: D→Sheet1, E→Sheet1

**All connector refs seen on this sheet**:

`C0001-1` · `C0002-1` · `C0003-1` · `C0004-1` · `C0008-1` · `C0009-3` · `C0011-3` · `C0012-2` · `C0013-2` · `C0021-1` · `C0070-2` · `C0071-2` · `C0520-1` · `C0537-1` · `C0538-1` · `C0666-4` · `C1264-3` · `C1265-3` · `C1266-3` · `C1267-3`

#### 414-01 — Ground distribution (EWD sheet 04 of 06, p. 47)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Window-Front-LH (S139) | C0321-1 |
| Relay-ABS-Return pump (R173) | C0508-4 |
| Switch-Window-Front-RH (S138) | C0242-1 |
| Motor-Central door-locking-Driver (M236) | C0342-4 |
| Relay-Window-lift (R143) | C3416L-86 |
| Unit-Timer-Heated-front screen (D247) | C1624-2 |
| Relay-Heated front-screen (R208) | C0994-86 |
| Cigar lighter-Front (J112) | C0089-1, C0289-9 |
| ECU-Delay-Windscreen-wiper (D113) | C0303L-4 |
| Motor-Wiper-Windscreen (M105) | C0030-1, C1510-1, C1511-1 |
| Switch-Headlamp-levelling (S109) | C0093-3 |
| Switch-Buckle-Driver (S394) | C0100-2 |
| Switch-Fog guard-lamp-Rear (S111) | C0064-4 |
| Switch-Brake-fluid level (S212) | C0031L-1 |
| Relay-Hazard-warning (R141) | C0536L-4 |
| ECU-Alarm (D111) | C0057L-11 |
| Relay-Headlamp (R123) | C0282L-85 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D`

**Cross-sheet headers**: Header (K109).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, C→Sheet1

**All connector refs seen on this sheet**:

`C0030-1` · `C0031L-1` · `C0057L-11` · `C0064-4` · `C0089-1` · `C0093-3` · `C0100-2` · `C0242-1` · `C0282L-85` · `C0289-1` · `C0289-10` · `C0289-11` · `C0289-12` · `C0289-13` · `C0289-14` · `C0289-15` · `C0289-16` · `C0289-17` · `C0289-18` · `C0289-19` · `C0289-2` · `C0289-20` · `C0289-3` · `C0289-4` · `C0289-5` · `C0289-6` · `C0289-7` · `C0289-8` · `C0289-9` · `C0303L-4` · `C0321-1` · `C0336-3` · `C0342-4` · `C0459-3` · `C0508-4` · `C0536L-4` · `C0994-86` · `C1510-1` · `C1511-1` · `C1624-2` · `C3416L-86`

#### 414-01 — Ground distribution (EWD sheet 05 of 06, p. 48)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| License plate lamp (A136) | C0139-1 |
| Socket-Accessory (V103) | C1412-1, C1692-1 |
| Turn signal indicator/hazard flasher lamp-Rear-RH (A118) ×2 | C0837-1 |
| Lamp-Fog-Rear-LH (A111) | C2121-1 |
| Turn signal indicator/hazard flasher lamp-Rear-LH (A119) ×2 | C2119-1 |
| Tail lamp unit-RH (A140) ×2 | C0125-1 |
| Tail lamp unit-LH (A139) | C0490-1 |
| Trailer pick-up (P124) ×2 | C0499-3, C0718-9 |
| Lamp-Reverse-RH (A129) | C2120-1 |
| Motor-Wiper-Rear screen (M106) | C0388-1 |
| Rear window heater element (H100) | C0382-1 |
| Lamp-High mounted stop (A126) | — |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A17, A4, A46, SJ1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,1.5D` · `B,2.0` · `B,2.0D` · `B,2.5D` · `B,4.0D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0125-1` · `C0139-1` · `C0139-2` · `C0382-1` · `C0388-1` · `C0489-1` · `C0490-1` · `C0499-3` · `C0557-1` · `C0704-6` · `C0718-9` · `C0837-1` · `C0929-9` · `C1102-6` · `C1105-3` · `C1305-9` · `C1412-1` · `C1413-1` · `C1692-1` · `C1745-1` · `C1756-1` · `C2119-1` · `C2120-1` · `C2121-1`

#### 414-01 — Ground distribution (EWD sheet 06 of 06, p. 49)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Heated screen-Front (H110) | C2006-1 |
| Engine control-module (ECM) (D131) | C0809-1, C0872-B3 |
| Switch-Heater-Seat-LH (S162) | C0250-5 |
| Switch-Heater-Seat-RH (S161) | C0249-5 |
| Switch-Heated-front screen (S261) | C0131-4 |
| ABS module (D125) | C0504-12 |
| Heated seat-LH (H104) | C0237-2, C0751-2, C1403-2 |
| License plate lamp (A136) | C0138-2 |
| Heated seat-RH (H103) | C0237-2, C0752-2, C1401-2 |
| Lamp-Fog-Rear-LH (A111) | C2122-1 |
| Turn signal indicator/hazard flasher lamp-Rear-LH (A119) | C0928-1 |
| Tail lamp unit-LH (A139) | C0121-1 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A632, A710, A77, SJ12, SJ7

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,0.75D` · `B,1.0D` · `B,1.5D` · `B,2.5D` · `B,4.0D` · `BY,0.75`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0121-1` · `C0131-4` · `C0138-2` · `C0162-A` · `C0162-B` · `C0237-2` · `C0249-5` · `C0250-5` · `C0362-1` · `C0411-G1` · `C0448-A` · `C0448-B` · `C0504-12` · `C0558-1` · `C0751-2` · `C0752-2` · `C0807-1` · `C0809-1` · `C0872-B3` · `C0872-F4` · `C0872-L4` · `C0872-M4` · `C0928-1` · `C1401-2` · `C1403-2` · `C1947-1` · `C1964-1` · `C2006-1` · `C2122-1` · `C2518-H1`

---

### 415-00 — INFORMATION AND ENTERTAINMENT SYSTEM

1 sheet(s), pp. 50–50 of the dump.

#### 415-00 — INFORMATION AND ENTERTAINMENT SYSTEM (EWD sheet 01 of 01, p. 50)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Radio/cassette-player (F100) | C0092-3, C1661-1 |
| Front Speaker-RH (F103) | C1577-1 |
| Junction box-Battery (P147) | C0570-1, C0632-1 |
| Front Tweeter-RH (F109) | C0531-3 |
| Front Speaker-LH (F104) | C0340-1 |
| Switch-Ignition (S176) | — |
| Front Tweeter-LH (F110) | C0530-3 |
| Junction box-Central (P101) | C0583L-1, C0583L-6 |
| Rear Speaker-LH (F106) | C0310-1 |
| Rear Speaker-RH (F105) | C0308-1 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 30 | 10.0 Amps | C0583L-1, C0583L-6 |
| FUSE 44 | 5.0 Amps | C0582L-11, C0582L-14 |
| LINK 1 | 100.0 Amps | C0632-1, C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A462, A724

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,40.0D` · `BG,0.5D` · `BK,0.5D` · `BN,0.5D` · `BO,0.5D` · `BR,0.5D` · `BU,0.5D` · `BW,0.5D` · `BY,0.5D` · `N,10.0D` · `NK,4.0D` · `NW,4.0D` · `PN,0.5D` · `WO,0.5D` · `WO,4.0D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0092-1` · `C0092-2` · `C0092-3` · `C0092-4` · `C0092-5` · `C0092-6` · `C0092-7` · `C0092-8` · `C0098-4` · `C0098-7` · `C0098-8` · `C0099L-1` · `C0192-1` · `C0308-1` · `C0309-1` · `C0310-1` · `C0311-1` · `C0340-1` · `C0361-1` · `C0369-1` · `C0379-1` · `C0379-2` · `C0379-3` · `C0379-4` · `C0393-1` · `C0393-2` · `C0393-3` · `C0393-4` · `C0530-1` · `C0530-3` · `C0531-1` · `C0531-3` · `C0570-1` · `C0570-2` · `C0582L-11` · `C0582L-14` · `C0583L-1` · `C0583L-6` · `C0632-1` · `C1492-1` · `C1577-1` · `C1661-1` · `C1762-1` · `C1762-2` · `C1762-3` · `C1762-4`

---

### 417-01 — EXTERIOR LIGHTING

14 sheet(s), pp. 51–64 of the dump.

#### 417-01 — Headlamp levelling (EWD sheet 01 of 01, p. 51)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-3, C0632-1, C1082-1 |
| Lighting control switch (S100) | C1082-1, C1082-2 |
| Junction box-Central (P101) | C0286-1, C0581L-1, C0581L-6 |
| Switch-Headlamp-levelling (S109) | C0093-3, C0093-5, C0289-13 |
| Motor-Headlamp-levelling-LH (M130) | C0071-1, C0071-2 |
| Motor-Headlamp-levelling-RH (M129) | C0070-1, C0070-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 20 | 10.0 Amps | C0581L-1, C0581L-6 |
| LINK 6 | 30.0 Amps | C0632-1, C0571-3 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A147, A203, B130

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.5D` · `B,40.0` · `N,10.0` · `NU,3.0D` · `R,1.5D` · `RO,0.5D` · `RO,1.0D` · `UY,0.5D` · `UY,1.0D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0045-1` · `C0070-1` · `C0070-2` · `C0070-3` · `C0071-1` · `C0071-2` · `C0071-3` · `C0093-2` · `C0093-3` · `C0093-4` · `C0093-5` · `C0192-1` · `C0286-1` · `C0286-13` · `C0286-14` · `C0286-5` · `C0286-6` · `C0286-7` · `C0286-8` · `C0289-13` · `C0289-20` · `C0550-4` · `C0550-6` · `C0550-7` · `C0571-3` · `C0581L-1` · `C0581L-6` · `C0632-1` · `C1082-1` · `C1082-2` · `C1264-14` · `C1264-3` · `C1264-7` · `C1265-14` · `C1265-3` · `C1265-7` · `C1266-3` · `C1266-7` · `C1266-8` · `C1267-3` · `C1267-7` · `C1267-8` · `C1661-1`

#### 417-01 — Head/Side lamps (EWD sheet 01 of 03, p. 52)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Switch-Column (S123) | — |
| Switch-Dip (S101) | C1739-1, C1739-5, C1739-6 |
| Junction box-Battery (P147) | C0572-1 |
| Switch-Headlamp flash (S108) | C1739-7 |
| Lighting control switch (S100) | C1082-1, C1082-2 |
| Switch-Ignition (S176) | — |
| Relay-Headlamp (R123) | C0282L-30, C0282L-87 |
| Junction box-Central (P101) | C0581L-10, C0581L-9, C1266-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 3 | 20.0 Amps | C0572-1 |
| FUSE 22 | 10.0 Amps | C0581L-9, C0581L-10 |
| FUSE 23 | 10.0 Amps | C0581L-12 |
| FUSE 18 | 10.0 Amps | C0581L-1, C0581L-2 |
| FUSE 19 | 10.0 Amps | C0581L-4 |
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 24 | 10.0 Amps | C0581L-13, C0581L-14 |
| FUSE 25 | 10.0 Amps | C0581L-16 |
| LINK 1 | 100.0 Amps | C0572-1 |
| LINK 6 | 30.0 Amps | C0632-1, C0571-3 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A305, A462, A700, A721, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,40.0D` · `N,10.0D` · `NP,1.5D` · `NU,3.0D` · `NW,4.0D` · `R,1.5D` · `RB,0.5D` · `RB,1.0D` · `RO,1.0D` · `U,2.0D` · `U,2.5D` · `UB,1.5D` · `UK,1.5D` · `UO,1.5D` · `UR,1.5D` · `US,0.5D` · `US,1.5D` · `UW,2.0D` · `W,4.0D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2, C→Sheet3, D→Sheet2, E→Sheet2, F→Sheet2, G→Sheet2, H→Sheet3, J→Sheet2, K→Sheet2, L→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0192-1` · `C0282L-30` · `C0282L-85` · `C0282L-86` · `C0282L-87` · `C0285-2` · `C0285-3` · `C0285-4` · `C0285-8` · `C0288-1` · `C0288-2` · `C0288-3` · `C0288-4` · `C0570-2` · `C0571-3` · `C0572-1` · `C0580L-16` · `C0580L-9` · `C0581L-1` · `C0581L-10` · `C0581L-12` · `C0581L-13` · `C0581L-14` · `C0581L-16` · `C0581L-2` · `C0581L-4` · `C0581L-9` · `C0632-1` · `C1082-1` · `C1082-2` · `C1082-4` · `C1264-1` · `C1264-2` · `C1265-1` · `C1265-2` · `C1266-1` · `C1266-2` · `C1267-1` · `C1267-2` · `C1661-1` · `C1739-1` · `C1739-5` · `C1739-6` · `C1739-7`

#### 417-01 — Head/Side lamps (EWD sheet 02 of 03, p. 53)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Headlamp-LH (A101) | — |
| Main beam-LH (Y135) | C0009-1, C0009-3 |
| Dipped beam-LH (Y136) | C0009-2 |
| Lamp-Side-Front-LH (A113) | C0538-1, C0538-2, C1265-5 |
| Headlamp-RH (A100) | — |
| Dipped beam-RH (Y133) | C0011-2, C0011-3 |
| Main beam-RH (Y132) | C0011-1 |
| Lamp-Side-Front-RH (A112) | C0537-1, C0537-2, C1267-5 |
| Instrument cluster (J100) | — |
| Warning lamp-Side lamp (J125) | C1040L-17, C1040L-25 |
| Main beam indicator (J126) | C1040L-27 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A126, A224, B130, B224

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `RB,0.5D` · `RO,0.5D` · `RO,1.0D` · `UB,1.5D` · `UK,1.5D` · `UO,1.5D` · `US,0.5D` · `US,1.5D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, D→Sheet1, E→Sheet1, F→Sheet1, G→Sheet1, J→Sheet1, K→Sheet1, L→Sheet1

**All connector refs seen on this sheet**:

`C0009-1` · `C0009-2` · `C0009-3` · `C0011-1` · `C0011-2` · `C0011-3` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-16` · `C0289-16` · `C0289-20` · `C0537-1` · `C0537-2` · `C0538-1` · `C0538-2` · `C0550-4` · `C0550-6` · `C0550-7` · `C1040L-17` · `C1040L-25` · `C1040L-27` · `C1264-3` · `C1264-5` · `C1265-3` · `C1265-5` · `C1266-3` · `C1266-5` · `C1267-3` · `C1267-5` · `C1398-1`

#### 417-01 — Head/Side lamps (EWD sheet 03 of 03, p. 54)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| License plate lamp (A136) ×3 | C0138-1, C0138-2 |
| Tail lamp unit-LH (A139) ×3 | — |
| Lamp-Tail-LH (A115) ×2 | C0121-1, C0121-3 |
| Lamp-Tail-RH (A114) ×4 | C0490-1, C0490-3 |
| Tail lamp unit-RH (A140) ×3 | — |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A1, A102, A17, A19, A2, A27, A4, A46, A53, A55, A77, A80, A97, SJ1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,1.5D` · `B,4.0D` · `RB,0.5D` · `RB,1.5D` · `RO,1.0D` · `RO,1.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: C→Sheet1, H→Sheet1

**All connector refs seen on this sheet**:

`C0121-1` · `C0121-3` · `C0125-1` · `C0125-3` · `C0138-1` · `C0138-2` · `C0139-1` · `C0140-1` · `C0376-1` · `C0376-2` · `C0390-1` · `C0390-2` · `C0489-1` · `C0489-3` · `C0490-1` · `C0490-3` · `C0557-1` · `C0558-1` · `C0564-1` · `C0565-1` · `C1412-1` · `C1413-1` · `C1759-1` · `C1759-2` · `C1763-1` · `C1763-2`

#### 417-01 — Turn signal indicators and hazard flashers (EWD sheet 01 of 03, p. 55)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-1, C0632-1 |
| Relay-Hazard-warning (R141) | C0536L-2, C0536L-4 |
| Switch-Column (S123) | — |
| Switch-Direction-indicator (S105) | C1739-2, C1739-3 |
| Switch-Hazard-warning (S121) | C0096-3, C0096-6 |
| Switch-Ignition (S176) | — |
| Instrument cluster (J100) | C1040L-21, C1040L-24 |
| Junction box-Central (P101) | C0583L-1, C0583L-8 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 31 | 15.0 Amps | C0583L-1, C0583L-8 |
| FUSE 21 | 10.0 Amps | C0581L-7, C0581L-8 |
| LINK 1 | 100.0 Amps | C0632-1, C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A376, A462, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.5D` · `B,40.0D` · `BR,0.5D` · `GR,0.5D` · `GR,1.0D` · `GW,0.5D` · `GW,1.0D` · `LG,1.5D` · `LGN,1.5D` · `LGP,0.5D` · `N,10.0D` · `NK,4.0D` · `NW,4.0D` · `PN,1.0D` · `W,4.0D` · `WG,1.0D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2, C→Sheet2, D→Sheet3, E→Sheet3, F→Sheet2, G→Sheet2, H→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0096-1` · `C0096-2` · `C0096-3` · `C0096-6` · `C0096-7` · `C0096-8` · `C0096-9` · `C0192-1` · `C0287-1` · `C0287-15` · `C0287-16` · `C0287-17` · `C0287-18` · `C0287-19` · `C0287-2` · `C0287-20` · `C0287-3` · `C0287-4` · `C0287-5` · `C0287-6` · `C0289-15` · `C0289-20` · `C0536L-2` · `C0536L-4` · `C0536L-6` · `C0536L-8` · `C0570-1` · `C0570-2` · `C0581L-7` · `C0581L-8` · `C0583L-1` · `C0583L-8` · `C0632-1` · `C1040L-17` · `C1040L-21` · `C1040L-22` · `C1040L-23` · `C1040L-24` · `C1661-1` · `C1739-2` · `C1739-3` · `C1739-4`

#### 417-01 — Turn signal indicators and hazard flashers (EWD sheet 02 of 03, p. 56)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Turn signal indicator/hazard warning lamp-Front RH (A116) | C0002-1, C0002-2 |
| Lamp-Side repeater-Front-RH (A120) | C0012-1, C0012-2 |
| Turn signal indicator/hazard flasher lamp-Rear-RH (A118) ×2 | C1756-1, C1756-2 |
| ECU-Alarm (D111) | C0057L-6 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A16, A17, A203, A204, A4, A46, A51, A98

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,0.75D` · `B,1.0D` · `B,1.5D` · `B,4.0D` · `GR,0.5D` · `GW,0.5D` · `GW,0.75D` · `GW,1.0D` · `GW,1.5D`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, C→Sheet1, F→Sheet1, G→Sheet1, H→Sheet1, J→Sheet3

**All connector refs seen on this sheet**:

`C0002-1` · `C0002-2` · `C0012-1` · `C0012-2` · `C0057L-1` · `C0057L-6` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-16` · `C0376-5` · `C0390-5` · `C0550-4` · `C0550-6` · `C0550-7` · `C0557-1` · `C0565-1` · `C0837-1` · `C0837-2` · `C1266-3` · `C1266-4` · `C1267-3` · `C1267-4` · `C1398-1` · `C1413-1` · `C1756-1` · `C1756-2` · `C1759-5` · `C1763-5`

#### 417-01 — Turn signal indicators and hazard flashers (EWD sheet 03 of 03, p. 57)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Turn signal indicator/hazard flasher lamp-Rear-LH (A119) ×2 | C1745-1, C1745-2 |
| Turn signal indicator/hazard warning lamp-Front LH (A117) | C0001-1, C0001-2 |
| Lamp-Side repeater-Front-LH (A121) | C0013-1, C0013-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A101, A104, A12, A126, A19, A58, A77, B130, SJ1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,0.75D` · `B,1.5D` · `B,4.0D` · `GR,0.5D` · `GR,0.75D` · `GR,1.0D` · `GR,1.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: D→Sheet1, E→Sheet1, J→Sheet2

**All connector refs seen on this sheet**:

`C0001-1` · `C0001-2` · `C0013-1` · `C0013-2` · `C0376-4` · `C0390-4` · `C0558-1` · `C0564-1` · `C0928-1` · `C0928-2` · `C1264-3` · `C1264-4` · `C1265-3` · `C1265-4` · `C1412-1` · `C1745-1` · `C1745-2` · `C1759-4` · `C1763-4`

#### 417-01 — Stop and reverse lamps (EWD sheet 01 of 03, p. 58)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-2, C0632-1 |
| Switch-Ignition (S176) | — |
| Junction box-Central (P101) | C0448-F, C0580L-14, C0580L-9 |
| Switch-Reverse-lamp (S103) | C0163-1, C0163-2 |
| Switch-Brake-1 (S334) | C0075L-1, C0075L-2 |
| Switch-Clutch pedal-position (S258) | C0667L-1, C0667L-2, C0872-G3 |
| Engine control-module (ECM) (D131) | C0872-G3 |
| Switch-Brake-2 (S335) | C0029L-1, C0029L-2, C0872-F3 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 14 | 10.0 Amps | C0580L-9, C0580L-14 |
| FUSE 13 | 15.0 Amps | C0580L-12 |
| LINK 5 | 60.0 Amps | C0632-1, C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A462, A591, A594, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,50.0D` · `BR,0.5D` · `BW,0.5D` · `GN,1.0D` · `GO,0.5D` · `GO,1.5D` · `GP,0.75D` · `GP,1.0D` · `GP,1.5D` · `LGP,1.0D` · `N,10.0D` · `NW,4.0D` · `OS,0.75` · `R,0.75` · `S,1.5D` · `W,4.0D`

**Cross-sheet headers**: Header (K109).
**Header letter → continuation sheet, as printed**: A→Sheet3, B→Sheet2, C→Sheet2, D→Sheet3, E→Sheet2, F→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0029L-1` · `C0029L-2` · `C0045-1` · `C0075L-1` · `C0075L-2` · `C0094L-1` · `C0162-E` · `C0162-F` · `C0163-1` · `C0163-2` · `C0192-1` · `C0288-5` · `C0288-6` · `C0288-7` · `C0376-6` · `C0376-7` · `C0390-6` · `C0390-7` · `C0448-E` · `C0448-F` · `C0570-2` · `C0580L-12` · `C0580L-14` · `C0580L-9` · `C0632-1` · `C0667L-1` · `C0667L-2` · `C0872-E3` · `C0872-F3` · `C0872-G3` · `C1661-1` · `C1759-6` · `C1759-7` · `C1763-6` · `C1763-7`

#### 417-01 — Stop and reverse lamps (EWD sheet 02 of 03, p. 59)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Lamp-Reverse-RH (A129) ×2 | C2120-1, C2120-2 |
| Tail lamp unit-RH (A140) ×2 | C0489-1, C0489-2 |
| Tail lamp unit-LH (A139) ×2 | C0490-1, C0490-2 |
| Lamp-High mounted stop (A126) | C0382-1, C0704-6, C0832-1, C1102-6 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A17, A210, A221, A4, A46, A77, SJ1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,1.5D` · `B,2.0D` · `B,4.0D` · `GP,1.5D` · `S,1.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: B→Sheet1, C→Sheet1, E→Sheet1, F→Sheet1

**All connector refs seen on this sheet**:

`C0121-1` · `C0121-2` · `C0125-1` · `C0125-2` · `C0382-1` · `C0489-1` · `C0489-2` · `C0490-1` · `C0490-2` · `C0557-1` · `C0558-1` · `C0704-2` · `C0704-6` · `C0832-1` · `C1102-2` · `C1102-6` · `C1412-1` · `C1413-1` · `C2119-1` · `C2119-2` · `C2120-1` · `C2120-2`

#### 417-01 — Stop and reverse lamps (EWD sheet 03 of 03, p. 60)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Lamp-Reverse-RH (A129) | C2119-1, C2119-2 |
| Tail lamp unit-RH (A140) | C0125-1, C0125-2 |
| Lamp-High mounted stop (A126) | C0382-1, C0704-6, C0832-1, C1102-6 |
| Tail lamp unit-LH (A139) | C0121-1, C0121-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A19, A200, A4

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,1.5D` · `B,4.0D` · `GP,1.5D` · `S,1.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet1, D→Sheet1

**All connector refs seen on this sheet**:

`C0121-1` · `C0121-2` · `C0125-1` · `C0125-2` · `C0382-1` · `C0564-1` · `C0565-1` · `C0704-2` · `C0704-6` · `C0832-1` · `C1102-2` · `C1102-6` · `C2119-1` · `C2119-2`

#### 417-01 — Rear fog guard lamps (EWD sheet 01 of 02, p. 61)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-3, C0632-1 |
| Lighting control switch (S100) | C1082-1, C1082-4 |
| Switch-Fog guard-lamp-Rear (S111) | C0064-5 |
| Switch-Ignition (S176) | — |
| ECU-Lamp-Fog-guard-Rear (D155) | C0543-1, C0543-4 |
| Junction box-Central (P101) | C0580L-16, C0580L-9 |
| Instrument cluster (J100) | C1040L-17, C1040L-20 |
| Relay-Headlamp (R123) | C0282L-30, C0282L-87 |
| Switch-Column (S123) | C0285-3, C1739-1 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 26 | 10.0 Amps | C0581L-17, C0581L-18 |
| LINK 6 | 30.0 Amps | C0632-1, C0571-3 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A305, A388, A462, B388, SJ11, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,40.0D` · `BS,0.5D` · `N,10.0D` · `NU,3.0D` · `NW,4.0D` · `RY,0.5D` · `RY,1.0D` · `U,2.0D` · `U,2.5D` · `UP,1.0D` · `W,4.0D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×3; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0064-1` · `C0064-4` · `C0064-5` · `C0094L-1` · `C0192-1` · `C0282L-30` · `C0282L-85` · `C0282L-86` · `C0282L-87` · `C0285-3` · `C0285-4` · `C0285-5` · `C0285-8` · `C0288-11` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-16` · `C0289-14` · `C0289-16` · `C0289-20` · `C0543-1` · `C0543-2` · `C0543-3` · `C0543-4` · `C0550-4` · `C0570-2` · `C0571-3` · `C0580L-16` · `C0580L-9` · `C0581L-17` · `C0581L-18` · `C0632-1` · `C1040L-17` · `C1040L-20` · `C1082-1` · `C1082-4` · `C1398-1` · `C1661-1` · `C1739-1`

#### 417-01 — Rear fog guard lamps (EWD sheet 02 of 02, p. 62)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Lamp-Fog-Rear-LH (A111) ×2 | C2122-1, C2122-2 |
| License plate lamp (A136) | C0139-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A19, A77, SJ1

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,1.5D` · `B,4.0D` · `RY,1.0D` · `W,1.5D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0139-1` · `C0139-2` · `C0376-8` · `C0390-8` · `C0558-1` · `C0564-1` · `C1412-1` · `C1759-8` · `C1763-8` · `C2121-1` · `C2121-2` · `C2122-1` · `C2122-2`

#### 417-01 — Trailer socket (EWD sheet 01 of 02, p. 63)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-3, C0632-1, C1082-1 |
| Lighting control switch (S100) | C1082-1, C1082-2 |
| Stop lamp switch (S215) | C0075L-2 |
| Junction box-Central (P101) | C0581L-1, C0581L-4 |
| ECU-Lamp-Fog-guard-Rear (D155) | C0543-3 |
| Switch-Column (S123) | C1739-4 |
| Switch-Hazard-warning (S121) | C0096-7 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 19 | 10.0 Amps | C0581L-1, C0581L-4 |
| FUSE 18 | 10.0 Amps | C0581L-2 |
| LINK 6 | 30.0 Amps | C0632-1, C0571-3 |

**Grounds**: none printed

**Splices/joints printed**: A388, A700, B388

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,40.0` · `GP,1.0D` · `GP,1.5D` · `GR,0.5D` · `GR,1.0D` · `GW,0.5D` · `GW,1.0D` · `N,10.0` · `NU,3.0D` · `R,1.5D` · `RB,0.5D` · `RB,1.0D` · `RO,1.0D` · `RY,1.0D`

**Cross-sheet headers**: Header (K109) ×3.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2, C→Sheet2, D→Sheet2, E→Sheet2, F→Sheet2

**All connector refs seen on this sheet**:

`C0045-1` · `C0075L-2` · `C0096-7` · `C0096-9` · `C0192-1` · `C0287-1` · `C0287-15` · `C0287-16` · `C0287-18` · `C0287-2` · `C0287-4` · `C0288-3` · `C0288-4` · `C0288-5` · `C0288-6` · `C0543-3` · `C0571-3` · `C0581L-1` · `C0581L-2` · `C0581L-4` · `C0632-1` · `C1082-1` · `C1082-2` · `C1661-1` · `C1739-2` · `C1739-4`

#### 417-01 — Trailer socket (EWD sheet 02 of 02, p. 64)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Diode (G126) | C0439-1, C0439-2, C0718-8, C0929-8 |
| Trailer pick-up (P124) | C0499-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A1, A101, A102, A12, A16, A17, A200, A210, A221, A27, A4, A46, A51, A53, A55, A58, A97, A98

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,2.0` · `B,2.0D` · `B,2.5D` · `B,4.0D` · `GP,1.0D` · `GP,1.5` · `GP,1.5D` · `GR,1.0D` · `GR,1.5` · `GR,1.5D` · `GW,1.0D` · `GW,1.5` · `GW,1.5D` · `RB,0.5D` · `RB,1.5` · `RB,1.5D` · `RO,1.0D` · `RO,1.5` · `RO,1.5D` · `RY,1.0D` · `RY,1.5` · `RY,1.5D`

**Cross-sheet headers**: none printed.
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, C→Sheet1, E→Sheet1, F→Sheet1

**All connector refs seen on this sheet**:

`C0376-1` · `C0376-2` · `C0376-3` · `C0376-4` · `C0376-5` · `C0376-6` · `C0390-1` · `C0390-2` · `C0390-3` · `C0390-4` · `C0390-5` · `C0390-6` · `C0439-1` · `C0439-2` · `C0499-1` · `C0499-2` · `C0499-3` · `C0499-4` · `C0499-5` · `C0499-6` · `C0499-7` · `C0557-1` · `C0565-1` · `C0718-1` · `C0718-2` · `C0718-3` · `C0718-4` · `C0718-5` · `C0718-8` · `C0718-9` · `C0929-1` · `C0929-2` · `C0929-3` · `C0929-4` · `C0929-5` · `C0929-8` · `C0929-9` · `C1305-1` · `C1305-2` · `C1305-3` · `C1305-4` · `C1305-5` · `C1305-8` · `C1305-9` · `C1413-1` · `C1759-1` · `C1759-2` · `C1759-3` · `C1759-4` · `C1759-5` · `C1759-6` · `C1763-1` · `C1763-2` · `C1763-3` · `C1763-4` · `C1763-5` · `C1763-6`

---

### 417-02 — INTERIOR LIGHTING

2 sheet(s), pp. 65–66 of the dump.

#### 417-02 — INTERIOR LIGHTING (EWD sheet 01 of 02, p. 65)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-3, C0632-1 |
| Lighting control switch (S100) | C0571-3, C1082-1, C1082-2 |
| Junction box-Central (P101) | C0581L-1, C0581L-6 |
| Switch-Headlamp-levelling (S109) | C0093-3, C0093-5 |
| Switch-Window-Front-RH (S138) | C0242-1, C0242-6, C0289-2 |
| Switch-Window-Front-LH (S139) | C0321-1, C0321-6 |
| Switch pack-Air-conditioning (A/C) (S194) | C0275-2, C0275-5 |
| Cigar lighter-Front (J112) | C0074-1, C0089-1, C0289-9 |
| Clock-Analogue (J107) | C0232-2, C0232-5 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 20 | 10.0 Amps | C0581L-1, C0581L-6 |
| LINK 1 | 100.0 Amps | C0632-1 |
| LINK 6 | 30.0 Amps | C0571-3 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A546, SJ14

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.0D` · `B,40.0D` · `N,10.0D` · `NU,3.0D` · `R,1.5D` · `RO,0.5D` · `RO,1.0D`

**Cross-sheet headers**: Header (K109) ×3; Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet2, C→Sheet2, D→Sheet2, E→Sheet2, F→Sheet2

**All connector refs seen on this sheet**:

`C0045-1` · `C0074-1` · `C0089-1` · `C0093-3` · `C0093-5` · `C0192-1` · `C0232-2` · `C0232-5` · `C0242-1` · `C0242-6` · `C0275-2` · `C0275-5` · `C0286-1` · `C0286-13` · `C0286-15` · `C0286-16` · `C0286-17` · `C0286-18` · `C0286-2` · `C0286-3` · `C0286-4` · `C0286-6` · `C0286-8` · `C0289-1` · `C0289-12` · `C0289-2` · `C0289-4` · `C0289-9` · `C0321-1` · `C0321-6` · `C0550-1` · `C0550-3` · `C0550-9` · `C0571-3` · `C0581L-1` · `C0581L-6` · `C0632-1` · `C1082-1` · `C1082-2` · `C1661-1`

#### 417-02 — INTERIOR LIGHTING (EWD sheet 02 of 02, p. 66)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Switch-Heated-front screen (S261) | C0131-2, C0131-4 |
| Switch-Heater-Seat-LH (S162) | C0250-2, C0250-5 |
| Switch-Heater-Seat-RH (S161) | C0249-2, C0249-5 |
| Switch-Fog guard-lamp-Rear (S111) | C0064-2, C0064-4, C0289-14 |
| Switch-Heated-rear screen (S120) | C0072-2, C0072-5 |
| Switch-Wiper-Rear (S116) | C0079-2, C0079-4 |
| Switch-Washer-Rear screen (S114) | C0073-2, C0073-5 |
| Switch-Hazard-warning (S121) | C0096-4, C0096-5 |
| Radio/cassette-player (F100) | C0098-6, C0098-8 |
| Switch-Blower motor (S184) | C0051-1, C0051-2, C0098-6 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed

**Splices/joints printed**: A616, A621, A632, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.0D` · `B,2.5D` · `RO,0.5D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: A→Sheet1, C→Sheet1, D→Sheet1, E→Sheet1, F→Sheet1

**All connector refs seen on this sheet**:

`C0051-1` · `C0051-2` · `C0064-2` · `C0064-4` · `C0072-2` · `C0072-5` · `C0073-2` · `C0073-5` · `C0079-2` · `C0079-4` · `C0096-4` · `C0096-5` · `C0098-6` · `C0098-8` · `C0131-2` · `C0131-4` · `C0249-2` · `C0249-5` · `C0250-2` · `C0250-5` · `C0289-13` · `C0289-14` · `C0289-20` · `C0361-1` · `C0550-4` · `C0550-8` · `C0809-1`

---

### 418-00 — MODULE COMMUNICATIONS NETWORK

1 sheet(s), pp. 67–67 of the dump.

#### 418-00 — Diagnostic socket (EWD sheet 01 of 01, p. 67)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-1, C0632-1 |
| Diagnostic socket (V100) | C0040L-7 |
| ABS module (D125) | C0504-5 |
| Junction box-Central (P101) | C0583L-1, C0583L-6 |
| Engine control-module (ECM) (D131) | C0872-B4 |
| Instrument cluster (J100) | C1040L-16 |
| ECU-Alarm (D111) | C0061L-17 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 30 | 10.0 Amps | C0583L-1, C0583L-6 |
| LINK 1 | 100.0 Amps | C0632-1, C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |

**Grounds**: GND

**Splices/joints printed**: A525, A724, SJ5, SJ6

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,40.0D` · `GB,0.5D` · `K,0.5D` · `N,10.0D` · `NK,4.0D` · `OLG,0.5D` · `PN,0.5D` · `UB,0.5D`

**Cross-sheet headers**: Header (K109) ×2.

**All connector refs seen on this sheet**:

`C0040L-14` · `C0040L-16` · `C0040L-4` · `C0040L-5` · `C0040L-6` · `C0040L-7` · `C0040L-8` · `C0045-1` · `C0061L-17` · `C0192-1` · `C0287-13` · `C0287-14` · `C0288-15` · `C0288-16` · `C0504-5` · `C0570-1` · `C0583L-1` · `C0583L-6` · `C0632-1` · `C0872-A4` · `C0872-B4` · `C1040L-16` · `C1040L-32` · `C1398-1` · `C1661-1`

---

### 419-01 — ANTI-THEFT SYSTEM

4 sheet(s), pp. 68–71 of the dump.

#### 419-01 — Passive (EWD sheet 01 of 01, p. 68)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| ECU-Alarm (D111) | C0057L-7 |
| Transponder coil (D219) | C0049L-1 |
| Junction box-Battery (P147) | C0574-1, C0632-1 |
| Diagnostic socket (V100) | C0040L-8 |
| Switch-Ignition (S176) | C0090L-1 |
| Relay-Starter (R102) | C0151-85, C0151-86 |
| Engine control-module (ECM) (D131) | C0872-B4 |
| Instrument cluster (J100) | C1040L-16, C1040L-4 |
| Junction box-Central (P101) | C0285-10, C0580L-1, C0580L-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 7 | 20.0 Amps | C0632-1, C0574-1 |
| FUSE 8 | 10.0 Amps | C0580L-1, C0580L-2 |
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 30 | 5.0 Amps | C0583L-1, C0583L-6 |
| LINK 5 | 60.0 Amps | C0570-2 |
| LINK 1 | 100.0 Amps | C0570-1 |
| LINK 2 | 60.0 Amps | C0570-1 |

**Grounds**: GND; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A462, A724, SJ3, SJ5, SJ6

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,40.0D` · `BO,1.0D` · `GB,0.5D` · `LGS,0.5D` · `N,10.0D` · `NK,4.0D` · `NW,4.0D` · `OG,0.5D` · `OLG,0.5D` · `OP,0.5D` · `PN,0.5D` · `PN,1.5D` · `UB,0.5D` · `W,4.0D` · `WG,0.5D` · `WR,4.0D`

**Cross-sheet headers**: Header (K109) ×4; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0040L-8` · `C0045-1` · `C0049L-1` · `C0049L-2` · `C0057L-10` · `C0057L-11` · `C0057L-12` · `C0057L-7` · `C0061L-10` · `C0061L-14` · `C0061L-17` · `C0061L-25` · `C0090L-1` · `C0094L-1` · `C0151-85` · `C0151-86` · `C0192-1` · `C0285-1` · `C0285-10` · `C0285-3` · `C0285-9` · `C0287-12` · `C0287-14` · `C0288-12` · `C0288-13` · `C0288-14` · `C0288-16` · `C0289-19` · `C0289-20` · `C0550-4` · `C0570-1` · `C0570-2` · `C0574-1` · `C0580L-1` · `C0580L-16` · `C0580L-2` · `C0580L-9` · `C0583L-1` · `C0583L-6` · `C0632-1` · `C0872-A4` · `C0872-B4` · `C0872-G4` · `C1040L-1` · `C1040L-16` · `C1040L-17` · `C1040L-2` · `C1040L-3` · `C1040L-32` · `C1040L-4` · `C1398-1` · `C1661-1`

#### 419-01 — Active (EWD sheet 01 of 03, p. 69)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Sounder-Battery backed (D154) | C0666-1, C1264-10, C1265-10 |
| Junction box-Battery (P147) | C0574-1, C0632-1 |
| Relay-Sounder-Alarm (R200) | C0731L-30, C1264-8, C1265-8 |
| Unit-Sounder-Alarm (D110) | C0520-1, C0520-2, C1265-8 |
| Switch-Ignition (S176) | — |
| Switch-Column (S123) | — |
| Switch-Horn (S104) | C0287-7, C1739-7, C1739-8 |
| Junction box-Central (P101) | C0581L-19, C0581L-20 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 7 | 20.0 Amps | C0632-1, C0574-1 |
| FUSE 6 | 15.0 Amps | C0574-2 |
| FUSE 3 | 20.0 Amps | C0572-1 |
| FUSE 27 | 10.0 Amps | C0581L-19, C0581L-20 |
| FUSE 8 | 10.0 Amps | C0580L-1, C0580L-2 |
| LINK 5 | 60.0 Amps | C0570-2 |
| LINK 1 | 100.0 Amps | C0572-1 |

**Grounds**: none printed

**Splices/joints printed**: A126, A295, A462, A659, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,40.0` · `N,10.0` · `NP,1.5D` · `NW,4.0D` · `OB,1.0D` · `OR,1.0D` · `OW,0.5D` · `PB,1.5D` · `PN,1.0D` · `PN,1.5D` · `W,4.0D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2, C→Sheet2, D→Sheet2, E→Sheet2, F→Sheet2, G→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0192-1` · `C0287-7` · `C0287-8` · `C0288-10` · `C0288-8` · `C0288-9` · `C0520-1` · `C0520-2` · `C0570-2` · `C0572-1` · `C0574-1` · `C0574-2` · `C0580L-1` · `C0580L-2` · `C0581L-19` · `C0581L-20` · `C0632-1` · `C0666-1` · `C0666-2` · `C0666-3` · `C0666-4` · `C0731L-30` · `C0731L-85` · `C0731L-86` · `C0731L-87` · `C0731L-87A` · `C1264-10` · `C1264-11` · `C1264-8` · `C1264-9` · `C1265-10` · `C1265-11` · `C1265-8` · `C1265-9` · `C1661-1` · `C1739-7` · `C1739-8`

#### 419-01 — Active (EWD sheet 02 of 03, p. 70)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| ECU-Alarm (D111) | C0061L-10, C0061L-16 |
| Switch-Door-RH (S127) | C2007-1 |
| Switch-Boot-tail door (S181) ×4 | C1993-1 |
| Instrument cluster (J100) | C0057L-4, C1040L-30 |
| Switch-Door-Rear-RH (S129) | C0108-1 |
| Sensor-Ultrasonic (T232) ×2 | C0719-3 |
| Switch-Door-Rear-LH (S130) | C0104-1 |
| Switch-Door-LH (S128) | C0266-1 |
| Switch-Bonnet (S224) | C0007L-1, C0007L-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A1, A440, B130, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.0D` · `BN,0.5D` · `K,0.5D` · `LGS,0.5D` · `OU,0.5D` · `OW,0.5D` · `PN,1.0D` · `PN,1.5D` · `PU,0.5D` · `PU,0.75D` · `PU,1.0D` · `SW,0.5D` · `WB,0.5D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×3; Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1, C→Sheet1, D→Sheet1, E→Sheet1, F→Sheet1, G→Sheet1

**All connector refs seen on this sheet**:

`C0007L-1` · `C0007L-2` · `C0057L-11` · `C0057L-4` · `C0057L-5` · `C0057L-8` · `C0061L-10` · `C0061L-14` · `C0061L-16` · `C0061L-20` · `C0061L-25` · `C0061L-3` · `C0061L-5` · `C0061L-9` · `C0104-1` · `C0108-1` · `C0259-10` · `C0259-4` · `C0259-8` · `C0259-9` · `C0266-1` · `C0285-10` · `C0285-11` · `C0285-9` · `C0286-10` · `C0286-11` · `C0286-9` · `C0289-19` · `C0289-20` · `C0359-1` · `C0359-2` · `C0359-3` · `C0488-10` · `C0488-4` · `C0488-8` · `C0488-9` · `C0550-4` · `C0550-6` · `C0550-8` · `C0615-1` · `C0719-1` · `C0719-2` · `C0719-3` · `C1040L-3` · `C1040L-30` · `C1264-3` · `C1265-3` · `C1398-1` · `C1992-1` · `C1993-1` · `C1994-1` · `C2004-2` · `C2005-2` · `C2007-1`

#### 419-01 — Active (EWD sheet 03 of 03, p. 71)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Diagnostic socket (V100) | C0040L-8, C0061L-17 |
| ECU-Alarm (D111) | C0057L-7, C0061L-17 |
| Transponder coil (D219) | C0049L-1 |
| Aerial (F113) | C1582-1 |
| Lamp-Interior-Rear (B104) ×2 | C0357-1 |
| Switch-Hazard-warning (S121) | C0096-9 |
| Lamp-Interior-Front (B100) | C0355-1 |
| Motor-Central door-locking-Driver (M236) | C0336-3, C0342-3, C0342-4, C0459-3 |
| Motor-Central door-locking-Passenger (M237) | C0327-1, C0327-2, C0338-1, C0462-1 |
| Motor-Central door-locking-Rear-RH (M166) | C1989-1, C1990-1, C1996-1, C1996-2 |
| Motor-Central door-locking-Rear-LH (M167) | C1990-1, C1996-1, C1996-2, C2008-1 |
| Motor-Lock-Tail door (M114) | C0617-1, C0617-2, C1986-2, C1987-2, C1988-1, C1988-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A15, A3, A334, A360, A5, A6

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.5D` · `GR,0.5D` · `GR,1.0D` · `GW,0.5D` · `GW,1.0D` · `K,0.75D` · `K,1.0D` · `K,1.5D` · `O,0.75D` · `O,1.0D` · `O,1.5D` · `OG,0.5D` · `OLG,0.5D` · `OP,0.5D` · `OS,0.5D` · `PW,0.5D` · `PW,1.0D` · `YK,0.5D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0040L-8` · `C0049L-1` · `C0049L-2` · `C0057L-1` · `C0057L-12` · `C0057L-2` · `C0057L-3` · `C0057L-6` · `C0057L-7` · `C0061L-1` · `C0061L-17` · `C0061L-26` · `C0061L-7` · `C0096-7` · `C0096-9` · `C0259-2` · `C0259-5` · `C0259-6` · `C0287-16` · `C0287-19` · `C0287-2` · `C0287-5` · `C0289-4` · `C0289-6` · `C0327-1` · `C0327-2` · `C0336-1` · `C0336-2` · `C0336-3` · `C0336-4` · `C0338-1` · `C0338-2` · `C0342-1` · `C0342-2` · `C0342-3` · `C0342-4` · `C0355-1` · `C0356-1` · `C0357-1` · `C0459-1` · `C0459-2` · `C0459-3` · `C0459-4` · `C0462-1` · `C0462-2` · `C0488-2` · `C0488-5` · `C0488-6` · `C0550-1` · `C0617-1` · `C0617-2` · `C1582-1` · `C1986-1` · `C1986-2` · `C1987-1` · `C1987-2` · `C1988-1` · `C1988-2` · `C1989-1` · `C1989-2` · `C1990-1` · `C1990-2` · `C1996-1` · `C1996-2` · `C2004-1` · `C2004-3` · `C2005-1` · `C2005-3` · `C2008-1` · `C2008-2`

---

### 501-10 — SEATING

1 sheet(s), pp. 72–72 of the dump.

#### 501-10 — Heated - front (EWD sheet 01 of 01, p. 72)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-1, C0632-1 |
| Relay-Window-lift (R143) | C3416L-30, C3416L-86 |
| Switch-Ignition (S176) | — |
| Junction box-Central (P101) | C0580L-16, C0580L-9 |
| Switch-Heater-Seat-LH (S162) | C0250-1, C0250-4, C0751-1, C1401-1 |
| Heated seat-LH (H104) | C0237-1, C0237-2, C0751-2, C1401-2 |
| Switch-Heater-Seat-RH (S161) | C0249-1, C0249-4, C0752-1, C1403-1 |
| Heated seat-RH (H103) | C0237-1, C0237-2, C0752-2, C1403-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 33 | 20.0 Amps | C0583L-11, C0583L-12 |
| LINK 1 | 100.0 Amps | C0632-1, C0571-1 |
| LINK 3 | 60.0 Amps | C0571-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A325, A462, A632, SJ12, SJ16, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,0.75` · `B,1.5D` · `B,2.5` · `B,40.0D` · `LGW,1.0D` · `N,10.0D` · `NR,4.0D` · `NS,4.0D` · `NW,4.0D` · `UK,0.75` · `UK,0.75D` · `US,0.75` · `US,0.75D` · `W,4.0D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0192-1` · `C0237-1` · `C0237-2` · `C0249-1` · `C0249-4` · `C0250-1` · `C0250-4` · `C0285-3` · `C0285-4` · `C0285-5` · `C0285-6` · `C0289-3` · `C0289-4` · `C0550-1` · `C0570-2` · `C0571-1` · `C0580L-16` · `C0580L-9` · `C0583L-11` · `C0583L-12` · `C0632-1` · `C0751-1` · `C0751-2` · `C0752-1` · `C0752-2` · `C0809-1` · `C1401-1` · `C1401-2` · `C1403-1` · `C1403-2` · `C1661-1` · `C3416L-30` · `C3416L-85` · `C3416L-86` · `C3416L-87`

---

### 501-11 — GLASS, FRAMES AND MECHANISMS

1 sheet(s), pp. 73–73 of the dump.

#### 501-11 — Window lift (EWD sheet 01 of 01, p. 73)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-1, C0632-1 |
| Relay-Window-lift (R143) | C3416L-30, C3416L-86 |
| Switch-Ignition (S176) | — |
| Junction box-Central (P101) | C0580L-16, C0580L-9 |
| Switch-Window-Front-RH (S138) | C0242-4 |
| Motor-Window-Front-RH (M109) | C0326-1, C0326-2 |
| Switch-Window-Front-LH (S139) | C0321-2, C0321-4 |
| Motor-Window-Front-LH (M110) | C0326-1, C0326-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 34 | 20.0 Amps | C0583L-11, C0583L-14 |
| FUSE 35 | 20.0 Amps | C0583L-16 |
| LINK 1 | 60.0 Amps | C0632-1, C0571-1 |
| LINK 3 | 10.0 Amps | C0632-1, C0571-1 |
| LINK 5 | 10.0 Amps | C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A462, SJ16, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.5D` · `B,40.0D` · `N,10.0D` · `NR,4.0D` · `NS,4.0D` · `NW,4.0D` · `OR,1.5D` · `OU,1.5D` · `R,1.5D` · `R,2.0D` · `RG,1.5D` · `SO,1.5D` · `U,1.5D` · `U,2.0D` · `W,4.0D` · `WG,0.5D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0192-1` · `C0242-1` · `C0242-2` · `C0242-3` · `C0242-4` · `C0285-3` · `C0285-4` · `C0285-5` · `C0285-6` · `C0289-1` · `C0289-2` · `C0289-3` · `C0289-4` · `C0321-1` · `C0321-2` · `C0321-3` · `C0321-4` · `C0322-1` · `C0322-2` · `C0326-1` · `C0326-2` · `C0463-1` · `C0463-2` · `C0464-1` · `C0464-2` · `C0550-1` · `C0570-2` · `C0571-1` · `C0580L-16` · `C0580L-9` · `C0583L-11` · `C0583L-14` · `C0583L-16` · `C0632-1` · `C1661-1` · `C3416L-30` · `C3416L-85` · `C3416L-86` · `C3416L-87`

---

### 501-12 — INSTRUMENT PANEL AND CONSOLE

2 sheet(s), pp. 74–75 of the dump.

#### 501-12 — Cigar lighter (EWD sheet 01 of 01, p. 74)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0570-2, C0632-1 |
| Switch-Ignition (S176) | C0099L-1 |
| Junction box-Central (P101) | C0582L-11, C0582L-12 |
| Cigar lighter-Front (J112) | C0089-1, C0089-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 43 | 20.0 Amps | C0582L-11, C0582L-12 |
| LINK 5 | 60.0 Amps | C0632-1, C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A462

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.0D` · `B,1.5D` · `B,40.0D` · `N,10.0D` · `NW,4.0D` · `PG,1.0D` · `WO,4.0D`

**Cross-sheet headers**: Header (K109); Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0089-1` · `C0089-2` · `C0099L-1` · `C0192-1` · `C0289-12` · `C0289-9` · `C0550-3` · `C0570-2` · `C0582L-11` · `C0582L-12` · `C0632-1` · `C1661-1`

#### 501-12 — Accessory socket(s) (EWD sheet 01 of 01, p. 75)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Socket-Accessory (V103) ×3 | C0350-1 |
| Junction box-Battery (P147) | C0378-1, C0573-3, C0632-1 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 2 | 20.0 Amps | C0573-3, C0378-1 |
| LINK 1 | 100.0 Amps | C0632-1, C0573-3 |

**Grounds**: none printed

**Splices/joints printed**: A103, A17, A26, A4

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,4.0D` · `B,40.0D` · `N,10.0D` · `P,2.5D` · `P,3.0D`

**Cross-sheet headers**: none printed.

**All connector refs seen on this sheet**:

`C0045-1` · `C0192-1` · `C0350-1` · `C0378-1` · `C0392-1` · `C0557-1` · `C0565-1` · `C0573-3` · `C0632-1` · `C0929-6` · `C1260-6` · `C1305-6` · `C1661-1` · `C1692-1` · `C1692-2` · `C1761-1` · `C1765-1`

---

### 501-16 — WIPERS AND WASHERS

3 sheet(s), pp. 76–78 of the dump.

#### 501-16 — Front (EWD sheet 01 of 02, p. 76)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Junction box-Battery (P147) | C0571-1, C0632-1 |
| Relay-Window-lift (R143) | C3416L-30, C3416L-86 |
| Switch-Ignition (S176) | — |
| Junction box-Central (P101) ×2 | C0580L-16, C0580L-9 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 15 | 5.0 Amps | C0580L-9, C0580L-16 |
| FUSE 11 | 15.0 Amps | C0580L-5, C0580L-8 |
| LINK 1 | 100.0 Amps | C0632-1, C0571-1 |
| LINK 3 | 100.0 Amps | C0632-1, C0571-1 |
| LINK 5 | 60.0 Amps | C0570-2 |

**Grounds**: none printed

**Splices/joints printed**: A462, SJ16, SJ3

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,1.5D` · `B,40.0D` · `N,10.0D` · `NR,4.0D` · `NS,4.0D` · `NW,4.0D` · `W,4.0D` · `WG,0.5D` · `WG,1.0D`

**Cross-sheet headers**: Header (K109) ×2.
**Header letter → continuation sheet, as printed**: A→Sheet2, B→Sheet2

**All connector refs seen on this sheet**:

`C0028L-1` · `C0045-1` · `C0094L-1` · `C0192-1` · `C0285-3` · `C0285-4` · `C0285-5` · `C0285-6` · `C0289-3` · `C0289-4` · `C0570-2` · `C0571-1` · `C0580L-16` · `C0580L-5` · `C0580L-8` · `C0580L-9` · `C0632-1` · `C1661-1` · `C3416L-30` · `C3416L-85` · `C3416L-86` · `C3416L-87`

#### 501-16 — Front (EWD sheet 02 of 02, p. 77)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Motor-Wiper-Windscreen (M105) | C0030-1, C0030-5 |
| Switch-Park (S289) | C0030-2, C0030-4 |
| ECU-Delay-Windscreen-wiper (D113) | C0303L-4, C0303L-5 |
| Switch-Wash/wipe-Windscreen (S117) | — |
| Intermittent (Y152) | C1740-3 |
| Flick-wipe 1 (Y157) | C1740-1, C1740-4 |
| Flick-wipe 2 (Y158) | C1740-5 |
| Wash-Switch (Y159) | C1740-2, C1740-6 |
| Pump-Washer-Windscreen (M153) | C0008-1, C0008-2 |

**Fuses/links**

None printed on this sheet.

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A368, B130

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `LGB,0.5D` · `NLG,1.0D` · `RLG,1.0D` · `ULG,1.0D` · `WG,1.0D` · `WG,1.5D` · `YLG,1.0D`

**Cross-sheet headers**: Header (K109) ×2; Header-Earth (K108).
**Header letter → continuation sheet, as printed**: A→Sheet1, B→Sheet1

**All connector refs seen on this sheet**:

`C0008-1` · `C0008-2` · `C0030-1` · `C0030-2` · `C0030-3` · `C0030-4` · `C0030-5` · `C0285-17` · `C0285-18` · `C0285-19` · `C0289-10` · `C0289-11` · `C0289-12` · `C0303L-1` · `C0303L-2` · `C0303L-4` · `C0303L-5` · `C0303L-6` · `C0303L-8` · `C0550-1` · `C0550-3` · `C0550-6` · `C1264-12` · `C1264-3` · `C1265-12` · `C1265-3` · `C1510-1` · `C1510-2` · `C1510-3` · `C1510-4` · `C1510-5` · `C1511-1` · `C1511-2` · `C1511-3` · `C1511-4` · `C1511-5` · `C1740-1` · `C1740-2` · `C1740-3` · `C1740-4` · `C1740-5` · `C1740-6`

#### 501-16 — Rear (EWD sheet 01 of 01, p. 78)

**Components on this sheet**

| Component (ref) | Connector(s) seen near label |
|---|---|
| Battery (P100) | C0045-1, C0192-1, C1661-1 |
| Motor-Wiper-Rear screen (M106) | C0388-1, C0388-2 |
| Junction box-Battery (P147) | C0570-2, C0632-1 |
| Switch-Park (S289) | C1105-1, C1105-2 |
| Relay-Rear-wiper (R137) | C0124-5, C0124-8 |
| Switch-Ignition (S176) | C0099L-1 |
| Junction box-Central (P101) | C0582L-10, C0582L-7 |
| Switch-Wiper-Rear (S116) | C0079-1, C0079-4 |
| Switch-Washer-Rear screen (S114) | C0073-1, C0073-4 |
| Pump-Washer-Rear screen (M154) | C0021-1, C0021-2 |

**Fuses/links**

| Fuse/link ID | Rating | Connector refs on same line |
|---|---|---|
| FUSE 42 | 10.0 Amps | C0582L-7, C0582L-10 |
| LINK 5 | 60.0 Amps | C0632-1, C0570-2 |

**Grounds**: none printed; earth distribution via Header-Earth (K108)

**Splices/joints printed**: A1, A17, A4, A462, A7, B130, SJ13

**Wire colours appearing** (distinct `COLOUR,CSA` labels as printed):

`B,0.5D` · `B,1.0D` · `B,1.5D` · `B,2.0D` · `B,4.0D` · `B,40.0D` · `BG,0.5D` · `BG,1.0D` · `BLG,0.5D` · `N,10.0D` · `NLG,1.0D` · `NW,4.0D` · `RLG,1.0D` · `WG,0.5D` · `WG,1.0D` · `WO,4.0D`

**Cross-sheet headers**: Header-Earth (K108).

**All connector refs seen on this sheet**:

`C0021-1` · `C0021-2` · `C0028L-1` · `C0045-1` · `C0073-1` · `C0073-4` · `C0079-1` · `C0079-4` · `C0099L-1` · `C0124-2` · `C0124-4` · `C0124-5` · `C0124-6` · `C0124-8` · `C0192-1` · `C0376-13` · `C0376-14` · `C0388-1` · `C0388-2` · `C0390-13` · `C0390-14` · `C0550-6` · `C0550-8` · `C0557-1` · `C0565-1` · `C0570-2` · `C0582L-10` · `C0582L-7` · `C0632-1` · `C0704-3` · `C0704-4` · `C0704-6` · `C1102-3` · `C1102-4` · `C1102-6` · `C1105-1` · `C1105-2` · `C1105-3` · `C1264-13` · `C1264-3` · `C1265-13` · `C1265-3` · `C1661-1` · `C1759-13` · `C1759-14`

---

## Differences in the 2011 LHD EWD (JLR 16 26 21_1E)

Scanned `DEF_JLR-16-26-21-1E-2011_Defender_Electric_Wiring_Diagrams_LHD_VIN_412051_On.txt`
(2011 edition, VIN 412051 >, circuit sheets footer-numbered 1–66) and compared its sheet headers
and connector numbers against the 2009 edition above.

### Section / circuit changes vs 2009

| Section | 2009 edition | 2011 edition | Change |
|---|---|---|---|
| 303-14 | ELECTRONIC ENGINE CONTROLS, circuit "D4", 4 sheets (pp. 9–12) | **303-14A** — ELECTRONIC ENGINE CONTROLS - D4, 5 sheets (pp. 5–9) | **Renamed** 303-14 → 303-14A, section title now carries the "- D4" engine suffix; one extra sheet |
| 310-01 | — (does not exist) | **310-01 — FUEL TANK AND FUEL LINES**, 2 sheets (pp. 10–11) | **Added** (fuel tank/fuel lines content moved out of other sheets into its own section) |
| 412-02 | circuits "Non air conditioning", "Windshield heater", "Rear window heater" | "Non air conditioning", **"Heated windshield"**, **"Heated rear window"" | Circuit names reworded |
| 413-01 | INSTRUMENT CLUSTER, 3 sheets | 2 sheets | One sheet fewer |
| 414-01 | Battery junction box (6) + Header joints (5) + **Splices (8)** + Ground distribution (6) = 25 sheets | Battery junction box (7) + Header joints (5) + Ground distribution (6) = 18 sheets | **"Splices" sub-circuit removed**; battery junction box gains a sheet (fuse/link layout changed to alpha-identified fuses, e.g. `FUSE F8`, and new-style junction-box connectors `C0570A/B/C/D`) |
| 417-01 | 14 sheets; order: Headlamp levelling, Head/Side lamps (3), Turn signals (3), Stop & reverse (3), Rear fog (2), Trailer socket (2) | 12 sheets; order: Head/Side lamps (3), Headlamp levelling, Stop & reverse (2), Turn signals (2), Rear fog (2), Trailer socket (2) | Sheet order changed; Turn signals and Stop & reverse drop from 3 to 2 sheets each |
| 418-00 | sheet subtitle "Diagnostic socket" | header prints no circuit subtitle | Header wording only |
| 501-12 | "Cigar lighter" + "Accessory socket(s)" (2 sheets) | "Cigar lighter" (1 sheet) | **Accessory socket(s) circuit removed** |
| 303-06 | circuit subtitle "Starting and charging - D4" | no subtitle printed | Header wording only |
| all others | 206-09, 412-01, 413-00, 413-06, 413-07, 415-00, 417-02, 419-01 (Passive/Active), 501-10, 501-11, 501-16 (Front ×2 / Rear) | same sections, same circuit names | Unchanged in section naming |

### NEW connector numbers in the 2011 dump (absent from the 2009 dump)

28 connector numbers appear in the 2011 dump that do not appear anywhere in the 2009 dump:

`C0123` · `C0175` · `C0189` · `C0190` · `C0556` · `C0559` · `C1136` · `C1559` · `C1656` · `C1967` · `C1968` · `C2583` · `C2741` · `C2870` · `C3307` · `C3565` · `C3690` · `C3691` · `C3692` · `C3693` · `C3762` · `C3763` · `C3764` · `C3765` · `C3766` · `C3767` · `C3768` · `C3769`

(For context, 48 connector numbers printed in the 2009 dump no longer appear in 2011 — the biggest
group being the old ABS/starter/climate relay and junction-box feeds, e.g. `C0504`–`C0508`,
`C0151`, `C0571`–`C0575`, `C0583`, `C0712`, consistent with the renumbered junction-box and
fuse-identification scheme visible in the 2011 battery junction box sheets.)
