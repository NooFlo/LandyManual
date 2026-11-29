# Cooling and engine auxiliary procedures — 2.4L Puma

This document gives **doc-14-depth** extraction of the cooling system and engine auxiliary procedures for the Defender 110 2.4L Duratorq-TDCi HPCR (Puma) engine, taken directly from the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)**:

| WSM section | Subject | Pages |
|---|---|---|
| 303-03 | Engine Cooling — draining/filling/bleeding, vacuum filling, expansion tank, cooling fan, fan shroud, coolant pump, radiator, thermostat | 447–474 |
| 303-05 | Accessory Drive — belt, idler pulley, tensioner, component bracket | 539–549 |
| 303-06 | Starting System — starter motor R&I + diagnosis | 550–556 |
| 303-07 | Glow Plug System — glow plug R&I + diagnosis | 557–562 |
| 303-08 | Engine Emission Control — EGR cooler and EGR valve R&I | 563–571 |
| 303-12 | Intake Air Distribution and Filtering — air cleaner, element, outlet pipe, charge air cooler | 572–584 |

**How to read this document**

* All values are reproduced **verbatim** — metric and imperial as printed, torque stages exactly as specified. Nothing is converted, rounded or supplied from memory.
* Every numbered step is reproduced **complete but condensed**; the many illustrations in the WSM are graphics and cannot be reproduced as text, so callouts like *Remove the 5 bolts* refer to the figures on the cited WSM page.
* **Special tools** are listed with their Land Rover tool numbers. Many steps cannot be performed correctly without them.
* **Torque and specification tables are not duplicated here** — they live in [11 — Torques and capacities](11-torques-and-capacities.md) (§303-03 cooling table, §303-05 accessory drive, §303-06 starting system, §303-07 glow plugs, §303-08 EGR, §303-12 intake). This document cross-references them; torque values that appear **inside** the numbered procedures are reproduced in the steps.
* Spots where the text extraction of the WSM is illegible or ambiguous are flagged **in place** as "(illegible in source)" or "(printed as such in source)" rather than guessed, and summarised in [Flagged source spots](#flagged-source-spots) at the end.

---

## §303-03 Engine Cooling (WSM-8935 pp. 447–474)

### Specification (WSM-8935 p. 447)

Key values (full tables in [11 — Torques and capacities](11-torques-and-capacities.md), §303-03):

* Anti-freeze **WAS-M97B44-D**, concentration **50%** (frost protection to −40 °C/−40 °F); specific gravity of coolant at 20 °C (68 °F): **1.068**.
* Capacity: cooling system **10 L** (17.6 pints/10.6 quarts); radiator **2.3 L**; expansion tank to cold level **1.2 L**.
* Pressure cap rating **100 kPa (1 bar) (15.9 lbf/in!)** *(the "!" is a missing "²" glyph in the source text layer — printed as such)*.
* Thermostat: starts to open **82 °C (180 °F)**, fully open **96 °C (205 °F)**.
* Cooling fan: viscous, bi-metallic control, **475 mm** diameter, clockwise viewed from the front of the engine. Coolant pump: centrifugal flow impeller, belt driven from the crankshaft.
* Torque table highlights (full table in [11 — Torques and capacities](11-torques-and-capacities.md)): coolant pump bolts 23 Nm; coolant pump outlet manifold 10 Nm; coolant pump hose clip 3 Nm; viscous coupling bolts 10 Nm; expansion tank bolt 10 Nm; charge air cooler to radiator bolts 20 Nm; charge air cooler inlet/outlet hose clips 3 Nm; charge air cooler bracket bolts 9 Nm; power steering reservoir nuts 4 Nm; heater hose air bleed screw 2 Nm.

### Description and operation (WSM-8935 pp. 448–449)

Bypass-type cooling system: coolant circulates around the engine and heater circuit while the thermostat is closed. Primary function is temperature control; secondary functions are passenger-compartment heating and EGR cooling. Components: radiator, heater matrix, EGR cooler, coolant pump, expansion tank, viscous cooling fan, hoses/pipes.

* The coolant pump is a centrifugal type mounted on the front **LH** side of the engine, driven by the accessory drive "polyvee" belt.
* The thermostat sits in the **bottom hose assembly on the inlet side** of the circuit.
* The radiator is cross-flow, aluminium matrix with plastic end tanks; the end tanks carry brackets for the fan cowl, intercooler and (if fitted) A/C condenser. The bottom locates in rubber bushes on the chassis longitudinals; the top in rubber bushes on brackets on the bonnet locking platform.
* An air-to-air intercooler (charge air cooler) sits in front of the radiator.
* The radiator top hose connects to a coolant outlet elbow bolted to the cylinder head (with heater matrix feed connection); the bottom hose routes around the front of the engine to the thermostat assembly (with a return connection from the fuel cooler; the fuel cooler feed comes from just below the bottom-hose connection on the RH side of the radiator).
* The expansion tank is fitted to the RH suspension turret; it absorbs expansion when hot and refills the system as the engine cools.
* The EGR cooler is in the coolant return line from the engine and top hose.
* The heater matrix outlet hose incorporates the **cooling system bleed screw**.

### Diagnosis and testing (WSM-8935 pp. 450–452)

1. Verify the customer concern.
2. Visually inspect for obvious mechanical or electrical faults — mechanical: coolant leaks, coolant hoses, expansion tank, radiator, heater core, accessory drive belt, viscous fan; electrical: **fuse 29 (passenger compartment)**, harnesses, loose/corroded connectors, cylinder head temperature (CHT) sensor, engine oil temperature (EOT) sensor.
3. Correct any obvious cause before proceeding.
4. Retrieve DTCs with the approved diagnostic system before moving to the symptom chart or DTC index. Clear all DTCs after rectification.

Symptom chart (condensed):

| Symptom | Possible cause | Action |
|---|---|---|
| Coolant loss | hoses, hose connections, radiator, water pump, heater core, gaskets, engine casting cracks, engine block core plugs | Visual inspection; if no obvious leak, pressure-test with workshop tester; rectify. |
| Overheating | low/contaminated coolant, thermostat, viscous fan, CHT sensor, restricted air flow over radiator | Check coolant level/condition; pressure test; check thermostat; check viscous fan rotates freely; check for air-flow obstructions over the radiator. |
| Engine not reaching normal temperature | thermostat, viscous fan, electric fan | Check thermostat operation; make sure the viscous fan is not seized; rectify. |

DTC index (pp. 450–452; full ECM DTC list in §303-14):

* **P01152F / P011516 / P011517** — ECT (CHT) sensor 1 circuit erratic / voltage below threshold / voltage above threshold — causes: CHT sensor circuit short to power/ground, open circuit, sensor fault. Action: check the CHT sensor and circuit (electrical guides); install a new CHT sensor if necessary (§303-14 R&I); clear DTCs and test.
* **P048000** — Fan 1 control circuit on/off — causes: cooling fan control circuit short to ground/power, open circuit, fan fault. Action: check the cooling fan and circuits (electrical guides); install a new cooling fan if necessary (§303-03 Cooling Fan R&I); clear DTCs and test.

### Cooling system draining, filling and bleeding (WSM-8935 pp. 453–455)

> **WARNING:** Since injury such as scalding could be caused by escaping steam or coolant, do not remove the filler cap from the coolant expansion tank (or loosen the cooling system bleed screw) while the system is hot.
>
> **CAUTIONS:** The cooling system must be maintained with the correct concentration and type of anti-freeze to prevent corrosion and frost damage. Engine coolant will damage painted surfaces — if spilt, remove immediately and clean the area with water.

1. Set the heater controls to **Hot**.
2. Remove the coolant expansion tank cap *(only when cold — see warning above)*.
3. Loosen the cooling system bleed screw.
4. **WARNING:** Do not work on or under a vehicle supported only by a jack. Raise and support the vehicle.
5. **WARNING:** Eye protection must be worn. Position a container to collect the coolant. Disconnect the **2 fuel cooler coolant pipes**; allow the coolant to drain.
6. **WARNING:** Eye protection must be worn. Disconnect the **oil thermostat coolant hose**; allow the coolant to drain. Remove the container.
7. Connect the 2 fuel cooler coolant pipes.
8. Connect the oil thermostat coolant hose.
9. Fill the cooling system expansion tank until the coolant level becomes static within the **"COLD FILL RANGE"**.
10. Tighten the cooling system bleed screw.
11. Install the coolant expansion tank cap.
12. **CAUTIONS:** Make sure the coolant level remains above the "COLD FILL RANGE" lower level mark; observe the engine temperature gauge and switch off immediately if the engine starts to over-heat. Start and run the engine: hold **3,000 rpm for one minute**, return to **idle for five minutes**, hold **3,000 rpm for one minute**, then run until the thermostat opens.
13. **WARNING:** Release cooling system pressure by slowly turning the expansion tank cap a quarter of a turn, covered with a thick cloth. Switch the engine off; remove the cap, allow the level to settle and **top-up to 30 mm above the upper level** (the note prints "30mm above the maximum level" before cap installation); allow the engine to cool.
14. Clean any spilt coolant from the vehicle.
15. Check and top-up the coolant if required.

*(Page footer of p. 453 prints as "4537.of of 1212" in the text layer — an extraction artefact, the page is 453 of 1212.)*

### Cooling system draining and vacuum filling (WSM-8935 pp. 456–460)

> **WARNING:** To avoid scalding-hot coolant or steam blowing out of the system, use extreme care when removing the pressure cap from a hot system — wait until cooled, wrap a thick cloth around the cap and turn slowly until pressure begins to release; step back while pressure releases. Same anti-freeze/paint cautions as above.

Draining (as for the fill-and-bleed procedure, pp. 456–457):

1. Set the heater controls to maximum **HOT**.
2. Remove the hood (§501-02 Front End Body Panels, R&I).
3. Remove the coolant expansion tank filler cap *(only when cold)*.
4. Loosen the cooling system bleed screw.
5. **WARNING:** Raise and support the vehicle on safety stands. Position a container to collect coolant.
6. Disconnect the **2 fuel cooler coolant pipes**; allow the coolant to drain.
7. Disconnect the **coolant hose from the engine oil cooler** (release the clip); allow the coolant to drain.
8. Connect the coolant hose to the engine oil cooler (install the clip).
9. Connect the 2 fuel cooler coolant pipes; remove the container.
10. Tighten the cooling system bleed screw.
11. Prepare a sufficient amount of coolant to the required concentration (50%) and transfer to a container.

Vacuum filling (pp. 457–460):

12. Install the **cooling system vacuum refill adaptor** to the expansion tank.
13. Install the **vacuum filler gauge** to the refill adaptor.
14. Install the **venturi tube assembly** to the vacuum filler gauge.
15. With both gauge valves closed, connect a regulated compressed air supply to the venturi tube assembly.
16. Make sure air cannot enter the hose; position the coolant pick-up pipe into a container of clean coolant.
17. Position the evacuated air hose into a container.
18. With the coolant supply valve on the gauge closed, open the air supply valve. **NOTE:** the coolant vacuum fill tool needs an air pressure of **6 to 8 bar (87 to 116 psi)** to operate correctly; small-diameter or long air lines may restrict air flow to the tool.
19. Open the coolant supply valve for **2 seconds** to prime the coolant supply hose.
20. Apply air pressure progressively until the arrow on the vacuum filler gauge reaches the **green segment**.
21. Close the air supply valve and disconnect the air supply.
22. Allow **1 minute** to check the vacuum is held.
23. Open the coolant supply valve and allow coolant to be drawn into the system.
24. When the expansion tank is full and coolant movement has ceased, close the coolant supply valve.
25. Remove the vacuum refill adaptor and gauge from the expansion tank; install the expansion tank filler cap.
26. Install the hood (§501-02).
27. **CAUTION:** coolant level must remain above the "COLD FILL RANGE" lower level mark; observe the temperature gauge and switch off immediately on over-heating. Start and run the engine: **3,000 rpm for one minute, idle for five minutes, 3,000 rpm for one minute**, then run until normal operating temperature is reached.
28. Switch off the engine and allow to cool; **WARNING:** do not remove the filler cap while hot. Check and top-up the coolant level if required.

### Coolant expansion tank — R&I (WSM-8935 pp. 461–462)

**Removal** (p. 461):

1. **WARNINGS:** release the cooling system pressure by slowly turning the expansion tank cap a quarter of a turn, covered with a thick cloth; do not remove the filler cap while the system is hot. **CAUTION:** engine coolant damages painted surfaces. Release the cooling system pressure.
2. Disconnect the coolant hose — clamp the hose to minimise coolant loss, position a container for spillage, release the clip.
3. Disconnect the radiator bleed hose — release the clip.
4. Remove the coolant expansion tank — remove the bolt.

**Installation** (p. 462):

1. Install the expansion tank; tighten the bolt to **10 Nm (7 lb.ft)**.
2. Connect the radiator bleed hose; secure with the clip.
3. Connect the coolant hose; secure with the clip; remove the hose clamp.
4. Check and top up the coolant; remove the container.

### Cooling fan — R&I (WSM-8935 pp. 462–464)

**Special tools:** **303-1142** cooling fan spanner; **303-1334** cooling fan retaining tool.

**Removal** (pp. 462–463):

1. Disconnect the battery ground cable (§414-01 Battery, Mounting and Cables, General Procedures).
2. Remove the cooling fan upper shroud — release the **6 clips**.
3. Using the special tools (303-1142 / 303-1334), remove the cooling fan.
4. **NOTE:** do not disassemble further if the component is removed for access only. Remove the viscous coupling — remove the **4 bolts**.

**Installation** (p. 464):

1. Install the viscous coupling — clean the mating faces; tighten the bolts to **10 Nm (7 lb.ft)**.
2. Using the special tools, install the cooling fan.
3. Install the cooling fan upper shroud — secure the 6 clips.
4. Connect the battery ground cable.

### Cooling fan shroud — R&I (WSM-8935 pp. 465–466)

**Removal** (p. 465):

1. Disconnect the battery ground cable.
2. Drain the cooling system (§303-03 General Procedures).
3. Remove the cooling fan (§303-03 R&I).
4. **CAUTION:** make sure all openings are sealed; use new blanking caps. Release the cooling fan shroud: (1) disconnect the coolant expansion tank hose; (2) release the expansion tank hose from the shroud; (3) release the shroud and remove the **2 screws**.
5. **CAUTION:** seal all openings with new blanking caps. Disconnect the radiator top hose.
6. Release the thermostat from the cooling fan shroud.
7. Remove the cooling fan shroud.

**Installation** (p. 466): reverse the removal procedure; connect the battery ground cable.

### Coolant pump — R&I (WSM-8935 pp. 467–468)

**Removal** (p. 467):

1. Disconnect the battery ground cable.
2. **WARNING:** raise and support the vehicle on safety stands.
3. Drain the cooling system (§303-03 General Procedures).
4. Remove the brake vacuum pump (§206-07 Power Brake Actuation, R&I).
5. **CAUTION:** seal all openings with new blanking caps. Disconnect the coolant hose from the coolant pump — release the clip.
6. **CAUTION:** seal all openings. Release the coolant pump outlet manifold — remove the **3 bolts**, remove and discard the **O-ring seal**.
7. **CAUTION:** seal all openings. Remove the coolant pump — remove the **4 bolts**, remove and discard the **gasket**.

**Installation** (p. 468):

1. Remove/discard blanking caps; clean mating faces; **install a new gasket**. Install the coolant pump — tighten to **23 Nm (17 lb.ft)**.
2. Remove/discard blanking caps; clean mating faces; **install a new O-ring seal**. Secure the coolant pump outlet manifold — tighten to **10 Nm (7 lb.ft)**.
3. Remove/discard blanking caps. Connect the coolant hose to the coolant pump — tighten the clip to **3 Nm (2 lb.ft)**.
4. Install the brake vacuum pump (§206-07).
5. Fill and bleed the cooling system (§303-03 General Procedures).
6. Connect the battery ground cable.

### Radiator — R&I (WSM-8935 pp. 469–471)

**Removal** (pp. 469–470):

1. Disconnect the battery ground cable.
2. Remove the cooling fan shroud (§303-03 R&I).
3. Remove the hood latch panel (§501-27 Front End Sheet Metal Repairs, R&I).
4. Remove the **2 O-rings** (RH shown, LH similar).
5. Remove the **2 charge air cooler brackets** — remove the **4 bolts** (RH shown, LH similar).
6. **CAUTION:** seal all openings with new blanking caps. Disconnect the charge air cooler inlet hose and charge air cooler outlet hose.
7. **CAUTION:** seal all openings. Disconnect the **fuel cooler to radiator hose**.
8. **CAUTION:** seal all openings. Disconnect the **radiator bottom hose**.
9. **CAUTION:** make sure the radiator and charge air cooler are not damaged when removed. Remove the **radiator and charge air cooler assembly**.
10. Remove the radiator.

**Installation** (pp. 470–471): reverse the removal procedure, with the following torques (the procedure steps give values without component text — attribution by the illustration on p. 470, matching the §303-03 torque table):

1. Tighten to **20 Nm (15 lb.ft)** — charge air cooler to radiator bolts.
2. Tighten to **3 Nm (2 lb.ft)** — charge air cooler inlet and outlet hose clips.
3. Tighten to **9 Nm (7 lb.ft)** — charge air cooler bracket bolts.
4. Connect the battery ground cable.

### Thermostat — R&I (WSM-8935 pp. 472–474)

**Removal** (pp. 472–473):

1. Disconnect the battery ground cable.
2. Drain the cooling system (§303-03 General Procedures).
3. Remove the cooling fan upper shroud — release the **6 clips**.
4. Release the power steering fluid reservoir — remove the **2 nuts**.
5. Disconnect the charge air cooler outlet hose.
6. **NOTE:** cooling fan shroud removed for clarity. Disconnect the **thermostat to radiator top hose** — release the clip.
7. **NOTE:** cooling fan shroud removed for clarity. Disconnect the **thermostat to coolant pump inlet hose** — release the clip.
8. **NOTE:** cooling fan shroud removed for clarity. Remove the thermostat.

**Installation** (pp. 473–474): reverse the removal procedure — the printed steps give torques without component text (attribution by the illustrations, pp. 473–474):

1. Tighten to **3 Nm (2 lb.ft)** — hose clips.
2. Tighten to **4 Nm (3 lb.ft)** *(component not named in the source text; illustration-referenced — see [Flagged source spots](#flagged-source-spots))*.
3. Connect the battery ground cable.

---

## §303-05 Accessory Drive (WSM-8935 pp. 539–549)

### Specification (WSM-8935 p. 539)

Torque table (full table in [11 — Torques and capacities](11-torques-and-capacities.md), §303-05): accessory drive component bracket bolts **48 Nm (35 lb-ft)**; engine lifting bracket bolts **10 Nm (7 lb-ft)**; accessory drive belt tensioner bolt **25 Nm (18 lb-ft)**; accessory drive belt idler pulley bolt **48 Nm (35 lb-ft)**.

### Description and operation (WSM-8935 pp. 540–541)

The engine crankshaft pulley drives the accessory components — torsional vibration damper, generator, power steering pump, A/C compressor, vacuum pump and coolant pump — via the accessory drive belt. The belt is a **maintenance-free poly-V type**, automatically pre-loaded by the automatic tensioner and routed over deflection pulleys to maintain sufficient adhesion about the drive wheels, ensuring slip-free drive.

Belt-driven components and pulleys (component location chart, p. 540): A/C compressor, deflection pulley, deflection pulley, vacuum pump, coolant pump, power steering pump, crankshaft pulley, engine cooling fan pulley, automatic tensioner, generator, deflection pulley.

**Belt routing in words:** the WSM gives the routing **only as an illustration** (p. 540); no step-by-step routing text is printed in the source. From the component location chart the belt run connects the **crankshaft pulley** (drive) around the **coolant pump**, **engine cooling fan pulley**, **vacuum pump**, **power steering pump**, **A/C compressor** and **generator**, across the **automatic tensioner** and over the **three deflection pulleys**; exact pulley-by-pulley order must be taken from the routing illustration on WSM p. 540 (see [Flagged source spots](#flagged-source-spots)).

### Diagnosis and testing (WSM-8935 pp. 542–543)

1. Verify the customer concern.
2. Visually inspect: drive belt condition (cracking/damage/contamination), idler assembly, generator, engine cooling fan, tensioner assembly, engine coolant pump, power steering pump, A/C compressor, torsional vibration damper, accessory drive belt.
3. Correct any obvious cause before proceeding.
4. **CAUTION:** if the engine is run without the accessory drive belts connected to eliminate driven components, DTCs may be set which must be cleared before the vehicle is returned to the owner; the engine should **not** be run for more than **2–3 minutes** with the belts disconnected. Retrieve DTCs with the approved diagnostic system; clear all DTCs after rectification.

Symptom chart (condensed):

| Symptom | Possible cause | Action |
|---|---|---|
| Noise | belt condition, belt tension, pulleys misaligned, driven components (incl. tensioners) resisting rotation | Check belt condition (visual inspection), tensioner function, pulley alignment, driven components for excessive resistance to rotation; rectify. |
| Drive belt does not hold tension | belt condition, tensioner fault | Check belt condition and tensioner function; rectify. |

DTC index (p. 543):

* **P062300** — Generator lamp control circuit — causes: belt broken/excessively worn/slipping, generator lamp control circuit fault, generator fault. Action: check the charging voltage; install a new accessory drive belt if necessary (§303-05 R&I). Check the charging system circuits and the generator lamp control circuit (electrical guides); install a new generator if necessary (§414-02 R&I). Clear DTCs and test for normal operation.

### Accessory drive belt — R&I (WSM-8935 pp. 544)

**Removal:**

1. Disconnect the battery ground cable (§414-01 Battery, Mounting and Cables, General Procedures).
2. Remove the accessory drive belt tensioner (§303-05 R&I below).
3. Remove the A/C compressor pulley cover — remove the nut, remove the **2 bolts**.
4. Remove the accessory drive belt.

**Installation:** reverse the removal procedure; clean and inspect the drive pulleys for damage. Connect the battery ground cable.

### Accessory drive belt idler pulley — R&I (WSM-8935 p. 545)

**Removal:**

1. Disconnect the battery ground cable.
2. Remove the cooling fan (§303-03 R&I).
3. Release the tension from the accessory drive belt — rotate the accessory drive belt tensioner **clockwise**.
4. Remove the accessory drive belt idler pulley.

**Installation:** reverse the removal procedure; clean the component mating faces; tighten the bolt to **48 Nm (35 lb.ft)**. Connect the battery ground cable.

### Accessory drive belt tensioner — R&I (WSM-8935 pp. 546)

**Removal:**

1. Disconnect the battery ground cable.
2. Remove the cooling fan (§303-03 R&I).
3. Release the tension from the accessory drive belt — rotate the accessory drive belt tensioner **clockwise**.
4. Remove the accessory drive belt tensioner — remove the bolt.

**Installation:** reverse the removal procedure; clean the component mating faces; tighten the bolt to **25 Nm (18 lb.ft)**. Connect the battery ground cable.

### Accessory drive component bracket — R&I (WSM-8935 pp. 547–549)

**Removal** (pp. 547–548):

1. Disconnect the battery ground cable.
2. Remove the accessory drive belt (§303-05 R&I above).
3. Remove the engine cover — remove the **2 bolts**.
4. Remove the engine lifting bracket — remove the **3 bolts**.
5. **NOTE:** the generator upper bolt can only be removed when the generator has been released from the accessory drive component bracket. Release the generator — remove the **3 bolts**.
6. Remove the accessory drive component bracket — remove the **5 bolts**.

**Installation** (pp. 548–549):

1. Install the accessory drive component bracket — tighten the 5 bolts to **48 Nm (35 lb.ft)**.
2. **NOTE:** the generator upper bolt must be installed before the generator is installed to the bracket. Install the generator — tighten the 3 bolts to **48 Nm (35 lb.ft)**.
3. Install the engine lifting bracket — tighten the 3 bolts to **10 Nm (7 lb.ft)**.
4. Install the engine cover.
5. Install the accessory drive belt (§303-05 R&I above).
6. Connect the battery ground cable.

---

## §303-06 Starting System (WSM-8935 pp. 550–556)

### Specification (WSM-8935 p. 550)

Torque table (full table in [11 — Torques and capacities](11-torques-and-capacities.md), §303-06): starter motor bolts **35 Nm (26 lb-ft)**; starter motor battery positive cable nut **12 Nm (9 lb-ft)**; starter motor solenoid cable nut **8 Nm (6 lb-ft)**; fuel line support bracket nut **8 Nm (6 lb-ft)**.

### Description and operation (WSM-8935 p. 551)

* Starter motor rated **2.0 kW**, conventional design with motor and drive pinion in line, solenoid mounted above; **pre-engaged type** — series wound motor, overrunning clutch, integral solenoid. A labyrinth in the front end nose casting helps water management, sealing and drainage; the solenoid is sealed against water ingress to alleviate cranking failures due to moisture.
* The solenoid is energised by a signal from the ECM when the ignition switch is moved to the crank position; the ECM checks a valid key code has been received before granting the crank request. Power is supplied on a single substantial cable direct from the battery positive terminal, connected to the solenoid via a copper threaded stud and nut.
* Location: **rear LH side of the engine block**, protruding through a recess to drive the flywheel ring gear; secured by **2 bolts**.

### Diagnosis and testing (WSM-8935 pp. 552–553)

1. Verify the customer concern.
2. Visually inspect for mechanical damage (starter motor, engine turns freely) and electrical damage — battery, fuses (**fuse link 5, fuse box under seat**; **Megafuse**), starter relay, wiring harnesses, damaged/loose/corroded connectors, ignition switch, generator, ECM.
3. Correct any obvious cause before proceeding.
4. Retrieve DTCs with the approved diagnostic system before the symptom chart or DTC index; clear all DTCs following rectification.

Symptom chart (condensed):

| Symptom | Possible causes | Action |
|---|---|---|
| Engine does not crank (starter does not turn) | battery; starter relay (output circuit high resistance / short to power); invalid key code received by immobilizer; harness/connectors; starter motor; ignition switch; generator; engine seized | Check battery condition and state of charge; check for immobilizer-fault DTCs; check starter relay, ignition switch and generator circuits (electrical guides); check the engine turns freely. |
| Engine does not crank (starter does turn) | starter motor fitment; starter motor; flywheel/drive plate ring gear | Check starter motor fitment (fasteners tight, motor square to engine); check ring-gear teeth for damage/foreign objects. |
| Engine cranks too slowly | battery; harness/connectors; starter motor; oil grade | Check battery condition/state of charge; check starter motor circuits (electrical guides); check engine oil grade and condition. |
| Engine cranks too fast | low engine compression | Check engine condition and compressions. |
| Excessive starter motor noise | starter motor; flywheel/drive plate ring gear; starter motor fitment/casing | Check starter motor fitment and casing condition; check ring-gear teeth for damage/foreign objects. |

DTC index (p. 553):

* **P061512 / P061514** — Starter relay circuit, short to battery / short to ground or open — action: check the starter relay circuits (electrical guides), rectify, clear DTCs and test.
* **P160231** — Immobilizer/ECM communication error, no signal — causes: alarm (immobilizer)-instrument cluster circuit short to ground/power or open, ECM fault, instrument cluster fault. Action: check for related DTCs, check the alarm (immobilizer) circuits (electrical guides), rectify, clear DTCs and test; refer to the warranty policy if a module is suspect.

### Starter motor — R&I (WSM-8935 pp. 554–556)

**Removal** (pp. 554–555):

1. Disconnect the battery ground cable (§414-01 Battery, Mounting and Cables, General Procedures).
2. **WARNING:** do not work on or under a vehicle supported only by a jack — raise and support the vehicle on safety stands (§100-02 Jacking and Lifting).
3. Remove the fuel line support bracket — remove the nut.
4. Release the starter motor wiring harness clip.
5. Release the **2 battery positive cables** and the **switch lead** from the starter motor solenoid — (1) remove the battery positive cable nut; (2) release the starter motor switch lead nut.
6. Remove the starter motor lower bolt.
7. Remove the starter motor.

**Installation** (pp. 555–556):

1. Install the starter motor — tighten to **35 Nm (26 lb.ft)**.
2. Tighten to **35 Nm (26 lb.ft)** *(the second starter bolt; step text is illustration-referenced in the source)*.
3. Secure the 2 battery positive cables and the switch lead to the starter motor solenoid — (1) tighten to **12 Nm (9 lb.ft)**; (2) tighten to **8 Nm (6 lb.ft)**.
4. Secure the starter motor wiring harness clip.
5. Install the fuel line support bracket — tighten to **8 Nm (6 lb.ft)**.
6. Connect the battery ground cable (§414-01).

---

## §303-07 Glow Plug System (WSM-8935 pp. 557–562)

### Specification (WSM-8935 p. 557)

Torque table (full table in [11 — Torques and capacities](11-torques-and-capacities.md), §303-07): glow plug wiring harness nuts **2 Nm (1 lb-ft)**; glow plugs **13 Nm (10 lb-ft)**.

> **Source discrepancy, flagged:** the §303-07 Specification (p. 557) and the R&I procedure (p. 561) both give the glow plug torque as **13 Nm (10 lb.ft)**, while the §303-01 engine Specification table (p. 290, reproduced in [11 — Torques and capacities](11-torques-and-capacities.md)) lists **10 Nm (7 lb-ft)**, and the cylinder head installation procedure (p. 349) prints **12 Nm (9 lb.ft)**. All three values transcribed as printed; the section's own specification/procedure pair (13 Nm) is normally authoritative for glow plug service in situ — see [Flagged source spots](#flagged-source-spots).

### Description and operation (WSM-8935 p. 558)

* The glow plugs are located in the **side of the cylinder head** and aid engine starting and efficiency; the glow plugs and glow plug indicator lamp are controlled by the ECM.
* Preheat: the ECM uses the CHT sensor signal to determine preheat time — the lower the temperature, the longer the preheat. **Maximum preheat time 8 seconds at −20 °C or lower; no preheat phase above 80 °C.**
* After-glow: after starting, improves idling and reduces hydrocarbon emissions; operates only below **2,500 rpm** (interrupted above that to increase glow plug durability). **Maximum after-glow time 30 seconds at −20 °C or lower; no after-glow above 50 °C.**

### Diagnosis and testing (WSM-8935 pp. 559–560)

1. Verify the customer concern.
2. Visually inspect for mechanical or electrical damage — glow plug lamp; fuses (**Link 1, fuse box under seat**); glow plug relay; engine management relay; wiring harness/connectors; glow plugs; ECM.
3. Correct any obvious cause before proceeding.
4. Retrieve DTCs with the approved diagnostic system; clear all DTCs following rectification.

Symptom chart (condensed):

| Symptom | Possible cause | Action |
|---|---|---|
| Poor starting (extreme weather conditions) | glow plugs inoperative/inefficient; fuel temperature too low (the fuel system recycles fuel until operating temperature is reached) | Check the glow plug harnesses at the glow plugs and at the connections to the main harness (electrical guides); check for glow-plug-fault DTCs; rectify, clear DTCs, check normal operation. |
| High cold-engine emissions / cold-engine noise, vibration or harshness | after-glow phase inoperative | Same harness/DTC checks. After-glow is designed to function at engine temperatures below 50 °C (122 °F), below 2,500 rpm and for a maximum of 30 seconds after engine starting. |

DTC index (p. 560):

* **P037D29** — Glow plug relay sensor circuit, signal invalid — causes: glow plug short to ground, relay circuit to relay, relay circuit from relay, glow plug relay fault. Action: check the relay and circuits (electrical guides); activate the relay and check for an audible "click"; rectify, clear DTCs, test.
* **P038011 / P038015** — Glow plug/heater circuit A, short to ground / short to battery or open — causes: glow plug relay control circuit short to ground / to power / open, relay fault. Action: check the relay and circuits; activate the relay and check for an audible "click"; rectify, clear DTCs, test.

### Glow plug — R&I (WSM-8935 pp. 561–562)

**Removal** (p. 561):

1. Disconnect the battery ground cable (§414-01 Battery, Mounting and Cables, General Procedures).
2. Remove the intake manifold (§303-01 Engine, In-vehicle Repair).
3. Release the glow plug wiring harness — remove the **4 nuts**.
4. Remove the glow plugs.

**Installation** (pp. 561–562): reverse the removal procedure:

1. Tighten to **13 Nm (10 lb.ft)** — glow plugs.
2. Tighten to **2 Nm (1 lb.ft)** — glow plug wiring harness nuts.

---

## §303-08 Engine Emission Control (WSM-8935 pp. 563–571)

### Specification (WSM-8935 p. 563)

Torque table (full table in [11 — Torques and capacities](11-torques-and-capacities.md), §303-08): EGR valve to EGR valve outlet tube bolts **10 Nm (7 lb-ft)**; EGR valve to EGR cooler bolts **23 Nm (17 lb-ft)**; exhaust manifold to EGR cooler bolts **23 Nm (17 lb-ft)**; EGR valve outlet tube to cylinder block bolt **23 Nm (17 lb-ft)**.

### Description and operation (WSM-8935 pp. 564–565)

**EGR system** (p. 564): comprises EGR modulator, EGR cooler, gas transfer pipe and mixer. The EGR cooler receives exhaust gas directly from the exhaust manifold and cools it with a water matrix integrated into the engine cooling system. The EGR valve is attached to the cool side of the cooler; it is motor driven, ECM-controlled, metering recirculation to suit engine operation. At engine switch-off the valve opens and closes several times to clear accumulated deposits. The EGR pipe transports the cooled gas to the mixer, where it blends into the incoming air stream. The ECM monitors EGR function, stores fault codes, and the EGR valve can be activated for testing with the Land Rover recommended diagnostic tool. (Component location chart: MAP sensor shown for location only; EGR valve; EGR cooler; gas transfer and mixer pipes.)

**Crankcase ventilation** (p. 565): the oil separator in the engine cam cover removes oil from crankcase gases (driven by the pressure differential between crankcase and air induction duct); crankcase pressure is released into the air induction system via the crank case vent tube; separated oil drains from the separator to the oil pan via the engine's internal oil galleries.

### Diagnosis and testing (WSM-8935 pp. 566–568)

1. Verify the customer concern.
2. Visually inspect — mechanical: engine breather hoses, oil separator, EGR pipes (check for cracks), EGR valve, EGR cooler(s); electrical: fuse(s), wiring harness, loose/corroded connectors, EGR valve, ECM.
3. Correct any obvious cause before proceeding.
4. Retrieve DTCs with the approved diagnostic system; clear all DTCs following rectification.

Symptom chart (condensed):

| Symptom | Possible cause | Action |
|---|---|---|
| Difficult to start; poor/erratic idle; lack of power when accelerating | EGR valve stuck open | Check the EGR valve and circuits (electrical guides); check the mechanical condition of the EGR valve; rectify. |
| Engine stops/stalls | EGR valve stuck open; breather system disconnected/restricted/blocked | Check EGR valve and circuits; check mechanical condition of the valve; check the engine breather system and oil separator. |
| Excessive fuel consumption; excessive black smoke; excessive emissions | EGR valve stuck open; EGR not operating; breather system restricted/blocked | Refer to §303-08 Description and Operation; check for DTCs indicating an EGR valve, throttle or sensor fault; rectify. |
| Excessive blow-by; engine oil leaks | Breather system restricted/blocked | Check the engine breather hoses and the oil separator; rectify. |

DTC index (pp. 567–568; all actions — check the EGR (control) valve actuator and circuits per the electrical guides, install a new EGR valve if necessary (§303-08 EGR Valve R&I), clear DTCs and test):

* **P006A00** — MAP sensor mass/volume air flow correlation (MAP sensor is part of the MAPT sensor) — causes: restricted air intake path, EGR valve stuck open, turbocharger fault, MAP sensor fault, MAF sensor fault; also check the intake air path for restrictions and related DTCs.
* **P010029** — Mass or volume air flow A circuit, signal invalid — causes: restricted air intake path; leak between MAF sensor and turbocharger; MAF sensor, turbocharger or EGR valve fault. Check the intake air system for leaks/restrictions and related DTCs.
* **P04031A / P04031B / P040311 / P040312** — EGR control circuit, resistance below/above threshold, short to ground/battery — causes: EGR control valve actuator circuit short to ground/power or open; EGR control valve fault.
* **P040472 / P040473** — EGR control circuit range/performance, actuator stuck open/closed — causes: actuator circuit fault, EGR control valve fault.
* **P14022F / P140216 / P140217** — EGR control valve metering orifice restricted (signal erratic) / circuit voltage below/above threshold — causes: EGR valve control circuit open, short to ground or to power; EGR valve fault.
* **P140977** — EGR control valve vacuum regulator solenoid circuit, commanded position not reachable — causes: EGR valve control circuit open/short to ground/short to power; EGR valve fault.

### EGR cooler — R&I (WSM-8935 pp. 569–570)

**Removal** (p. 569):

1. Disconnect the battery ground cable (§414-01 Battery, Mounting and Cables, General Procedures).
2. **WARNING:** do not work on or under a vehicle supported only by a jack — raise and support the vehicle on safety stands.
3. **NOTE:** position a container to collect the fluid spillage. Disconnect the EGR cooler **LH coolant hose** — clamp the hose to minimise coolant loss, release the clip.
4. Release the EGR cooler from the EGR valve and from the EGR cooler bracket — remove the **4 bolts**, remove and discard the **gasket**.
5. Disconnect the EGR cooler **RH coolant hose** — clamp the hose, release the clip, release the coolant hoses from the EGR cooler.
6. Reposition the coolant expansion tank — remove the bolt.
7. **NOTE:** engine shown removed for clarity. Remove the EGR cooler — remove the **2 bolts**, remove and discard the **gasket**.

**Installation** (p. 570):

1. **NOTE:** clean the component mating faces. Install the EGR cooler — **install a new gasket**, tighten the bolts to **23 Nm (17 lb.ft)**.
2. Secure the coolant expansion tank — tighten the bolt to **10 Nm (7 lb.ft)**.
3. Connect the EGR cooler RH coolant hose — secure with the clip, secure the coolant hoses to the cooler, remove the hose clamp.
4. Secure the EGR cooler to the EGR valve and the EGR cooler bracket — **install a new gasket**, tighten the bolts to **23 Nm (17 lb.ft)**.
5. Connect the EGR cooler LH coolant hose — secure with the clip, remove the hose clamp, remove the container.
6. Connect the battery ground cable.
7. Check and top up the coolant.

### EGR valve — R&I (WSM-8935 p. 571)

**Removal:**

1. Disconnect the battery ground cable (§414-01).
2. Disconnect the EGR valve electrical connector.
3. **NOTE:** engine shown removed for clarity. Remove the EGR valve — remove the **4 bolts**, remove and discard the **2 gaskets**.

**Installation:**

1. Install the EGR valve — clean the mating faces, **install new gaskets**, tighten the **M6 bolts to 10 Nm (7 lb.ft)** and the **M8 bolts to 23 Nm (17 lb.ft)** *(the removal step counts 4 bolts in total while the installation splits them M6/M8 by illustration — printed as such in source; see [Flagged source spots](#flagged-source-spots))*.
2. Connect the EGR valve electrical connector.
3. Connect the battery ground cable.

---

## §303-12 Intake Air Distribution and Filtering (WSM-8935 pp. 572–584)

### Specification (WSM-8935 p. 572)

Torque table (full table in [11 — Torques and capacities](11-torques-and-capacities.md), §303-12): air cleaner bolts **13 Nm (10 lb-ft)**; A/C compressor low-pressure and high-pressure refrigerant lines bolt **30 Nm (22 lb-ft)**; charge air cooler to radiator bolts **20 Nm (15 lb-ft)**; charge air cooler inlet and outlet hose clips **3 Nm (2 lb-ft)**; charge air cooler bracket bolts **9 Nm (7 lb-ft)**; air cleaner outlet pipe clips **3 Nm (2 lb-ft)**.

### Description and operation (WSM-8935 pp. 573–574)

* Air is drawn in from the vehicle exterior via the RH wing-mounted intake duct, along the inside of the wing to the air cleaner box intake; after the air cleaner it is drawn along a duct to the turbocharger, and from the turbocharger forced through the charge air cooler up to the intake manifold.
* **Air cleaner box** (p. 574): located on the inside of the RH fender, attached by **four rubber mounts** (2 on the side to the inside of the inner fender, 2 on the base); contains a **replaceable paper filter element**.
* **Charge air cooler** (p. 574): located in front of the radiator, secured to the radiator by **2 bolts at the top and 2 location points at the bottom**; cooling the charge air makes it denser, improving combustion.
* Component location chart (pp. 573–574): air intake; dirty air duct; turbocharger; charge air cooler; air intake manifold; mass airflow sensor housing and EGR connection; EGR connection tube; charge air cooler to intake manifold tube; air cleaner box; air cleaner box to turbo tube; turbocharger to charge air cooler tube.

### Diagnosis and testing (WSM-8935 pp. 575–577)

1. Verify the customer concern.
2. Visually inspect — mechanical: hoses and ducts (condition and fitment), air cleaner element condition and fitment, restricted air intake, vacuum hoses, pipework to/from turbocharger, turbocharger condition and fitment, charge air cooler; electrical: fuse(s), wiring harnesses, loose/corroded connectors, MAF sensor, MAPT sensors, IAT sensor (**IAT sensor 1 is part of the MAF sensor**).
3. Correct any obvious cause before proceeding.
4. Retrieve DTCs with the approved diagnostic system; clear all DTCs following rectification.

Symptom chart (condensed):

| Symptom | Possible causes | Action |
|---|---|---|
| Vehicle does not start / hard starting | restricted/blocked air intake; restricted/blocked air cleaner element | Check the intake air system for blockages or restriction; rectify. |
| Poor performance | intake air system fault; turbocharger fault(s); EGR valve fault; low fuel pressure; restricted exhaust system | Check intake for blockages/restriction; check for DTCs indicating turbocharger, EGR valve or fuel pressure fault; check the exhaust system for damage or restriction; rectify. |
| Excessive intake noise | intake air leak after the turbocharger; intake pipe disconnected/damaged after the air cleaner; air cleaner assembly incorrectly assembled/damaged | Check for loose/disconnected hoses or ducts and for damage/splits; rectify. |

DTC index (pp. 576–577):

* **P00952F / P009511 / P009515** — IAT sensor 2 circuit, signal erratic / short to ground / short to battery or open (IAT sensor 2 is part of the MAPT sensor) — check the sensor and circuits (electrical guides); install a new MAPT sensor if necessary (§303-14 R&I); clear DTCs and test.
* **P010029** — Mass or volume air flow A circuit, signal invalid — causes: restricted air intake path, leak between MAF sensor and turbocharger, MAF/turbo/EGR valve fault. Check the intake air system for leaks/restrictions and related DTCs; rectify; clear DTCs and test.
* **P010036 / P010037 / P010064** — MAF sensor A circuit, signal frequency too low / too high / plausibility failure — causes: MAF sensor circuit short to ground or to power, open circuit, sensor fault. Check the MAF sensor and circuit (electrical guides); install a new MAF sensor if necessary (§303-14 R&I); clear DTCs and test.
* **P01102F / P011011 / P011015** — IAT sensor 1 circuit, signal erratic / short to ground / short to battery or open (IAT sensor 1 is part of the MAF sensor) — check the sensor and circuit; install a new MAF sensor if necessary (§303-14 R&I); clear DTCs and test.
* **P110200 / P110300** — MAF sensor in range but lower/higher than expected — causes: intake air path fault, MAF sensor circuit faults. Check the intake air system for leaks/restrictions and the MAF sensor and circuits; rectify; clear DTCs and test.

### Air cleaner — R&I (WSM-8935 pp. 578–580)

**Removal** (pp. 578–579):

*All vehicles:*
1. Disconnect the battery ground cable (§414-01 Battery, Mounting and Cables, General Procedures).

*Vehicles with air conditioning:*
2. Recover the A/C refrigerant (§412-00 Climate Control System, General Procedures).
3. **CAUTION:** make sure all openings are sealed; use new blanking caps. Disconnect the A/C compressor low-pressure and high-pressure refrigerant lines — remove the bolt, remove and discard the **O-ring seal**.

*All vehicles:*
4. Remove the cooling fan upper shroud — release the **6 clips**.
5. Remove the air cleaner element (§303-12 Air Cleaner Element R&I — see note below).
6. Release the air cleaner — remove the **3 bolts**.
7. Remove the air cleaner — (1) disconnect the air cleaner intake pipe; (2) remove the air cleaner.

**Installation** (pp. 579–580):

*All vehicles:*
1. Reverse the removal procedure — tighten to **13 Nm (10 lb.ft)** (air cleaner bolts).

*Vehicles with air conditioning:*
2. **NOTE:** coat the compressor O-ring seals in clean refrigerant oil prior to installation; remove and discard the blanking caps; **install new O-ring seals** — tighten to **30 Nm (22 lb.ft)** (refrigerant lines bolt).

*All vehicles:*
3. Connect the battery ground cable.

> **Air Cleaner Element procedure — missing from source:** the section index lists an "Air Cleaner Element — Removal and Installation" procedure and the Air Cleaner R&I (step 5) and the maintenance schedule (§100-03) both cross-refer to it, but the procedure itself **does not appear anywhere in the text dump** of WSM-8935 — the printed pages run directly from the Air Cleaner procedure (ends p. 580) to the Air Cleaner Outlet Pipe (p. 581). The element R&I steps are therefore unavailable in the source text; the maintenance schedule entry (p. 68 area) gives only "Replace air cleaner element". See [Flagged source spots](#flagged-source-spots).

### Air cleaner outlet pipe — R&I (WSM-8935 p. 581)

**Removal:**

1. Release the positive crankcase ventilation (PCV) hose from the valve cover — release the clip.
2. Release the MAF sensor wiring harness.
3. Remove the air cleaner outlet pipe — release the **2 clips**.

**Installation:** reverse the removal procedure. (Air cleaner outlet pipe clips torque: 3 Nm (2 lb.ft) per the §303-12 torque table, [11 — Torques and capacities](11-torques-and-capacities.md).)

### Charge air cooler — R&I (WSM-8935 pp. 582–584)

**Removal** (pp. 582–583):

1. Disconnect the battery ground cable.
2. Remove the radiator grille (§501-08 Exterior Trim and Ornamentation, R&I).
3. Remove the cooling fan upper shroud — release the **6 clips**.
4. Remove the hood latch panel (§501-27 Front End Sheet Metal Repairs, R&I).
5. Remove the **2 O-rings** (RH shown, LH similar).
6. Remove the **2 charge air cooler brackets** — remove the **4 bolts** (RH shown, LH similar).
7. **CAUTION:** make sure all openings are sealed; use new blanking caps. Disconnect the charge air cooler inlet hose and charge air cooler outlet hose.
8. Remove the charge air cooler — remove the **2 bolts**.

**Installation** (pp. 583–584): reverse the removal procedure, with the following torques (steps give values without component text — attribution by illustration, matching the §303-12 torque table):

1. Tighten to **20 Nm (15 lb.ft)** — charge air cooler to radiator bolts.
2. Tighten to **3 Nm (2 lb.ft)** — charge air cooler inlet and outlet hose clips.
3. Tighten to **9 Nm (7 lb.ft)** — charge air cooler bracket bolts.
4. Connect the battery ground cable.

---

## Cross-references

| Topic | This document | Elsewhere in the library |
|---|---|---|
| Coolant spec/capacities, §303-03/05/06/07/08/12 torque tables | procedure steps above | [11 — Torques and capacities](11-torques-and-capacities.md) §303-03 … §303-14 |
| Battery disconnect/connect (every R&I procedure) | steps above | [05 — General information and safety](05-general-information-and-safety.md), [09 — Battery care](09-battery-care.md) |
| Cooling system diagnostic DTCs, sensor R&I (CHT, MAPT, MAF) | DTC indexes above | [04 — Troubleshooting guide](04-troubleshooting-guide.md), [07 — Electrical wiring](07-electrical-wiring.md) |
| Air cleaner element service interval | §303-12 note above | [02 — Maintenance schedule](02-maintenance-schedule.md), [03 — Step-by-step service guides](03-step-by-step-service-guides.md) |
| Intake manifold removal (glow plugs), EGR/intake components in engine overhaul | §303-07, §303-08 above | [01 — WSM index](01-workshop-manual-index.md) §303-01 |
| MT82/LT230 overhaul (uses several of these procedures for access) | — | [14 — MT82/LT230 overhaul](14-mt82-lt230-overhaul.md) |

---

## <a id="flagged-source-spots"></a>Flagged source spots

All places where the text extraction of the WSM (`wsm8935.txt`, pdftotext of `land-rover-defender-2007-workshop-manual-wsm-8935.pdf`) is illegible, ambiguous or incomplete. Values are transcribed as printed, never guessed.

1. **Pressure cap rating, p. 447** — prints "100 kPa (1 bar) (15.9 lbf/in!)" — the "!" is a missing "²" glyph in the text layer; the unit is lbf/in².
2. **Page footer glitch, p. 453** — the footer extracts as "4537.of of 1212" (an artefact of "453 of 1212"); the page number is 453.
3. **Thermostat installation, pp. 473–474** — steps 1–2 give "Tighten to 3 Nm (2 lb.ft)" and "Tighten to 4 Nm (3 lb.ft)" with **no component text**; the attribution (hose clips / thermostat fastening) is by the illustrations only, and the 4 Nm value does not appear in the §303-03 torque table.
4. **Radiator installation, pp. 470–471** — steps 1–3 give 20 Nm / 3 Nm / 9 Nm with no component text; attribution (charge air cooler to radiator bolts / hose clips / bracket bolts) is by illustration and matches the §303-03 torque table. Same pattern in **charge air cooler installation, pp. 583–584** (§303-12).
5. **Starter motor installation, pp. 555–556** — step 2 repeats "Tighten to 35 Nm (26 lb.ft)" with no component text (the second starter mounting bolt, by illustration).
6. **Glow plug torque discrepancy** — §303-07 Specification (p. 557) and R&I procedure (p. 561): **13 Nm (10 lb-ft)**; §303-01 engine Specification (p. 290): **10 Nm (7 lb-ft)**; cylinder head installation procedure (p. 349): **12 Nm (9 lb.ft)**. All three transcribed as printed; the section's own pair (13 Nm) is normally authoritative for in-situ service. Also noted in [11 — Torques and capacities](11-torques-and-capacities.md).
7. **EGR valve, p. 571** — removal counts **4 bolts** (with 2 gaskets), installation splits the fasteners into **M6 bolts to 10 Nm and M8 bolts to 23 Nm**; the M6/M8 split is illustration-referenced, printed as such in source.
8. **Belt routing, §303-05 p. 540** — routing exists only as an illustration; the source prints no routing sequence in text. The word description in this document is inferred from the component location chart and flagged as such.
9. **Air Cleaner Element R&I — missing from source, §303-12** — the procedure is listed in the manual's section index and cross-referenced from both the Air Cleaner R&I (p. 578) and the maintenance schedule (§100-03), but **no procedure text appears anywhere in the dump**: the printed pages run from the Air Cleaner procedure (ends p. 580) directly to the Air Cleaner Outlet Pipe (p. 581). The element R&I steps are therefore unavailable in the source text.
10. **Double-numbered steps in the WSM's own "Inspection and Verification"** — the source prints each verification step as "1. 1. Verify the customer concern." etc.; the duplicated numbering is a source artefact and is normalised here.

---

*Source: Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06), §303-03 pp. 447–474, §303-05 pp. 539–549, §303-06 pp. 550–556, §303-07 pp. 557–562, §303-08 pp. 563–571, §303-12 pp. 572–584. Page numbers are the manual's printed "N of 1212".*






