# 19 — Owner's Handbook data (owner-level technical data)

**Vehicle:** Land Rover Defender 110 Station Wagon (5-door), 2010 MY, LHD, VIN SALLDHMS8AA790935, 2.4L Duratorq-TDCi HPCR "Puma", MT82 + LT230.

**Source publication:** *Defender Owner's Handbook*, Land Rover publication **LRL 10 02 51 801**, 2007 edition (FrameMaker-generated PDF, 152 pages, verified `PDF document, version 1.6`, 7,505,368 bytes). Downloaded 2026-11-29 from `https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_LRL-10-02-51-801-2007_Defender_Owner's_Handbook.pdf` and **stored locally at `../DEF_LRL-10-02-51-801-2007_Defender_Owner's_Handbook.pdf`** (i.e. in the folder containing this repo). Text extracted with `pdftotext -layout` to `../owners_handbook.txt`; the PDF's page numbers match the printed handbook page numbers exactly (verified on pp. 39, 64, 71, 94, 116, 118–129).

This document closes **Gap 5** of [10-coverage-audit.md](10-coverage-audit.md).

> ### ⚠️ Honesty caveat — 2007 edition vs. 2010 MY
> This handbook is the **2007 edition** (LRL 10 02 51 801). It already covers the 2.4L Puma engine and its drivetrain (the 2.4 replaced the Td5 in MY2007), and the core mechanical data below matches the 2010 MY vehicle. However, a 2010 MY car **could differ in**: factory-fitted options and equipment (e.g. audio units, alarm variants, air conditioning, heated screens/windows — reflected in fuse allocation), trim, and any running changes made between 2007 and 2010. **The Workshop Manual (WSM-8935) remains authoritative for all workshop data**; where the handbook and WSM disagree, the WSM wins for repair purposes and the discrepancy is flagged below. All figures are transcribed as printed — nothing is invented.

---

## 1. Engine oil fill quantity — the key number (p. 94)

The WSM nowhere states an engine oil fill quantity (see [11-torques-and-capacities.md](11-torques-and-capacities.md)). The Owner's Handbook **Capacities** table (p. 94) supplies it:

| Item | Capacity (as printed) |
|---|---|
| **Engine oil refill and filter change** | **7 litres (12.32 pints)** |
| Engine oil MIN to MAX on dipstick | 2 litres (3.52 pints) |

The 2-litre MIN→MAX figure is repeated in the maintenance chapter (p. 88): *"The approximate quantity of oil required to raise the level from the MIN mark to the MAX mark on the dipstick is 2 litres (3.52 pints)."*

**Specification consistency with the WSM** — confirmed identical across both publications:

* Owner's Handbook (pp. 88, 94): *"Use only 5W-30 oil meeting Land Rover specification WSS-M2C913-B."*
* WSM-8935 §303-01 (p. 290 of 1212): SAE 5W-30 meeting **WSS-M2C913-B** (as recorded in [11-torques-and-capacities.md](11-torques-and-capacities.md)).

Handbook warnings (p. 88): overfilling can cause severe engine damage — add in small quantities and re-check; using off-spec oil may invalidate the warranty.

---

## 2. Lubricants and fluids — owner-level specification table (p. 94)

From **TECHNICAL SPECIFICATIONS → Lubricants and fluids** (p. 94). Capacities on the same page are quoted as *"approximate and provided as a guide only. All oil levels must be checked using the dipstick or level plugs."*

| Item | Specification (as printed) |
|---|---|
| Fuel | Diesel to EN 590 specification |
| Engine oil | Use only 5W-30 oil meeting Land Rover specification WSS-M2C913-B |
| Main gearbox oil | Castrol BOT 130M |
| Front differential oil | Texaco Geartex EP 85W/90 |
| Rear differential oil | Texaco Geartex EP 85W/90 |
| Front axle swivel pin housings | Texaco Molytex EP00 |
| Gearbox extension shaft to transfer gearbox | Weicon Anti Seize Standard Grade |
| Wheel hubs | Castrol Optimal Olista Long Time 2 grease |
| Power steering fluid | Texaco Cold Climate 33270 PAS fluid |
| Brake fluid | Shell ESL Donax EBL ¹ |
| Clutch fluid | Shell ESL Donax EB ¹ |
| Screen washer | Screen wash with frost protection |
| Coolant | 50% mixture of Texaco XLC antifreeze and water |

¹ Handbook footnote (p. 94): *If Shell ESL Donax EBL is not available, brake fluid having a minimum boiling point of 260 °C and complying with FMVSS 116 DOT4 may be used.* (Compare WSM §206-00: **DOT 4 ESL**, Shell Donax YB, fallback low-viscosity DOT 4 ISO 4925 Class 6 — see [11](11-torques-and-capacities.md).)

### Capacities table (p. 94)

| Item | Capacity (as printed) |
|---|---|
| Fuel tank — 90 models | 57 litres (12.54 gallons) |
| **Fuel tank — 110 models** | **73 litres (16.06 gallons)** ⚠️ WSM §310-01 says **70 L** — discrepancy, WSM authoritative |
| Engine oil refill and filter change | 7 litres (12.32 pints) |
| Engine oil MIN to MAX on dipstick | 2 litres (3.52 pints) |
| Manual gearbox (from dry) | 2.4 litres (4.2 pints) |
| Manual gearbox (refill) | 2.2 litres (3.9 pints) |
| Differentials (all models) | 1.60 litres (2.81 pints) ⚠️ WSM §205-02 gives rear diff 110 = **2.26 L**, 90/front = 1.70 L — discrepancy, WSM authoritative |
| Front axle swivel pin housings | 0.38 litres (0.66 pints) (WSM cites 0.35 L per housing) |
| Cooling system | 11.5 litres (20.24 pints) ⚠️ WSM §303-03 says **10.0 L** — discrepancy, WSM authoritative |
| Screen washer | no capacity stated in the handbook (check/top-up weekly, p. 93) |
| Power steering | no capacity stated in the handbook (WSM: 2.90 L LHD / 3.40 L RHD) |

---

## 3. Transmission fluids and capacities (p. 64)

**TECHNICAL SPECIFICATIONS → Transmission fluids and capacities** (p. 64):

| Transmission unit | Fluid specification (as printed) | Fluid capacity |
|---|---|---|
| Manual gearbox | Castrol BOT 130M | 2.40 litres (4.22 pints) |
| Transfer gearbox | Castrol Syntrax 75W/90 or Texaco Multigear 75W/90R | 2.30 litres (4.05 pints) |
| Final drive units | Castrol EPX 80W/90 or Texaco Geartex EP 85W/90 | 1.60 litres (2.81 pints) |
| Front axle swivel pin housings | Texaco Molytex EP00 | 0.38 litres (0.66 pints) |

⚠️ **Spec discrepancy, 2007 handbook vs 2010.06 WSM:** the WSM specifies manual transmission fluid **WSD-M2C200-C** (fill-for-life) for the MT82, and API GL-4/GL-5 MIL-L-2105/B for the LT230 transfer case; capacities agree (2.4 L dry / 2.2 L service; 2.3 L transfer). For a 2010 MY vehicle use the WSM specification.

---

## 4. Fuel data (pp. 71, 94, 126)

* **Fuel specification:** Diesel **EN 590** (pp. 71, 94). Engine specifications table (p. 126): *"Diesel (biodiesel: maximum 5% RME content)"*.
* **Tank capacity — 110 models: 73 litres (16.06 gallons)** (p. 94). ⚠️ WSM §310-01 states 70 L for the 110 — the WSM figure is authoritative for workshop purposes.
* Filling cautions (p. 71): if misfuelled, seek qualified assistance before starting; commercial-vehicle pumps deliver at a higher rate — use standard light vehicle pumps; do not fill past the pump cut-off (expansion spillage).
* Fuel consumption (p. 71, 2.4L Puma figures as printed):

| Variant | Urban l/100 km (mpg) | Extra-urban l/100 km (mpg) | Combined l/100 km (mpg) | CO₂ g/km |
|---|---|---|---|---|
| 90 Station Wagon | 12.5 (22.6) | 8.6 (32.9) | 10.0 (28.3) | 228 |
| 90 Commercial | 13.3 (21.2) | 8.6 (32.9) | 10.3 (27.4) | 229 |
| **110 Station Wagon** | **13.5 (20.9)** | **9.5 (29.7)** | **11.0 (25.7)** | **252** |
| 110 Commercial | 13.6 (20.8) | 9.7 (29.1) | 11.1 (25.5) | 295 |
| 130 Commercial | 13.6 (20.8) | 9.7 (29.1) | 11.1 (25.5) | 295 |

*(Note: figures reflect the 2007 type-approval cycle; a 2010 MY vehicle's certified figures may differ.)*

---

## 5. Fuse specification chart (pp. 118–120)

Two fuse boxes: **main fuse box** below and to one side of the steering column (cover fixed by screws, turn fully counterclockwise), **secondary fuse box** with a catch-release cover (p. 117–118). Handbook warning: always switch off the ignition and the affected circuit before replacing a fuse, and use only fuses of the same rating and type.

### Main fuse box (pp. 118–119)

| Fuse no. | Rating (A) | Fuse colour | Circuit protected |
|---|---|---|---|
| F8 | 10 | Red | Alarm system |
| F9 | 10 | Red | Anti-lock brakes |
| F10 | 10 | Red | Rear wipers/wash |
| F11 | 15 | Blue | Front wipers/wash |
| F12 | 10 | Red | Speed transducer |
| F13 | 10 | Red | Brake lamps |
| F14 | 10 | Red | Reverse lamps |
| F15 | 5 | Tan | Ignition |
| F16 | – | – | Not used |
| F17 | – | – | Not used |
| F18 | 10 | Red | Side lamps (left) |
| F19 | 10 | Red | Side lamps (right) |
| F20 | 10 | Red | Illumination/clock illumination |
| F21 | 10 | Red | Hazard switch |
| F22 | 10 | Red | Headlamp dipped beam (right) |
| F23 | 10 | Red | Headlamp dipped beam (left) |
| F24 | 10 | Red | Headlamp main beam (right) |
| F25 | 10 | Red | Headlamp main beam (left) |
| F26 | 10 | Red | Rear fog lamps |
| F27 | 10 | Red | Alarm sounder |
| F28 | 20 | Yellow | Heated rear window |
| F29 | 20 | Yellow | Cooling fan/A/C clutch link |
| F30 | 10 | Red | Audio/clock/diagnostic socket |
| F31 | 15 | Blue | Hazard switch |
| F32 | – | – | Not used |
| F33 | 20 | Yellow | Seat heater |
| F34 | 20 | Yellow | Electric window (right) |
| F35 | 20 | Yellow | Electric window (left) |
| F36 | 30 | Green | Heated front screen |
| F37 | 30 | Green | Spare fuse |
| F38 | 10 | Red | Engine ECU/PCM |
| F39 | 5 | Tan | Engine ECU/PCM |
| F40 | – | – | Not used |
| F41 | 5 | Tan | Engine ECU/PCM |
| F42 | 10 | Red | Air conditioning switch |
| F43 | 20 | Yellow | Cigar lighter |
| F44 | 5 | Tan | Audio unit |
| F45 | 30 | Green | Blower motor |
| F46 | – | – | Not used |
| F47 | – | – | Not used |

### Secondary fuse box (p. 120)

| Fuse no. | Rating (A) | Fuse colour | Circuit protected |
|---|---|---|---|
| F1 | 30 | Green | Anti-lock braking |
| F2 | 20 | Yellow | Accessory socket |
| F3 | 20 | Yellow | Headlamp flash/horn |
| F4 | – | – | Not used |
| F5 | 30 | Green | Main relay |
| F6 | 15 | Blue | Alarm system |
| F7 | 20 | Yellow | Alarm system |

*(Fuse allocation reflects 2007 equipment; a 2010 MY car may differ — for circuit-level diagnosis use the 2011 Electrical Wiring Diagrams / Electrical Reference Library PDFs already in the library.)*

---

## 6. Bulb specification chart (p. 39)

| Lamp | Specification | Power (Watts) |
|---|---|---|
| Halogen headlamp (dip and main beam) | H7 | 60/55 |
| Front side lamps | W5W | 5 |
| Front direction indicators | PY21W | 21 |
| Rear direction indicators | PY21W | 21 |
| Side repeater lamps | W5W | 5 |
| Reverse lamps | P21W | 21 |
| Rear fog lamps | P21W | 21 |
| Stop lamps | P21W | 21 |
| Tail lamps | W5W | 5 |
| High mounted stop lamp | P21W | 21 |
| Number plate lamps | W4W | 4 |
| Interior lamps | W10W | 10 |

Caution (p. 39): turn off the affected lamp and the starter switch before replacing a bulb. *(The single "H7 60/55" headlamp row is transcribed as printed; if dip and main take different bulb types on this vehicle, verify against the lamp unit before ordering.)* Bulb-access procedures: pp. 33–38.

---

## 7. Wheels, tyre sizes and pressures (p. 116)

### Wheel specifications (p. 116)

| Wheel type | Wheel size | Tyre size |
|---|---|---|
| Alloy | 7.0J x 16 | 235/85 R 16 |
| Steel | 6.5J x 16 | 7.50 R16C / 7.50 R16 |
| Steel | 6JK x 16 | 205/80 R 16 |
| Steel | 5.5F x 16 | 7.50 R16C / 7.50 R16 |
| Steel | 5.5J x 16 | 205/80 R 16 / 7.50 R16 |

### Tyre pressures (p. 116)

| Model / loading condition | Axle | Tyre size | Pressure kPa / bar / psi |
|---|---|---|---|
| 90 — all operating conditions | Front | All | 207 / 2.1 / 30 |
| 90 — all operating conditions | Rear | All | 262 / 2.6 / 38 |
| **110 — normal conditions** | **Front** | **All** | **207 / 2.1 / 30** |
| **110 — normal conditions** | **Rear** | **All** | **262 / 2.6 / 38** |
| **110 — loaded to gross maximum weight and/or when towing** | **Front** | **All** | **207 / 2.1 / 30** |
| **110 — loaded to gross maximum weight and/or when towing** | **Rear** | **All** | **448 / 4.5 / 65** |
| 130 — all operating conditions | Front | All | 310 / 3.1 / 45 |
| 130 — all operating conditions | Rear | All | 448 / 4.5 / 65 |

*This vehicle is a 110 Station Wagon: **2.1 bar (30 psi) front, 2.6 bar (38 psi) rear normally; 4.5 bar (65 psi) rear when loaded to GVW or towing.** The handbook also advises increasing rear tyre pressures to maximum-loading values when towing (p. 75) and compensating pressures for ambient temperature changes (p. 107).*

---

## 8. Weights (pp. 126–127)

### Engine specifications (p. 126) — 2.4L Duratorq-TDCi HPCR "Puma"

| Specification | Data |
|---|---|
| Fuel | Diesel (biodiesel: maximum 5% RME content) |
| Number of cylinders | 4 |
| Capacity | 2402 cm³ |
| Firing order | 1-3-4-2 |
| Compression ratio | 19:1 |
| Bore | 89.9 mm |
| Stroke | 94.6 mm |
| Idle speed | 900 rpm |
| Power output | 90 kW (122 PS) @ 3500 rpm |
| Maximum torque | 360 Nm @ 2000 rpm |

### Axle weights and gross vehicle weights (p. 126)

110 models as printed (three columns):

| | 110 Standard duty | 110 Standard duty Station Wagon | 110 1-ton Station Wagon |
|---|---|---|---|
| Maximum front axle weight | 1250 kg (2756 lbs) | 1250 kg (2756 lbs) | 1250 kg (2756 lbs) |
| Maximum rear axle weight | 1850 kg (4079 lbs) | 1750 kg (3858 lbs) | 1940 kg (4277 lbs) |
| Gross vehicle weight | 3050 kg (6724 lbs) | **2950 kg (6504 lbs)** | 3050 kg (6724 lbs) |

*Our vehicle (standard-duty 110 Station Wagon): **GVW 2950 kg, front axle 1250 kg, rear axle 1750 kg.*** Other columns as printed: 90 models — front 1250 kg, rear 1500 kg (HD incl. SW) / 1380 kg (standard), GVW 2550 kg (HD) / 2400 kg (standard); heavy duty 110/130 — front 1580 kg, rear 2200 kg, GVW 3500 kg. Handbook note: GVW is *not* the sum of the maximum axle loads; neither may be exceeded.

### EEC kerb weights (unladen + 90% fuel + 75 kg driver) (p. 127)

110 models (relevant rows in bold):

| 110 model | No options | All options |
|---|---|---|
| Pick-up | 1880 kg (4145 lbs) | 1975 kg (4354 lbs) |
| High capacity pick-up (HCPU) | 1915 kg (4222 lbs) | 2010 kg (4431 lbs) |
| Hard top | 1915 kg (4222 lbs) | 1990 kg (4387 lbs) |
| Soft top | 1900 kg (4189 lbs) | 1980 kg (4365 lbs) |
| **5-seat Station Wagon** | **2045 kg (4508 lbs)** | **2110 kg (4331 lbs)** |
| **7-seat Station Wagon** | **2110 kg (4652 lbs)** | **2175 kg (4795 lbs)** |
| Crew cab pick-up | 2010 kg (4431 lbs) | 2120 kg (4674 lbs) |

*(The handbook prints "2110 kg (4431 lbs)" in the 5-seat SW all-options column — the lbs conversion appears inconsistent with the other rows and is transcribed as printed.)*

---

## 9. Dimensions (pp. 128–129)

**110 models** (p. 129; 110 Station Wagon dimensions illustrated on p. 128):

| Ref | Description | mm / inches | Degrees |
|---|---|---|---|
| 1 | Width excluding mirrors | 1626 / 64 ⚠️ *see note* | – |
| 1 | Width including mirrors | 1790 / 70 ⚠️ *see note* | – |
| 2 | Max overall height (Standard & Heavy Duty): Hard Top, Station Wagon and Double cab pick-up | 2181 / 85.9 | – |
| 2 | … Soft top and pick-up | 2079 / 81.9 | – |
| 2 | … High capacity pick-up | 2035 / 80.1 | – |
| 2 | … Chassis cab | 2400 / 94.5 | – |
| 3 | Approach angle | – | 49 |
| 4 | Breakover angle | – | 150 |
| 5 | Wheelbase | 2794 / 110 | – |
| 6 | Overall length: Hard top and Station Wagon | 4639 / 183 | – |
| 6 | Overall length: Soft top and pick-up | 4370 / 172 | – |
| 7 | Departure angle without tow hitch | – | 36 |
| 8 | Ground clearance | 314 / 12 | – |

⚠️ *Transcribed as printed, but the 110 "width excluding mirrors 1626 mm / including mirrors 1790 mm" figures look suspicious against the 90 column (1790 mm excluding / 1992 mm including, p. 128) — likely a 2007-handbook misprint. Treat the 90 column's 1790 mm as the body width and verify on the vehicle.*

90 models (p. 128) for comparison: width 1790/1992 mm; height (SW/HT) 2128 mm; approach 47° (205 tyres) / 51° (235); breakover 147°/144°; wheelbase 2360 mm; length (SW/HT) 3894 mm; departure 47°/49°; ground clearance 260 mm (205) / 323 mm (235).

---

## 10. Towing (pp. 74–76)

* Speed limits when towing (p. 74): max **100 km/h (60 mph) for Station Wagons**, 80 km/h (50 mph) for other models. Only Land Rover approved towing accessories; never tow a trailer from the towing eyes or lashing points.

### Recommended towing weights (p. 75)

| Maximum permissible towing weight | On-road | Off-road |
|---|---|---|
| Unbraked trailers | 750 kg (1653 lbs) | 500 kg (1102 lbs) |
| Trailers with overrun brakes | 3500 kg (7716 lbs) | 1000 kg (2205 lbs) |
| Trailers with fully coupled brakes | 4000 kg (8818 lbs) | 1500 kg (3307 lbs) |
| Nose weight | 150 kg (330 lbs) | 150 kg (330 lbs) |

Nose weight may be raised to a maximum of 250 kg (550 lbs) if the vehicle load is reduced so GVW and rear-axle limits are not exceeded (p. 75). Increase rear tyre pressures to maximum-loading values when towing (pp. 75, 116).

* Emergency towing (vehicle recovery, p. 124): front towing eye; max **50 km (30 miles) at max 50 km/h (30 mph)**, ignition on, gearbox in neutral, foot brake applied.
* Tow-bar dimensions and factory mounting-point coordinates are tabulated on p. 76 (110/130 column); NATO hook / jaw-and-pintle fittings must use an adaptor plate kit, never the rear cross-member directly (p. 77).

---

## 11. Jacking points and wheel changing (pp. 108–113) — summary

* Vehicle has either a **bottle jack** or a **pillar jack**; stowed under the LH front seat, behind the front seats, or beneath the rear seats (p. 108).
* Warnings (pp. 110–112): firm, level ground only (never soft ground, gratings or manhole covers); wheels straight ahead, steering lock engaged, parking brake on, engage 1st or reverse gear; never place anything between jack and ground or jack and vehicle; **never work beneath the vehicle with the jack as the only support — use axle stands**; no part of the body under a jacked vehicle; never use the bottle jack from the side of the vehicle.
* Bottle jack operation (pp. 111–112): two-part lever, spring clip must protrude from the engagement slot; lower via the release valve pegs — **do not fully unscrew the release valve**.
* The exact jacking-point locations are given as illustrations on pp. 112–113 (E84682/E84683) and are not text-extractable — consult the handbook PDF pages directly. Locking wheel nuts: p. 110; spare wheel (rear-mounted): p. 109; wheel-change safety: p. 110.

---

## 12. Battery precautions (pp. 99–100) — summary

* **Battery location: under the left-hand front seat** (remove the LH front seat; release the battery-compartment buckle and slide the lid).
* Vehicles may have a **battery-backed-up sounder** (anti-theft siren): the battery must be **disconnected within 15 seconds of removing the starter key**, or the siren will sound (p. 99).
* Disconnect order (pp. 99–100): circuits off, windows closed, alarm disarmed; starter switch on then off, remove key; **negative clamp first**, then positive; then disconnect the vent pipe at the positive-terminal side; undo the clamp and lift out. Refitting is the reverse — terminals clean and lightly coated with petroleum jelly; keep the supplied plastic terminal covers on until each clamp is fitted.
* Cautions: do not tip more than 45° (electrolyte leak — corrosive and toxic); do not rest the battery on vehicle parts; **never run the engine with the battery disconnected** (charging-system damage); do not allow metal objects to contact the terminals (explosion risk); only fit a battery of the correct type and rating; after reconnection some systems reset and full operability returns only after driving.
* Battery disposal via Dealer/local authority (p. 100).

*(No key-fob battery data exists in this 2007 edition — the vehicle uses a conventional key; no "key battery" table is printed.)*

---

## 13. Owner-critical items NOT in this handbook (honesty flags)

| Item | Status in 2007 handbook |
|---|---|
| **Wading depth** | **No numeric wading depth is stated anywhere in this edition.** The maintenance chapter (p. 82) only lists "driving on rough and/or muddy roads and/or wading" as an arduous condition requiring more frequent servicing ("even daily servicing could be necessary" in deep wading). The often-quoted 500 mm static / reduced-speed figures come from other Land Rover publications, not this book — do not attribute them to it. |
| Screen-wash capacity | Not stated (check/top-up weekly, p. 93) |
| Power steering capacity | Not stated (WSM: 2.90 L LHD) |
| Washer-jet adjustment, wheel nut torque | Jet adjustment pp. 40–41; no wheel-nut torque in the handbook (WSM §204-04: 130 Nm) |

---

## 14. Handbook ↔ WSM cross-check summary

| Item | Owner's Handbook (2007, page) | WSM-8935 (2010.06) | Verdict |
|---|---|---|---|
| Engine oil spec | 5W-30, WSS-M2C913-B (pp. 88, 94) | SAE 5W-30, WSS-M2C913-B (§303-01) | ✅ Consistent |
| **Engine oil fill** | **7.0 L with filter change; 2.0 L MIN→MAX (p. 94)** | **not stated** | ✅ Handbook closes this WSM gap |
| Gearbox capacity | 2.4 L dry / 2.2 L refill (pp. 64, 94) | 2.4 L / 2.2 L (§308-03) | ✅ Consistent |
| Gearbox fluid spec | Castrol BOT 130M (pp. 64, 94) | WSD-M2C200-C fill-for-life | ⚠️ Use WSM spec for 2010 MY |
| Transfer case | 2.3 L, Syntrax 75W/90 (p. 64) | 2.3 L, API GL-4/GL-5 | ✅ Capacity consistent; prefer WSM spec |
| Fuel tank (110) | 73 L (p. 94) | 70 L (§310-01) | ⚠️ Discrepancy — WSM authoritative |
| Cooling system | 11.5 L (p. 94) | 10.0 L (§303-03) | ⚠️ Discrepancy — WSM authoritative |
| Differentials | 1.60 L all models (p. 94) | rear 110 2.26 L; 90/front 1.70 L | ⚠️ Discrepancy — WSM authoritative |
| Swivel pin housings | 0.38 L (pp. 64, 94) | 0.35 L each | ⚠️ Minor discrepancy |
| Brake fluid | Shell ESL Donax EBL, DOT4 ≥260 °C fallback (p. 94) | DOT 4 ESL (Shell Donax YB), ISO 4925 Cl. 6 fallback | ✅ Consistent in substance; use WSM wording |

## Extraction notes

* Tool: `pdftotext -layout` from the official PDF stored at `../DEF_LRL-10-02-51-801-2007_Defender_Owner's_Handbook.pdf` (source URL at top). All tables above extracted cleanly from the text layer; the only content not text-extractable are the jacking-point illustrations (pp. 112–113) and fuse-box layout drawings (pp. 118, 120).
* Page citations refer to the printed handbook page numbers, which equal the PDF page numbers in this file.
* Every value is transcribed verbatim from the handbook, including the three apparent misprints flagged inline (110 width figures p. 129; 5-seat SW lbs conversion p. 127; single H7 headlamp row p. 39). No value was invented or corrected silently.
