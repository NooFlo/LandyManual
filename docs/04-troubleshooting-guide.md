# Troubleshooting guide — Defender 110 Station Wagon 2.4 TDI (2010 MY)

Symptom-first troubleshooting map for the Defender 110 2.4 TDI (Puma), based on the Diagnosis and Testing procedures of the Workshop Manual Defender MY2007–ON (WSM-8935). For every symptom, start with the WSM *Diagnosis and Testing* block of the listed section — the manual's structured diagnostics are designed to be used together with the Land Rover **T4** fault diagnostic equipment (WSM 100-00, *Fault Diagnostic Equipment*), which can interrogate the electronic systems for stored faults.

## How the manual structures diagnosis

From WSM 100-00 *How To Use This Manual*: each sub-section contains, where applicable, **Specification → Description and Operation → Diagnosis and Testing → General Procedures → Repair Procedures**. When troubleshooting, always:

1. Read *Description and Operation* to understand the system.
2. Follow the *Diagnosis and Testing* charts/tables.
3. Confirm the repair with the *Specification* values during reassembly.

## Engine — no start / hard start

| Check | WSM section |
|---|---|
| Starting system (starter motor, circuits) | 303-06 Starting System — Diagnosis and Testing |
| Glow plug system (cold start) | 303-07 Glow Plug System — Diagnosis and Testing |
| Fuel charging and controls (high-pressure pump, injectors, rail, metering valve, pressure relief valve) | 303-04A — Diagnosis and Testing |
| Low-pressure fuel supply / air in fuel / water in filter | 310-00 — Low-Pressure Fuel System Bleeding; Diesel Filter Water Drain-Off |
| Battery and cables | 414-01; charging system 414-00 |
| Electronic engine controls (CKP, CMP, APP, ECM) | 303-14 — Diagnosis and Testing |

Note: the engine is a common-rail (HPCR) diesel — follow high-pressure fuel cautions in 303-04A *Fuel Injection Component Cleaning* before opening any fuel connection.

## Engine — runs poorly / lacks power

| Check | WSM section |
|---|---|
| Electronic engine controls (MAF, MAPT, CHT, EOP sensors, ECM) | 303-14 — Diagnosis and Testing |
| Turbocharger (boost, operation) | 303-04B Turbocharger — Diagnosis and Testing |
| Intake air distribution, charge air cooler, air cleaner restriction | 303-12 — Diagnosis and Testing |
| Emission control: EGR valve and EGR cooler | 303-08 — Diagnosis and Testing |
| Accessory drive (belt slip) | 303-05 — Diagnosis and Testing |
| Exhaust restriction (catalytic converter) | 309-00 |

## Engine — overheating / cooling problems

| Check | WSM section |
|---|---|
| Cooling system diagnosis | 303-03 Engine Cooling — Diagnosis and Testing |
| Coolant level and bleed (air locks) | 303-03 — Cooling System Draining, Filling and Bleeding |
| Thermostat, coolant pump, radiator, fan/shroud | 303-03 — R&I procedures |

## Engine — oil pressure / lubrication

| Check | WSM section |
|---|---|
| Engine oil pressure sensor | 303-14 — R&I: Engine Oil Pressure (EOP) Sensor |
| Oil pump, oil cooler, filter housing, pan | 303-01 — In-Vehicle Repair procedures |
| Oil specification/level | 303-01 — Specification; 303-01 Engine Oil Draining and Filling |

## Charging / electrical

| Check | WSM section |
|---|---|
| Battery not holding charge | 414-00 Charging System — Diagnosis and Testing; 414-01 Battery and Cables |
| Generator output | 414-02 Generator and Regulator — Specification/D&O |
| Warning indicators / instrument cluster | 413-01 Instrument Cluster — Diagnosis and Testing |
| Lighting faults | 417-01/417-02 (per lamp R&I procedures) |
| Communications/network faults | 418-00 Module Communications Network |
| Non-start with alarm symptoms | 419-01A/419-01B Anti-Theft — Active/Passive |

## Clutch and gearbox (MT82 6-speed)

| Symptom | WSM section |
|---|---|
| Clutch drag / poor gearchange | 308-00 Clutch Pedal Freeplay Adjustment; 308-01 Clutch; 308-02 Clutch Controls |
| Spongy pedal / hydraulics | 308-00 Clutch System Bleeding; 308-02 Clutch Slave Cylinder |
| Gearbox noise / jumping out of gear / leaks | 308-03 — In-Vehicle Repair (shaft seals, detents) and Transmission R&I |
| Gear lever faults | 308-06 External Controls — Gearshift Lever |

## Transfer case / four-wheel drive

| Symptom | WSM section |
|---|---|
| No high/low range or stiff selection | 308-07A — High/Low Range Selector Rod Adjustment; High/Low Range Linkage |
| Diff-lock or low-range indicator faults | 308-07B — Differential Lock Indicator Switch Adjustment; indicator switches |
| Oil leaks | 308-07A — shaft seals (front/rear output, input), covers |
| Driveline noise / vibration | 205-01 Driveshaft (universal joints) |

**Never test the vehicle on a two-wheel roller test** (see 02-maintenance-schedule.md) — permanent 4WD drivetrain damage will result.

## Brakes

| Symptom | WSM section |
|---|---|
| Spongy pedal / air in system | 206-00 Brake System Bleeding |
| Parking brake ineffective | 206-05 Parking Brake Shoe and Lining Adjustment; shoes/cable R&I |
| Pulling / poor braking | 206-03 Front Disc Brake (pads, caliper, disc); 206-04 Rear Disc Brake |
| Pedal/booster faults, hissing | 206-06 Hydraulic Actuation; 206-07 Power Brake Actuation (booster, non-return valve, vacuum pump) |
| ABS/traction warning | 206-09 Anti-Lock Control — Traction Control Diagnosis and Testing (ABS module, HCU, wheel speed sensors) |

## Steering and suspension

| Symptom | WSM section |
|---|---|
| Wandering / poor self-centering | 211-00 Steering System Diagnosis and Testing; Steering Gear Adjustment/Centralization |
| Steering noise / heavy steering | 211-00 Power Steering Filling/Bleeding/Flushing; 211-02 Power Steering (pump, gear) |
| Uneven tire wear | 204-00 Front Toe Adjustment; 204-04 Wheels and Tires Specification |
| Worn linkage / knocks | 211-03 Steering Linkage (tie rod ends, drag link, damper, drop arm) |
| Suspension knocks / sagging | 204-01 Front Suspension; 204-02 Rear Suspension (shocks, springs, arms, bump stops) |

## Axles and driveline

| Symptom | WSM section |
|---|---|
| Axle noise / whine | 205-02 Rear Drive Axle/Differential — Diagnosis and Testing; 205-03 Front |
| Front hub / swivel wear | 205-03 — Front Stub Axle, CV Joint and Swivel Pin Housing |
| Driveshaft vibration | 205-01 Driveshaft; universal joint replacement |

## HVAC and body

| Symptom | WSM section |
|---|---|
| Heater poor / blower faults | 412-02 Heating and Ventilation (blower, motor, heater core, control valve) |
| A/C not cooling | 412-00 diagnosis (recovery/evacuation/charging, leak tests); 412-03 A/C components |
| Water leaks into cabin | 501-25C Body Repairs — Water Leaks |
| Corrosion / panel repair | 501-25B Corrosion Protection; 501-25A/26/27–30 body repair sections |
| Door/taildoor fit or latch faults | 501-03 striker adjustments; 501-14 latches, handles, actuators |
| Window regulator faults | 501-11 Glass, Frames and Mechanisms |
| Wiper/washer faults | 501-16 Wipers and Washers |

## Water leaks into the cabin — WSM 501-25C procedure

The full WSM 501-25C *Body Repairs — Water Leaks* diagnosis (pp. 1182–1183 of 1212) is extracted below. The dedicated **Water Ingress Rectification service manual** (official Land Rover publication, 25 leak-path rectification processes with sealant specifications) is extracted in full in [12-water-ingress-rectification.md](12-water-ingress-rectification.md) — use its leak-path table to go from "general leak area" to the exact rectification process.

**Approach:** sealing charts in 501-25B *Corrosion Protection* show the bodyshell areas most likely to be affected by accident damage and water leaks. Never conclude from visual evidence alone — a wet footwell does not mean the windscreen seal is at fault; the source is often elsewhere.

**Recommended detection equipment:** hand-operated garden sprayer (pressure/jet adjustable), wet/dry vacuum cleaner, dry absorbent cloths, battery torch, small mirror, weatherstrip locating tool, trim panel remover, small wooden/plastic wedges, dry compressed air, hot air blower, sealer applicators, ultrasonic leak detector.

**Zone sequence:** consider the vehicle in three sections — front interior space, rear passenger space (where applicable), rear loadspace/boot. Using customer information, identify the area, then find the actual entry point.

**Testing:** start at the **lowest point and work slowly upwards** so water cascading from a higher test does not mask the real leak (e.g. testing the windscreen first can leak through a bulkhead grommet into the footwell and be misread as a windscreen seal fault). Use a garden sprayer to direct a jet or fine spray; inspect with mirror and **battery** torch (never a mains inspection lamp). Visually examine door aperture seals, grommets and weatherstrips for damage, deterioration or misalignment, and the door fit against the seals.

**Rectification:** renew any door aperture seal or weatherstrip that is damaged, misaligned or deteriorated; check all body seals are correctly located on their mounting flanges (use a locating tool); dry out seams with compressed air and/or hot air blower; apply sealant on the **outside** of the joint wherever possible; when sealing between screen glass and weatherstrip (or glass and body on direct glazing) avoid removing the glass — apply the approved material at the glass-to-weatherstrip or glass-to-body joint.

## Diagnostic equipment note

The WSM directs that the Land Rover **T4** TestBook-style diagnostic system "must be used where specified" (WSM 100-00, *Fault Diagnostic Equipment*) to interrogate the ECM (303-14), ABS (206-09), instrument cluster (413-01) and other electronic systems. Aftermarket equivalents exist, but the WSM procedures and fault-code interpretations are written around T4.
