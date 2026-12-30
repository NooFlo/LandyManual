# Steering system — procedures and diagnosis (WSM §211)

This document covers the complete **§211 Steering System** of the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)**: §211-00 (pp. 209–227), §211-02 (pp. 228–248), §211-03 (pp. 249–254), §211-04 (pp. 255–263) and §211-05 (pp. 264–268 of 1212). It documents the steering system of **one vehicle**: Land Rover Defender 110 Station Wagon (5-door), 2010 MY, **LHD**, VIN SALLDHMS8AA790935, 2.4L Duratorq-TDCi HPCR "Puma", MT82 + LT230. The steering box is the **Adwest Varamatic worm-and-roller** type with JTekt P4 hydraulic pump; the overhaul procedure in §211-02 is for the Adwest gear only.

**How to read this document**

* All values are reproduced **verbatim** — metric and imperial as printed, torque stages exactly as specified. Nothing is converted, rounded or supplied from memory.
* Every numbered step is reproduced **complete** (condensed in wording where the original is repetitive, but keeping every torque value, stage, measurement and special tool number); the many illustrations are graphics and cannot be reproduced as text, so callouts like *Remove the 2 bolts* refer to the figures on the cited WSM page.
* **Specification and torque tables are NOT duplicated here** — they are transcribed in full in [11 — Torques and Capacities](11-torques-and-capacities.md) (§211-00 geometry/box/pump/fluids/torques pp. 209–210; pressure test data pp. 217–218; lock stop settings p. 227; steering gear overhaul settings pp. 238–248; per-section procedure torques). This document cross-references them.
* **This car is LHD.** Wherever the WSM prints different instructions or values for LH vs RH drive (fluid capacity, gear centralization locks, drag link correction direction), both are reproduced and the LHD case is marked.
* Spots where the text extraction of the WSM is illegible or ambiguous are flagged **in place** as "(illegible in source)" or "(printed as such in source)" rather than guessed, and collected in [Illegible spots and source discrepancies](#illegible-spots-and-source-discrepancies) below.
* The source dump prints superscript "2" glyphs as `!` throughout (`kgf/cm!` = kgf/cm², `lbf/in!` = lbf/in²); values are written here as kgf/cm² with the defect noted once, in the illegible-spots section.

**Safety** — steering repairs are safety-critical and the WSM's own warnings apply: never work under a vehicle supported only by a jack (WSM repeats this at pp. 222, 225, 235); do not hold the steering on full lock for more than **30 seconds in any one minute** (pp. 214–219, 220); do not adjust or overhaul a steering box that is still within warranty (pp. 216, 225, 238 — reproduced verbatim below); the steering column is designed to collapse on impact and its fasteners are single-use (211-04).

---

## 211-00 — Steering System, General Information (pp. 209–227)

### Specification (pp. 209–210)

Not duplicated here — see [11 — Torques and Capacities, §211-00](11-torques-and-capacities.md): steering geometry, turning circles, box/pump data, fluids and capacities, torque table, and the standard fixing torque table (p. 210). Key LHD/RHD difference as printed (p. 209): **fluid capacity, steering gear and reservoir — LHD 2.90 litres (5.0 pints); RHD 3.40 litres (6.00 pints)**. Fluid: Texaco Cold Climate 33270. **This car (LHD): 2.90 litres.**

### Description and Operation (pp. 211–215)

* **System layout** (p. 211, fig.): hydraulic pump (1), fluid reservoir (2), steering box (3), upper column (4), universal joints (5), lower shaft (6), **compression joint (7)**, drag link (8).
* **Steering box components** (p. 212, fig. — 20 items): housing with sector shaft bearings (1), cover plate with bearing (2), sector shaft (3), hydraulic piston/rack (4), worm/valve and torsion bar assembly (5), shims for centralizing worm/valve (6), ball race (7), 'Teflon' seals for valve sleeve (8), bearing adjuster, locknut and seal (9), worm shaft pressure seal, circlip and dirt excluder (10), 'Teflon' and rubber seal for piston (11), end cover seal and snap ring (12), adjustment components for piston/rack (13), hydraulic pipe (14), bleed screw (15), sector shaft adjustment lock nut with seal (16), cover plate bolts (17), cover plate seal (18), seal, washer and backup seal (19), circlip and dust cover (20).
* **General** (p. 212): the steering system incorporates a compression joint in the lower shaft and **is designed to collapse on impact**. The misalignment of the upper steering column with the steering box, and the inclusion of two universal joints, are also designed to prevent the column moving toward the driver under frontal impact. The steering box is located behind the first chassis cross member and is connected to the road wheel swivel housing by a drag link and track rod; a hydraulic damper absorbs shocks caused by road wheel deflections when operating on rough terrain.
* **Power steering system** (pp. 212–213): hydraulic pump belt-driven from the engine, supplied with fluid from **a reservoir that also acts as a cooler**. The steering box houses a self-neutralizing **rotary valve** (part of the worm/valve assembly) and a hydraulic piston/rack to assist the mechanical operation; the rotary valve, operated by movement of the steering wheel, directs fluid pressure to the appropriate side of the piston/rack.
* **Rotary valve operation** (pp. 213–214): assembly comprises worm (1), valve sleeve (2), input shaft (4) and torsion bar (5); the valve sleeve is retained inside the worm by a trim screw (3). With no demand for assistance the torsion bar — secured to worm and input shaft with pins (6) at each end — holds the valve ports in neutral, allowing equal pump pressure (A) to both sides of the piston/rack (9); excess flow returns to the reservoir via (B). Turning the wheel twists the torsion bar, misaligning the ports so all pressure (A) goes to one side of the piston and displaced fluid (B) returns. If the torsion bar fails mechanically, a coarse splined connection (7) between input shaft and worm maintains sufficient steering control to recover the vehicle.

  > **CAUTION: To avoid excessive fluid temperatures which could damage the oil seals, the steering must not be held on full lock for more than 30 seconds in one minute.** (p. 214, verbatim)

* **Pump and regulator valve operation** (pp. 214–215): the belt-driven pump is an **eccentric roller type** and houses the pressure regulator and flow control valve; pressure is controlled by a spring loaded ball valve (3) inside the flow control valve piston (4). (Item list as printed, p. 214: 1 reservoir, 2 pump, 3 pressure control ball valve and spring, 4 flow control valve and spring, 4 press fit plug (ball bearing) — item numbering duplicated in source — 5 restrictor.) With no assistance demand the rotary valve acts as a pressure relief valve, letting fluid (A) flow freely through the box back to reservoir and pump inlet (B). When the steering is turned, the rotary valve effectively stops flow through the box; the pressure rise opens the relief valve (3) and the flow control valve moves to let pump output (A) escape directly into the pump inlet (B). After the wheel is released the system reverts to the neutral condition and the road wheels are returned to straight ahead by the mechanical steering geometry. **In the event of any hydraulic failure, steering control, though heavy, will be maintained through the mechanical components in the steering box.**

### Diagnosis and Testing (pp. 216–219)

> **WARNING: Adjustments of steering box should not be required while in warranty period. If box is within warranty, it must be returned to manufacturer. No attempt must be made to introduce backlash.** (p. 216, verbatim)

**Power steering pressure faults** (p. 216): excessive pressure in the system is almost always caused by a faulty relief valve in the PAS pump. Insufficient pressure is usually caused by low fluid level or PAS pump drive belt slip, or one of: PAS system leaks, faulty PAS pump relief valve, fault in steering box valve and worm assembly, leak at piston in steering box, worn components in PAS pump or box.

**Symptom charts** (pp. 216–217). Caution printed with all fluid-leak testing (p. 216): *the steering wheel must not be held on full lock for more than 30 seconds in any one minute, as this may overheat the fluid and cause damage to the oil seals.*

| Symptom | Possible sources → Action (condensed) |
|---|---|
| Insufficient power assistance (p. 216) | Fluid leaks → check for leaks, top-up reservoir · incorrect system pressures → carry out pressure test · pump drive belt → check for contamination and/or correct tension |
| Excessive kickback through steering wheel (p. 216) | Faulty steering damper → replace damper · looseness/free play in steering linkage → check linkage, replace worn components · looseness/worn bushes in front suspension → check suspension, replace worn components — when replacing suspension bushes, ALL bushes and fixings must be replaced · swivel hub resistance incorrect → check swivel pin bearing pre-load |
| Fluid leaks from steering box (p. 216) | Excessive system pressure → replace power steering pump; if problems persist, overhaul the steering box |
| Power steering fluid leaks (p. 216) | Incorrect fluid level → refill or drain to correct level · leak from hoses/joints → slacken and re-torque unions, replace faulty pipes or hoses · fluid escaping from filler cap → bleed power steering system · worn or damaged seal in steering system component → replace faulty seal(s) |
| Insufficient power assistance — normal castor return action (p. 217) | Incorrect tire pressures or incorrect type of tire → adjust pressures and/or replace tires · low fluid level or air locks → top-up, bleed system · incorrect system pressures → check pressures and bleed; if fault persists, replace pump and/or overhaul steering box |
| Stiff or heavy steering — poor castor return (p. 217) | Incorrect tire/pressure → fit correct tires or inflate correctly · universal joint incorrectly aligned or seized → free off or replace, align correctly · steering box incorrectly adjusted → adjust steering box (→ [Steering Gear Adjustment](#steering-gear-adjustment-p-225)) · steering ball joints seized → replace seized components · swivel pins need lubrication or bearing preload resetting → lubricate/reset preload · steering box worn or seized → overhaul steering box |
| Light steering / excessive free play (pp. 216–217) | Incorrectly adjusted steering box → adjust steering box · worn panhard rod or radius arm bushes (also check ball joints and lower steering column shaft universal joint for wear) → replace worn/faulty components |
| Steering vibration, road wheel shimmy — wobble (p. 217) | NOTE printed with this chart: vibration powerful enough to induce high-frequency oscillation of the steering wheel is generally caused by out-of-balance road wheels; carry out the checks in the order presented. Balance/condition/specification of road wheels → balance wheels, replace faulty or incorrect-specification tires · faulty steering damper → replace · worn/misaligned universal joints → replace, align correctly · worn steering linkage ball joints including steering box and tie rod → replace worn or damaged components · worn suspension bushes / incorrectly tightened fixings → replace worn components; ensure all fixings are tightened to correct torque **with vehicle wheels on the ground** · if problem persists, fit damper kits: **90 Models — STC288 (front) and STC289 (rear); 110/130 Models — STC290 (front); 110 Models (levelled) — STC291 (rear); 110 Models (unlevelled) — STC92 (rear); 130 Models — STC293 (rear)** · incorrectly adjusted power steering box → adjust steering box · excessive hub bearing end-float → check hub bearings, adjust end-float · swivel joints incorrectly set → adjust swivel pin bearing preload · steering geometry out of specification → carry out full steering geometry check |
| Steering veer — not under braking (p. 217) | Unevenly worn or faulty front tires → inspect, swap front tires left-to-right; if vehicle veers in the opposite direction, replace tires; if solved, leave tires in new positions · steering box not centralised → centralise steering box (→ [Steering Gear Centralization](#steering-gear-centralization-p-226)) |
| Steering veer — under braking (p. 217) | Air in brake system → carry out brake system bleeding (206-00) · brake pads glazed → remove glaze or replace pads · swivel pin bearing preload incorrectly set → adjust preload |
| Directional stability (p. 217) | Vehicle overloaded or load incorrectly positioned → check loading parameters in Owner Handbook · rear trailing link/chassis bushes worn → replace · worn front and rear shock absorbers → replace · faulty steering damper → replace · road wheels out of balance → balance road wheels |
| Excessive noise (p. 217) | Incorrect fluid level → refill or drain to correct level · hoses fouling vehicle body → re-route hoses · PAS drive belt tension → re-tension drive belt · air in power steering system → bleed system · faulty steering box and/or pump → replace faulty components |

#### Power steering system pressure test (pp. 217–218)

> **NOTE: If steering lacks power assistance. Check pressure of hydraulic pump before fitting new components. Use fault diagnosis chart to assist in tracing faults.** (p. 217)

Test equipment (p. 217, fig. RR3959M): A steering box, B steering pump, C existing hose steering box to pump, **D hose LRT-57-030, E test adaptor LRT-57-001, F pressure gauge LRT-57-005, G thread adaptor LRT-57-004, H thread adaptor LRT-57-022**.

1. The hydraulic pressure gauge and test adaptor measures up to **140 kgf/cm²** (printed `kgf/cm!`); maximum system pressure is **77 kgf/cm²**.
2. Under certain hydraulic pump fault conditions pressures up to **105 kgf/cm²** are possible. Pressure on the gauge is the same pressure being exerted upon the steering wheel — turn the steering wheel gradually while reading the gauge.
3. Check and maintain maximum fluid level of reservoir.
4. Examine power steering units and connections for leaks — all leaks must be rectified before testing.
5. Check steering pump drive belt tension; renew belt if necessary.
6. Assemble test equipment and fit to vehicle as shown in RR3959M.
7. Open tap of adaptor.
8. Bleed system, taking care not to overload the pressure gauge.
9. With the system in good condition, pressures should be: **(A) steering wheel held on full lock, engine running at 1,000 rev/min — 70 to 77 kgf/cm²; (B) steering wheel held on full lock, engine idling — 28 kgf/cm².** Carry out checks on both full lock positions.

   > **CAUTION: Do not maintain this pressure for more than 30 seconds in any one minute to avoid overheating fluid and possibly damaging seals.**

10. Release steering wheel, engine idling — pressure should read **below 7 kgf/cm²**.
11. If pressures differ from those given, a fault exists.
12. To determine whether the fault is steering box or pump: close adaptor tap for a **maximum five seconds**.
13. If the gauge does not register specified pressure, the pump is faulty.
14. Fit a new pump, bleed system and repeat test. If low pressure or a substantial imbalance exists, the fault is in the steering box valve and worm assembly.

(All pressure values tabulated in [11 — Torques and Capacities](11-torques-and-capacities.md), §211-00, pp. 217–218.)

#### Steering damper check (p. 219)

The hydraulic damper is fitted in the steering linkage **between the track rod and the differential casing**; it offers the same resistance in extension and compression and **is sealed for life**.

1. Inspect damper for casing damage or leaks.
2. Clamp one end of the damper horizontally in a vice using soft jaws; compress and extend the unit by hand — resistance should be equal in both directions.
3. If the unit is felt to be outside acceptable limits, fit a new steering damper.

#### Visual and safety checks and road test procedure (p. 219)

> **WARNING: Before taking vehicle out on the public highway for road test, it is important that the following basic visual checks are carried out to ensure that the vehicle complies with legal requirements.**

Visual and safety checks (NOTE printed: refers to standard tyres fitted as original equipment): 1. check and adjust tyre pressures · 2. check tyre condition — uneven wear, damage, feathering · 3. check tread depth; tyre make, type and general condition must be common across each axle · 4. check wheel rims for damage and excessive run out.

> **WARNING: Ensure that all road tests are conducted by suitably qualified drivers in a safe and legal manner, and where local traffic conditions allow.**

Road test (p. 219) — general steering/handling problems are *generally related to the age, condition and use of the vehicle*:

1. Carry out visual and safety checks.
2. Confirm the general nature of the complaint with the customer, simulating where possible the conditions under which the problem occurs.
3. Steering load assessment — drive at **16 km/h (10 mph)**; put a **90° turn input** into the steering wheel and check self-centering. Self-centering should be equal on each lock but not necessarily return to exactly straight ahead without assistance from the driver.
4. Steering assessment — drive at **64 km/h (40 mph)** on a straight FLAT road (no camber); check for steering veer. The vehicle should follow a straight path with NO tendency to follow a curved path. If the vehicle veers towards the kerb it may be 'camber sensitive'; a small amount of veer in the direction of camber is acceptable.
5. Directional stability assessment — drive at **112 km/h (70 mph)** or maximum legal speed on a straight flat road; carry out a normal lane change — the vehicle should quickly settle into a new straight path.
6. Braking assessment (medium effort) — drive at **96 km/h (60 mph)**; apply steady medium braking effort, noting any tendency to veer. Carry out the brake test three times; if a veer is consistently noted, carry out a braking efficiency test on a rolling road.
7. Braking assessment (full effort) — as step 6 with full braking effort.
8. If the symptom is stiff steering or steering niggle, carry out the stiff steering procedure; if not, proceed with basic checks and adjustments.

### General Procedures

#### Power steering system filling and bleeding (p. 220)

1. Check that fluid level is at maximum level.
2. Run engine to normal operating temperature.
3. Recheck reservoir fluid level, top up if necessary.
4. **NOTE: Maintain maximum fluid level in reservoir. Do not increase engine speed or move steering wheel.** With engine at idle speed, slacken the bleed screw; when fluid seeps past the bleed screw, re-tighten the screw.
5. Check fluid level.
6. Clean fluid from around bleed screw.
7. Check hose connections, pump and steering box for fluid leaks by holding steering on full lock in both directions.

   > **CAUTION: Do not maintain this pressure for more than 30 seconds in any one minute to avoid overheating fluid and possibly damaging seals.**

8. Carry out road test.
9. Check and top-up fluid level.

#### Power steering system flushing (pp. 221–224)

> **NOTE: If heavy steering or contamination within the power steering system is found, it is necessary to carry out the system flush procedure as detailed below. If any components have been replaced in the power steering system the procedure below must be carried out in full.** (p. 221)

1. Remove the power steering fluid reservoir cap.
2. Using a suitable syringe, remove the fluid from the reservoir.
3. **CAUTION: Be prepared to collect escaping fluids.** NOTE printed: note the orientation of the clip. Detach (but do not remove) the reservoir; release the fluid return hose from the reservoir — if a quick release coupling is fitted to the return hose, release the hose from the coupling by removing the clip.
4. **CAUTION: Be prepared to collect escaping fluids.** NOTE: make sure that all openings are sealed — use new blanking caps. Cap the reservoir return pipe with a suitable blanking cap.
5. **CAUTION: Be prepared to collect escaping fluids.** NOTE: make sure the extended pipe is not kinked or twisted and is correctly secured with hose clips. Attach a suitable pipe to the return hose to allow the fluid to drain.
6. NOTE: the suitable funnel should have a capacity of **4 litres** and an O-ring seal; it must be tightly sealed to the reservoir to avoid fluid leakage. Install the funnel onto the reservoir.
7. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** Raise and support the vehicle with the wheels just clear of the ground.
8. **CAUTIONS: Steps 8 and 9 must be carried out within 2 – 3 seconds of each other. Failure to follow this instruction may result in damage to the power steering system. Be prepared to collect escaping fluids.** Using the funnel, top up the system with the specified fluid; keep the fluid level maintained at **two thirds full in the funnel**.
9. **CAUTIONS: Be prepared to collect escaping fluids. Do not allow the fluid level in the reservoir to fall below the minimum level — failure to follow this instruction may result in damage to the power steering system. Make sure the engine is switched off as soon as the full 4 litres of fluid has entered the reservoir.** Flush the system: start the engine; with assistance turn the steering slowly lock to lock **3 times at approximately 1 revolution every 5 seconds**; continue flushing until **4 litres** of fluid has been added — this should take approximately **30 seconds**.
10. **CAUTION: Be prepared to collect escaping fluids.** Remove the funnel.
11. **CAUTION: Be prepared to collect escaping fluids.** Remove the pipe from the return hose.
12. **CAUTION: Be prepared to collect escaping fluids.** NOTE: note the orientation of the clip. If a quick release coupling is fitted, connect the return hose to the coupling by installing the clip.
13. **Install a new power steering fluid reservoir** (→ [Power Steering Fluid Reservoir R&I](#power-steering-fluid-reservoir-removal-and-installation-p-234)).

#### Steering Gear Adjustment (p. 225)

Special preconditions printed: park brake applied, wheels chocked, front of vehicle jacked up until wheels clear of ground (step 1), chassis front supported on axle stands (step 2).

> **WARNING: Adjustments of steering box should not be required while in warranty period. If box is stiff or tight and within warranty, it must be returned to manufacturer. No attempt must be made to introduce backlash.** (step 1, verbatim)

1. (Warning above.) Apply park brake, chock wheels and jack up front of vehicle until wheels are clear of ground.
2. Support chassis front on axle stands.
3. Disconnect drag link from steering drop arm.
4. Check torque to turn (→ Diagnosis and Testing, [Power steering system pressure test](#power-steering-system-pressure-test-pp-217–218)).
5. **NOTE: Only check for no backlash when steering box is in central position.** NOTE: if the steering wheel is not straight it should be repositioned (→ Steering Wheel, 211-04 R&I). Centralise the steering box (→ [Steering Gear Centralization](#steering-gear-centralization-p-226)).
6. Adjustment is obtained by rocking the drop arm about centre whilst an assistant slowly tightens the steering box adjuster screw.
7. Tighten the locknut when all backlash has been removed. (Adjuster locknut torque: see [11 — Torques and Capacities](11-torques-and-capacities.md), 211-00 torque table, p. 209: 60 Nm / 45 lb-ft.)
8. Repeat the check for backlash; if backlash exists, loosen locknut and repeat the adjustment procedure.
9. Turn steering wheel lock to lock and check no tightness exists.
10. Ensure front wheels are aligned and in the straight ahead position.
11. Adjust drag link to **924 mm between ball joint centres**.
12. Connect drag link and tighten to **40 Nm (30 lbf.ft)**.
13. Lower vehicle to ground level and remove chocks.
14. Road test vehicle (→ Diagnosis and Testing).
15. **RH drive vehicles** — if steering wheel is to the right, the drag link is too long; if to the left, too short. **LH drive vehicles** — if the steering wheel is to the right, the drag link is too short; if to the left, too long. *(This car is LHD.)*
16. Adjust drag link until the steering wheel points straight ahead when the vehicle is travelling in a straight line.

#### Steering Gear Centralization (p. 226)

1. Disconnect the sector shaft arm drag link from the drop arm (→ 211-03, Sector Shaft Arm Drag Link R&I).
2. Turn steering wheel on **full RH lock**.
3. Turn steering wheel back **exactly two turns**.
4. Fit the sector shaft arm drag link (→ 211-03).
5. **Repeat the operation for a LH drive vehicle but turn the steering wheel on full LH lock.** *(This car is LHD: centralize from full LH lock, back exactly two turns.)*

#### Steering Lock Stop Adjustment (p. 227)

1. Measure the clearance between tire wall and radius arm at full lock — **must be not less than 20 mm**.
2. Loosen the stop bolt locknut.
3. Turn the stop bolt as required.
4. Tighten the locknut.
5. Check the clearance between tire wall and radius arm on each lock.
6. **NOTE: Alternatively the lock stop adjustment may be carried out using the following procedure.** Measure the stop bolt protrusion 'A' and set to the value from the table (alloy wheels: BF Goodrich Mud Terrain 265 — 59.7 mm; Goodyear GT+4 235 — 55.7 mm; Michelin M+S 4X4 235 — 52.2 mm. steel wheels: Goodyear 205 — 55.2 mm; Michelin 205 — 55.2 mm; Avon 7.50 — 56 mm; Michelin 7.50 — 56 mm; Goodyear 7.50 — 56 mm — full table in [11 — Torques and Capacities](11-torques-and-capacities.md), p. 227).
7. Loosen the stop bolt locknut.
8. Turn the stop bolt as required.
9. Tighten the locknut.
10. Check wheel position at full lock.

---

## 211-02 — Power Steering (pp. 228–248)

### Specification (pp. 228–229)

Torque table p. 228 (power steering pump bolts 23 Nm / 17 lb-ft; fluid reservoir nuts 4 Nm / 3 lb-ft; high-pressure pipe union 20 Nm / 15 lb-ft) — transcribed in [11 — Torques and Capacities](11-torques-and-capacities.md), §211-02. **Page 229 of the source prints only "Content not found"** — the §211-02 Description and Operation page is absent from the WSM text layer (flagged in [Illegible spots and source discrepancies](#illegible-spots-and-source-discrepancies)).

### Steering Gear, Removal and Installation (pp. 230–233)

**Removal**

1. Center the steering wheel; lock in position and remove the ignition key.
2. Loosen the steering column lower shaft **upper** bolt.
3. Release the steering column lower shaft from the steering gear — remove the lower shaft **lower** bolt.
4. **CAUTIONS: If power steering fluid comes into contact with the paintwork, the affected area must be immediately washed down with cold water. Before disconnecting or removing the components, make sure the area around the joint faces and connections are clean. Plug open connections to prevent contamination.** Disconnect the PAS return hose from the steering gear; position a suitable container to collect spillage.
5. Same two cautions as step 4. Disconnect the PAS feed pipe from the steering gear.
6. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** Raise and support the vehicle.
7. Remove the panhard rod: remove the 2 panhard rod nuts and bolts; **discard the 2 nuts**.
8. **CAUTION: Make sure the ball joint seal is not damaged. A damaged seal will lead to the premature failure of the joint.** Using the special tool, release the drag link from the drop arm (remove the split pin; remove the drag link to drop arm nut). *(Tool not numbered in this procedure; 211-03 uses extractor LRT-57-018 for the same operation.)*
9. Remove the tie bar.
10. With assistance, remove the steering gear: release the 2 tab washers; **remove and discard the 4 steering gear bolts; remove and discard the 2 tab washers**.
11. **NOTE: When installing a reconditioned steering gear, complete steps 12, 13 and 14.** Release the drop arm nut lock washer.
12. Remove and discard the drop arm nut; discard the drop arm nut lock washer.
13. Using the special tool (extractor LRT-57-012), remove the drop arm from the steering gear.

**Installation**

1. Clean the drop arm and steering gear mating faces.
2. **NOTE: Install a new nut and lock washer.** Install the drop arm to the steering gear; install the lock washer; install but do not fully tighten the drop arm nut.
3. Install the centralizing bolt to the steering gear.
4. Secure the drop arm in a suitable vice. (Step 5, whose number is lost in the garbled pp. 232/233 footer overlap — see illegible spots:) **Tighten the drop arm nut to 176 Nm (130 lb.ft).**
6. Secure the drop arm nut using the lock washer.
7. Remove the steering gear assembly from the vice.
8. **NOTE: Install new bolts and tab washers.** With assistance, install the steering gear: install the tab washers; install the steering gear bolts and tighten to **65 Nm (48 lb.ft)**.
9. Secure the steering gear bolts using the tab washers.
10. Install the tie bar to the steering gear — loosely install the nuts and bolts.
11. Tighten the tie bar to panhard rod mount bracket nut to **83 Nm (61 lb.ft)**.
12. Tighten the tie bar to steering gear nuts and bolts to **85 Nm (63 lb.ft)**.
13. Secure the drag link to the drop arm: install the nut and tighten to **40 Nm (30 lb.ft)**; install the split pin.
14. **NOTE: Install new nuts.** Install the panhard rod; tighten the nuts and bolts to **230 Nm (178 lb.ft)**.
15. **CAUTION: If power steering fluid comes into contact with the paintwork, the affected area must be immediately washed down with cold water.** NOTE: inspect the O-ring seal — if there is any indication of damage install a new seal. Connect the PAS feed pipe to the steering gear; tighten to **20 Nm (15 lb.ft)**.
16. Same caution and O-ring note. Connect the PAS return hose to the steering gear; tighten to **15 Nm (11 lb.ft)**.
17. Check the alignment and install the steering column lower shaft to the steering gear; install the lower shaft **lower** bolt and tighten to **22 Nm (16 lb.ft)**. *(See illegible-spots note: 211-04 prints 30 Nm for the same bolts.)*
18. Tighten the steering column lower shaft **upper** bolt to **22 Nm (16 lb.ft)**.
19. Remove the centralizing bolt from the steering gear.
20. Refill and bleed the PAS system (→ [Power steering system filling and bleeding](#power-steering-system-filling-and-bleeding-p-220)).

### Power Steering Fluid Reservoir, Removal and Installation (p. 234)

**Removal**

1. Position a drain tin beneath the reservoir.
2. Slacken the mounting bracket clamp bolt and raise the reservoir to gain access to the feed and return hose retaining clips.
3. Slacken the clips, disconnect the hoses from the reservoir, allow fluid to drain.
4. **CAUTION: Plug connections to prevent ingress of dirt.** Discard fluid drained from the system. Do not allow fluid to contact paintwork — if spilled, remove fluid and clean the area with warm water. Remove the reservoir.

**Installation**

1. Position the reservoir, connect the feed and return hoses and tighten the clips to **3 Nm (2 lbf/ft)**.
2. Fit the reservoir in the clamp; tighten the clamp bolt.
3. Fill the reservoir **between the upper mark and the end of the dipstick** with power steering fluid (→ Specifications, 211-00; fluid and LHD capacity in [11 — Torques and Capacities](11-torques-and-capacities.md)).
4. Bleed the power steering system (→ [Power steering system filling and bleeding](#power-steering-system-filling-and-bleeding-p-220)).

### Power Steering Pump, Removal and Installation (pp. 235–237)

**Removal**

1. Disconnect the battery ground cable (→ 414-01 Battery Disconnect and Connect).
2. Remove the cooling fan (→ 303-03 Engine Cooling, R&I).
3. Release the tension from the accessory drive belt — rotate the tensioner clockwise.
4. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** Raise and support the vehicle.
5. **CAUTIONS: Make sure that the area around the component is clean and free of foreign material. Make sure that all openings are sealed — use new blanking caps. If power steering fluid comes into contact with the paintwork, the affected area must be immediately washed down with cold water.** Disconnect the power steering high-pressure pipe union; **remove and discard the O-ring seal**.
6. Remove the 2 bolts from the power steering pump.
7. Release the power steering fluid reservoir — remove the 2 nuts.
8. Disconnect the power steering fluid reservoir supply hose — release the clip.
9. Remove the power steering pump — remove the bolt.

**Installation**

1. Install the power steering pump; tighten to **23 Nm (17 lb.ft)**.
2. **CAUTION: A 15 mm gap, or greater, must exist between the power steering pump pulley and the hose, at the rearmost edge of the pulley. Adjust the hose if required.** Connect the reservoir supply hose; secure the clip; check that the correct gap exists.
3. Secure the power steering fluid reservoir; tighten to **4 Nm (3 lb.ft)**.
4. Tighten to **23 Nm (17 lb.ft)**.
5. **NOTE: Remove and discard the blanking caps. NOTE: Install a new O-ring seal.** Connect the power steering high-pressure pipe union; tighten to **20 Nm (15 lb.ft)**.
6. Secure the accessory drive belt — rotate the tensioner clockwise.
7. Install the cooling fan (→ 303-03).
8. Connect the battery ground cable (→ 414-01 Battery Connect).
9. Fill and bleed the power steering system (→ [Power steering system filling and bleeding](#power-steering-system-filling-and-bleeding-p-220)).

### Steering Gear, Disassembly and Assembly (Adwest gear, pp. 238–248)

> **WARNING: Wear safety glasses while removing and refitting circlips and retaining ring.**
>
> **CAUTION: Absolute cleanliness is essential when overhauling steering gear.**
>
> **NOTE: Overhaul of steering gear should not be carried out during the warranty period.**
>
> **NOTE: This procedure is for Adwest steering gear only.** (all p. 238, verbatim)

**Special tools used in this procedure:** extractor LRT-57-012 (drop arm), 'C' wrench LRT-57-007 (worm adjuster locknut), worm adjusting wrench LRT-57-006, spline socket LRT-57-025 (rolling torque measurement), seal saver LRT-57-021 (sector shaft), locknut wrench LRT-57-028, seal saver LRT-57-016 and seal installer LRT-57-026 (input shaft seal), dirt excluder installer LRT-57-027.

**Disassembly**

1. Remove the steering gear from the vehicle (→ [Steering Gear R&I](#steering-gear-removal-and-installation-pp-230–233)). Mark drop arm and steering gear for realignment on assembly. Remove the drop arm using extractor LRT-57-012 — loosen the securing nut first but **do not remove it before using the extractor**. Remove the dirt excluder from the output shaft.
2. Drain oil: remove blanking plugs and bleed screw; hold the gear over a suitable container and turn the input shaft lock to lock until oil is drained. Refit the bleed screw.
3. Rotate the retainer ring until one end is **12 mm from the extractor hole**; using a drift through the hole in the cylinder, lift the retaining ring from the groove in the cylinder bore.
4. Remove the retainer ring using a screwdriver.
5. Turn the input shaft (**left lock on left hand drive vehicles, right lock on right hand drive vehicles** — this car: left lock) until the piston pushes out the cover; then turn the input shaft fully in the opposite direction, applying pressure to the piston.
6. Remove the set screw retaining the rack pad adjuster.
7. Remove the rack adjuster and pad.
8. Remove the sector shaft adjuster locknut.
9. Remove the four bolts from the sector shaft cover.
10. Screw in the sector shaft adjuster until the cover is removed.
11. Slide out the sector shaft.
12. Remove the piston — a bolt screwed into the piston will assist removal.
13. Remove the input shaft dirt excluder.
14. Remove the worm adjuster locknut using 'C' wrench LRT-57-007.
15. Remove the worm adjuster using wrench LRT-57-006.
16. Tap the splined end of the shaft to free the bearing.
17. Remove the bearing cup and caged ball bearing assembly.
18. Remove the valve and worm assembly.
19. Remove the inner bearing cage, cup and shim washers; **retain the shims for reassembly**. **NOTE: If difficulty is experienced, warm the casing and bearing assembly, cool the bearing cup using a mandrel and tap the steering gear on a bench.**
20. **CAUTION: Do not remove sector shaft bearings from casing. Replacement parts are not available. If sector shaft bearings are worn fit a new steering gear.** Remove the circlip and seal from the sector shaft housing bore.
21. **CAUTION: The use of a seal puller is recommended to prevent damage to casing, resulting in possible oil leaks.** Remove the dirt excluder, circlip and seal from the input shaft housing bore.
22. Discard all rubber seals and obtain replacements. NOTE: a rubber seal is fitted behind the plastic ring on the rack piston — discard seal and plastic ring.
23. Examine the piston bore for scoring and wear.
24. Examine the feed tube.
25. Fit a new feed tube if damaged; tighten the union to **22 Nm (16 lbf/ft)**.
26. Check there is no side play on the roller.
27. If side play on the roller exists, fit a new sector shaft.
28. Check the condition of the adjuster screw threads; check the adjuster end float — **fit a new adjuster if the end float exceeds 0.15 mm**.
29. Examine bearing areas on the shaft for excessive wear.
30. Examine gear teeth for uneven or excessive wear.
31. Inspect the cover and bearing — if worn or damaged, fit a new steering gear.
32. The sector shaft adjuster locknut is also a fluid seal — **fit a new nut during assembly**.
33. Examine bearing areas for wear — the areas must be smooth and not indented.
34. Examine the worm track — it must be smooth and not indented.
35. **NOTE: Any sign of wear makes it essential to fit a new valve and worm assembly.** Check for wear on the torsion bar assembly pin — no free movement should exist between input shaft and torsion bar, or between torsion bar and worm.
36. Examine the valve rings for cuts, scratches and grooves; the valve rings should be free to rotate in the grooves. **Renew the valve and worm assembly if any faults are found.**
37. Examine the ball races and cups for wear and general condition.
38. If the ball cage has worn against the bearing cup, fit replacements.
39. Bearing balls must be retained by the cage.
40. Bearing and cage repair is carried out by complete replacement of the assembly.
41. Examine the thrust pad for scores.
42. Examine the adjuster for wear in the pad seat.
43. Fit a new sealing ring to the rack adjuster.
44. Examine for excessive wear on the rack teeth.
45. Ensure the thrust pad bearing surface is free from scores and wear.
46. Ensure the piston outer diameters are free from burrs and damage.
47. Examine the seal and ring groove for scores and damage.

**Assembly**

1. Fit a new ring to the piston; warm the nylon seal and fit it to the piston.
2. Slide the piston assembly into the cylinder with the rack tube outwards. **NOTE: When fitting replacement oil seals lubricate with recommended fluid and ensure absolute cleanliness.**
3. Fit the oil seal, lip side first.
4. Fit the extrusion washer.
5. Fit the dust seal, lipped side last.
6. Fit the circlip.
7. Refit the original shims and inner bearing cup — use Petroleum Jelly to aid assembly. **NOTE: If the original shims are not used, fit shims of 0.76 mm thickness.**
8. Fit the inner cage and bearings assembly.
9. Fit the valve and worm assembly.
10. Fit the outer cage and bearings assembly.
11. Fit the outer bearing cup.
12. Fit a new worm adjuster sealing ring.
13. Loosely screw the adjuster into the casing.
14. Fit the locknut — do not tighten.
15. Turn in the worm adjuster until the end float is almost eliminated; ensure the bearing cages are seated correctly.
16. Measure the maximum rolling torque of the valve and worm assembly using a torque wrench and spline socket LRT-57-025.
17. Turn in the worm adjuster while rotating the shaft to increase the figure measured to **0.56 Nm**.
18. **Back off the worm adjuster ! turn** *(illegible in source — fraction glyph lost; likely ½ turn)*. Turn in the worm adjuster to increase the reading by **0.21 – 0.34 Nm** with the locknut tight — **100 Nm (74 lbf/ft)**; use worm adjusting wrench LRT-57-006 and locknut wrench LRT-57-028.
19. Screw a slave bolt into the piston to aid assembly.
20. Fit the piston and rack so the piston is **70 mm (2.75 in) from the outer end of the bore**.
21. Fit the sector shaft using seal saver LRT-57-021; align the roller with the cut out in the casing; push in the sector shaft while rotating the input shaft to allow the sector roller to engage the worm.
22. Fit the rack adjuster and thrust pad to engage the rack; back off half a turn on the adjuster.
23. Loosely fit the new nylon pad and adjuster set screw assembly.
24. Fit a new sealing ring to the cover.
25. Align the cover with the casing.
26. Screw the cover assembly fully on to the sector shaft adjuster screw.
27. If necessary back off the sector shaft adjuster screw; tap the cover in place to allow the cover to joint fully with the casing. **NOTE: Before tightening fixings, rotate the input shaft to ensure the sector shaft roller is free to move in the valve worm. If initial resistance is left, turn the adjuster screw approximately two turns in a clockwise direction.** *(printed as such in source)*
28. Fit the cover bolts; tighten to **75 Nm (55 lbf/ft)**.
29. Fit a new square section seal to the cover.
30. Remove the slave bolt from the piston; press the cover into the cylinder just to clear the retainer ring groove.
31. Fit the retaining ring to the groove with one end of the ring positioned **12 mm from the extractor hole**.
32. Refit the drop arm and tighten the nut sufficiently to ensure that no backlash exists between drop arm and sector shaft.
33. To set the worm on centre: rotate the input shaft to full inner-lock (**full right lock for left hand drive vehicles, full left lock for right hand drive vehicles** — this car: full right lock); rotate the input shaft back towards centre **two full turns**.
34. The box is now on centre and can be adjusted.
35. Hold the input shaft and rock the drop arm to establish that backlash is present; continue rocking and slowly turn the sector shaft adjusting screw clockwise; continue until the backlash has almost been eliminated.
36. Refit the locknut and tighten. **NOTE: It is important the steering gear is centralised before any adjustments are made.**
37. Check the maximum rolling torque **one and a quarter turns either side of the centre position** using a torque wrench and spline socket LRT-57-025; rotate the adjuster screw to obtain an **across-centre torque of 0.34 Nm plus the torque figure at one and a quarter turns**. Tighten the adjuster locknut to **60 Nm (44 lbf/ft)**.
38. Turn in the rack adjuster to increase the figure measured in the previous instruction by **0.23 – 0.34 Nm**. The final figure may be less, but **must not exceed 1.35 Nm**.
39. Lock the rack adjuster in position with the grub screw; tighten to **5 Nm (4 lbf/ft)**.
40. With the input coupling shaft toward the operator, turn the shaft fully anti-clockwise.
41. Check the torque figures obtained from lock to lock using the torque wrench and spline socket LRT-57-025.
42. Check also for equal engagement either side of centre.
43. Note where the greatest figures are recorded relative to steering position. If the greatest figures are **not** recorded across the centre of travel (steering straight-ahead), adjust the shimming: (1) if the torque peak occurs **before** the centre position, add to the shim washer value; (2) if the torque peak occurs **after** the centre position, subtract from the shim washer value; (3) **shims are available in thicknesses 0.03 mm, 0.07 mm, 0.12 mm and 0.24 mm**.

    > **CAUTION: When reshimming valve and worm, extreme caution must be exercised to prevent seal damage during reassembly.**
    >
    > **NOTE: Adjustment of 0.07 mm to the shim value will move the torque peak area by ! turn on the shaft.** *(illegible in source — fraction glyph lost)*

    Torque-peak background notes printed with step 39 (pp. 245–246): with the input shaft rotated from lock to lock, rolling torque figures should be greatest across the centre position and equally disposed about it; this condition depends on the value of the shimming fitted between the valve and worm assembly inner bearing cup and the casing — the original shim value will give the correct torque peak position unless major components have been replaced.

44. Fit the seal, lip side first, into the housing, using seal saver LRT-57-016 and seal installer LRT-57-026. **The seal is fitted to a depth of 4.75 – 5.00 mm from the face of the box.**
45. Secure the seal with the circlip.
46. Smear the inner lip of the dirt excluder with PTFE grease; fit the dirt excluder using LRT-57-027. **When fitted correctly, the outer shoulder of the excluder is 4.00 – 4.50 mm from the face of the box (dimension X).**
47. Remove the drop arm. Smear the inner lip of the dirt excluder with PTFE grease and refit, ensuring the outer lip is flush with the casing.
48. With the input shaft on centre, align the assembly marks on drop arm and steering gear; fit the drop arm using a **new tab washer**; tighten to **176 Nm (130 lbf/ft)** and bend over the tab.
49. Fit the steering gear (→ [Steering Gear R&I](#steering-gear-removal-and-installation-pp-230–233)).

(All overhaul settings and limits from this procedure are tabulated in [11 — Torques and Capacities](11-torques-and-capacities.md), §211-02 "Steering gear overhaul — settings and limits".)

---

## 211-03 — Steering Linkage (pp. 249–254)

Special tools: ball joint extractor **LRT-57-018** (tie rod ends, sector shaft arm drag link ball joints, drag link ball joint); drop arm extractor **LRT-57-012** (drop arm).

### Tie Rod End, Removal and Installation (pp. 249–250)

**Removal**

1. Park the vehicle on level ground and chock the rear wheels.
2. Raise the vehicle and locate axle stands, or use a ramp.
3. Centralise the steering (→ [Steering Gear Centralization](#steering-gear-centralization-p-226)).
4. Unscrew the 2 bolts and remove the tie rod protection bracket from the axle differential housing.
5. Remove the split pin and castellated nut securing the tie rod to the swivel housing arms.
6. Disconnect the tie rod ends using LRT-57-018.
7. Remove the tie rod.
8. Slacken the clamp bolts.
9. Unscrew the tie rod ends.

**Installation**

1. Fit new tie rod ends to the tie rod and loosely tighten the clamp bolts.
2. Screw in the tie rod ends to the full extent of the threads and fully tighten the clamp bolts.

   > **CAUTION: A tie rod that is damaged or bent must be renewed. DO NOT attempt to repair or straighten it.**

3. Fit the tie rod to the swivel housing arms and tighten the tie rod end nuts to **44 Nm (32 lbf/ft)**; fit a new split pin.
4. Fit the tie rod protection bracket to the axle differential housing and tighten to **30 Nm (22 lbf/ft)**.
5. Check wheel alignment (→ Front Toe Adjustment, 204-00 Suspension System — General Procedures).
6. Remove the axle stands or the vehicle from the ramp.

### Steering Linkage Damper, Removal and Installation (p. 251)

**Removal**

1. Park the vehicle on level ground and chock the rear wheels.
2. Raise the vehicle and locate axle stands, or use a ramp.
3. Remove the bolt securing the steering linkage damper to the drag link bracket.
4. Remove the retaining nuts, washers and rubber bush securing the damper to the chassis mounting.
5. Withdraw the steering linkage damper.
6. Check the rubber bushes and washers; renew if necessary.

**Installation**

1. Ensuring the rubber bushes and washers are correctly positioned, fit the damper to the chassis mounting.
2. Install the damper to the drag link bracket.
3. Remove the axle stands or the vehicle from the ramp.

### Sector Shaft Arm Drag Link, Removal and Installation (pp. 252–253)

**Removal**

1. Park the vehicle on level ground and chock the rear wheels.
2. Set the road wheels in the straight-ahead position.
3. Raise the vehicle and fit axle stands, or use a ramp.
4. Remove the front road wheel.
5. Disconnect the steering damper at the sector shaft arm drag link bracket.
6. Remove the split pin and castellated nut securing the drag link ball joint to the swivel housing arm.
7. Disconnect the drag link ball joints using LRT-57-018.
8. Remove the sector shaft arm drag link.
9. Slacken the clamp bolts.
10. Unscrew the ball joints and remove them from the drag link.

**Installation**

1. Clean the internal threads of the drag link.
2. Fit new ends to the drag link and loosely fit the clamp bolts.
3. Set the ball joints to the drag link measurement of **28,5 mm** *(printed with a decimal comma in source)*.
4. Adjust the ball pin centres to the nominal length of **924 mm** — this length is adjusted during refit.
5. Centralise the steering box (→ [Steering Gear Centralization](#steering-gear-centralization-p-226)).
6. Align the steering wheel, if necessary.
7. **CAUTION: A sector shaft arm drag link that is damaged or bent must be renewed. DO NOT attempt repair.** Fit the drag link to the swivel housing arms and tighten the nuts to **40 Nm (30 lbf/ft)**; fit new split pins.
8. Ensure full steering travel is obtained between the lock stops (→ [Steering Lock Stop Adjustment](#steering-lock-stop-adjustment-p-227)); adjust the drag link length to suit.
9. Tap the ball joints in the direction shown so both pins are in the same angular plane.
10. Tighten the clamp bolts to **14 Nm (10 lbf/ft)**.
11. Refit the road wheel and remove the axle stands or the vehicle from the ramp.
12. Road test the vehicle.
13. **WARNING: To correct steering wheel deviations greater than ± 5° remove and reposition the steering wheel.** If, driving straight ahead, the steering wheel is offset by 0° ± 5° in either direction *(printed as such in source)*, correct by adjusting the sector shaft arm drag link length.

### Steering Gear Drop Arm, Removal and Installation (p. 254)

**Removal**

1. Park the vehicle on a level surface and chock the rear wheels.
2. Raise the vehicle and locate axle stands, or use a ramp.
3. Disconnect the steering linkage damper from the drag link (→ [Steering Linkage Damper R&I](#steering-linkage-damper-removal-and-installation-p-251)).
4. Disconnect the drag link ball joint from the drop arm using extractor LRT-57-018.
5. Mark the drop arm and steering box for reassembly.
6. Bend back the tabs on the locking washer; slacken the retaining nut but **do not remove it**.
7. Fit extractor LRT-57-012 and release the drop arm from the steering box spline.
8. Remove the nut and discard the locking washer.
9. Remove the drop arm.

**Installation**

1. Centralise the steering box (→ [Steering Gear Centralization](#steering-gear-centralization-p-226)).
2. Align the reassembly marks and fit the drop arm onto the steering box splines.
3. Install a **new tab washer** and retaining nut; tighten to **176 Nm (130 lbf.ft)** and bend over the tab washer.
4. Install the drag link to the drop arm; tighten the ball joint nut to **40 Nm (30 lbf.ft)**.
5. Remove the axle stands or the vehicle from the ramp.

---

## 211-04 — Steering Column (pp. 255–263)

> **No SRS/airbag warning is printed anywhere in the WSM §211 Steering Column procedures as extracted** — the steering wheel R&I (pp. 262–263) carries no airbag caution in the source text layer. (The 2010 MY Defender's driver airbag is documented elsewhere in the WSM; §211 prints nothing about it. Flagged in [Illegible spots and source discrepancies](#illegible-spots-and-source-discrepancies) in case the caution was lost with an illustration.)

### Steering Column, Removal and Installation (pp. 255–259)

> **NOTE: Make sure that the wheels and tires are in the straight-ahead position.** (p. 255)

**Removal**

1. Disconnect the battery ground cable (→ 414-01 Battery Disconnect and Connect).
2. Remove the instrument panel (→ 501-12 Instrument Panel and Console, R&I).
3. Remove the steering column lock and ignition switch housing (→ 211-05 Steering Column Switches, R&I). *(Procedure missing from the source dump — see [211-05](#steering-column-lock-and-ignition-switch-housing-removal-and-installation).)*
4. Release the central junction box (CJB) from the bulkhead — remove the 4 nuts.
5. Release the steering column — remove the bolt.
6. Remove the brake pedal and bracket (→ 206-06 Hydraulic Brake Actuation, R&I).
7. Release the steering column from the lower shaft — mark the relationship between both shafts; remove and discard the bolt.
8. Release the steering column from the vehicle body — remove the 2 bolts.
9. Release the heater control valve and bracket — remove the 2 bolts.
10. Remove the steering column upper support bracket — remove the 4 bolts; collect the rubber strip from around the steering column shaft.
11. Remove the steering column from the steering column lower shaft.
12. Release the steering column main support bracket — remove the bolt.
13. **NOTE: The steering column must be positioned correctly to pass through the bulkhead.** Remove the steering column.

**Installation**

> **CAUTION: Care must be taken when installing the steering column to the steering column lower shaft; failure to follow this instruction may result in damage to the steering column lower shaft.** (p. 257, verbatim)

1. To install, reverse the removal procedure. Tighten to **22 Nm (16 lb.ft)**.
2. Tighten to **22 Nm (16 lb.ft)**. *(Two column-fixing stages at 22 Nm as printed.)*
3. Install the steering column upper support bracket — tighten the **M6 bolts to 9 Nm (7 lb.ft)** and the **M8 bolts to 22 Nm (16 lb.ft)**.
4. Tighten to **22 Nm (16 lb.ft)**.
5. **NOTE: Install a new bolt.** Tighten to **30 Nm (22 lb.ft)**. *(The column-to-lower-shaft bolt — single-use.)*
6. Tighten to **48 Nm (35 lb.ft)**.
7. Connect the battery ground cable (→ 414-01 Battery Connect).

### Steering Column Lower Shaft, Removal and Installation (pp. 260–261)

> **NOTE: Make sure that the wheels and tires are in the straight-ahead position.** (p. 260)

**Removal**

1. Release the steering column lower shaft — remove and discard the 2 bolts.
2. Remove the steering column lower shaft — mark the relationship between both shafts; remove and discard the bolt.

**Installation**

1. To install, reverse the removal procedure. Tighten to **30 Nm (22 lb.ft)**.
2. Tighten to **30 Nm (22 lb.ft)**.

*(Both lower shaft bolts at 30 Nm here; the 211-02 steering gear installation (p. 233) prints 22 Nm (16 lb.ft) for the same upper and lower bolts — discrepancy flagged below. The 211-00 Specification table lists "Universal joint pinch bolt 30 Nm (22 lb-ft)" (p. 209).)*

### Steering Wheel, Removal and Installation (pp. 262–263)

**Special tool:** Remover, Steering Wheel — **211-295** (p. 262).

> **NOTE: Make sure that the wheels and tires are in the straight-ahead position.** (p. 262)

**Removal**

1. Remove the steering wheel center pad.
2. Remove the steering wheel nut and locking washer.
3. Mark the relationship between the steering wheel and steering column.
4. Using the special tool (211-295), remove the steering wheel.

**Installation**

1. **NOTE: Make sure the alignment marks are correctly aligned.** Install the steering wheel; tighten to **43 Nm (32 lb.ft)**.
2. Install the steering wheel center pad.

---

## 211-05 — Steering Column Switches (pp. 264–268)

### Description and Operation (pp. 264–265)

* **Overview** (p. 264): the steering column switches comprise the steering column multifunction switch and the ignition switch, both located on the steering column assembly. The multifunction switch comprises a case housing a turn signal indicator switch assembly and a windshield wiper switch assembly; it is located behind the steering wheel, secured at the top of the steering column assembly and at the bottom of the column lock housing.
* **LH column switch — turn signal indicator** (p. 264): located on the LH side of the case; connected to the main harness via a connector on the back of the switch. Controls **left/right turn signal operation, high/low beam operation, headlamp flash and horn operation**. Indicators are operated by pushing the switch **up for RH indicators and down for LH indicators**; the switch has a detent position locking it until moved to the central off position. The LH and RH positions are wired separately to the hazard warning relay via the hazard warning switch; when a selection is made, a circuit is completed from the relay to ground and the relay operates the selected indicator until the switch is moved to central off. Indicators cancel manually or automatically when the steering wheel is rotated to the straight-ahead position.
* **High/low beam and headlamp flash** (p. 264): **high beam** is operated by pushing the switch forwards (latched until pulled rearwards); **headlamp flash** by pulling the switch rearwards (non-latching — active only while operated). Both positions are wired separately to the high/low beam relay and ground.
* **RH column switch — windshield wiper and washer** (pp. 264–265): wiper functions operated by moving the switch up or down — **flick/single wipe** by pushing up against spring pressure; **intermittent** by pushing down to the detent (delay period controlled by the windshield wiper delay ECU); **low speed** and **high speed** by pushing up to the detent positions. All switch contacts complete circuits between the delay ECU and ground; wipers run in the selected mode for as long as the contact is made. **The windshield washers are operated by pressing the button on the end of the wash/wipe stalk on the RH side of the steering column** — washers run immediately the button is pressed and stop immediately it is released. (Switch positions as printed, p. 265: 1 intermittent wipe, 2 low speed wipe, 3 high speed wipe, 4 single wipe.)
* **Ignition switch** (p. 265): located in the **LH end** of the steering column assembly; held in the column lock casting with 2 locking tabs engaging slots in the casting. The switch has a slot locating the drive shaft, which passes through the column lock; the shaft is rotated by the driver when the ignition key is turned in the key barrel, turning a drum inside the switch which moves 2 electrical contacts to select the required ignition position. A spring loaded ball locates in a seat for each of the **3 ignition switch positions**, giving the driver feel for each position.

### Ignition Switch, Removal and Installation (pp. 265–266)

**Removal**

1. Remove the instrument cluster (→ 413-01 Instrument Cluster, R&I).
2. Remove the steering column shroud (→ 501-05 Interior Trim and Ornamentation, R&I).
3. Note the position of the harness leads on the back of the ignition switch and disconnect the harness leads. If fitted, remove the anti theft system passive coil from the switch.
4. Remove the single screw and withdraw the ignition switch from the steering column lock.

**Installation**

1. Fit a new switch in the steering column lock.
2. Connect the harness leads to the ignition switch.
3. If applicable, fit the anti theft system passive coil.
4. Fit the steering column shroud (→ 501-05).
5. Fit the instrument cluster (→ 413-01).

### Steering Column Lock and Ignition Switch Housing, Removal and Installation

**Procedure listed in the WSM table of contents (after Ignition Switch) and cross-referenced from the 211-04 Steering Column removal step 3 (p. 255), but NOT present in the text dump** — the source pages between p. 266 (Ignition Switch) and p. 267 (Multifunction Switch RH) contain no such procedure, and §211 ends at p. 268 with the Multifunction Switch LH procedure. The procedure appears to be missing from the source PDF/text layer itself. **Flagged; not reconstructed.** The ignition switch above is the electrical switch only; the column lock housing itself must be removed to separate the steering column (211-04 step 3).

### Steering Column Multifunction Switch RH, Removal and Installation (p. 267)

**Removal**

1. Remove the steering column shroud (→ 501-05 Interior Trim and Ornamentation, R&I).
2. Disconnect the switch multiplug from the main harness.
3. Remove the 2 screws and shake proof washer securing the switch to the mounting bracket.
4. Remove the switch complete with harness.

**Installation**

1. Fit a new switch to the mounting bracket.
2. Reconnect the switch multiplug.
3. Fit the steering column shroud (→ 501-05).

### Steering Column Multifunction Switch LH, Removal and Installation (p. 268)

**Removal**

1. Disconnect the battery ground cable (→ 414-01 Battery Disconnect and Connect).
2. Remove the steering wheel (→ 211-04 Steering Column, Steering Wheel R&I).
3. Remove the steering column shrouds (→ 501-05).
4. Disconnect the 2 electrical connectors.
5. Disconnect the electrical connector.
6. Remove the steering column multifunction switch assembly — undo but do not remove the multifunction switch clamp screw.

**Installation**

1. To install, reverse the removal procedure.
2. Connect the battery ground cable (→ 414-01 Battery Connect).

*(No torque or specification values are printed anywhere in §211-05, and none are required by its procedures.)*

---

## Illegible spots and source discrepancies

All flagged items, collected (page numbers are the manual's printed "N of 1212"):

1. **Superscript "2" glyphs lost throughout §211** (same defect noted in [11 — Torques and Capacities](11-torques-and-capacities.md)): `kgf/cm!` = kgf/cm² (pp. 217–218), `lbf/in!` = lbf/in² (torque step callouts pp. 234, 238–248). Transcribed here with the correct unit and noted once.
2. **p. 210 standard fixing torque table, "! in" row** — fraction glyph lost; by position ½ in (90 Nm / 65 lb-ft). Table transcribed in [11 — Torques and Capacities](11-torques-and-capacities.md).
3. **p. 229 prints only "Content not found"** — the §211-02 Description and Operation page carries no text in the source. (Confirmed in [11 — Torques and Capacities](11-torques-and-capacities.md), §211-02.)
4. **Steering gear installation step 5 (pp. 232/233) lost in garbled page footer** — the pages' footers overlap as "2325.of 1212" in the text layer, and the "5." step number is absorbed into it; its text ("Tighten the drop arm nut to 176 Nm (130 lb.ft).") is intact. Transcribed with the note at the step.
5. **Steering gear disassembly/assembly boundary pp. 238/239 and pp. 242/243** — footers overlap as "2387.of 1212" and "242 6. of 1212"; assembly step 6 ("Fit circlip.") merges with the p. 242 footer. Step numbers 6–8 of disassembly and 6–7 of assembly are otherwise intact.
6. **Steering gear assembly step 18 (p. 244): "Back off worm adjuster ! turn"** — fraction glyph lost (illegible in source; by context likely ½ turn).
7. **Steering gear assembly step 43 note (p. 247): "move the torque peak area by ! turn"** — fraction glyph lost (illegible in source).
8. **Steering gear assembly step 27 note (p. 245): "If initial resistance is left, turn the adjuster screw approximately two turns"** — printed as such ("left" for "felt"); transcribed verbatim.
9. **Drop arm nut torque — 175 Nm vs 176 Nm as printed**: the 211-00 Specification table (p. 209) lists 175 Nm (130 lb-ft); the 211-02 steering gear procedures (pp. 233, 248) and the 211-03 drop arm procedure (p. 254) print 176 Nm (130 lb.ft). Both transcribed as printed (also noted in [11 — Torques and Capacities](11-torques-and-capacities.md)).
10. **Steering column lower shaft bolts — 22 Nm vs 30 Nm as printed**: the 211-02 steering gear installation (p. 233) tightens the lower shaft upper and lower bolts to 22 Nm (16 lb.ft); the 211-04 lower shaft R&I (pp. 260–261) prints 30 Nm (22 lb.ft) for the same bolts, and the 211-00 table (p. 209) lists the universal joint pinch bolt at 30 Nm (22 lb-ft). All three transcribed as printed; the dedicated 211-04 procedure (30 Nm) and the Specification table agree.
11. **Power steering pump bolts — 35 Nm vs 23 Nm as printed**: the 211-00 Specification table (p. 209) lists "Power steering pump mounting — 35 Nm (25 lb-ft)"; the 211-02 Specification (p. 228) and pump R&I procedure (pp. 236–237) print 23 Nm (17 lb.ft) for the pump bolts. Both transcribed as printed; the 211-02 values apply to the pump R&I procedure.
12. **Sector shaft arm drag link measurement "28,5 mm"** (p. 252) — printed with a decimal comma; transcribed as printed.
13. **Drag link installation step 13 (p. 253): "steering wheel is offset by 0° ± 5°"** — printed as such (evidently meaning within ± 5° of zero); transcribed verbatim, with the WARNING above it that deviations greater than ± 5° require repositioning the steering wheel.
14. **Steering wheel R&I (pp. 262–263): no SRS/airbag caution printed** in the source text layer. If the source PDF carries an airbag warning, it is embedded in a graphic; nothing is reproduced here because nothing is printed in the text.
15. **Steering Column Lock and Ignition Switch Housing R&I — procedure absent from the source** despite being listed in the WSM table of contents and cross-referenced from 211-04 (p. 255). See [211-05](#steering-column-lock-and-ignition-switch-housing-removal-and-installation).
16. **Pump/regulator item list numbering duplicated in source** (p. 214): two consecutive items numbered "4". Transcribed as printed.

---

## Report

**Sections covered** (all of WSM §211 as present in the source):

| WSM section | Contents extracted | Pages |
|---|---|---|
| 211-00 | Specification (cross-ref to docs/11); Description and Operation; Diagnosis and Testing (symptom charts, pressure test, damper check, visual checks, road test); General Procedures: filling and bleeding, flushing, steering gear adjustment, gear centralization, lock stop adjustment | 209–227 |
| 211-02 | Specification (cross-ref to docs/11); steering gear R&I; fluid reservoir R&I; pump R&I; steering gear complete disassembly, inspection and assembly | 228–248 |
| 211-03 | Tie rod end, steering linkage damper, sector shaft arm drag link, steering gear drop arm R&I | 249–254 |
| 211-04 | Steering column, steering column lower shaft, steering wheel R&I (special tool 211-295) | 255–263 |
| 211-05 | Description and operation; ignition switch, multifunction switch RH/LH R&I | 264–268 |

**LHD/RHD differences preserved** (this car is LHD): fluid capacity 2.90 L LHD vs 3.40 L RHD (p. 209); gear centralization from full LH lock on LHD vs full RH lock on RHD (p. 226); drag link correction direction opposite on LH vs RH drive (p. 225, step 15); disassembly step 5 left lock LHD / right lock RHD and assembly step 33 full right lock LHD / full left lock RHD (pp. 239, 246); ignition switch located at the LH end of the column (p. 265).

**Quality issues** — 16 items flagged in [Illegible spots and source discrepancies](#illegible-spots-and-source-discrepancies); the most significant are: p. 229 "Content not found" (§211-02 Description and Operation missing from source); the Steering Column Lock and Ignition Switch Housing procedure missing entirely from §211-05 despite the TOC listing and cross-reference; three procedure-vs-specification torque discrepancies (drop arm nut 175/176 Nm, lower shaft bolts 22/30 Nm, pump bolts 35/23 Nm) transcribed as printed; two lost fraction glyphs in the steering gear overhaul (worm adjuster back-off turn, shim-to-torque-peak note); no SRS/airbag caution present in the steering wheel procedure text.

**Cross-references** — all §211 specification and torque tables live in [11 — Torques and Capacities](11-torques-and-capacities.md) and are referenced, not duplicated, here. Owner-level procedures and checks: [03 — Service Guides, guide J](03-step-by-step-service-guides.md); symptom routing: [04 — Troubleshooting Guide](04-troubleshooting-guide.md); section map: [01 — WSM Index](01-workshop-manual-index.md). This document closes the steering row of the coverage audit in [10 — Coverage Audit](10-coverage-audit.md) (steering was "✅ specs; 🔶 procedures in WSM" — procedures are now extracted at doc-14 depth).
