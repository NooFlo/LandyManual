# Electrical wiring — Defender 110 Station Wagon 2.4 TDI (2010 MY)

Wiring harness, connector and cable-colour information for the Defender 2.4 (Puma) is published by Land Rover in two dedicated publications, separate from the Workshop Manual's Electrical section. This page documents them and explains exactly how to read the diagrams.

**Full extracted data now lives in two companion pages (supplied-local-PDF session):**

- **[07a — Wiring circuit extracts](07a-wiring-circuit-extracts.md)** — per-circuit sheets from the LHD EWD (JLR 14 46 21_1E): components, fuses/links, grounds, wire colours, with the 2011-edition differences.
- **[07b — Connector pin-out tables](07b-connector-pin-tables.md)** — every connector of the 2011 ERL (JLR 16 25 21_1E): all 303 connectors, 1,687 wire-chart rows (cavity, terminal part number, CSA, colour, circuit, destination), verified against both printings of each connector page (the per-connector Service Repair Kit tables do not text-extract reliably — read them from the PDF).

## Official wiring publications

| Publication | Part No. | Date | Applicability |
|---|---|---|---|
| Defender Electric Wiring Diagrams **(RHD)** | JLR 13 30 10_2E | 08/2008 | Defender (RHD), VIN 751063 > |
| Defender Electric Wiring Diagrams **(LHD)** | JLR 13 30 21_2E | 08/2008 | Defender (LHD), VIN 751063 > |
| Defender Electric Wiring Diagrams **(LHD)** | JLR 14 46 21_1E | 03/2009 | Defender (LHD), VIN 760595 > |
| Defender Electric Wiring Diagrams (TD4 2007) | JLR 13 30 21_1E | 09/2007 | Early 2007 MY cars |
| Defender Puma 60th Anniversary EWD — Supplement | JLR 13 65 10_1E | 06/2008 | 60th Anniversary models † |
| Defender Electrical Reference Library (ERL) | JLR 16 25 21_1E | 2011 | Defender VIN 412051 > — **the** connector/pinout reference for 2011 cars |
| Defender MY07 Electrical Reference Library | JLR 12 61 10_1E | — | MY07 on |

† **Source-numbering collision:** the mirror filenames show both this supplement and the Battery Care Manual carrying the number **JLR 13 65 10_1E** (both dated 06/2008). Supplement: [DEF_JLR-13-65-10-1E-200806_Electrical_Wiring_Diagrams_60th_Anniversary-_Supplement.pdf](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-13-65-10-1E-200806_Electrical_Wiring_Diagrams_60th_Anniversary-_Supplement.pdf); Battery Care Manual: [DEF_JLR13-65-10-1E-2008_Battery_Care_Manuel__Edition_1.pdf](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR13-65-10-1E-2008_Battery_Care_Manuel__Edition_1.pdf) — one publication number was evidently reused by JLR for two different documents.

- **Wiring Diagrams** = full circuit diagrams with wire colours, cross-sections, connector and pin references, fuses/links, splices, header joints and ground distribution.
- **Electrical Reference Library (ERL)** = "provides detailed connector information": connector face views, cavity/pin layouts, and the Service Repair Kits for harness repair. Both publications reference each other.

Openly hosted copies (Land Rover publications, mirrored for preservation):
- RHD EWD: [fuddymuckers.co.uk — JLR 13 30 10_2E (RHD)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-13-30-10-2E-200808_Defender_RHD_Electrical_Wiring_Diagrams.pdf)
- LHD EWD (2008 edition): [fuddymuckers.co.uk — JLR 13 30 21_2E (LHD, VIN 751063 on)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-13-30-21-2E-200808_Electrical_Wiring_Diagrams_Defender_LHD_VIN_751063_On.pdf) *(verified downloadable 2026-11-29)*
- LHD EWD: [fuddymuckers.co.uk — JLR 14 46 21_1E (LHD, VIN 760595 on)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-14-46-21-1E-200903__Electrical_Wiring_Diagrams_LHD_VIN_760595_on_1M.pdf)
- LHD EWD (2011 MY, VIN 412051 on): [JLR 16 26 21_1E](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-16-26-21-1E-2011_Defender_Electric_Wiring_Diagrams_LHD_VIN_412051_On.pdf)
- 2011 ERL: [JLR 16 25 21_1E (VIN 412051 on)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_JLR-16-25-21-1E-2011_Defender_VIN_412051_On_Electrical_Reference_Library_1a.pdf) *(53 MB)*
- Full document list: [fuddymuckers.co.uk /rtfm/Defender index](https://www.fuddymuckers.co.uk/rtfm/Defender/); [amicale-lr.ch Puma 2.4 documents listing](https://www.amicale-lr.ch/documents-techniques/td4/)

> **Choose the correct book for your VIN and hand of drive.** This vehicle is a 2010 MY Defender 110 Station Wagon, LHD, VIN **SALLDHMS8AA790935** (serial 790935) — a serial that falls inside the applicability ranges of **both** LHD EWDs (the 2009 edition JLR 14 46 21_1E, VIN 760595 >, and the 2011 edition JLR 16 26 21_1E, VIN 412051 >) **and** the 2011 ERL (JLR 16 25 21_1E, VIN 412051 >). Both LHD EWD editions therefore apply to this car; an on-car determination checklist for establishing which edition's circuits match this individual vehicle follows in [16-vehicle-identity.md](16-vehicle-identity.md).

**Extraction note (verified):** the three EWD PDFs above that were fully mined (RHD 2008, LHD 2009, LHD 2011; 2.4–2.6 MB) are freely downloadable and text-extractable. The 2011 LHD edition (JLR 16 26 21_1E, 10/2011) additionally prints the **wire length in millimetres on every wire** (format `colour,CSA,length`, e.g. `W,4.0D,140`), making it the richest source for harness data. A text mirror at dokumen.tips is bot-blocked — use the PDFs.

## How to read the circuit diagrams (from the publications' "Using this publication")

**Intended user.** The information is for use only by competent, qualified auto-electricians. Use it with the recommended test equipment and always follow battery disconnection/reconnection information (WSM 414-01).

**Harness repair.** Repairs should only be undertaken for connectors where a **Service Repair Kit** is available; refer to the appropriate ERL. Fibre optic circuits cannot be repaired — refer to the Workshop Manual.

**Section numbering.** Sections match the Workshop Manual's Global Outline numbering. Power and Ground distribution circuits are under **414-01 Battery, Mounting and Cables**. Where a circuit diagram shows more than one sub-system, it is filed under the first-named sub-system (e.g. "Starting and Charging" sits under **303-06 Starting System**).

**Circuit sheet numbering.** Bracketed figures left of the page number give the sheet number and total, e.g. `(01 / 05)` = sheet 1 of 5.

**Components.** Each component carries a translation code in brackets, e.g. Starter relay (R102), Engine control module (ECM) (D131). The codes can be ignored. A dotted outline means the component is not shown in its entirety.

**Connectors.** Connectors and header joints are identified by their connector number with a numbered suffix for the pin: **C0292-1 = connector 292, pin 1**. The cup-and-ball symbol represents the male/female halves of a connector; some components are wired via a 'flylead' connector (e.g. wheel speed sensors on C0503). Body-harness connectors carry an L or R suffix depending on the publication (e.g. C0580L… in the LHD book, C0580R… in the RHD book).

**Wire colours.** Wire insulation colours are given as colour codes; where a wire has a predominant colour with a secondary tracer, the main colour is identified first, e.g. **WH-BK = white with a black tracer**. The colour and cross-sectional area are shown together (e.g. `YG,0.35`). In Power and Ground Distribution only, an additional figure gives the approximate splice position in millimetres from a named connector, e.g. `SR,0.35,480`.

**Line types.** Crossed wires indicate a twisted pair. Arrows are page-break symbols — the circuit continues at the corresponding letter on the indicated sheet. Ground points use an eyelet symbol and connector number; components grounded through their fixings show the eyelet only.

## Wire colour codes (verbatim from the publications)

| Code | Colour |
|---|---|
| BK or B | BLACK |
| BN or N | BROWN |
| BU or U | BLUE |
| GN or G | GREEN |
| GY or S | GREY (slate) |
| OG or O | ORANGE |
| PK or K | PINK |
| RD or R | RED |
| VT or P | PURPLE |
| WH or W | WHITE |
| YE or Y | YELLOW |

## Circuits covered (section map)

| Circuit | EWD section |
|---|---|
| Anti-lock control (ABS) | 206-09 |
| Starting and charging — D4 diesel | 303-06 |
| Electronic engine controls — D4 | 303-14 |
| Climate control / auxiliary climate control (heated screens, non-A/C blower) | 412-01, 412-02 |
| Instrument cluster and panel illumination | 413-00, 413-01 |
| Horn / clock | 413-06, 413-07 |
| Battery junction box, splices, header joints, ground distribution | 414-01 |
| Information and entertainment | 415-00 |
| Exterior lighting (head/side, indicators/hazard, stop/reverse, fog, trailer socket, dim dip, headlamp levelling) | 417-01 |
| Interior lighting | 417-02 |
| Diagnostic socket (module communications) | 418-00 |
| Anti-theft (active/passive) | 419-01 |
| Heated front seats | 501-10 |
| Window lift | 501-11 |
| Cigar lighter / accessory sockets | 501-12 |
| Wipers and washers | 501-16 |

(D4 = diesel engine, straight-four — the 2.4L Duratorq-TDCi. Abbreviations HS CAN / MS CAN = high/medium speed controller-area-network buses.)

## Key connectors and pin functions (extracted from the D4 engine circuits)

The ECM (Engine control module, D131) connects to the vehicle through numbered connectors, each pin labelled with its function on the diagram. Functions extracted from the 2.4 D4 circuits include:

- **ECM main connector C0872** — vehicle interface: `CANH` / `CANL` (high-speed CAN bus), `SIGRTN` (signal return), `BOO1`/`BOO2` (brake on/off), `CPP-TT` (clutch pedal position — tip toe), `PTO/FFT`, `PDS/IMMO`, `VSO/CTO`, `ACCR` (A/C request), `ACPSW/INSW`, `ACCS`, `EDF` (electric drive fan), `APP1`/`APP2`/`APPBVREF` (accelerator pedal position), `GPC` (glug plug control), `GPFB`, `IGNSNS`, `PWRSTN`, `STARTENL`, `VSF/HEDF/WABCO`, `PWRGND`, `CASE GND`.
- **ECM connector C0411** — injectors and engine sensors: `INJHSD1`/`INJHSD2` (injector high-side), `INJLSD1`…`INJLSD4` (injector low-side), `VPWR`/`VPWR2` (vehicle power), `CPS+`/`CPS-` (crankshaft position sensor), `CHT`/`CHT RTN` (cylinder head temperature), `OPS`/`OLS`/`OLTRTN` (oil pressure/level), `OTS` (oil temperature), `RPS`, `RPS RTN`, `RPS SCREEN`, `BVREF` (reference voltage), `GND2`.
- **ECM connector C2518** — engine management sensors: `SCV+`/`SCV-` (fuel volume control valve), `EVA+`/`EVA-` (EGR throttle), `VNT+`/`VNT-`/`VNTP` (VGT turbo actuator), `ACT` (air charge temp), `MAP`, `CID` (cylinder ID / camshaft), `FTS` (fuel temperature), `FMAF`/`FMAF RTN` (MAF), `IAT`, `VSS`, `D+`/`ALTMON` (generator monitor), `SIGRTN`/`SIGRTN2`/`SIGRTN3`, `BVREF`/`BVREF2`, `EVP`.
- **ABS module (D125)** — fed via battery junction box LINK 1 (100 A), LINK 4/5, fuses (RHD: FUSE 1 30 A, central junction box FUSE 11 10 A; LHD: FUSE 9 10 A) driving the ABS return pump/modulator; wheel speed sensors T149–T152 connect on C0502/C0503 and C0516/C0517/C0505/C2367; the module talks to the cluster (J100) and ECM over CAN.
- **Instrument cluster (J100)** connector C1040 (C1040L / C1040R by hand): pins include `BATT`, `IGN`, `HS CAN H`/`HS CAN L`, `FUEL INPUT`, `FUEL SENS GND`, `VEH SPEED`, `HI/LO`, `ENG RUN`, `ALARM LED`, `IMMOB IN`/`IMMOB OUT`, `HRW`, `REAR FOG`, `SIDE LIGHT`, `MAIN BEAM`, `IND LEFT`/`IND RIGHT`, `REV GEAR`, `ABS WARN`, `TRACTION CTRL`, `BR FL/H-BRAKE`, `DIF LOCK`, `S/BELT WARN`, `HAZARD WARN`, `TRAILER IND`, `GND`.
- **Starter/charging (303-06)** — battery to starter via 400 A MEGA FUSE and R,40.0/R,50.0 cable; starter relay R102, main relay R100, glow plug relay R114 feeding glow plugs T171 (R,6.0); generator M100 with `D+`/`ALTMON` monitor to ECM.

Exact pin allocation differs between LHD and RHD publications and by VIN range — **always confirm against the diagram for your VIN/hand before probing or repairing**, and use the ERL for connector face views, cavity layouts and repair kits.

## Working practices (from the publications)

1. For qualified auto-electricians only; follow Workshop Manual health and safety and battery disconnect/reconnect procedures (WSM 414-01).
2. Fault diagnosis: use the recommended test equipment (T4-class diagnostic tool); refer to the Workshop Manual.
3. Harness repair only where a Service Repair Kit exists (ERL); fibre optics are not repairable.
4. Identify the exact publication for your VIN/hand before tracing wires: LHD VIN 760595 > (JLR 14 46 21_1E) / 412051 > (JLR 16 26 21_1E); RHD VIN 751063 > (JLR 13 30 10_2E).
