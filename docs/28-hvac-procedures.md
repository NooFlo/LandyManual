# HVAC procedures — WSM §412 Climate Control System

This document provides the full workshop-procedure depth for the heating, ventilation and air conditioning system of the Defender 110 Station Wagon 2.4L Duratorq-TDCi HPCR "Puma" (MT82 + LT230). Everything below is extracted directly from the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)**, §412 Climate Control System, printed pages **817–877 of 1212**. Page citations are given at every heading so each value and step can be traced to the source.

**How to read this document**

* All values are reproduced **verbatim** — metric and imperial as printed, torque values exactly as specified. Nothing is converted, rounded or supplied from memory.
* Every numbered step of every removal/installation procedure is reproduced **complete**; the many illustrations in the WSM are graphics and cannot be reproduced as text, so callouts like *Remove the 3 bolts* refer to the figures on the cited WSM page.
* **No Land Rover special tool numbers appear anywhere in §412** — the R&I procedures list none. The only equipment the section calls for is the A/C servicing equipment on p. 828 (see [412-00 Diagnosis](#412-00--climate-control-system--general-information)). Several other sections' procedures reached from here do use special tools; those are cross-referenced, not reproduced.
* Specification and torque tables are **not duplicated** here — they live in [11 — Torques and Capacities](11-torques-and-capacities.md), §412 (all tables, pp. 817, 824, 828–830, 841, 859). Torque callouts that appear *inside* procedure steps are kept in the steps.
* Spots where the source is illegible, misprinted or self-contradictory are transcribed as printed and flagged **in place** as "(sic)", "(illegible in source)" or "(printed as such in source)"; all are collected in [Flagged source spots](#flagged-source-spots).
* The climate control electrical circuits (blower, compressor clutch, trinary and thermostatic switches, condenser fan) are in [07a — Wiring Circuit Extracts](07a-wiring-circuit-extracts.md), sections 412-01 Climate Control (2 sheets) and 412-02 Auxiliary Climate Control (non-A/C).

**A note on which specification applies to this vehicle.** §412-00 carries a generic/legacy "General data" table (p. 817) listing engines this vehicle does not have (V8, 300 TDi, Td5) with NipponDenso ND-OIL8 oil and 180 ml system fill, and a legacy torque table. The **2.4 Puma-specific** refrigerant/oil data and torque table live in §412-03 (p. 859): **R134a, 600 g ± 25 g, SP-15 compressor oil, Sanden SD7H15**. For this vehicle use the §412-03 values; the §412-00 tables are transcribed below only for completeness and flagged. See [Flagged source spots](#flagged-source-spots).

**Section map (WSM-8935 §412, printed pages)**

| Sub-section | Content | Pages |
|---|---|---|
| 412-00 | General data; Description and Operation; Diagnosis and Testing; General Procedures: A/C System Recovery, Evacuation and Charging; Refrigerant System Tests; Electronic Leak Detection | 817–834 |
| 412-01 | Air Distribution and Filtering; R&I: Air Inlet Duct; Instrument Panel Registers | 835–840 |
| 412-02 | Specification; R&I: Blower; Blower Motor; Heater Control Valve; Heater Core; Heater Core and Evaporator Core Housing; Heater Core Housing | 841–858 |
| 412-03 | Specification; R&I: A/C Compressor; A/C Switch; Condenser Core; Condenser Fan; De-Icing Switch; Evaporator Core; Thermostatic Expansion Valve; Receiver Drier | 859–874 |
| 412-04 | R&I: Climate Control Assembly; Blower Motor Resistor | 875–877 |

*(Printed page N of 1212 = PDF page N+1.)*

---

## 412-00 — Climate Control System — General Information

### General data / Specification (p. 817 of 1212)

⚠ **Legacy table — not for this vehicle.** As printed, this table lists only the engines the manual inherited (V8 & Td5, 300 TDi) — there is no 2.4 Puma row. Full transcription in [11 — Torques and Capacities](11-torques-and-capacities.md), §412-00. In brief, as printed: system type *CFC free expansion valve system*; compressors *NipponDenso 10PA17* (V8 & Td5) / *Sanden TRS105N* (300TDi); refrigerant R134A, quantities 900 g ± 30 g (V8) / 1100 g ± 50 g (300 TDi) / 750 g ± 50 g (Td5); refrigerant oil NipponDenso ND-OIL8, 180 ml (6.3 fl oz). Its "Torque wrench settings" table (compressor to mounting bracket 25 Nm; compressor pipe flange bolts 10 Nm; receiver drier union bolts 6 Nm; pressure cut-off switch 11 Nm; pressure pipe union nuts M16 14 Nm; discharge pipe union nuts M22 22 Nm; suction pipe union nuts M24 33 Nm) **does not apply to the Puma installation** — the §412-03 table (p. 859) supersedes it. The Puma values: [11 — Torques and Capacities](11-torques-and-capacities.md), §412-03.

### System description — summary (pp. 818–826 of 1212)

The climate control system is manual heating plus (where fitted) A/C; the heated seats, heated windshield and heated rear window are **not** part of it (p. 819).

* **Heating** — LH rotary control on the centre console, via Bowden cable, to a **water valve** at the rear of the engine compartment; the valve varies hot coolant flow into the heater matrix (no heat request = full bypass back to the engine) (p. 819).
* **Blower** — 4-position sliding switch giving **3 blower speeds** through a **resistor pack** mounted inboard of the blower motor casing (engine compartment, passenger side); blower and resistor are both in the engine bay (pp. 819–820).
* **Air distribution** — RH rotary control, Bowden cable, 2 air distribution doors with cams on the heater assembly (p. 819); fresh/recirculated air via a 2-position sliding switch and a flap in the air intake and blower assembly (p. 819). The vehicle has **no pollen filter** (p. 835).
* **A/C** — switch in the centre console; operates only with the engine running; if A/C is requested with blower at 0, blower speed 1 engages automatically. The ECM controls the compressor clutch relay and suspends A/C on out-of-range pressure or freeze risk (p. 819).
* **Compressor** — constant-displacement, accessory-drive-belt driven, with a pressure relief valve on the outlet side (p. 821). **Condenser** sits immediately in front of the radiator (RH end = high-pressure line from compressor, LH end = low-pressure line to receiver drier); **receiver drier** in the LH front corner; **evaporator** in the heater assembly (replacing the diffuser plate fitted to non-A/C vehicles), with a drain tube to the underside of the vehicle; **thermostatic expansion valve** is a block valve behind the heater assembly on the evaporator inlet/outlet ports (pp. 822–823).
* **Refrigerant pressure switch** — 3 ranges: High 32/6 bar, Medium 15.5/12.5 bar, Low 2.3/2 bar; ECM suspends compressor below 2 bar or above 32 bar (p. 824; table in [11 — Torques and Capacities](11-torques-and-capacities.md)).
* **Thermostatic switch** — measures air off the evaporator; ECM suspends the compressor at **1 °C (34 °F)** and reinstates at **3.5 °C (38 °F)** to prevent evaporator freeze (p. 824).

Electrical control path (pp. 824–825): ignition switch → BJB → main relay → ECM, A/C compressor clutch relay, refrigerant pressure switch, A/C switch, thermostatic switch, blower motor relay/switch/resistor pack/motor, cooling fan relay and fan, CJB. Circuit extracts: [07a — Wiring Circuit Extracts](07a-wiring-circuit-extracts.md), §412-01 Climate Control.

### Diagnosis and Testing (pp. 827–830 of 1212)

#### General precautions and refrigerant handling warnings (p. 827) — verbatim

> The refrigerant used in the air conditioning system is HFC (Hydrofluorocarbon) R134a.
>
> **WARNINGS:**
>
> R134a is a hazardous liquid and when handled incorrectly can cause serious injury. Suitable protective clothing must be worn when carrying out servicing operations on the air conditioning system.
>
> R134a is odourless and colourless. Do not handle or discharge in an enclosed area, or in any area where the vapour or liquid can come in contact with naked flame or hot metal. R134a is not flammable, but can form a highly toxic gas.
>
> Do not smoke or weld in areas where R134a is in use. Inhalation of concentrations of the vapour can cause dizziness, disorientation. uncoordination, narcosis, nausea or vomiting. *(sic — as printed)*
>
> Do not allow fluids other than R134a or compressor lubricant to enter the air conditioning system. Spontaneous combustion may occur.
>
> R134a splashed on any part of the body will cause immediate freezing of that area. Also refrigerant cylinders and replenishment trolleys when discharging will freeze skin to them if contact is made.
>
> The refrigerant used in an air conditioning system must be reclaimed in accordance with the recommendations given with a Refrigerant Recovery Recycling Recharging Station.
>
> **NOTE:** Suitable protective clothing comprises: Wrap around safety glasses or helmet, heatproof gloves, rubber apron or waterproof overalls and rubber boots.

**Remedial actions / first aid (p. 827) — warnings verbatim:**

> **WARNINGS:**
>
> Do not allow a refrigerant container to be heated by a direct flame or to be placed near any heating appliance. A refrigerant container must not be heated above 50° C.
>
> Do not leave a container of refrigerant without its cap fitted. Do not transport a container of refrigerant that is unrestrained, especially in the boot of a car.
>
> **NOTE:** Due to its low evaporating temperature of -30° C, R134a should be handled with care.

First aid as printed: R134a in the eye — do not rub; run large quantities of eyewash (or cool clean water) over the eye, cover with a clean pad, seek immediate medical attention. R134a on skin — run large quantities of water over the area, wrap affected parts in blankets and seek immediate medical attention. Inhalation — fresh air; if unconscious remove to fresh air, apply artificial respiration and/or oxygen, seek immediate medical attention (pp. 827–828).

#### Routine visual inspections (p. 827)

Routine servicing apart from visual checks is not necessary:

* **Condenser** — clean fins with water hose or air line (flies, leaves); check pipe connections for oil leakage.
* **Compressor** — check pipe connections for oil leakage, hoses for swelling, belt for tightness and condition.
* **Sight glass** — examine for bubbles with the system operating; check connections for leakage. *(See [Flagged source spots](#flagged-source-spots) — the Puma receiver drier procedure does not mention a sight glass.)*
* **Evaporator** — examine the refrigeration connections at the unit.

#### Servicing precautions (pp. 827–828) — condensed, key points as printed

* Do not lift units by hoses, pipes or capillary lines; no twist or stress on hoses; position hoses in their correct run before fully tightening; use all clips and supports.
* Torque wrenches of the correct type must be used on refrigerant connections; use an additional spanner to hold the union to prevent pipe twist.
* Apply refrigerant oil to the seat of each new O-ring **but not to the threads** before connecting.
* Check the oil trap for the amount of oil lost.
* Leave all protective plugs in place until immediately before connection. Clean dirty connections with alcohol and a clean cloth; all new parts must be marked for use with R134a.
* **CAUTION: Whenever the refrigerant system is opened, the receiver/drier must be renewed immediately before evacuating and recharging the system.**

#### Refrigerant oil — component renewal quantities (p. 828) — exact

The section states: *Use the approved refrigerant lubricating oil — Nippon Denso ND-OIL 8*, with **CAUTION: Do not use any other type of refrigerant oil.** ⚠ This is the legacy §412-00 text; the **§412-03 Puma specification (p. 859) names SP-15 as the compressor oil** for this vehicle — see [Flagged source spots](#flagged-source-spots). Refrigerant oil absorbs water: do not store for long periods; do not pour unused oil back into the container.

**When renewing system components, add the following quantities of refrigerant oil (p. 828, as printed):**

| Component renewed | Oil quantity to add |
|---|---|
| Condenser | **40 ml** |
| Evaporator | **80 ml** |
| Pipe or hose | **20 ml** |
| Receiver/drier | **20 ml** |
| Total quantity of refrigerant oil in system | **140 ml** |

**New-compressor oil handling (p. 828, as printed):**

* A new compressor is sealed and pressurised with nitrogen gas — slowly release the sealing cap; gas pressure should be heard to release as the seal is broken. Sealing caps must stay in place until immediately prior to fitting.
* A new compressor is supplied with an oil fill of **140 ml**. *(§412-03 prints the compressor oil quantity as "4.56 FL. OZ" ≈ 135 ml — see [Flagged source spots](#flagged-source-spots).)*
* A **calculated quantity must be drained from the new compressor before fitting**:
  1. Remove the sealing plugs from the **old** compressor.
  2. Invert and gravity-drain the oil into a measuring cylinder; rotating the compressor clutch plate assists complete draining.
  3. Note the quantity drained (**Y ml**).
  4. Quantity (**Q ml**) to drain from the **new** compressor: **Xml − (Yml + 20ml) = Qml** *(X is not defined in the source — see [Flagged source spots](#flagged-source-spots))*
* **After rapid refrigerant discharge** (accident damage puncturing the circuit — most of the oil is lost): remove the compressor, gravity drain all remaining oil (assist by rotating the clutch plate, **not** the pulley), **refill with 90 ml of new refrigerant oil**, plug inlet and outlet ports (p. 828).

#### Servicing equipment (p. 828)

* Recovery, recycling and charging station
* Leak detector
* Thermometer +20 °C to −60 °C
* Safety goggles and gloves

#### Precautions when handling refrigerant lines (pp. 828–829) — condensed, key points as printed

> **WARNING: Wear eye and hand protection when disconnecting components containing refrigerant. Plug all exposed connections immediately.**

* Discharge all pressure before disconnecting; proceed cautiously regardless of gauge readings; open connections slowly, hands and face well clear; let pressure bleed off slowly.
* Cap lines/flexible end connections/components immediately on opening (dirt and moisture).
* Wipe fittings with a clean alcohol-dampened cloth; **do not use chlorinated solvents such as trichloroethylene**; replace hoses whose interiors cannot be cleaned.
* Open replacement components only immediately before connection; bring to room temperature before uncapping; **components must not remain uncapped longer than 15 minutes**.
* **A receiver/drier left uncapped must not be used — fit a new unit** (silica gel absorbs atmospheric moisture); connect the receiver/drier **last** for optimum dehydration.
* Do not rotate the compressor shaft until the system is entirely assembled and contains a refrigerant charge.
* Prevent all damage to fittings — slight damage could cause a leak at system pressures. Use **two wrenches of the correct size, one on each fitting**, when releasing/tightening refrigeration unions. Coat joints and O-rings with refrigeration oil to aid seating.
* No kinks (one kink/restriction reduces system efficiency); flexible hoses not bent below **90 mm radius**; not within **100 mm of the exhaust manifold**; check completed assemblies for refrigerant lines touching metal panels (noise transmission).

#### Performance test (pp. 829–830)

> **WARNING: R134A is hazardous.** REFER to Health and Safety Precautions (100-00 General Information, Description and Operation).

Conditions: hood and doors or windows open, A/C on, temperature control cold, blower maximum, fresh air supply.

1. Close the low pressure valve, then the high pressure valve on the refrigerant station. *(Steps print as "1. 1.", "2. 2." etc. in the source — [Flagged source spots](#flagged-source-spots).)*
2. Connect a refrigerant station to the high and low pressure servicing connections.
3. Insert a dry bulb thermometer into the cold air outlet; position dry and wet bulb thermometers close to the outside air inlet (do not spill water from the wet thermometer/psychrometer).
4. Start the engine, run at **1500 rev/min for 10 minutes** with A/C switched on.
5. Read both gauges and thermometers; check against the performance table with **humidity between 60% and 80%**.
6. Switch off A/C, stop engine, disconnect test equipment.

**Performance range table (p. 829)** and **gauge readings vs ambient temperature (p. 830)** are transcribed in full in [11 — Torques and Capacities](11-torques-and-capacities.md), §412-00. Note as printed: the 95 °F intake row (outlet 52–72 °F) carries **no pressure values** in the source, and pressure units print as "lbf/in!" (lost ² superscript glyph).

### General Procedures — Air Conditioning (A/C) System Recovery, Evacuation and Charging (pp. 831–832 of 1212)

> **WARNINGS:**
>
> The air conditioning system is charged with a high pressure, potentially toxic refrigerant. Repairs or servicing must only be carried out by an operator familiar with both the vehicle system and the charging and testing equipment. All operations must be carried out in a well-ventilated area away from open flame and heat sources. Always wear safety goggles and gloves when opening refrigerant connections.
>
> Wear eye and hand safety protection. Open connections slowly in case liquid or pressure is present. Allow to bleed off slowly.
>
> **CAUTION: Overcharging air conditioning system will cause excessive head pressure.**

**Recovery (p. 831):**

1. Remove the dust caps from the high and low pressure connectors.
2. Connect the high and low pressure hoses to the appropriate connections.
3. Open the valves on the connectors.
4. Turn the valves on the refrigerant station to the correct positions.
5. Turn the Process switch to the correct position.
6. Turn the Main switch to 'ON'.
7. Allow the station to recover refrigerant from the system.
8. Close the valves on the station, then turn the Main switch to 'OFF'.
9. Close the valves on the connectors; disconnect the high and low pressure hoses; fit the dust caps.
10. Open the tap at the rear of the station to drain the refrigerant oil recovered from the system.
11. **Measure and record the quantity of refrigerant oil recovered.**
12. Close the tap at the rear of the station.

> **WARNING (verbatim, step 16):** Refrigerant must always be recycled before reuse, to ensure that the purity of the refrigerant is high enough for safe use in the air conditioning system. Recycling should always be carried out with equipment which is design certified by Underwriter Laboratory Inc. for compliance with SAE-J1991. Other equipment may not recycle refrigerant to the required level of purity. A R134a Refrigerant Recovery Recycling Recharging Station must not be used with any other type of refrigerant. Refrigerant R134a from domestic and commercial sources must not be used in motor vehicle air conditioning systems.

13. **Measure the quantity of oil discharged from the system. Add an equal amount of new refrigerant oil to the compressor before the evacuation sequence.**
14. **CAUTIONS (verbatim):** *When a major repair has been carried out, a leak test should be carried out using inert gas.* / *Whenever the refrigerant system is opened, the receiver/drier must be renewed immediately before evacuating and recharging the system.*
15. Renew the receiver/drier.

**Evacuation and charging (pp. 831–832):**

16. Remove the dust caps; connect the high and low pressure hoses; open the connector valves; set the station valves and Process switch; turn the Main switch to 'ON'.
17. Allow the station to evacuate the system.
18. **CAUTION (verbatim): The system must be Evacuated immediately before recharging commences. Delay between Evacuation and Recharging is not permitted.**
19. **If the vacuum reading is below 700 mm Hg (28 in Hg) after 15 minutes, suspect a leak.** Partially recharge the system and check for leaks with an electronic leak tester — suction lines first, then run the compressor for 5 minutes and check the high pressure lines.
20. **WARNINGS (verbatim):** *A R134a Refrigerant Recovery Recycling Recharging station must not be used with any other type of refrigerant.* / *R134a refrigerant from domestic and commercial sources must not be used in motor vehicle air conditioning systems.* **CAUTION:** *When a major repair has been carried out, a leak test should be carried out using inert gas.* Close the valves on the refrigerant station.
21. Close the valve on the oil charger; disconnect the yellow hose from the station.
22. Remove the lid from the oil charger; pour in the **correct quantity of refrigerant oil**; refit the lid; reconnect the yellow hose; open the oil charger valve.
23. Move the pointer on the refrigerant gauge to the mark position of the refrigerant drop.
24. Slowly open the correct valve on the station and allow the vacuum to pull refrigerant into the system.
25. Close the station valve when the correct amount of refrigerant has been drawn in. *(For this vehicle: R134a, 600 g ± 25 g — §412-03 Specification, p. 859; [11 — Torques and Capacities](11-torques-and-capacities.md).)*
26. If the full charge is not accepted, start the engine and run at **1500 rev/min for a minimum of 2 minutes**, switch on the A/C, open the windows, temperature control cold, blower maximum.
27. Consult the refrigerant station instruction manual for the procedure to complete the charge.
28. Turn the Main switch to 'OFF'; close the connector valves; disconnect the high and low pressure hoses; fit the dust caps.
29. Carry out the A/C performance test (see above).

*(The source numbers this procedure in 43 fine-grained steps; steps above are condensed without omitting any action, value or warning.)*

### General Procedures — Refrigerant System Tests (p. 833 of 1212)

1. Place the vehicle in a ventilated, shaded area free from excessive draught, doors and windows open.
2. Check the condenser surface (including between condenser and radiator) is not restricted with dirt, leaves, flies; clean as necessary.
3. Switch on the ignition and the A/C airflow control; check the blower operates efficiently at low, medium and high speeds; switch off blower and ignition.
4. Check the evaporator drain tube is open and clear.
5. Check the compressor drive belt tension; adjust if necessary.
6. Inspect all connections for refrigerant oil — oil evident means a leak; repair as necessary. **NOTE (verbatim): The compressor oil is soluble in Refrigerant R134a and is deposited when the refrigerant evaporates from a leak.**
7. Start the engine.
8. Set temperature controls to cold and switch the A/C blower control on and off several times, checking that the compressor magnetic clutch engages and releases each time.
9. With temperature control at maximum cooling and blower at high speed, warm up the engine and fast idle at **1000 rev/min**.
10. Repeat at **1800 rev/min**.
11. Gradually increase engine speed to the high range and check the sight glass at intervals.
12. Check for frosting on the service valves.
13. Check the high pressure hoses and connections by hand for varying temperature — low temperature indicates a restriction or blockage at that point.
14. Switch off the A/C blower and stop the engine.
15. If the equipment is still not satisfactory, carry out the pressure (performance) test described in Diagnosis and Testing above.

### General Procedures — Electronic Leak Detection (p. 834 of 1212)

> **CAUTION (verbatim): When a major repair has been carried out, a leak test should be carried out using an inert gas (see below).**

1. Place the vehicle in a well-ventilated area free from draughts — leakage could be dissipated without detection.
2. Follow the instructions issued by the manufacturer of the particular leak detector being used.
3. Search for leaks by passing the detector probe around all joints and components — refrigerant gas is heavier than air.
4. Insert the probe into an air outlet of the evaporator or into the evaporator drain tube; switch the A/C blower on and off at **intervals of ten seconds** — any leaking refrigerant will be gathered in by the blower and detected.
5. Insert the probe between the magnetic clutch and compressor to check the shaft seal for leaks.
6. Check all service valve connections, valve plate, head and base plate joints and back seal plate.
7. Check the condenser for leaks at the pipe unions.
8. If any leaks are found, the system must be discharged before rectification.
9. Rectify any leaks and recheck for leaks during evacuation prior to charging.
10. **Leak test using inert gas:** 1. Connect a gas line to the recharging station. 2. Pressurise the system to **3 bar (45 lbf/in²)**. 3. Carry out the leak test as above.

---

## 412-01 — Air Distribution and Filtering (pp. 835–840 of 1212)

Air distribution overview (p. 835): fresh air enters through the air inlet duct in the passenger-side front fender; recirculated air enters through an inlet in the lower surface of the instrument panel above the passenger footwell; distribution via LH/RH face-level registers, windshield vents, side window vents and footwell vents. **The vehicle is not fitted with a pollen filter.** Component-location callouts refer to the figure on p. 835.

### Air Inlet Duct — Removal and Installation (pp. 836–838 of 1212)

**Special tools:** none specified.

**Removal**

1. Remove the air inlet grille — remove the **7 screws**.
2. Release the air inlet duct — remove the **2 screws**.
3. Remove the fender support bracket — remove the **2 bolts**.
4. Disconnect the mass air flow (MAF) sensor electrical connector.
5. Release the air cleaner outlet pipe clip.
6. Release the air cleaner outlet pipe — release the clip.
7. Remove the air inlet duct.

**Installation**

> **NOTE (verbatim): To prevent water ingress, make sure the air inlet duct is correctly aligned with the blower motor seal.**

1. To install, reverse the removal procedure. **Tighten to 3 Nm (2 lb.ft).** (a second **3 Nm (2 lb.ft)** torque callout prints for the second fastener stage across the pp. 837–838 page break)

### Instrument Panel Registers — Removal and Installation (pp. 839–840 of 1212)

**Special tools:** none specified. Access is from the driver/passenger footwell area; the registers sit on top of the evaporator casing.

**Removal**

1. Lever under each bottom corner and remove the cold air vents from the instrument panel registers.
2. Remove the screw securing the underside of the registers to the panel.
3. Remove the **3 screws** securing the inside of the registers to the panel.
4. Lift the registers away from the evaporator casing.
5. Withdraw the capillary tube from the evaporator fins.
6. Disconnect the multiplug from the fan interlock relay.
7. Remove the **2 screws** securing the cover to the rear of the registers.
8. Release the **2 connectors** from the temperature control switch.
9. Disconnect the multiplug from the fan switch.
10. Remove the instrument panel registers. *(Step 10 prints twice across the p. 839/840 page break — pagination artifact.)*
11. Pull the control knobs from the switches.
12. Remove the switch panel.
13. Remove the nuts securing the switches to the registers.
14. Remove the temperature control switch.
15. Remove the fan switch.
16. Transfer components to the new instrument panel registers.

**Installation**

1. Position the register assembly and connect the multiplug to the fan switch.
2. Fit the connectors to the temperature control switch.
3. Position the capillary tube to the RH side of the registers.
4. Fit the screws securing the cover to the rear of the registers.
5. Connect the multiplug to the fan interlock relay.
6. Position the registers and insert the capillary tube **60 mm (2.5 in)** into the evaporator fins.
7. Fit the registers to the panel and above the evaporator casing; secure with screws.
8. Fit the cold air vents.
9. Carry out the refrigerant system tests ([412-00](#general-procedures--refrigerant-system-tests-p-833-of-1212)).

---

## 412-02 — Heating and Ventilation (pp. 841–858 of 1212)

### Specification (p. 841 of 1212)

* **Sealant — blower motor to blower motor housing: WSE-M4G323-A4** (silicone sealant; listed again under Materials at p. 844).
* Torque table (heading prints "Discription" *(sic)*): Blower **15 Nm / 11 lb-ft**; heater core and evaporator core housing **15 Nm / 11 lb-ft**; heater control valve nut **6 Nm / 4 lb-ft**; heater control valve bolt **22 Nm / 16 lb-ft**. Transcribed in [11 — Torques and Capacities](11-torques-and-capacities.md), §412-02.

### Blower — Removal and Installation (pp. 842–843 of 1212)

**Special tools:** none specified. **Materials:** none listed here.

**Removal**

1. Remove the air inlet duct ([412-01](#air-inlet-duct--removal-and-installation-pp-836-838-of-1212)).
2. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** Disconnect the coolant expansion tank pipe — release the clip. *(Caution printed as such in source — see [Flagged source spots](#flagged-source-spots).)*
3. Disconnect the recirculation blend door control cable — release the clip.
4. Disconnect the blower motor resistor electrical connector.
5. Disconnect the blower motor electrical connector.
6. Remove the blower — remove the **3 nuts**.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 15 Nm (11 lb.ft).**

### Blower Motor — Removal and Installation (pp. 844–845 of 1212)

**Special tools:** none specified. **Materials:** Silicone Sealant **WSE-M4G323-A4** (p. 844).

**Removal** *(LHD shown, RHD similar)*

1. Release the coolant expansion tank to radiator pipe.
2. Release the coolant expansion tank — remove the bolt.
3. Disconnect the blower motor electrical connector.
4. Remove the blower motor — remove the **3 screws**.

**Installation**

1. To install, reverse the removal procedure. **Apply a bead of sealant (WSE-M4G323-A4) to the mating faces of the blower motor and blower motor housing.** **Tighten to 10 Nm (7 lb.ft).**

### Heater Control Valve — Removal and Installation (pp. 846–848 of 1212)

**Special tools:** none specified (a *suitable pipe clamp* is called for in the steps).

**Removal**

1. Remove the bonnet switch — disconnect the bonnet switch electrical connector.
2. **NOTE: Note the fitted position of the cable prior to removal.** Disconnect the heater control valve control cable — release the clip.
3. Disconnect the heater core feed hose — using a suitable pipe clamp, clamp the hose; release the clip.
4. Disconnect the heater control valve feed and return hoses — clamp the hoses; release the **2 clips**.
5. Disconnect the heater core return hose — release the clip.
6. Release the heater control valve — remove the nut.
7. Remove the heater control valve — remove the bolt.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 22 Nm (16 lb.ft).**
2. **Tighten to 6 Nm (4 lb.ft).**

### Heater Core — Removal and Installation (p. 849 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (Battery Disconnect and Connect, 414-01).
2. Remove the heater core housing ([below](#heater-core-housing--removal-and-installation-pp-855-858-of-1212)).
3. **CAUTION: Make sure no damage occurs to the foam seal on the heater core. Failure to follow this caution may result in damage to the component.** Remove the heater core — remove the screw; remove the pipe clamp.
4. **NOTE: Do not disassemble further if the component is removed for access only.** Remove the grommet from the heater core pipes.

**Installation**

1. To install, reverse the removal procedure.
2. Connect the battery ground cable (Battery Connect, 414-01).

### Heater Core and Evaporator Core Housing — Removal and Installation (pp. 850–854 of 1212)

**Special tools:** none specified. This is the major A/C-vehicle housing R&I: recover refrigerant first, remove the ECM and the instrument panel.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. **Recover the A/C refrigerant** ([412-00 recovery procedure](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212)).
3. Remove the engine control module (ECM) (303-14 Electronic Engine Controls — 2.4L Puma).
4. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** Release the thermostatic expansion valve manifold and tube assembly — remove the bolt; **remove and discard the O-ring seals**.
5. Disconnect the heater core hoses — clamp the heater hoses with a suitable pipe clamp; release the **2 clips**.
6. Remove the instrument panel (501-12 Instrument Panel and Console).
7. **NOTE: Make sure the clips are discarded.** Remove the audio unit support bracket — **remove and discard the 5 clips**.
8. Remove the LH demister duct — remove the clip.
9. Release the LH defrost vent duct — remove the screw.
10. Remove the LH defrost vent duct — remove the clip.
11. Remove the RH demister duct — remove the clip.
12. Release the RH defrost vent duct — remove the screw.
13. Remove the RH vent duct — remove the clip.
14. Remove the centre register duct.
15. Remove the air inlet duct — remove the nut. *(as printed; the figure on p. 852 shows this housing-internal callout, not the 412-01 fender air inlet duct)*
16. Disconnect the defrost duct blend door control cable — release the clip.
17. Disconnect the footwell duct blend door control cable — release the clip.
18. Release the grommet from the bulkhead.
19. Disconnect the de-icing switch electrical connector.
20. Remove the heater core and evaporator core housing — remove the **4 nuts**.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 15 Nm (11 lb.ft).**
2. **Tighten to 8 Nm (6 lb.ft).**
3. Connect the battery ground cable (414-01). Recharge the A/C system per [412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212).

### Heater Core Housing — Removal and Installation (pp. 855–858 of 1212)

Non-A/C-vehicle equivalent of the housing above (no refrigerant recovery; otherwise parallel).

**Removal**

1. Disconnect the battery ground cable (414-01).
2. Disconnect the heater core hoses — clamp the heater hoses; release the **2 clips**.
3. Remove the instrument panel (501-12).
4. **NOTE: Make sure the clips are discarded.** Remove the audio unit support bracket — **remove and discard the 5 clips**.
5. Remove the LH demister duct — remove the clip.
6. Release the LH defrost vent duct — remove the screw.
7. Remove the LH defrost vent duct — remove the clip.
8. Remove the RH demister duct — remove the clip.
9. Release the RH defrost vent duct — remove the screw.
10. Remove the RH vent duct — remove the clip.
11. Remove the centre register duct.
12. Remove the air inlet duct — remove the nut. *(as printed; the figure on p. 857 shows this housing-internal callout, not the 412-01 fender air inlet duct)*
13. Disconnect the defrost duct blend door control cable — release the clip.
14. Disconnect the footwell duct blend door control cable — release the clip.
15. Release the grommet from the bulkhead.
16. Remove the heater core housing — remove the **4 nuts**.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 15 Nm (11 lb.ft).**
2. Connect the battery ground cable (414-01).

---

## 412-03 — Air Conditioning — 2.4L Duratorq-TDCi HPCR (103kW/140PS) — Puma (pp. 859–874 of 1212)

### Specification (p. 859 of 1212) — Puma-specific

* **Compressor oil: SP-15** (printed under both "Lubricant" and a second lubricant block, where **"Total system capacity 600g +/- 25g"** and **"Compressor 4.56 FL. OZ"** also print — see [Flagged source spots](#flagged-source-spots)).
* **Refrigerant type R134A; total system capacity 600 g ± 25 g.** *(Cross-ref: [11 — Torques and Capacities](11-torques-and-capacities.md), §412-03. This supersedes the legacy 412-00 quantities — 600 g ± 25 g is the charge for this vehicle.)*
* **Compressor: Make "Sandan" *(sic — Sanden)*, Type SD7H15.**
* Torque table (transcribed in [11 — Torques and Capacities](11-torques-and-capacities.md)): A/C compressor bolts **48 Nm / 35 lb-ft**; compressor low-/high-pressure pipe bolt **30 Nm / 22 lb-ft**; condenser core refrigerant lines **8 Nm / 6 lb-ft**; condenser core and condenser fan assembly bolts **15 Nm / 11 lb-ft**; condenser fan bolts **2 Nm / 1 lb-ft**; condenser core nuts **8 Nm / 6 lb-ft**; receiver drier nuts **8 Nm / 6 lb-ft**; receiver drier refrigerant line bolts **8 Nm / 6 lb-ft**; power steering fluid reservoir nuts **4 Nm / 3 lb-ft**.

### Air Conditioning (A/C) Compressor — Removal and Installation (pp. 860–861 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. **Recover the A/C refrigerant** ([412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212)).
3. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** Disconnect the compressor low-pressure and high-pressure refrigerant lines — remove the bolt; **remove and discard the O-ring seal**.
4. Remove the accessory drive belt (303-05 Accessory Drive — 2.4L Puma).
5. Disconnect the compressor clutch electrical connector.
6. Remove the A/C compressor — remove the **3 bolts**.

**Installation**

> **NOTE (verbatim): If a new compressor is being installed, the required amount of refrigerant oil must be drained from it.** (see [Refrigerant oil — component renewal quantities](#refrigerant-oil--component-renewal-quantities-p-828-of-1212--exact) for the drain calculation)

1. To install, reverse the removal procedure. **Tighten to 23 Nm (17 lb.ft).** ⚠ *Procedure value; the p. 859 torque table prints 48 Nm (35 lb-ft) for "A/C compressor bolts" — see [Flagged source spots](#flagged-source-spots).*
2. **NOTE (verbatim): Coat the compressor O-ring seals in clean refrigerant oil prior to installation. NOTE: Remove and discard the blanking caps.** Install new O-ring seals and connect the refrigerant lines. **Tighten to 30 Nm (22 lb.ft).**
3. Connect the battery ground cable (414-01). Evacuate and recharge per [412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212).

### Air Conditioning (A/C) Switch — Removal and Installation (p. 862 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. Remove the audio unit (415-01A Audio Unit).
3. Release the instrument panel console.
4. Release the A/C switch.
5. Remove the A/C switch — disconnect the electrical connector.

**Installation**

1. To install, reverse the removal procedure.
2. Connect the battery ground cable (414-01).

*(Electrical context: the A/C switch is part of switch pack S194 in the EWD — see [07a — Wiring Circuit Extracts](07a-wiring-circuit-extracts.md), §412-01 Climate Control.)*

### Condenser Core — Removal and Installation (pp. 863–865 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. **Recover the A/C refrigerant** ([412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212)).
3. Remove the radiator grille (501-08 Exterior Trim and Ornamentation).
4. Disconnect the condenser fan electrical connector.
5. Disconnect the A/C condenser core low-pressure and high-pressure refrigerant lines — remove the **2 bolts**; **remove and discard the O-ring seals**.
6. Release the condenser fan electrical connector. *(as printed; the figure on p. 863 shows the loom clip)*
7. Remove the condenser core and condenser fan assembly — remove the **3 bolts**.
8. Remove the condenser fan — remove the **4 bolts**.
9. Remove the condenser core — remove the **8 nuts**.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 8 Nm (6 lb.ft).**
2. **Tighten to 2 Nm (1 lb.ft).**
3. **Tighten to 15 Nm (11 lb.ft).**
4. **Tighten to 8 Nm (6 lb.ft).**
5. Connect the battery ground cable (414-01). Recharge per [412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212). *(On renewal add 40 ml refrigerant oil — p. 828.)*

### Condenser Fan — Removal and Installation (pp. 866–867 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. Remove the radiator grille (501-08).
3. Disconnect the condenser fan electrical connector.
4. Release the condenser fan electrical connector. *(as printed; the figure on p. 866 shows the loom clip)*
5. Remove the condenser fan — remove the **4 bolts**.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 2 Nm (1 lb.ft).**
2. Connect the battery ground cable (414-01).

### De-Icing Switch — Removal and Installation (p. 868 of 1212)

**Special tools:** none specified. **The evaporator core must be removed to reach the switch** — plan the job as an evaporator core R&I.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. Remove the evaporator core ([below](#evaporator-core--removal-and-installation-pp-869-871-of-1212)).
3. Remove the de-icing switch from the evaporator core.

**Installation**

1. To install, reverse the removal procedure.
2. Connect the battery ground cable (414-01).

*(Electrical context: thermostatic switch S203 in the EWD — [07a — Wiring Circuit Extracts](07a-wiring-circuit-extracts.md), §412-01 Climate Control. The ECM cuts the compressor at 1 °C / reinstates at 3.5 °C evaporator-outlet air temperature, p. 824.)*

### Evaporator Core — Removal and Installation (pp. 869–871 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. Remove the heater core ([412-02](#heater-core--removal-and-installation-p-849-of-1212)).
3. Remove the evaporator core end cover — remove the **3 screws**.
4. Release the evaporator core housing lower cover — remove the **2 screws**.
5. Release the de-icing sensor.
6. Remove the evaporator core housing lower cover — remove the **6 screws**.
7. Remove the air flow deflector — remove the **2 screws**.
8. Remove the foam seal.
9. Remove the thermostatic expansion valve — remove the **2 bolts**; **remove and discard the O-ring seals**.
10. Separate ("Seperate" *(sic)* in source) the evaporator core housing — remove the **5 screws**.
11. Remove the evaporator core.
12. Remove the de-icing switch from the evaporator core.

**Installation**

1. To install, reverse the removal procedure.
2. Connect the battery ground cable (414-01). Recharge per [412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212). *(On renewal add 80 ml refrigerant oil — p. 828.)*

### Thermostatic Expansion Valve — Removal and Installation (p. 872 of 1212)

**Special tools:** none specified.

**Removal**

1. Disconnect the battery ground cable (414-01).
2. **Recover the A/C refrigerant** ([412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212)).
3. Remove the ECM (303-14 Electronic Engine Controls — 2.4L Puma).
4. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** Release the thermostatic expansion valve manifold and tube assembly — remove the bolt; **remove and discard the O-ring seal**.
5. Remove the thermostatic expansion valve — remove the **2 bolts**; **remove and discard the O-ring seals**.

**Installation**

1. To install, reverse the removal procedure.
2. Connect the battery ground cable (414-01). Recharge per [412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212).

### Receiver Drier — Removal and Installation (pp. 873–874 of 1212)

**Special tools:** none specified. *(No battery-disconnect step is printed for this procedure — as printed in source.)*

**Removal**

1. **Recover the A/C refrigerant** ([412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212)).
2. Release the power steering fluid reservoir — remove the **2 nuts**.
3. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** Disconnect the A/C receiver drier low-pressure and high-pressure refrigerant lines — remove the **2 bolts**; **remove and discard the O-ring seals**.
4. Remove the A/C receiver drier — remove the **2 nuts**.

**Installation**

1. Install the A/C receiver drier. **Tighten to 8 Nm (6 lb.ft).**
2. **NOTE (verbatim): Coat the receiver drier O-ring seals in clean refrigerant oil prior to installation. NOTE: Remove and discard the blanking caps.** Connect the low-pressure and high-pressure refrigerant lines. **Tighten to 8 Nm (6 lb.ft).**
3. Secure the power steering fluid reservoir. **Tighten to 4 Nm (3 lb.ft).**
4. Refill the A/C refrigerant per [412-00](#general-procedures--air-conditioning-ac-system-recovery-evacuation-and-charging-pp-831-832-of-1212). *(On renewal add 20 ml refrigerant oil — p. 828. The receiver/drier must be the last component connected — p. 829.)*

---

## 412-04 — Control Components (pp. 875–877 of 1212)

### Climate Control Assembly — Removal and Installation (pp. 875–876 of 1212)

**Special tools:** none specified.

**Removal**

1. Remove the instrument panel console (501-12 Instrument Panel and Console).
2. Release the climate control assembly — remove the **4 screws**.
3. Disconnect the blower motor speed control switch electrical connector.
4. Disconnect the recirculation blend door control cable — release the clip.
5. Disconnect the heater control valve control cable — release the clip.
6. Disconnect the climate control assembly illumination electrical connector.
7. Remove the climate control assembly — release the clips; disconnect the **2 blend door control cables**.

**Installation**

1. To install, reverse the removal procedure. *(No torque values are printed in the source for this procedure.)*

### Blower Motor Resistor — Removal and Installation (p. 877 of 1212)

**Special tools:** none specified. The resistor pack is mounted inboard of the blower motor casing in the engine compartment (p. 820).

**Removal**

1. Disconnect the electrical connector.
2. Remove the blower motor resistor — remove the **2 screws**.

**Installation**

1. To install, reverse the removal procedure. *(No torque values are printed in the source for this procedure.)*

*(Electrical context: blower motor resistor G105, blower switch S184, blower motor M132 — [07a — Wiring Circuit Extracts](07a-wiring-circuit-extracts.md), §412-01 Climate Control and §412-02 Auxiliary Climate Control (non-A/C).)*

---

## Flagged source spots

Every spot where the WSM-8935 text is illegible, misprinted or self-contradictory is listed here. All are transcribed **as printed** at their point of use above. (No image extracts are attached to this document; the source PDF is `land-rover-defender-2007-workshop-manual-wsm-8935.pdf` — printed page N is PDF page N+1, and the spots can be verified there directly.)

1. **§412-00 General data is the legacy table (p. 817).** It lists only V8, 300 TDi and Td5 refrigerant quantities (900/1100/750 g), ND-OIL8 oil, 180 ml system fill, and a compressor/torque table (25/10/6/11/14/22/33 Nm) for the earlier installations. Nothing Puma appears in it. The Puma values are in §412-03 (p. 859): **R134a, 600 g ± 25 g, SP-15 oil, Sanden SD7H15**, with its own torque table. For this vehicle the §412-03 data governs.
2. **Refrigerant oil type conflict (p. 828 vs p. 859).** §412-00 Diagnosis text: "Use the approved refrigerant lubricating oil — Nippon Denso ND-OIL 8. CAUTION: Do not use any other type of refrigerant oil." §412-03 Specification: "Compressor oil SP-15." Both as printed; the SP-15 entry is the Puma-specific one. The **oil quantities** (40/80/20/20 ml, 140 ml total) are printed only in the §412-00 text — no Puma-specific replacement table exists in the source.
3. **A/C compressor mounting bolts: 23 Nm in the procedure vs 48 Nm in the torque table (pp. 861 vs 859).** Procedure: "Tighten to 23 Nm (17 lb.ft)"; §412-03 torque table: "A/C compressor bolts 48 Nm / 35 lb-ft." Both transcribed. (Elsewhere in the manual the §303 compressor-removal procedure uses 22 Nm — see [11 — Torques and Capacities](11-torques-and-capacities.md), p. 438 entry.) The Specification table would normally be treated as authoritative, but with three values in circulation, verify against the vehicle before final torquing.
4. **"Compressor 4.56 FL. OZ" (p. 859).** Printed under the second "Lubricant" block next to "Total system capacity 600g +/- 25g"; it is the compressor's oil fill (≈135 ml) but prints without a unit conversion, and the same block prints "Total system capacity 600g +/- 25g" under *Lubricant* as well as under the refrigerant block. "Compressor: Make Sandan" is a source typo for Sanden (the SD7H15 is a Sanden unit). All as printed.
5. **New-compressor drain formula: "Xml − (Yml + 20ml) = Qml" (p. 828).** X is never defined in the source. By context X is the total system oil charge (140 ml stated immediately above, and 140 − (Y + 20) would leave a new compressor drained to match the old one plus 20 ml system loss) — treat that attribution as inference, not source.
6. **Performance test table (p. 829).** The 95 °F intake row (outlet 52–72 °F) prints with **no pressure values**; pressure units print as "lbf/in!" — the superscript ² glyph is lost from the text layer (values are lbf/in²). Transcribed with these flags in [11 — Torques and Capacities](11-torques-and-capacities.md).
7. **Double step numbering (p. 829).** The performance test prints each step as "1. 1.", "2. 2." etc. — a numbered-list artifact of the source layout. Steps condensed above without the duplication.
8. **Blower removal step 2 (p. 842).** The generic caution "Make sure that all openings are sealed. Use new blanking caps." is printed against *disconnect the coolant expansion tank pipe* — a refrigerant-context caution applied to a coolant line. Printed as such; no sealing of the coolant pipe is otherwise specified.
9. **Instrument panel registers step 10 (pp. 839–840).** "Remove the instrument panel registers." prints twice — once at the foot of p. 839 and again after the page break. Pagination artifact.
10. **Typos as printed:** "Discription" (torque table heading, p. 841), "Seperate the evaporator core housing" (p. 870), "dizziness, disorientation. uncoordination" (p. 827). All transcribed verbatim at point of use.
11. **Receiver drier R&I (pp. 873–874)** is the only §412-03 procedure printed **without** a battery ground cable disconnect step. As printed.
12. **Sight glass (p. 827).** The routine visual inspections include a sight-glass check, but the Puma receiver drier R&I (pp. 873–874) makes no mention of a sight glass; the check is inherited generic text. Verify the presence of a sight glass on the actual receiver drier before relying on it.

---

## Related sections

| WSM section | Subject | In this documentation set |
|---|---|---|
| 412-00/01/02/03/04 | HVAC specifications, capacities, torque tables | [11 — Torques and Capacities](11-torques-and-capacities.md) §412 (pp. 817, 824, 828–830, 841, 859) |
| EWD 412-01 / 412-02 | Climate control circuits — compressor clutch relay R181, A/C switch pack S194, trinary switch S188, thermostatic switch S203, blower motor M132, resistor G105, blower switch S184, condenser fan M137 | [07a — Wiring Circuit Extracts](07a-wiring-circuit-extracts.md) |
| 100-00 | Health and Safety Precautions (referenced by the A/C performance test warning) | [05 — General Information and Safety](05-general-information-and-safety.md) |
| 414-01 | Battery disconnect/connect (used by most §412 procedures) | [01 — WSM Index](01-workshop-manual-index.md), [09 — Battery Care](09-battery-care.md) |
| 303-05 / 303-14 / 303-12 | Accessory drive belt; ECM; air cleaner (reached from compressor / TXV / air inlet duct procedures) | [01 — WSM Index](01-workshop-manual-index.md) |
| 501-12 / 501-08 / 415-01A | Instrument panel and console; radiator grille; audio unit (access for housing / condenser / A/C switch) | [01 — WSM Index](01-workshop-manual-index.md) |
| HVAC fault symptoms | Poor heat / blower faults; A/C not cooling | [04 — Troubleshooting Guide](04-troubleshooting-guide.md) |

*Source: Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06), §412, pp. 817–877 of 1212. Facts in this document come from that manual only; page citations are the manual's printed page numbers.*
