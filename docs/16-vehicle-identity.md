# Vehicle identity — Defender 110 Station Wagon 2.4 TDI, 2010 MY, LHD — VIN SALLDHMS8AA790935

Anchor document for **this exact car**: a 2010 model-year, left-hand-drive Defender 110 5-door Station Wagon with the 2.4L Duratorq-TDCi HPCR "Puma" engine (engine code S), 6-speed MT82 gearbox + LT230 transfer case, permanent 4WD. The other pages in this library quote the official publications; this page states which of those publications, which wiring-diagram edition, which option circuits and which VIN change points apply to **SALLDHMS8AA790935**.

## 1. VIN decode — SALLDHMS8AA790935, character by character

Decode table per the parts-catalogue VIN breakdown ([08-parts-catalogues.md](08-parts-catalogues.md) §2):

| Pos | Char | Meaning | Value for this car |
|---|---|---|---|
| 1–3 | SAL | Manufacturer | SAL = Jaguar Land Rover |
| 4 | L | Marque | Land Rover |
| 5 | D | Model | Defender |
| 6 | H | Class | **110** |
| 7 | M | Body style | **5-door station wagon** |
| 8 | S | Engine | **2.4 litre, EU4 Euro spec.** ("Puma", engine code S) |
| 9 | 8 | Steering & gearbox | **LHD, 6-speed manual** (7 = RHD 6-speed manual) |
| 10 | A | Model year | **2010 MY** (7=2007 … 9=2009, A=2010, B=2011 …) |
| 11 | A | Manufacturing plant | Solihull UK |
| 12–17 | 790935 | Serial number | 790935 |

So the VIN reads: Land Rover Defender 110, 5-door station wagon, 2.4 EU4 Puma, LHD 6-speed manual, 2010 model year, built at Solihull, serial 790935.

**Three physical VIN locations** (per [08-parts-catalogues.md](08-parts-catalogues.md) §2):

1. Stamped on the **chassis, RH side, toward the rear of the front lashing eye**.
2. **Bottom of the windscreen glass** (RH side, visible externally).
3. **Plate on the brake pedal box** in the engine compartment.

## 2. Official publications that apply to this car

Applicability as printed on each publication (sources: [00-sources.md](00-sources.md), [07-electrical-wiring.md](07-electrical-wiring.md), [09-battery-care.md](09-battery-care.md), [12-water-ingress-rectification.md](12-water-ingress-rectification.md)):

| Publication | Reference | Applicability as printed | Applies? |
|---|---|---|---|
| Workshop Manual — Defender MY2007–ON (2.4L Duratorq-TDCi HPCR) | WSM-8935 (rev 2010.06) | Defender MY2007–ON | **Yes** — 2010 MY 2.4 Puma |
| Electric Wiring Diagrams **(LHD)**, 2008 | JLR 13 30 21_2E | Defender LHD, VIN 751063 > | **Yes** — serial 790935 > 751063 |
| Electric Wiring Diagrams **(LHD)**, 2009 | JLR 14 46 21_1E (03/2009) | Defender LHD, VIN 760595 > | **Yes** — serial 790935 > 760595 |
| Electric Wiring Diagrams **(LHD)**, 2011 | JLR 16 26 21_1E (10/2011) | Defender LHD, VIN 412051 > | **Yes** — see §3 for which edition matches the harness |
| Electrical Reference Library (ERL), 2011 | JLR 16 25 21_1E | Defender, VIN 412051 > | **Yes** — connector/pin-out reference |
| Battery Care Manual, Edition 1 | JLR 13 65 10_1E (© 2008) | 2007MY > ("vehicles from 2007MY only use one type of battery: Lead Calcium") | **Yes** |
| Maintenance Check Sheet, Defender 2.4D | JLR12 63 10_1E (18/1/2007) | "All models from 07MY on" | **Yes** |
| Water Ingress Rectification ("Service Rectification Processes") | Defender service manual | Defender (no VIN restriction printed) | **Yes** |

**RHD publications do NOT apply — this car is LHD (VIN position 9 = 8).** The RHD EWD (JLR 13 30 10_2E, RHD VIN 751063 >) and any RHD-specific circuits are irrelevant to this car. The "RHD EWD still remote-blocked" gap noted in the coverage audit ([10-coverage-audit.md](10-coverage-audit.md) gap 2) therefore does not affect this vehicle.

## 3. Which LHD EWD edition matches the harness — 10-minute on-car checklist

The cover ranges alone cannot pick the book: read as printed, this car's serial satisfies **both** LHD EWD ranges (VIN 760595 > in the 2009 edition, VIN 412051 > in the 2011 edition), because each edition's range belongs to its own model-year serial sequence. The two editions document **different harness generations**, so the physical harness decides. The decisive differences (from the comparison of the two local EWD text dumps, [07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md) "Differences in the 2011 LHD EWD"):

| # | Check (≈2 min each) | If you find this | Then the harness matches |
|---|---|---|---|
| 1 | Open the **central junction box** and read the fuse identification printed on it / its lid | Plain numeric fuses **FUSE 1 … FUSE 45** | **2009 edition** (JLR 14 46 21_1E) — all its fuse IDs are numeric |
| | | Alpha-style fuses **FUSE F1 … FUSE F16** | **2011 edition** (JLR 16 26 21_1E) — fuse layout re-identified to F-codes with new-style junction-box connectors C0570A/B/C/D |
| 2 | Follow the glow plug feed from the battery junction box | Glow plugs switched by **relay R114 only**, no separate control unit | **2009 edition** — the 2009 dump has no glow plug ECU |
| | | A distinct **ECU-Glow plug (D140)** | **2011 edition** — D140 appears only in the 2011 dump (303-14A sheets) |
| 3 | Look **beneath the RH front seat**: the main-harness ↔ engine-compartment-harness junction | No 24-way C3766/C3767 pair; engine-bay fuse feed via fuse holder **P110 (C0602)** | **2009 edition** — C3766/C3767 are absent from the 2009 dump |
| | | 24-way junction connectors **C3766 / C3767** (main harness to engine compartment fuse box harness, per the ERL both located beneath RH front seat) | **2011 edition** — both numbers appear only in the 2011 dump/ERL |
| 4 | Any labels or documents referencing the engine-controls section | Section **303-14** (ELECTRONIC ENGINE CONTROLS, 4 sheets) | **2009 edition** |
| | | Section **303-14A** (ELECTRONIC ENGINE CONTROLS – D4, 5 sheets) | **2011 edition** — the section was renamed 303-14 → 303-14A |
| 5 | ECM connectors at the **rear RH side of the engine compartment** | Lettered cavity codes **C0872-A1 … C0872-M4** (plus C0411, C1589, C2518) | **2009 edition** |
| | | Plain numeric cavities **C0872-1 … C0872-53** (plus C0411, C2518) | **2011 edition** — the ECM connector set is the same three connectors (C0872/C2518 53-way main harness, C0411 48-way engine harness) but the 2011 book numbers their cavities numerically |

Checks 1–3 are decisive physical features (each is present in one dump and entirely absent from the other); checks 4–5 confirm the same choice from diagram/label conventions. Any single decisive observation selects the edition — all five will agree.

**Until the checklist is run, [07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md) covers both cases**: its per-circuit extracts are taken from the 2009 edition, and its closing "Differences in the 2011 LHD EWD" section lists every section change, the new connector numbers (including C3766/C3767) and the fuse-identification change, so either harness can be traced from the existing library.

## 4. Option circuits — which Cct codes this car carries

The ERL assigns every wire a circuit code (Cct); a pin row in [07b-connector-pin-tables.md](07b-connector-pin-tables.md) applies to this car only if its Cct matches the car's build (or is "ALL" = all models with the feature). Cct index per [07b-connector-pin-tables.md](07b-connector-pin-tables.md) §"Circuit (Cct) index".

**Carried with certainty** (fixed by the VIN decode in §1 and the drivetrain):

| Cct | Meaning | Why certain |
|---|---|---|
| 771 | 110 PUMA ENGINE | 110 (pos 6 = H) + 2.4 Puma (pos 8 = S) |
| 254 / 254L / 254R | ENGINE MANAGEMENT DIESEL | every 2.4 TDCi has the ECM (D131) circuits |
| 139L | LHD VEHICLES | pos 9 = 8 (LHD) |
| 903 | 110 CWS | 110 5-door station wagon (pos 6 = H, pos 7 = M) |
| 95L | WIPERS & WASHERS (LHD hand) | all cars have wipers; LHD hand selects 95L |

**Certainly NOT carried** (wrong wheelbase, hand, market or variant):

| Cct | Meaning |
|---|---|
| 200R | RHD VEHICLES — this car is LHD |
| 770 / 772 | 90 / 130 PUMA ENGINE |
| 902 / 905 / 907 / 909 | 90-derivative codes (90 CWS, CDL 90 station wagon / hardtop) |
| 985 | 110 PUMA ENGINE HCPU (HiCap) |
| 897 | MILITARY |

**Option-dependent — owner completes this checklist on the car.** Tick what is fitted; each tick keeps those Cct rows (and the matching EWD sheets) in scope, an unticked box strikes them out:

| ☐ | Cct | Feature | Confirm on the car by |
|---|---|---|---|
| ☐ | 14 / 14L / 14R | AIRCON | A/C switch pack (S194) on the console; compressor + condenser fan present |
| ☐ | 767 / 767L / 767R, 892, 893, **906 CDL 110 ST WAGON** | CENTRAL DOOR LOCKING | remote/door-key locking; door lock motors on all five doors |
| ☐ | 766 / 766L / 766R | COLD CLIMATE PACK | cold-climate option pack on the build; heated screens + auxiliary heating hardware |
| ☐ | 769 / 769L / 769R (+ 192 rear speakers) | RADIO | head unit (F100) fitted; rear speakers if present |
| ☐ | 247L / 247R, 248 | WINDOW LIFT / WINDOW LIFT FRONT | electric window switches (S138/S139); window-lift relay (R143) |
| ☐ | 107 / 107L / 107R | HEADLAMP LEVEL (MANUAL) | headlamp levelling switch (S109) on the panel |
| ☐ | 109L / 109R | HEATED FRONT SCREEN | heated windshield circuit — front screen element, timer D247, switch S261 |
| ☐ | 111 (or 1053 variant) | HEATED REAR SCREEN | heated rear window element + switch S120 (1053 = no rear wash/wipe variant) |
| ☐ | 121 | HIGH MOUNTED STOP | third (high-mounted) stop lamp |
| ☐ | 765 | DIM/DIP | dim/dip headlamp function |
| ☐ | 828 | BBUS | battery-backed alarm sounder (D154) |
| ☐ | 22 / 22L / 22R, 768L / 768R, 295 | ANTI-THEFT ALARM (active) + alarm sounder | alarm siren/volume sounder fitted and armed by locking |
| ☐ | 1 / 9 / 10 — or 151 NO ABS | ABS | ABS warning lamp at ignition = ABS fitted (cct 1/9/10); never-lights = NO ABS (151) |
| ☐ | 153L / 153R | NO AIRCONDITIONING | complement of AIRCON above — tick if (and only if) 14 is unticked |
| ☐ | 193 | WIPERS & WASHERS REAR | rear-window wiper/washer fitted |
| ☐ | (trailer circuits) | Trailer / towing | towbar + trailer socket (trailer pick-up P124, trailer socket sheets 417-01) |
| ☐ | (EWD 501-10) | Heated front seats | seat heater switches S161/S162 — circuits in EWD sheet 501-10 (no distinct Cct code printed in the ERL index) |

**Ticking this checklist finalises which ERL pin rows and EWD sheets apply**: filter the Cct column of every pin-out table in [07b-connector-pin-tables.md](07b-connector-pin-tables.md) against the ticked codes, and use the corresponding circuit sheets in [07a-wiring-circuit-extracts.md](07a-wiring-circuit-extracts.md). Rows whose Cct is struck out do not exist on this harness even though the connector itself is fitted (wires may not be fitted to all cavities).

## 5. VIN change-point position

On 2007-on Defenders all powertrain and drivetrain change points are documented by VIN only; the change-point VIN is the model-year letter + plant + serial (positions 10–17) ([08-parts-catalogues.md](08-parts-catalogues.md) §2). This car is **A790935** (2010 MY, Solihull). Where it sits against every major change point:

| Change point | Meaning | This car (A790935) |
|---|---|---|
| 7A999999 → 8A000001 | 2007→2008 MY running change | **After** — order parts listed "FROM VIN 8A000001" |
| 9A767712 | Mid-2009 MY running change (e.g. service engines LR055432/LR057902 are listed "FROM VIN 9A767712 TO VIN BA406486") | **After** — inside such FROM…TO ranges |
| BA999999 → CA000001 | **2.4 → 2.2 engine** at the end of the 2011 model year | **Before** — this is a 2.4 Puma; "up to (VIN) BA999999" parts always apply |
| DA444246 → DA444247 | Spin-on oil filter (2.2 era); element-type filter before it | **Before** — element-type oil filter **LR030778** and service kit **LL1539** apply ([08-parts-catalogues.md](08-parts-catalogues.md) §3) |

Practical rule: **for the 2.4 Puma era, every "up to VIN" parts range covers this car and every "from VIN" 2.2-era range excludes it.** The car sits in the stable middle of the 2.4 production run — past the 2007–09 running changes, before the 2011MY engine change and the 2.2-era filter change — so VIN-based part identification reduces to: confirm the part's range reads "up to (VIN) BA999999" (or includes 8A/9A/A-prefix VINs) and it fits this car.
