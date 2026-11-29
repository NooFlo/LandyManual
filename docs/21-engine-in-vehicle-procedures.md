# Engine 2.4L Puma — in-vehicle procedures, unit repair and inspection methods

This document is a doc-14-depth extraction of the engine sections of the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)** for the Defender 110 2.4L Duratorq-TDCi HPCR ("Puma"):

* **§303-00 Engine System — General Information, General Procedures** — the component-measurement and inspection methods (pp. 269–289 of 1212). These are the procedures behind the wear limits; the numeric limits themselves live in the Specification blocks (see [11 — Torques and capacities](11-torques-and-capacities.md)).
* **§303-01 Engine — 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma** — General Procedures (Engine Oil Draining and Filling), the complete **In-Vehicle Repair** section (Camshafts through Valve Cover, pp. 332–386), and the **Engine Removal / Disassembly / Assembly / Installation** sequences (pp. 386–446).

**How to read this document**

* Every value is reproduced **verbatim as printed** — metric and imperial as the manual prints them, torque stages exactly as specified. Nothing is converted or supplied from memory.
* Every numbered step is reproduced faithfully but condensed; the WSM's many illustrations are graphics and cannot be reproduced as text, so callouts like *Remove the 5 bolts* refer to the figures on the cited WSM page.
* **Special tools** are listed per procedure with their Land Rover tool numbers. Several procedures (timing, oil pump alignment, timing cover alignment) cannot be performed correctly without them.
* Torque specification tables are **not duplicated** here — the complete §303-01 torque table, staged sequences and specification data are in [11 — Torques and capacities, section 303-01](11-torques-and-capacities.md). Torque values that appear **in the procedure text itself** are transcribed here, because those are what you follow at the bench.
* The manual's own lb-ft conversions are sometimes internally inconsistent (e.g. 23 Nm prints as both "16 lb.ft" and "17 lb.ft"; 33 Nm as "26 lb.ft"; 20 Nm as "14" and "15 lb.ft"). Values are transcribed as printed at each occurrence; discrepancies are flagged in [Flagged source spots](#flagged-source-spots).
* Spots where the text extraction is garbled or ambiguous are flagged **in place** as "(illegible in source)" or "(printed as such in source)" rather than guessed.
* Page numbers are the manual's printed "N of 1212".

**Safety**

* **Fuel system warnings** (reproduced verbatim in the Intake Manifold and Valve Cover procedures, pp. 363, 383): fuel spillage is unavoidable — precautions against fire and explosion; no cellular phones; no smoking or open flame; flush eyes with cold water and seek medical attention if fuel contacts them; wash hands after fuel handling; never work on the fuel system with the engine running — **the fuel pressure can be as high as 2000 bar (29,008 lb-sq-in)**. Diesel injection equipment is manufactured to very precise tolerances — absolute cleanliness and new blanking plugs/caps on every open orifice are mandatory.
* **Hot oil** (oil pressure check, p. 329): the spilling of hot engine oil is unavoidable — care must be taken to prevent scalding; wear protective gloves.
* **Jacking**: "Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands."
* The cylinder head **must not be placed face down** (pp. 349, 412), and with the engine out, lifting and many steps are explicit two-person operations.

**Related sections**

| WSM section | Subject | In this documentation set |
|---|---|---|
| 303-01 Specification | Torque tables, head gasket selection, oil pressure limits | [11 — Torques and capacities](11-torques-and-capacities.md) |
| 303-03 | Cooling system drain/fill/bleed (cross-referenced by Oil Filter Housing, Timing Cover, engine R&I) | [01 — WSM Index](01-workshop-manual-index.md) |
| 303-04A / 303-04B | Fuel injectors, injection pump, turbocharger (cross-referenced by Valve Cover, Camshafts, Exhaust Manifold) | [01 — WSM Index](01-workshop-manual-index.md) |
| 303-05 | Accessory drive belt and component bracket | [01 — WSM Index](01-workshop-manual-index.md) |
| 303-14 | CKP, CMP, EOP sensors (cross-referenced throughout) | [01 — WSM Index](01-workshop-manual-index.md) |
| 308-01 | Clutch disc and pressure plate (cross-referenced by Flywheel) | [14 — MT82/LT230 overhaul](14-mt82-lt230-overhaul.md) |
| 414-01 | Battery disconnect/connect (first/last step of nearly every procedure) | [05 — General info](05-general-information-and-safety.md) |

---

## Part 1 — §303-00 Engine System General Information — General Procedures (pp. 269–289)

These are the WSM's standard inspection and measurement methods. They are written generically ("verify the value is within specification") — for the 2.4L Puma the numeric limits that exist are in the §303-01 Specification block (pp. 289–291; transcribed in [11 — Torques and capacities](11-torques-and-capacities.md)): cylinder head maximum distortion 0.10 mm measured longitudinally and diagonally, peak-to-valley mating-surface height 0.02 mm, head gasket selection by piston protrusion, oil pressure ≥1.25 bar at idle / ≥2.0 bar at 2,000 rpm. The manual prints no other numeric wear limits for this engine — the procedures below define the method only.

### Bearing Inspection (p. 269)

1. Inspect bearings for the following defects:
   1. Cratering — fatigue failure
   2. Spot polishing — incorrect seating
   3. Imbedded dirt engine oil *(printed as such in source — the customary reading is "imbedded dirt — dirty engine oil")*
   4. Scratching — dirty engine oil
   5. Base exposed — poor lubrication
   6. Both edges worn — journal damaged
   7. One edge worn — journal tapered or bearing not seated

### Camshaft Bearing Journal Clearance (pp. 270–271)

1. **NOTE:** Make sure that the following stages are followed exactly. The tappets or followers must be removed to carry out this measurement.
   * **NOTE:** Make sure that the camshaft is to specification.
   * **NOTE:** The bearing caps and journals should be free from engine oil and dirt.
   * Position a length of plastigage on the bearing cap. Insert the camshaft, **without lubrication**, into the cylinder head. Position a plastigage strip — equal to the width of the bearing cap — on the bearing journal.
2. Install the camshaft bearing caps. Follow the relevant tightening sequence.
3. **NOTE:** Do not strike the bearing caps. Remove the camshaft bearing caps, following the relevant loosening sequence.
4. Using the special tool (plastigage scale), read off the measurement: compare the width of the plastigage with the scale. The value read off is the bearing clearance. If the values are not to specification, install a new camshaft.

### Camshaft Bearing Journal Diameter (p. 271)

1. Determine the diameter of the camshaft journals:
   * Using a micrometer, measure the diameter at 90-degree intervals to determine if the journals are out-of-round.
   * Measure at two different points on the journal to determine if there is any tapering.
   * If the measurements are out of the specified range, install a new camshaft.

### Camshaft End Play (p. 272)

1. **NOTE:** Make sure that the camshaft is to specification. Using the special tool (dial indicator gauge), measure the end play:
   * Slide the camshaft in both directions. Read and note the maximum and minimum values on the dial indicator gauge.
   * End play = maximum value minus minimum value.
   * If the measurement is out of specification, install new components.

### Camshaft Lobe Lift (p. 273)

1. Measure the diameter (1) and diameter (2) with a vernier caliper. The difference in measurements is the lobe lift. *(Points 1 and 2 are the base-circle and lobe-peak diameters in the WSM illustration.)*

### Camshaft Surface Inspection (p. 274)

1. Inspect camshaft lobes for pitting or damage in the active area. Minor pitting is acceptable outside the active area.

### Connecting Rod Cleaning (p. 275)

1. **CAUTION:** Do not use a caustic cleaning solution or damage to connecting rods may occur. Mark and separate the parts and clean with solvent. Clean the oil passages.

### Connecting Rod Large End Bore (p. 276)

1. Measure the bearing bore in two directions. The difference is the connecting rod bore out-of-round. Verify the out-of-round is within specification.
2. Measure the bearing bore diameter in two directions. Verify the bearing bore is within specification.

### Crankshaft End Play (p. 277)

1. Using the Dial Indicator Gauge with Brackets, measure the end play:
   * Measure the end play by lifting the crankshaft using a lever.
   * If the value is out of specification, install new thrust half rings to take up the end float and repeat the measurement.

### Cylinder Bore Out-of-Round (p. 278)

1. **NOTE:** The main bearing caps or lower crankcase must be in place and tightened to the specified torque; however, the bearing shells should not be installed.
   * Measure the cylinder bore with an internal micrometer.
   * Carry out the measurements in different directions and at different heights to determine if there is any out-of-roundness or tapering.
   * If the measurement is out of the specified range, hone out the cylinder block or install a new block.

### Cylinder Head Distortion (p. 279)

1. Measure the cylinder block/cylinder head distortion:
   * Using the special tool (straight edge and feeler gauge), measure the mating face distortion.
   * If the value is not to specification, rework the mating face. *(Limit: 0.10 mm maximum, §303-01 Specification p. 290 — see [11](11-torques-and-capacities.md).)*

### Cylinder Block Distortion (p. 280)

1. Using a Straight Edge and a Feeler Gauge, measure the cylinder block/cylinder head distortion:
   * Measure the mating face distortion.
   * If the value is not to specification, rework the mating face (if allowed).

### Exhaust Manifold Cleaning and Inspection (p. 281)

1. Inspect the cylinder head joining flanges of the exhaust manifold for evidence of exhaust gas leaks.
2. Inspect the exhaust manifold for cracks, damaged gasket surfaces, or other damage that would make it unfit for further use.

### Piston Inspection (p. 282)

1. **CAUTION:** Do not use any aggressive cleaning fluid or a wire brush to clean the piston. Carry out a visual inspection:
   * Clean the piston skirt, pin bush, ring grooves and crown and check for wear or cracks.
   * If there are signs of wear on the piston skirt, check whether the connecting rod is twisted or bent.

### Piston Pin Diameter (p. 283)

1. **NOTE:** The piston and piston pin are a matched pair. Do not mix up the components. Measure the piston pin diameter:
   * Measure the diameter in two directions.
   * If the values are not to specification, install a new piston **and** a new piston pin.

### Piston Pin to Bore Diameter (p. 284)

1. **NOTE:** The piston and piston pin form a matched pair. Do not mix up the components. Measure the diameter of the piston pin bore:
   * Measure the diameter in two directions.
   * If the values are not to specification, install both a new piston and a new piston pin.

### Piston Ring End Gap (p. 285)

1. **CAUTION:** Do not mix up the piston rings. Install the piston rings in the same position and location. Using the Feeler Gauge, measure the piston ring gap.
   * The values given in the specification refer to a gauge ring used during production.

### Piston Ring-to-Groove Clearance (p. 286)

1. **NOTE:** The piston ring must protrude from the piston groove. To determine the piston ring clearance, insert the Feeler Gauge right to the back of the groove, behind the wear ridge. Using the Feeler Gauge, measure the piston ring clearance.

### Valve Spring Free Length (p. 287)

1. Using a vernier gauge, measure the free length of each valve spring. Verify the length is within specification.

### Valve Stem Diameter (p. 288)

1. Using a micrometer, measure the diameter of the valve stems. If the measurements are not to specification, install a new valve.

---

## Part 2 — §303-01 Specification, Description and Diagnosis (pp. 289–330)

### Specification (pp. 289–291)

The complete Specification block — lubricants (SAE 5W-30 to **WSS-M2C913-B**; sealant **WSE-M4G323-A4** for oil pan, camshaft carrier and engine front cover), cylinder head dimensions, head gasket thickness selection by piston protrusion (1.1/1.15/1.2 mm — one/two/three teeth), oil pressure limits and the full torque table with staged sequences — is transcribed in [11 — Torques and capacities, section 303-01](11-torques-and-capacities.md) and is **not duplicated here**.

### Description and Operation (pp. 291–328) — summary

For reference, the sub-sections and their pages: overview and engine structure pp. 291–292 (CGI cylinder block, aluminium ladder frame, aluminium head, pressed-steel one-piece oil sump); technical features and Technical Data p. 293 (2,402 cc, bore 89.9 mm, stroke 94.6 mm, compression 19:1, firing order 1-3-4-2, idle 900 rpm, 90 kW at 3,500 rpm, 360 Nm at 2,000 rpm — transcribed in [11](11-torques-and-capacities.md)); engine identification p. 294 (serial number and code stamped on the exhaust side of the block; identification plate on the timing cover); cylinder block components p. 295; crankshaft and sump components pp. 296–297; camshaft drive components pp. 297–298; cylinder head components p. 298 and pp. 303–324 (cylinder head and valves, camshafts — hollow steel tube with pressed-on sintered lobes, cylinder head gasket, glow plugs, injectors, CHT sensor, high-pressure fuel rail, inlet manifold, exhaust manifold, camshaft carrier, hydraulic lash adjusters — no valve clearance adjustment, CMP sensor); electrical/ancillary component locations pp. 299–303 (CKP sensor p. 299 — Hall effect, scans a trigger wheel on the back of the flywheel, bracket must be aligned correctly if removed; starter motor pp. 299–300; generator pp. 300–301; coolant pump — thermostat opens at 88°C (190°F) — and vacuum pump pp. 301–302; power steering pump p. 302; high-pressure fuel pump p. 303); lubrication system pp. 323–328 (turbocharger oil return, oil pick-up, oil pump, oil filter and cooler assembly with its own thermostat, oil pressure switch located in the filter/cooler mounting plate).

### Diagnosis and Testing (pp. 328–330)

Diagnosis is limited to an **oil pressure test**; other areas are covered by the general procedures above and the relevant system sections.

**Visual inspection chart** (p. 328) — mechanical: engine oil level, coolant level, transmission fluid level, fuel level, coolant leaks, oil leaks, fuel leaks, visibly damaged or worn parts, loose or missing nuts or bolts, fuel contamination/grade/quality, sensor fitment/condition, viscous fan and solenoid, routing of pipework to avoid vibrations, contact anywhere between the driveline and chassis. Electrical: fuses, wiring harness, electrical connectors, injectors, glow plugs, 5-volt sensor supply, sensors, viscous fan solenoid, ECM.

**Oil Pressure Check** (pp. 329–330):

* **NOTE:** Prior to checking the engine oil pressure, a road test of **6 miles (10 kilometres)** must be carried out. Do not attempt to attain engine normal operating temperature by allowing the engine to idle.
* **WARNINGS:** The spilling of hot engine oil is unavoidable during this procedure — care must be taken to prevent scalding; failure to follow this instruction may result in personal injury. Wear protective gloves.
1. Remove the oil pressure sensor (→ §303-14 EOP sensor R&I).
2. Install the oil pressure gauge and the oil pressure gauge connector.
3. Check and top-up the engine oil, if required.
4. Start and run the engine.
5. Note the oil pressure readings with the engine running at idle and at 2,000 rpm (→ Specification: minimum 1.25 bar at idle, 2.0 bar at 2,000 rpm — see [11](11-torques-and-capacities.md)).
6. Turn off the engine.
7. Remove the special tools.
8. Install the oil pressure sensor (→ §303-14).
9. Check and top-up the engine oil, if required.

---

## Part 3 — Engine Oil Draining and Filling (§303-01 General Procedures, pp. 330–332)

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle (→ Lifting, 100-02).
2. Loosen the oil filter cover **3 turns** and allow the engine oil to drain.
3. **NOTE:** Position cloth to collect fluid spillage. Remove the oil filter cover and oil filter element.
4. Remove and discard the oil filter element. Remove and discard the oil filter cover O-ring seal.
5. Drain the engine oil:
   * Position a container to collect the engine oil.
   * **Remove and discard the drain plug** (the drain plug is a single-use part).
   * Allow the engine oil to drain.
6. Install a **new** drain plug. Clean the component mating faces. Tighten the drain plug to **23 Nm (17 lb.ft)**. Remove the container.
7. Install a new oil filter cover O-ring seal. Clean the components. Lubricate the O-ring seal with clean engine oil.
8. Install a new oil filter element to the oil filter cover.
9. Install the oil filter cover and oil filter element. Tighten the oil filter cover to **35 Nm (26 lb.ft)**.
10. Fill the engine with the recommended oil to the correct level *(SAE 5W-30 WSS-M2C913-B; the fill quantity is Owner's Handbook data — see [06 — References](06-references.md))*.
11. Connect the battery ground cable (→ 414-01). *(The procedure ends with this connect step although no disconnect step is printed — as in source.)*
12. Check and top-up the engine oil.

---

## Part 4 — §303-01 In-Vehicle Repair (pp. 332–386)

Procedures in manual order. Battery disconnect/connect (414-01) is the first and last step of nearly every procedure and is not repeated in every list below unless the manual makes it a numbered step.

### Camshafts (pp. 332–343)

**Special tools**

| Tool | Number |
|---|---|
| Timing tool, crankshaft | 303-698 |

**Removal** (pp. 332–337)

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Remove the valve cover (→ Valve Cover, below).
4. Remove the timing cover (→ Timing Cover, below).
5. Remove the generator (→ 414-02).
6. Remove the CKP sensor (→ 303-14).
7. Remove the 2 rocker shafts — remove and discard the 10 bolts.
8. Loosen the 6 camshaft sprocket bolts. (p. 333)
9. Detension and lock the timing chain tensioner: 1) retract the pawl, 2) push the lock in, 3) insert a suitable pin.
10. Remove the timing chain tensioner and the RH timing chain guide — 2 bolts, 1 nut.
11. Remove the upper timing chain guide — 2 bolts.
12. Remove the camshaft sprockets and the timing chain — remove the 6 bolts.
13. *Vehicles with air conditioning:* remove the A/C compressor (→ 412-03).
14. Remove the turbocharger heatshield — 5 bolts. (p. 335)
15. Release the turbocharger heat shield bracket — bolt.
16. Remove the turbocharger heat shield bracket — bolt.
17. Remove the generator mounting bracket — 8 bolts.
18. Disconnect the CMP sensor.
19. Release the engine wiring harness — 3 clips.
20. Release the engine wiring harness support bracket — bolt and nut.
21. Release the oil level indicator tube — bolt.
22. **CAUTION:** Remove the bolts in the sequence shown. Failure to follow this instruction may result in damage to the vehicle. Remove the camshaft carrier — remove the 25 bolts. (p. 337)
23. Remove both camshafts.

**Installation** (pp. 337–343)

1. **CAUTION:** Do not turn the crankshaft when the special tool is fully located into the flywheel. Failure to follow this instruction may result in damage to the vehicle. Rotate the crankshaft to **50 degrees before top dead center (BTDC)**. Install the special tool 303-698 through the CKP sensor hole.
2. **NOTE:** Clean the component mating face. Apply a **2.5 mm (0.1 in) diameter bead** of the specified sealant (WSE-M4G323-A4) to the cylinder head.
3. **NOTE:** Clean the component mating faces. Install both camshafts — lubricate the camshaft journals and lobes with clean engine oil.
4. **CAUTION:** Tighten the bolts in the sequence shown, failure to follow this instruction may result in damage to the vehicle. Install the camshaft carrier:
   * Stage 1: tighten bolts 1 through 22 to **23 Nm (16 lb.ft)** *(printed as such — see [flagged spots](#flagged-source-spots))*.
   * Stage 2: tighten bolts 23 through 25 to **10 Nm (7 lb.ft)**.
5. Secure the oil level indicator tube — bolt to **10 Nm (7 lb.ft)**.
6. Secure the engine wiring harness support bracket — nut **10 Nm (7 lb.ft)**, bolt **10 Nm (7 lb.ft)**.
7. Secure the engine wiring harness clips.
8. Install the generator mounting bracket — bolts to **25 Nm (18 lb.ft)**.
9. Install the turbocharger heat shield bracket — M6 bolt **10 Nm (7 lb.ft)**, M8 bolt **20 Nm (15 lb.ft)**.
10. Install the turbocharger heatshield — **7 Nm (5 lb.ft)**.
11. *Vehicles with air conditioning:* install the A/C compressor.
12. **CAUTION:** Make sure the colored links align to the timing marks. Failure to follow this instruction may result in damage to the vehicle. Install both camshaft sprockets and the timing chain. (p. 340)
13. **CAUTION:** Make sure the timing chain tensioner is fully retracted before installation. Install the timing chain tensioner and the timing chain guides — bolts **15 Nm (11 lb.ft)**, nut **15 Nm (11 lb.ft)**.
14. Using a suitable **6 mm bar**, lock the camshaft sprockets. Loosely install the camshaft sprocket bolts.
15. Loosen the 4 bolts on the fuel injection pump sprocket.
16. **NOTE:** Make sure the timing chain tensioner is completely released. Unlock the timing chain tensioner — remove the pin.
17. Secure the camshaft sprockets and the fuel injection pump sprocket: camshaft sprocket bolts **35 Nm (24 lb.ft)**; fuel injection pump sprocket bolts **33 Nm (26 lb.ft)** *(printed as such — see [flagged spots](#flagged-source-spots))*.
18. Remove the special tool.
19. Remove the 6 mm bars.
20. **CAUTIONS:** Make sure that **new bolts** are installed. Make sure that the **oil supply holes in the rocker shafts point downwards** — failure to follow this instruction may result in damage to the vehicle. **NOTE:** Tighten the bolts in the stages shown. Install the rocker shafts:
    * Stage 1: tighten the bolts to **13 Nm (10 lb.ft)**.
    * Stage 2: tighten the bolts a further **45 degrees**.
21. Rotate the crankshaft clockwise **2 complete revolutions**.
22. **CAUTION:** Make sure the special tool is fully located in the flywheel. Check the timing by inserting the special tool in the CKP sensor hole.
23. Check the camshaft timing by inserting a suitable 6 mm bar through the holes in the camshaft sprockets.
24. Remove the special tool.
25. Remove the 6 mm bars.
26. Install the CKP sensor (→ 303-14).
27. Install the timing cover (→ Timing Cover, below).
28. Install the valve cover (→ Valve Cover, below). (p. 342)
29. Connect the battery ground cable (→ 414-01).

### Crankshaft Pulley (pp. 343–345)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the cooling fan (→ 303-03).
3. Release the tension from the accessory drive belt — rotate the accessory drive belt tensioner clockwise.
4. Remove the crankshaft pulley — remove and discard the 3 bolts.

**Installation**

1. **CAUTION / NOTE:** **New crankshaft pulley bolts must be installed.** Clean the component mating faces. Install the crankshaft pulley:
   * Stage 1: tighten the bolts to **45 Nm (33 lb.ft)**.
   * Stage 2: tighten the bolts a further **90 degrees** *(in-vehicle value; the engine build-up procedure, p. 432, prints 120 degrees — see [flagged spots](#flagged-source-spots))*.
2. Secure the accessory drive belt — rotate the tensioner clockwise.
3. Install the cooling fan (→ 303-03).
4. Connect the battery ground cable (→ 414-01).

### Crankshaft Front Seal (p. 345)

**Special tools**

| Tool | Number |
|---|---|
| Remover/Installer, front oil seal | 303-679 (21-238) |

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the crankshaft pulley (→ above).
3. Using the special tool, remove and discard the crankshaft front oil seal.

**Installation**

1. **NOTES:** Clean the component mating faces. Install a **new** crankshaft front oil seal. A new seal is supplied with an **alignment sleeve that will be pushed out during installation**. Using the special tool, install the crankshaft front oil seal.
2. Install the crankshaft pulley (→ above).
3. Connect the battery ground cable (→ 414-01).

### Crankshaft Rear Seal (pp. 346–348)

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Remove the flywheel (→ Flywheel, below).
4. Remove and discard the crankshaft rear seal — remove and discard the 8 bolts.

**Installation**

1. **CAUTION:** A new crankshaft rear seal is supplied with an alignment sleeve that **must not be removed until the seal is fully installed**. Failure to follow this instruction may result in damage to the vehicle. **NOTE:** Clean the component mating faces.
   * Check the 2 foam pads are located on the ladder frame gasket.
   * If the ladder frame gasket tabs are present, trim them flush to the engine block and ladder frame using a suitable tool.
   * Apply a thin layer of sealant to the areas shown.
2. **CAUTIONS:** Install the new crankshaft rear seal **within five minutes of applying the recommended sealant**. Do not add the sealant anywhere other than the area shown. Using the recommended sealant, completely fill the square areas shown (→ Specification for the sealant — WSE-M4G323-A4, see [11](11-torques-and-capacities.md)).
3. Install the crankshaft rear seal. Tighten the bolts **in the sequence shown** to **10 Nm (7 lb.ft)**.
4. Remove and discard the crankshaft rear seal alignment sleeve.
5. Install the flywheel (→ Flywheel, below).
6. Connect the battery ground cable (→ 414-01).

### Cylinder Head (pp. 348–351)

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Remove the camshafts (→ above).
4. Remove the intake manifold (→ below).
5. **NOTE:** Engine shown removed for clarity. Release the EGR cooler — remove the bolt.
6. Release the exhaust manifold — remove the 6 bolts, remove and discard the 2 nuts, remove and discard the 2 studs, remove and discard the gasket.
7. Release the glow plug wiring harness — remove the 4 nuts.
8. **CAUTION:** The cylinder head must not be placed face down. Failure to follow this instruction may result in damage to the vehicle. With assistance, carefully remove the cylinder head. (p. 349)
9. Remove and discard the bolts numbered 1 through 18. Remove bolt 19. Remove and discard the gasket.
10. **NOTE:** Do not dismantle further if component is removed for access only. Remove the 4 glow plugs.

**Installation**

1. Install the glow plugs. Tighten the glow plugs to **12 Nm (9 lb.ft)** *(procedure value; the §303-01 torque table lists glow plugs at 10 Nm (7 lb-ft) — see [flagged spots](#flagged-source-spots))*.
2. **NOTES:** Clean the component mating face. Measure the **piston protrusion of each cylinder at top dead center (TDC)** — measure the distance between the piston crown and the cylinder block at the points indicated.
3. Determine the cylinder head gasket thickness (→ Specification — piston protrusion 0.310–0.400 mm = 1.1 mm gasket (1 tooth); 0.401–0.450 mm = 1.15 mm (2 teeth); 0.451–0.500 mm = 1.2 mm (3 teeth); see [11](11-torques-and-capacities.md)).
4. **CAUTION:** The thickness of the new cylinder head gasket depends on the piston protrusion (hole/tooth marked). Install a new cylinder head gasket.
5. **CAUTION:** Install **new** cylinder head bolts. **NOTE:** Clean the component mating face. Install the cylinder head. Tighten the bolts **in the sequence shown**:
   * Stage 1: tighten bolts 1 through 10 to **20 Nm**.
   * Stage 2: tighten bolts 11 through 18 to **10 Nm**.
   * Stage 3: tighten bolts 1 through 10 to **40 Nm**.
   * Stage 4: tighten bolts 11 through 18 to **20 Nm**.
   * Stage 5: tighten bolts 1 through 10 a further **180 degrees**.
   * Stage 6: tighten bolts 11 through 18 a further **180 degrees**.
   * Stage 7: tighten the M6 bolt to **10 Nm (7 lb.ft)**.
   *(The manual introduces this as "six stages" and then lists seven — printed as such in source.)*
6. Secure the glow plug wiring harness — tighten the nuts to **3 Nm (2 lb.ft)**.
7. **NOTE:** Clean the component mating faces. Secure the exhaust manifold — install a new gasket; tighten the **new studs** to **20 Nm (15 lb.ft)**; tighten the **new nuts** to **40 Nm (30 lb.ft)**; tighten the bolts to **40 Nm (30 lb.ft)**.
8. Secure the EGR cooler — tighten the bolt to **20 Nm (15 lb.ft)**.
9. Install the intake manifold (→ below).
10. Install the camshafts (→ above).
11. Connect the battery ground cable (→ 414-01).

### Engine Mount LH (pp. 351–354)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the hood (→ 501-02).
3. Remove the cooling fan upper shroud — release the 6 clips.
4. Remove the air cleaner outlet pipe (→ 303-12).
5. Remove the RH engine mount nut.
6. Disconnect the charge air cooler outlet hose — loosen the clip.
7. Remove the LH engine mount nut. (p. 352)
8. Using a suitable hydraulic jack, raise the engine to a **maximum of 45 mm (1.77 inches)**.
9. Remove the LH engine mount — remove the 2 bolts.

**Installation**

1. To install, reverse the removal procedure. Tighten to **80 Nm (59 lb.ft)**.
2. Tighten to **80 Nm (59 lb.ft)**.
3. Tighten to **3 Nm (2 lb.ft)**. *(Steps 1–4 print torque lines only — the fasteners are identified in the page's illustrations, not in text.)*
4. Tighten to **80 Nm (59 lb.ft)**.
5. Connect the battery ground cable (→ 414-01).

*(Per the §303-01 torque table: engine mount nuts 80 Nm (59 lb-ft), engine mount bolts 80 Nm (59 lb-ft), engine mount bracket bolts 63 Nm (46 lb-ft) — see [11](11-torques-and-capacities.md).)*

### Engine Mount RH (pp. 354–358)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the hood (→ 501-02).
3. Remove the cooling fan upper shroud — release the 6 clips.
4. Remove the LH engine mount nut.
5. Remove the turbocharger heat shield — 5 bolts.
6. Remove the air cleaner outlet pipe (→ 303-12).
7. Disconnect the charge air cooler inlet hose — release the clip.
8. Remove the RH engine mount nut.
9. Using a suitable hydraulic jack, raise the engine to a **maximum of 45 mm (1.77 inches)**.
10. Remove the RH engine mount — remove the 2 bolts.

**Installation**

1. To install, reverse the removal procedure. Tighten to **80 Nm (59 lb.ft)**.
2. Tighten to **80 Nm (59 lb.ft)**.
3. Tighten to **3 Nm (2 lb.ft)**.
4. Tighten to **10 Nm (7 lb.ft)**.
5. Tighten to **80 Nm (59 lb.ft)**.
6. Connect the battery ground cable (→ 414-01). *(Steps 1–5 print torque lines only — fasteners identified in the illustrations.)*

### Exhaust Manifold (pp. 358–361)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the turbocharger (→ 303-04B).
3. Remove the turbocharger heat shield bracket — bolt.
4. Remove the 2 exhaust manifold to EGR cooler bolts.
5. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the oil level indicator and oil level tube — remove and discard the O-ring seal.
6. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the exhaust manifold — remove the 6 bolts and 2 nuts; remove and discard the exhaust manifold gasket. (p. 359)
7. Remove and discard the 2 exhaust manifold studs.

**Installation**

1. Install new exhaust manifold studs. Tighten to **20 Nm (14 lb.ft)** *(procedure value; the torque table lists exhaust manifold studs at 20 Nm (15 lb-ft) — see [flagged spots](#flagged-source-spots))*.
2. **NOTES:** Remove and discard the blanking caps. Clean the component mating faces. Install the exhaust manifold — install a new exhaust manifold gasket; tighten to **40 Nm (30 lb.ft)**.
3. **NOTE:** Remove and discard the blanking caps. Install the oil level indicator and oil level tube — install a new O-ring seal; tighten to **23 Nm (17 lb.ft)**. (p. 360)
4. Install the exhaust manifold to EGR cooler bolts — tighten to **23 Nm (17 lb.ft)**.
5. Install the turbocharger heat shield bracket — tighten to **10 Nm (7 lb.ft)**.
6. Install the turbocharger (→ 303-04B).
7. Connect the battery ground cable (→ 414-01).

### Flywheel (pp. 361–362)

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Remove the clutch disc and pressure plate (→ 308-01).
4. Remove the flywheel — remove and discard the 8 bolts.

**Installation**

1. **NOTES:** Clean the component mating faces. **New bolts must be installed.** Tighten the bolts **in the sequence shown**. Install the flywheel:
   * Stage 1: tighten bolts 1 through 8 to **25 Nm (18 lb.ft)**.
   * Stage 2: tighten bolts 1 through 8 to **40 Nm (30 lb.ft)**.
   * Stage 3: tighten bolts 1 through 8 a further **48 degrees**.
2. Install the clutch disc and pressure plate (→ 308-01).
3. Connect the battery ground cable (→ 414-01).

### Intake Manifold (pp. 362–366)

**WARNING block** (p. 363, reproduced verbatim in meaning): the spilling of fuel is unavoidable — take all necessary precautions to prevent fire and explosion; do not carry or operate cellular phones when working on or near fuel components; do not smoke or carry lighted tobacco or open flame of any type; if fuel contacts the eyes, flush with cold water or eyewash solution and seek immediate medical attention; wash hands thoroughly after fuel handling; **do not carry out any repairs to the fuel system with the engine running — the fuel pressure within the system can be as high as 2000 bar (29,008 lb-sq-in)**. **CAUTION:** diesel fuel injection equipment is manufactured to very precise tolerances and fine clearances — absolute cleanliness is essential; always install new blanking plugs to any open orifices or lines.

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Using the pneumatic vacuum gun, vacuum foreign material from the high-pressure fuel supply lines, the fuel rails and the fuel injection pump (→ Fuel Injection Component Cleaning, 303-04A).
3. Release the fuel line.
4. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Disconnect the fuel return line.
5. Disconnect the CMP sensor electrical connector.
6. Release the wiring harness clip.
7. Disconnect the EGR valve electrical connector.
8. Remove the 2 bolts from the intake manifold. (p. 364)
9. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the intake manifold — remove the 9 bolts.
10. Remove and discard the 9 O-ring seals from the intake manifold.

**Installation**

1. **NOTE:** Clean the component mating faces. Install new O-ring seals to the intake manifold.
2. **NOTE:** Remove and discard the blanking caps. Install the intake manifold — tighten the bolts to **15 Nm (11 lb.ft)**.
3. Tighten the bolts to **10 Nm (7 lb.ft)**. *(The 2 bolts of removal step 8; fastener shown in illustration only.)*
4. Connect the EGR valve electrical connector.
5. Connect the CMP sensor electrical connector — secure the wiring harness.
6. **NOTE:** Remove and discard the blanking caps. Connect the fuel return line.
7. Secure the fuel line.
8. Connect the battery ground cable (→ 414-01).

### Oil Cooler (pp. 366–367)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the oil filter housing (→ below).
3. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the oil cooler — remove the 5 bolts; remove and discard the O-ring seals.

**Installation**

1. **NOTES:** Remove and discard the blanking caps. Clean the component mating faces. Install new O-ring seals. To install, reverse the removal procedure — tighten the bolts to **10 Nm (7 lb.ft)**.
2. Connect the battery ground cable (→ 414-01).

### Oil Filter Housing (pp. 367–369)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
3. Drain the cooling system (→ 303-03).
4. Disconnect the EOP sensor electrical connector.
5. Disconnect the coolant hose from the engine oil cooler — release the clip.
6. Disconnect the coolant hose — release the clip.
7. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the oil filter housing assembly — remove the 6 bolts; remove and discard the gasket.

**Installation**

1. **NOTES:** Remove and discard the blanking caps. Clean the component mating faces. Install a new gasket. To install, reverse the removal procedure — tighten the bolts to **23 Nm (17 lb.ft)**.
2. Connect the battery ground cable (→ 414-01).

### Oil Pan (pp. 369–371)

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle (→ Lifting, 100-02).
2. Drain the engine oil (→ Engine Oil Draining and Filling, above).
3. Remove the 16 oil pan bolts.
4. **CAUTION:** Avoid damage to the oil pan mating face. Failure to follow this instruction may cause damage to the vehicle. **NOTE:** Lubricate the suitable tool with clean engine oil. Using a suitable tool, remove and **discard** the oil pan.

**Installation**

1. **CAUTIONS:** Avoid damage to the oil pan mating face of the cylinder block. **A new oil pan must be installed.** **Install the oil pan within five minutes of applying the sealer.** Failure to follow these instructions may cause damage to the vehicle. **NOTE:** Clean the cylinder block mating faces. Apply a **3 mm bead of sealer WSE-M4G323-A4** to the oil pan.
2. **NOTE:** Do not fully tighten the oil pan bolts at this stage. Install the oil pan.
3. Tighten the oil pan bolts **in the sequence shown in two stages**:
   * Stage 1: tighten bolts 1 through 16 to **7 Nm (5 lb.ft)**.
   * Stage 2: tighten bolts 1 through 16 to **14 Nm (10 lb.ft)**.
4. Fill the engine with engine oil (→ Engine Oil Draining and Filling, above).

### Oil Pump (pp. 371–373)

**Special tools**

| Tool | Number |
|---|---|
| Aligner, oil pump | 303-705 |

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Remove the oil pan (→ above).
4. **NOTE:** The profile of the special tool must be in contact with the oil pump sprocket. Install the special tool to the engine block and loosely install the 2 bolts. Push the special tool against the oil pump sprocket. Tighten the 2 bolts.
5. Remove the oil pickup pipe — remove the 2 bolts.
6. Release the oil pump — remove the 4 bolts.
7. **NOTE:** Engine oil will be expelled when the chain is pulled down. Remove the oil pump — pull down on the oil pump chain to release the chain from the sprocket.

**Installation**

1. **NOTE:** Do not fully tighten the oil pump bolts at this stage. Install the oil pump — install the chain onto the oil pump sprocket; loosely install the oil pump bolts.
2. Secure the oil pump — push the oil pump forward so that the sprocket is in contact with the special tool; tighten the bolts to **10 Nm (7 lb.ft)**.
3. Remove the special tool — remove the 2 bolts.
4. Install the oil pickup pipe — tighten the bolts to **10 Nm (7 lb.ft)**.
5. Install the oil pan (→ above).
6. Connect the battery ground cable (→ 414-01).

### Rocker Arm (pp. 373–374)

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Remove the valve cover (→ below).
3. Remove the rocker arm carrier — remove the 10 bolts.
4. **NOTE:** One rocker arm shown, others similar. Remove the rocker arm.

**Installation**

1. **NOTE:** Clean the component mating faces. Install the rocker arm.
2. **NOTE:** Clean the component mating faces. Install the rocker arm carrier:
   * Stage 1: tighten to **10 Nm (7 lb.ft)**.
   * Stage 2: tighten a further **30 degrees**.
3. Install the valve cover (→ below).
4. Connect the battery ground cable (→ 414-01).

### Timing Cover (pp. 374–378)

**Special tools**

| Tool | Number |
|---|---|
| Aligner Tool, timing cover | 303-682 |

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Drain the cooling system (→ 303-03).
4. Remove the accessory drive component bracket (→ 303-05).
5. Reposition the cylinder head coolant outlet elbow — remove the nut, remove the 2 bolts, remove and discard the O-ring seal.
6. Remove the crankshaft front seal (→ above).
7. Reposition the coolant pump — remove the 4 bolts, remove and discard the gasket.
8. Using a suitable tool, remove and **discard** the timing cover — remove the 20 bolts and the 2 nuts. (p. 375)

**Installation**

1. Clean the engine timing cover mating faces.
2. **CAUTIONS:** **A new engine timing cover must be installed.** **Install the engine timing cover within five minutes of applying the sealer.** Failure to follow these instructions may result in damage to the vehicle. **NOTE:** Some variation in the illustrations may occur, but the essential information is always correct. Apply a **3 mm (0.118 in) bead of sealer to the four T-joints**.
3. Apply a **3 mm (0.118 in) bead of sealant** *(printed "selaer" in source)* to the engine timing cover.
4. **WARNING:** Make sure that the engine timing cover does not come into contact with the engine until the correct position is obtained. With the aid of a second technician, position the engine timing cover. (p. 376)
5. **NOTE:** Engine shown removed for clarity. Using the special tool, align the engine timing cover:
   * Install and tighten 2 engine timing cover bolts to **6 Nm**.
   * Install and tighten the remaining 16 engine timing cover bolts and 2 nuts to **6 Nm**.
   * **Slacken the engine timing cover bolts and nuts 360 degrees.**
   * Install the special tool.
6. Tighten the engine timing cover nuts and bolts:
   * Tighten the engine timing cover nuts and bolts to **3 Nm**.
   * Tighten in the printed sequence: the 2 indicated bolts to **11 Nm**, the remaining nuts and bolts to **10 Nm**.
7. **NOTE:** Clean the component mating faces. Secure the coolant pump — install a new gasket; tighten the bolts to **22 Nm (16 lb.ft)**.
8. **NOTE:** Clean the component mating faces. Secure the cylinder head coolant outlet elbow — install a new O-ring seal; tighten the nut to **22 Nm (16 lb.ft)** and the bolts to **22 Nm (16 lb.ft)**.
9. Install the accessory drive component bracket (→ 303-05).
10. Connect the battery ground cable (→ 414-01).
11. Fill and bleed the cooling system (→ 303-03).

### Timing Chain (pp. 378–382)

**Special tools**

| Tool | Number |
|---|---|
| Timing tool, crankshaft | 303-698 |

**Removal**

1. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
2. Disconnect the battery ground cable (→ 414-01).
3. Remove the timing cover (→ above).
4. Remove the CKP sensor (→ 303-14).
5. **CAUTION:** Do not turn the crankshaft when the special tool is fully located into the flywheel. Failure to follow this instruction may result in damage to the vehicle. Rotate the crankshaft to **50 degrees BTDC**. Install the special tool through the CKP sensor hole.
6. Using suitable **6 mm bars**, lock the camshaft sprockets.
7. Loosen the 6 camshaft sprocket bolts.
8. Loosen the 4 fuel injection pump sprocket bolts.
9. Detension and lock the timing chain tensioner: 1) retract the pawl, 2) push the lock in, 3) insert a suitable pin.
10. Remove the timing chain tensioner and the RH timing chain guide — 2 bolts, 1 nut. (p. 380)
11. Remove the upper timing chain guide — 2 bolts.
12. Remove the timing chain.

**Installation**

1. **CAUTION:** Make sure the **colored links align to the timing marks**. Failure to follow this instruction may result in damage to the vehicle. Install the timing chain.
2. **CAUTION:** Make sure the timing chain tensioner is **fully retracted** before installation. Install the timing chain tensioner and the timing chain guides — bolts **15 Nm (11 lb.ft)**, nut **15 Nm (11 lb.ft)**. (p. 381)
3. **NOTE:** Make sure the timing chain tensioner is completely released. Unlock the timing chain tensioner — remove the pin.
4. Secure the camshaft sprockets and the fuel injection pump sprocket: camshaft sprocket bolts **35 Nm (24 lb.ft)**; fuel injection pump sprocket bolts **33 Nm (26 lb.ft)**.
5. Remove the special tool.
6. Remove the 6 mm bars.
7. Rotate the crankshaft clockwise **2 complete revolutions**.
8. **CAUTION:** Make sure the special tool is fully located in the flywheel. Check the timing by inserting the special tool in the CKP sensor hole.
9. Check the camshaft timing by inserting a suitable 6 mm bar through the holes in the camshaft sprockets.
10. Remove the special tool.
11. Remove the 6 mm bars.
12. Install the CKP sensor (→ 303-14).
13. Install the timing cover (→ above).
14. Connect the battery ground cable (→ 414-01).

### Valve Cover (pp. 382–386)

The same **fuel-system WARNING block** as the Intake Manifold procedure (above, p. 363) is reproduced on p. 383, including the **2000 bar (29,008 lb-sq-in)** fuel-pressure warning and the diesel-injection-cleanliness CAUTION.

**Removal**

1. Disconnect the battery ground cable (→ 414-01).
2. Disconnect the positive crankcase ventilation (PCV) hose.
3. Remove the fuel injectors (→ 303-04A).
4. Release the fuel line.
5. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Disconnect the fuel return line.
6. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Disconnect the fuel return line. *(steps 5 and 6 print identically — as in source.)*
7. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the fuel return line.
8. Release the engine wiring harness from the valve cover.
9. Remove the valve cover — fully loosen the 12 bolts; remove and discard the gasket.

**Installation**

1. **CAUTION:** Tighten the bolts **in the sequence shown**. To install, reverse the removal procedure — install a **new gasket**; tighten the bolts to **10 Nm (7 lb.ft)**.
2. Connect the battery ground cable (→ 414-01).

---

## Part 5 — Engine Removal (pp. 386–393)

**Removal — All vehicles** (condensed; battery disconnect first, jack/safety-stand warning at step 2)

1. Disconnect the battery ground cable (→ 414-01).
2. **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands. Raise and support the vehicle.
3. Remove the hood (→ 501-02).
4. Remove the cooling fan shroud (→ 303-03).
5. Remove the air cleaner (→ 303-12).
6. Remove the catalytic converter (→ 309-00).
7. Remove the starter motor (→ 303-06).
8. Release the CKP sensor and reverse light switch wiring harness from the transmission — release the 3 clips.
9. Disconnect the reverse light switch electrical connector.
10. Release the reverse light switch wiring harness from the transmission — release the clip. (p. 388)
11. Fully loosen the power steering pump lower 2 bolts.
12. Disconnect the coolant hose from the engine oil cooler — release the clip.
13. Disconnect the EGR cooler coolant hose — release the clip.
14. *Vehicles with air conditioning:* **CAUTION:** make sure that all openings are sealed, use new blanking caps. Disconnect the A/C high-pressure refrigerant line — remove and discard the 2 O-ring seals.
15. Remove the charge air cooler inlet hose — loosen the 2 clips.
16. Remove the charge air cooler outlet hose — loosen the 2 clips.
17. Disconnect the engine wiring harness electrical connector.
18. Disconnect the glow plug electrical connector.
19. Release the engine wiring harness — disconnect the 3 electrical connectors from the ECM; release from the 2 clips. (p. 390)
20. Release the wiring harness from the heater coolant hose.
21. Disconnect the radiator upper coolant hose — release the clip.
22. Disconnect the 3 coolant hoses from the coolant pump housing — release the 3 clips.
23. Disconnect the brake booster vacuum line from the brake vacuum pump.
24. Release the accessory drive belt from the power steering pump pulley — release the tension from the belt.
25. Release the power steering pump — remove the remaining bolt; tie the pump aside.
26. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Disconnect the 2 fuel lines — release the fuel return line from the clip. (p. 391)
27. Disconnect the heater coolant hose from the heater control valve — release the clip.
28. Disconnect the EGR cooler coolant hose — release the clip; release the coolant hoses from the EGR cooler.
29. Release the RH engine mount — remove the nut, remove the 2 bolts.
30. Release the LH engine mount — remove the nut, remove the 2 bolts. (p. 392)
31. Raise and support the engine; using a suitable hydraulic jack, support the transmission.
32. Remove both of the engine mounts.
33. Remove the 5 LH engine to transmission bolts.
34. Remove the 5 RH engine to transmission bolts.
35. With assistance, carefully remove the engine.

---

## Part 6 — Engine Disassembly (pp. 393–415)

Bench disassembly of the removed engine, in manual order. Bolt counts and discard items are as printed.

1. Install the engine on a suitable engine stand.
2. Drain the engine oil — remove the drain plug, allow to drain.
3. Disconnect the CKP sensor electrical connector.
4. Remove the CKP sensor — bolt. (p. 394)
5. Remove the CKP sensor bracket — 2 bolts.
6. **CAUTION:** Loosen the clutch pressure plate bolts **2 turns at a time in the sequence shown**. Remove the clutch disc and clutch pressure plate — 6 bolts.
7. Remove the flywheel — remove and discard the 8 bolts.
8. Remove and discard the crankshaft rear seal — 8 bolts.
9. Remove the EGR valve and the EGR cooler — disconnect the EGR valve electrical connector, remove the 5 bolts, discard the 2 gaskets.
10. Disconnect the CMP sensor electrical connector. (p. 395)
11. Release the engine wiring harness — clip.
12. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the fuel injection pump supply pipe — bolt.
13. Release the EGR valve outlet tube — bolt.
14. Remove the EGR valve outlet tube and intake manifold assembly — fully loosen the 9 bolts; remove and discard the 8 seals. (p. 396)
15. Release the engine wiring harness — 3 clips.
16. Disconnect the EOP sensor electrical connector.
17. Disconnect the fuel metering valve and the fuel temperature sensor electrical connectors.
18. Disconnect the coolant hose — clip. (p. 397)
19. Release the coolant manifold — 8 bolts; remove and discard the gasket.
20. Release the coolant pump — 4 bolts; remove and discard the gasket.
21. Remove the coolant pump and coolant manifold assembly.
22. Remove the power steering pump bracket — 3 bolts.
23. Remove the LH engine mount bracket — 4 bolts. (p. 398)
24. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the oil filter housing assembly — 6 bolts; discard the gasket.
25. Remove the A/C compressor pulley cover — 2 bolts and nut; remove the accessory drive belt.
26. Remove the engine lifting bracket — 3 bolts.
27. Disconnect the A/C compressor electrical connector.
28. Remove the A/C compressor — 3 bolts.
29. Disconnect the battery positive cable from the generator — nut.
30. Disconnect the generator electrical connector.
31. Remove the generator — 3 bolts. (p. 400)
32. Release the turbocharger heat shield bracket — bolt.
33. Remove the turbocharger heat shield bracket — bolt.
34. Remove the generator mounting bracket — 8 bolts. (p. 401)
35. Release the MAF sensor wiring harness — cut the tie strap.
36. Disconnect the turbocharger actuator electrical connector.
37. Disconnect the breather pipe — release the clip. (p. 402)
38. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Disconnect the turbocharger oil feed pipe — remove the banjo bolt; discard the sealing washers.
39. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the oil level indicator and tube — bolt; release the wiring harness; discard the O-ring seal.
40. Release the turbocharger oil return pipe — 2 bolts; discard the gasket.
41. Remove the exhaust manifold and turbocharger assembly — remove and discard the 2 nuts, remove the 6 bolts, remove and discard the gasket. (p. 403)
42. Remove the RH engine mount bracket — 4 bolts.
43. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove the turbocharger oil return tube — bolt, clamp; discard the O-ring seal.
44. Remove the engine cover — 2 bolts.
45. Disconnect the fuel rail pressure (FRP) sensor electrical connector. (p. 404)
46. Disconnect the 4 injector electrical connectors — release the injector wiring harness, release the 7 clips.
47. Release the engine wiring harness support bracket — nut and bolt.
48. Release the glow plug wiring harness — 4 nuts.
49. Remove the engine wiring harness.
50. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove and discard the high-pressure fuel rail supply line — release the 2 clips. (p. 405)
51. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Remove and discard the **4 high-pressure injector supply lines**.
52. **CAUTION:** Make sure that all openings are sealed. Use new blanking caps. Disconnect the injector spill rail — remove the 4 clips.
53. Remove the 2 injector clamp covers.
54. Remove the 2 injector clamps — 2 bolts.
55. Remove the 4 injectors — remove and discard the sealing washers.
56. Remove the fuel rail — 2 bolts; remove the bracket.
57. Remove the accessory drive belt idler assembly — 5 bolts.
58. Remove the cylinder head coolant outlet elbow — nut, 2 bolts; discard the O-ring seal. (p. 407)
59. Remove the crankshaft pulley — remove and discard the 3 bolts.
60. Using a suitable tool, remove and **discard** the timing cover — 20 bolts, 2 nuts.
61. Remove the valve cover — 12 bolts; discard the gasket. (p. 408)
62. Remove the rocker shafts — remove and discard the 10 bolts.
63. Loosen the 6 camshaft sprocket bolts.
64. Loosen the 4 fuel injection pump sprocket bolts. (p. 409)
65. Detension and lock the timing chain tensioner — retract the pawl, push the lock in, insert a pin.
66. Remove the timing chain tensioner and the RH timing chain guide — 2 bolts, 1 nut.
67. Remove the upper timing chain guide — 2 bolts.
68. Remove the camshaft sprockets and the timing chain — 6 bolts. (p. 410)
69. Remove the fuel injection pump sprocket — 4 bolts.
70. Remove the fuel injection pump — 2 bolts; discard the O-ring seal.
71. **CAUTION:** Remove the bolts in the sequence shown. Failure to follow this instruction may result in damage to the vehicle. Remove the camshaft carrier — 25 bolts. (p. 411)
72. Remove the camshafts.
73. **CAUTION:** The cylinder head must not be placed face down. Remove the cylinder head — remove and discard the bolts numbered 1 through 18, remove bolt 19, remove and discard the gasket. (p. 412)
74. Remove and discard the oil pan — 11 bolts, 5 nuts, 5 studs.
75. Remove the oil pump chain tensioner — 1) install the bolt and tension the tensioner, 2) lock the tensioner by inserting a pin, 3) remove the leaf spring from the retaining stud; remove the bolt.
76. Remove the oil pump pickup tube — 2 bolts; discard the O-ring seal. (p. 413)
77. Remove the oil pump — 4 bolts; release the chain from the crankshaft sprocket.
78. **CAUTION:** Remove the ladder frame bolts in the sequence shown. Remove the ladder frame — 22 bolts; discard the gasket.
79. Remove the connecting rod bearing caps — 8 bolts. (p. 414)
80. Remove the connecting rods and pistons.
81. Remove the crankshaft main bearing caps — 10 bolts.
82. Remove the crankshaft — remove the crankshaft thrust washers and the crankshaft main bearing shells.

---

## Part 7 — Engine Assembly (pp. 415–444)

**Special tools**

| Tool | Number |
|---|---|
| Ladder frame alignment tool | 303-1095 |
| Pointer, top dead center (TDC) | 303-1094 |
| Timing tool, crankshaft | 303-698 |
| Remover/Installer, crankshaft front oil seal | 303-679 |
| Alignment tool, engine front cover | 303-682 |
| Clutch alignment tool | 308-419 |

**Assembly — bottom end** (pp. 415–421)

1. **NOTE:** The grooves in the crankshaft thrust washers must face outwards. Install the crankshaft thrust washers — lubricate with clean engine oil.
2. Install the crankshaft — lubricate the journals and bearing shells with clean engine oil; install the crankshaft main bearing shells.
3. **CAUTIONS:** Assemble caps with **arrows pointing forward**; caps are identified from front to rear **F, 2, 3, 4, R**. **Crankshaft main bearing cap bolts must only be used four times.** Tighten the bolts **in three stages in the sequence shown**. **NOTES:** Lubricate the crankshaft and shells; **stamp the bolt heads with a center punch to indicate usage**. Install the crankshaft main bearing caps:
   * Stage 1: **45 Nm (33 lb.ft)**.
   * Stage 2: **80 Nm (59 lb.ft)**.
   * Stage 3: further **105 degrees**. (p. 416)
4. **CAUTION:** Make sure the connecting rod does not damage the crankshaft big end bearing surface. **NOTES:** The piston ring gaps must be distributed evenly around the circumference of the piston — this also applies to the oil control ring elements; align the piston ring gaps at **120 degrees** to each other. **The arrow on the piston must point to the front of the engine.** Using a suitable tool, install the pistons — lubricate the cylinder bores and pistons with clean engine oil.
5. **CAUTIONS:** **Connecting rod bearing cap bolts must only be used four times.** Make sure the **fracture-split** connecting rod bearing cap is installed correctly. **NOTES:** Stamp the bolt heads to indicate usage; the identification marks on the big-end bearing caps must point to the front of the engine. Install the connecting rod bearing caps — lubricate the shells; tighten the bolts in two stages:
   * Stage 1: **30 Nm (22 lb.ft)**.
   * Stage 2: further **80 degrees**. (p. 417)
6. **CAUTION:** Do not trim or damage protruding foam pads. **NOTE:** Install new ladder frame gaskets. Install the ladder frame — loosely install the bolts.
7. **CAUTION:** The ladder frame and the cylinder block must be aligned so that the **side clearance does not exceed 0.05 mm overlap to 0.05 mm gap**. Using the special tool 303-1095, align the ladder frame to the cylinder block.
8. **CAUTION:** The ladder frame and the cylinder block must be aligned so that the **rear clearance does not exceed 0.01 mm overlap to 0.2 mm gap** *(printed as such in source)*. Using a suitable straight edge, align the ladder frame to the cylinder block.
9. **NOTE:** Tighten the bolts in the sequence shown. Secure the ladder frame — tighten the bolts to **23 Nm (17 lb.ft)**. (p. 419)
10. **NOTES:** Install a **new crankshaft rear seal**; a new seal is supplied with an alignment sleeve that must be removed following installation; tighten the bolts in the sequence shown. Install the crankshaft rear seal — tighten the bolts to **10 Nm (7 lb.ft)**.
11. Remove the special tool — remove the bolt.
12. **NOTE:** Do not fully tighten the oil pump bolts at this stage. Install the oil pump and oil pump chain — install the chain to the crankshaft sprocket.
13. Using a suitable dial indicator gauge, take a reference measurement from the front face of the crankshaft sprocket: 1) position the dial gauge holding fixture on the cylinder block; 2) position the plunger on the crankshaft sprocket and set the dial to zero.
14. **NOTE:** Take measurements at two different points on the oil pump sprocket. Using the dial indicator gauge, align the oil pump sprocket and tighten the oil pump bolts.
15. Check the alignment of the oil pump sprocket with the crankshaft sprocket. Repeat the alignment procedure if necessary.
16. Secure the oil pump — tighten the bolts to **10 Nm (7 lb.ft)**.
17. Install the oil pump chain tensioner: 1) install the spring to the stud, 2) unlock the tensioner by removing the pin, 3) tighten the bolt **22 Nm (16 lb.ft)**. (p. 420)
18. **NOTE:** Install a new O-ring seal. Install the oil pump pickup tube — tighten the bolts to **10 Nm (7 lb.ft)**.
19. **NOTE:** Tighten the bolts in the sequence shown in two stages. Install the **new** oil pan — apply a **3 mm bead of the specified sealant**:
    * Stage 1: tighten bolts 1 through 16 to **7 Nm**.
    * Stage 2: tighten bolts 1 through 16 to **14 Nm**.
20. **NOTES:** Install **new flywheel bolts**; tighten in the sequence shown in three stages. Install the flywheel:
    * Stage 1: **25 Nm (18 lb.ft)**.
    * Stage 2: **40 Nm (30 lb.ft)**.
    * Stage 3: further **48 degrees**. (p. 421)
21. **NOTE:** Tighten the bolts in the sequence shown. Using the clutch alignment tool 308-419, install the clutch disc and pressure plate — tighten the bolts to **29 Nm (21 lb.ft)**.

**CKP sensor bracket and 50° BTDC timing mark** (pp. 421–423) — the CKP sensor bracket fixes the engine timing datum, and its position is set using the crankshaft timing tool:

22. **NOTE:** Do not fully tighten the CKP sensor bracket bolts at this stage. Install the CKP sensor bracket.
23. **NOTE:** After installation do not move the special tool. Install the special tool (303-698).
24. Rotate the crankshaft until piston number one is approximately **10 mm before top dead center (BTDC)**.
25. Position a dial gauge on the cylinder block — plunger on piston number 1; zero the gauge.
26. Mark the position on the flywheel. (p. 422)
27. **NOTE:** Rotate the flywheel **counterclockwise**. Rotate the crankshaft until piston number one achieves zero on the dial gauge. Mark the position on the flywheel.
28. Repeat the previous steps to make sure the marking is correct.
29. **NOTE:** The middle of the markings is TDC. Measure the distance between the two marks.
30. Divide the amount by two and mark the TDC position on the flywheel primary mass.
31. Measure the circumference of the flywheel.
32. **NOTE:** Mark the calculated amount on the flywheel by measuring from TDC counterclockwise. Multiply the circumference by **0.1388**. *(This gives the 50 degrees BTDC mark — 50/360 = 0.1388.)*
33. **NOTE:** Rotate the crankshaft in the normal direction of rotation to the mark of the calculated 50 degrees BTDC. Install the special tool.
34. Secure the CKP sensor bracket — tighten the bolts to **23 Nm (17 lb.ft)**. (p. 423)

**Cylinder head and valve train** (pp. 423–431)

35. **NOTES:** Clean the component mating face; **measure the piston protrusion of each cylinder at TDC**; the largest measurement determines the choice of the cylinder head gasket. Measure the distance between the piston crown and the cylinder block at the points indicated and determine the correct gasket from the specification table (→ head gasket selection, [11](11-torques-and-capacities.md)).
36. **CAUTION:** The thickness of the new cylinder head gasket depends on the piston protrusion (hole/tooth marked). Install a new cylinder head gasket.
37. **CAUTION:** Install **new** cylinder head bolts. **NOTE:** Clean the component mating face. Install the cylinder head. Tighten the bolts **in the sequence shown**:
    * Stage 1: bolts 1 through 10 to **20 Nm**.
    * Stage 2: bolts 11 through 18 to **10 Nm**.
    * Stage 3: bolts 1 through 10 to **40 Nm**.
    * Stage 4: bolts 11 through 18 to **20 Nm**.
    * Stage 5: bolts 1 through 10 a further **180 degrees**.
    * Stage 6: bolts 11 through 18 a further **180 degrees**.
    * Stage 7: the M6 bolt to **10 Nm (7 lb.ft)**. (p. 425)
38. **NOTES:** Clean the component mating face. Apply a **2.5 mm (0.1 in) diameter bead** of the specified sealant to the cylinder head.
39. **NOTE:** Clean the component mating faces. Install the camshafts — lubricate the journals and lobes with clean engine oil.
40. **NOTE:** Tighten the bolts in the sequence shown in two stages. Install the camshaft carrier:
    * Stage 1: bolts 1 through 22 to **23 Nm**.
    * Stage 2: bolts 23 through 25 to **10 Nm**. (p. 426)
41. Using a suitable **6 mm bar**, lock the camshaft sprockets. Loosely install the camshaft sprocket bolts.
42. **CAUTIONS:** **New bolts must be installed.** Tighten in the stages shown. **NOTES:** Lubricate the rocker shafts with clean engine oil; **the oil supply holes in the rocker shafts must point down**. Install the rocker shafts:
    * Stage 1: tighten the bolts to **13 Nm (10 lb.ft)**.
    * Stage 2: further **45 degrees**.
43. Install the fuel injection pump — tighten the bolts to **22 Nm (16 lb.ft)**.
44. **NOTE:** Do not tighten the bolts at this stage. Install the fuel injection pump sprocket — loosely install the bolts. (p. 427)
45. **CAUTION:** Make sure the colored links align to the timing marks. Install the timing chain.
46. **CAUTION:** Make sure the timing chain tensioner is fully retracted before installation. Install the timing chain tensioner and the timing chain guides — bolts **15 Nm (11 lb.ft)**, nut **15 Nm (11 lb.ft)**.
47. Unlock the timing chain tensioner — remove the pin.
48. Tighten the camshaft sprocket bolts to **35 Nm (24 lb.ft)**.
49. Tighten the fuel injection pump sprocket bolts to **33 Nm (26 lb.ft)**. (p. 429)
50. Remove the 6 mm bars.
51. Remove the special tool.
52. Rotate the crankshaft clockwise **2 complete revolutions**.
53. **CAUTION:** Make sure the special tool is fully located in the flywheel. Check the timing by inserting the special tool in the CKP sensor hole.
54. Check the camshaft timing by inserting a suitable 6 mm bar through the holes in the camshaft sprockets.
55. Remove the special tool.
56. Remove the 6 mm bars.

**Front cover, pulley and external build-up** (pp. 430–444)

57. **NOTE:** Clean the component mating faces. Using the special tool 303-682, install the **new** timing cover — apply a **3 mm diameter bead** of the specified sealant; tighten the bolts to **14 Nm (10 lb.ft)** and the nuts to **10 Nm (7 lb.ft)**. *(On the bench the cover is simply torqued; the 6 Nm → slacken 360° → 3 Nm → 10/11 Nm sequence applies to the in-vehicle alignment procedure, p. 377.)*
58. Remove the special tool.
59. **NOTES:** Install a new crankshaft front oil seal; a new seal is supplied with an alignment sleeve that will be pushed out during installation. Using the special tool 303-679, install the crankshaft front seal.
60. **CAUTIONS:** Tighten the bolts in the stages shown. **New bolts must be installed.** Install the crankshaft pulley:
    * Stage 1: **45 Nm (33 lb.ft)**.
    * Stage 2: further **120 degrees**. *(Build-up value; the in-vehicle procedure prints 90 degrees — see [flagged spots](#flagged-source-spots).)*
61. **NOTE:** Install a new valve cover gasket. Install the valve cover — tighten the bolts to **10 Nm (7 lb.ft)**.
62. Install the CKP sensor — tighten the bolt to **7 Nm (5 lb.ft)**.
63. **NOTE:** Clean the component mating faces. Install the cylinder head coolant outlet elbow — new O-ring seal; nut and bolts to **22 Nm (16 lb.ft)**.
64. Install the accessory drive component bracket — M10 bolts to **48 Nm (35 lb.ft)**, M8 bolt to **22 Nm (16 lb.ft)**.
65. **CAUTION:** Only tighten the bolts finger-tight at this stage. Install the fuel rail — install the bracket, loosely install the bolts. (p. 432)
66. Install the injectors — install new sealing washers.
67. **CAUTION:** **The injector clamp bolts must only be used two times.** Tighten the bolts in the stages shown. Secure the injectors — install the injector clamps:
    * Stage 1: tighten the bolts to **6 Nm (4 lb.ft)**.
    * Stage 2: further **180 degrees**.
    * Install the injector clamp covers.
68. **CAUTION:** Remove and discard the blanking caps. Connect the injector spill rail — install the clips.
69. **CAUTIONS:** Maintain pressure on the high-pressure fuel supply line to keep the **olives** in contact with the fuel injectors and the fuel rail cones while installing unions; do not allow the unions to hit the olive ends of the line; only tighten the unions finger-tight at this stage. **NOTE:** Remove and discard the blanking caps. Install the **new** high-pressure fuel supply lines.
70. **CAUTION:** Tighten the high-pressure fuel supply lines in the stages shown. Secure the high-pressure fuel supply lines: (p. 433)
    * Stage 1: tighten the unions at the fuel injectors and the fuel injection pump to **35 Nm (26 lb.ft)**.
    * Stage 2: tighten the high-pressure fuel supply line clips to **10 Nm (7 lb.ft)**.
    * Stage 3: tighten the fuel rail bolts to **23 Nm (17 lb.ft)**.
    * Stage 4: tighten the unions at the fuel rail to **35 Nm (26 lb.ft)**.
71. Install the engine wiring harness.
72. Connect the glow plug wiring harness — tighten the nuts to **2 Nm (1 lb.ft)**.
73. Secure the engine wiring harness support bracket — nut and bolt to **10 Nm (7 lb.ft)**.
74. Connect the injector electrical connectors — secure the injector wiring harness and the clips.
75. Connect the FRP sensor electrical connector. (p. 434)
76. **NOTE:** Make sure the engine wiring harness is routed correctly. Install the engine cover — bolts to **10 Nm (7 lb.ft)**.
77. **CAUTION:** Remove and discard the blanking caps. Install the turbocharger oil return tube — new O-ring seal, install the clamp; tighten the bolt to **22 Nm (16 lb.ft)**.
78. Install the RH engine mount bracket — tighten the bolts to **63 Nm (46 lb.ft)**.
79. **CAUTION:** **New nuts must be installed.** **NOTE:** Clean the component mating faces. Install the exhaust manifold and turbocharger assembly — new gasket; nuts to **40 Nm (30 lb.ft)**, bolts to **40 Nm (30 lb.ft)**. (p. 435)
80. Secure the turbocharger oil return pipe — new gasket; bolts to **10 Nm (7 lb.ft)**.
81. **CAUTION:** Remove and discard the blanking caps. Install the oil level indicator and tube — new O-ring seal; bolt to **10 Nm (7 lb.ft)**; secure the wiring harness.
82. **CAUTION:** Remove and discard the blanking caps. **NOTE:** Clean the component mating faces. Connect the turbocharger oil feed pipe — new sealing washers; banjo bolt to **35 Nm (26 lb.ft)**.
83. Connect the breather pipe — secure with the clip. (p. 436)
84. Connect the turbocharger actuator electrical connector.
85. Secure the MAF sensor wiring harness — with a suitable tie strap.
86. Install the generator mounting bracket — bolts to **25 Nm (18 lb.ft)**. (p. 437)
87. Install the turbocharger heat shield bracket — M6 bolt **10 Nm (7 lb.ft)**, M8 bolt **20 Nm (15 lb.ft)**.
88. Install the generator — bolts to **48 Nm (35 lb.ft)**.
89. Connect the generator electrical connector.
90. Connect the battery positive cable to the generator — nut to **8 Nm (6 lb.ft)**. (p. 438)
91. Install the A/C compressor — bolts to **22 Nm (16 lb.ft)**.
92. Connect the A/C compressor electrical connector.
93. Install the engine lifting bracket — bolts to **10 Nm (7 lb.ft)**.
94. Install the A/C compressor pulley cover — install the accessory drive belt to the A/C compressor pulley; bolts and nut to **10 Nm (7 lb.ft)**. (p. 439)
95. **CAUTION:** Remove and discard the blanking caps. **NOTE:** Clean the component mating faces. Install the oil filter housing assembly — new gasket; bolts to **23 Nm (17 lb.ft)**.
96. Install the LH engine mount bracket — bolts to **63 Nm (46 lb.ft)**.
97. Install the power steering pump bracket — bolts to **23 Nm (17 lb.ft)**.
98. Install the coolant pump and coolant manifold assembly.
99. **NOTE:** Clean the component mating faces. Secure the coolant pump — new gasket; bolts to **23 Nm (17 lb.ft)**. (p. 440)
100. Secure the coolant manifold — new gasket; bolts to **10 Nm (7 lb.ft)**.
101. Connect the coolant hose — secure with the clip.
102. Connect the fuel metering valve and the fuel temperature sensor electrical connectors.
103. Connect the EOP sensor electrical connector. (p. 441)
104. Secure the engine wiring harness — 3 clips.
105. **NOTE:** Clean the component mating faces. Install the EGR valve outlet tube and intake manifold assembly — new seals to the intake manifold; bolts to **15 Nm (11 lb.ft)**.
106. Secure the EGR valve outlet tube — bolt to **23 Nm (17 lb.ft)**.
107. **CAUTION:** Remove and discard the blanking caps. Install the fuel injection pump supply pipe — bolt to **7 Nm (5 lb.ft)**. (p. 442)
108. Secure the engine wiring harness.
109. Connect the CMP sensor electrical connector.
110. **NOTE:** Clean the component mating faces. Install the EGR valve and the EGR cooler — new gaskets; M8 bolts to **23 Nm (17 lb.ft)**, M6 bolts to **10 Nm (7 lb.ft)**; connect the EGR valve electrical connector.
111. Connect the CKP sensor electrical connector. (p. 443)
112. Remove the engine from the engine stand. (p. 444)

---

## Part 8 — Engine Installation (pp. 444–446)

**Installation — All vehicles**

1. With assistance, carefully install the engine. Clean the component mating faces.
2. Secure the engine to the transmission — tighten the bolts to **40 Nm (30 lb.ft)**; remove the hydraulic jack supporting the transmission.
3. Install the LH engine mount.
4. Install the RH engine mount.
5. Secure both of the engine mounts — lower the engine onto its mounts; tighten the bolts to **80 Nm (59 lb.ft)** and the nuts to **80 Nm (59 lb.ft)**.
6. Connect the EGR cooler coolant hose — secure with the clip; secure the coolant hoses to the EGR cooler.
7. Connect the heater coolant hose to the heater control valve — secure with the clip.
8. **NOTE:** Remove and discard the blanking caps. Connect the fuel lines — secure with the clip; secure the fuel return line in the clip.
9. Secure the power steering pump — remove and discard the tie-strap; tighten the bolts to **23 Nm (17 lb.ft)**.
10. Secure the accessory drive belt around the power steering pump pulley.
11. Connect the brake booster vacuum line to the brake vacuum pump.
12. Connect the coolant hoses to the coolant pump housing — secure with the clips.
13. Connect the radiator upper coolant hose — secure with the clip.
14. Secure the engine wiring harness — connect the ECM electrical connectors; secure in the clips.
15. Connect the glow plug electrical connector.
16. Connect the engine wiring harness electrical connector. (p. 445)
17. Install the charge air cooler outlet hose — tighten the clips.
18. Install the charge air cooler inlet hose — tighten the clips.
19. *Vehicles with air conditioning:* **NOTE:** Remove and discard the blanking caps. Connect the A/C compressor high-pressure line — install new O-ring seals.
20. Install the air cleaner (→ 303-12).
21. Connect the coolant hose to the EGR cooler — clip.
22. Connect the coolant hose to the engine oil cooler — clip.
23. Connect the reverse light switch electrical connector.
24. Secure the CKP sensor and reverse light switch wiring harness to the transmission — secure the clips.
25. Install the starter motor (→ 303-06).
26. Install the catalytic converter (→ 309-00).
27. Install the cooling fan shroud (→ 303-03).
28. Connect the battery ground cable (→ 414-01).
29. Install the hood (→ 501-02). (p. 446)

*(The manual's engine installation ends at p. 446; §303-03 Engine Cooling begins at p. 447. Engine oil fill and coolant fill/bleed are via the procedures cross-referenced above.)*

---

## Flagged source spots

Extraction and print defects found while transcribing. None of these makes a procedure unusable; all were transcribed as printed, not guessed.

1. **Camshaft carrier bolts — "23 Nm (16 lb.ft)"** (p. 340, Camshafts installation step 4). 23 Nm is printed elsewhere in the same manual as 17 lb.ft (e.g. engine mount bolts, p. 290); 16 lb.ft is the arithmetic for 22 Nm. Transcribed as printed; the metric value is unambiguous.
2. **Fuel injection pump sprocket bolts — "33 Nm (26 lb.ft)"** (pp. 342, 381, 429). The torque table (p. 290) also prints 33 Nm / 26 lb-ft, so the imperial conversion is consistently 26 lb.ft as printed (arithmetically 33 Nm ≈ 24 lb.ft). Metric value governs.
3. **Crankshaft pulley bolts Stage 2 — 90° (in-vehicle, p. 344) vs 120° (engine build-up, p. 432).** Both Stage 1 = 45 Nm (33 lb.ft). The §303-01 torque table (p. 291) prints "Further 120 degrees". Both values transcribed where they occur; the build-up (120°) matches the Specification block. Also flagged in [11 — Torques and capacities](11-torques-and-capacities.md).
4. **Glow plugs — 12 Nm (9 lb.ft) in the Cylinder Head procedure (p. 350) vs 10 Nm (7 lb-ft) in the §303-01 torque table (p. 291).** Both transcribed as printed. The Specification block is normally authoritative; follow the torque table (10 Nm) unless directed otherwise.
5. **Exhaust manifold studs — 20 Nm (14 lb.ft) in the Exhaust Manifold procedure (p. 360) vs 20 Nm (15 lb-ft) in the torque table (p. 291).** Metric value identical; the imperial conversion differs. Transcribed as printed.
6. **Cylinder head bolts — "six stages" then seven listed** (pp. 350 and 424–425). Stage 7 is the separate M6 bolt at 10 Nm (7 lb.ft); the six-stage sequence proper covers bolts 1–18. Printed as such in source.
7. **Ladder frame rear clearance — "0.01 mm overlap to 0.2 mm gap"** (p. 418, Assembly step 8). The side-clearance figure on the same page is 0.05 mm overlap to 0.05 mm gap; the rear figure's 0.01/0.2 asymmetry prints consistently as such. Transcribed as printed.
8. **Engine Mount LH/RH installation steps** (pp. 353–354, 357–358) — the torque-only steps (80 / 80 / 3 / [10] / 80 Nm) print without descriptive text; the fasteners are identified only in the page illustrations. Counts are consistent with the mount nuts/bolts at 80 Nm and the charge-air-cooler hose clip at 3 Nm.
9. **Page-footer collisions in the text dump** — on many pages the printed footer merges with body text in the extraction (e.g. "34228.ofInstall the valve cover" at p. 342, "3443.of 1212" at p. 344, "3687.of", "3702.of", "375 8.of", "44516.of"). These are extraction artifacts only; no procedure content was lost. The §303-00 divider page prints as "269 of"! 1212 (garbled font glyph) and the Bearing Inspection page carries no usable footer — the procedure is p. 269 by sequence.
10. **"Imbedded dirt engine oil"** (p. 269, Bearing Inspection defect 3) — printed without the expected separator; customary reading "imbedded dirt — dirty engine oil". Transcribed as printed.
11. **"selaer"** (p. 376, Timing Cover installation step 3) — typo for "sealant" in source; transcribed as printed with correction noted.
12. **Valve Cover removal steps 5 and 6** (pp. 383–384) — two consecutive steps print identically ("Disconnect the fuel return line" with the blanking-caps caution); printed as such in source (the illustrations show two different connections).

---

*Source: WSM-8935 (Workshop Manual Defender MY2007–ON, 2010.06), §303-00 pp. 269–289 and §303-01 pp. 289–446 of 1212, as extracted to `wsm8935.txt`. Section map: [01 — WSM Index](01-workshop-manual-index.md). Torque and specification tables: [11 — Torques and capacities](11-torques-and-capacities.md). Gearbox/transfer case: [14 — MT82/LT230 overhaul](14-mt82-lt230-overhaul.md).*
