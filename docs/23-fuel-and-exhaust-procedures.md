# Fuel and exhaust procedures — HPCR fuel system, turbocharger, exhaust and fuel tank (WSM-8935)

This document gives **doc-14-depth** procedures for the fuel and exhaust systems of the **Land Rover Defender 110 Station Wagon (5-door), 2010 MY, LHD, VIN SALLDHMS8AA790935, 2.4L Duratorq-TDCi HPCR "Puma" (103kW/140PS), MT82 + LT230**. Everything below is extracted directly from the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)** text dump (`wsm8935.txt`):

| WSM section | Subject | Pages (of 1212) |
|---|---|---|
| §303-04A | Fuel Charging and Controls — HPCR pump, rail, injectors | 474–519 |
| §303-04B | Fuel Charging and Controls — Turbocharger | 520–538 |
| §309-00 | Exhaust System — catalytic converter, front muffler | 782–792 |
| §310-00 | Fuel System — General Procedures | 793–798 |
| §310-01 | Fuel Tank and Lines | 799–815 |

**How to read this document**

* All values are reproduced **verbatim** — metric and imperial exactly as printed, torque stages exactly as specified. Nothing is converted, rounded or supplied from memory.
* Every numbered step keeps its torque values, stages, special tool numbers, NOTEs, CAUTIONs and per-step detail; illustration callouts refer to the figures on the cited WSM page (the illustrations are graphics and cannot be reproduced as text).
* **The high-pressure fuel safety warnings are reproduced verbatim** in the next section — they head every §303-04A procedure and are the single most important content of this document. Read them before touching the system.
* Specification/torque **tables** are not duplicated here: they are already transcribed in [11 — Torques and Capacities](11-torques-and-capacities.md) (§303-04A/§303-04B, §309, §310-01 blocks). This document cross-references them and quotes the torque values *inline in the steps* where they belong.
* Spots where the text extraction of the WSM is illegible or ambiguous are flagged **in place** as "(illegible in source)", "(extraction artifact)" or "(printed as such in source)" rather than guessed — see [Flagged source spots](#flagged-source-spots) at the end.
* Never run the engine or crack a high-pressure union without reading the warnings below. The system runs at up to **2000 bar (29,008 lb-sq-in)** — roughly 29,000 psi.

---

## Critical safety warnings — high-pressure fuel system (verbatim)

### The standard WARNINGS block — heads every §303-04A R&I procedure (pp. 497, 501, 508, 512, 515–516 of 1212)

> **WARNINGS:**
>
> * **The spilling of fuel is unavoidable during this operation. Make sure that all necessary precautions are taken to prevent fire and explosion.**
> * **Do not carry or operate cellular phones when working on or near any fuel related components. Highly flammable vapors are always present and may ignite. Failure to follow these instructions may result in personal injury.**
> * **Do not smoke or carry lighted tobacco or open flame of any type when working on or near any fuel related components. Highly flammable vapors are always present and may ignite. Failure to follow these instructions may result in personal injury.**
> * **If fuel contacts the eyes, flush the eyes with cold water or eyewash solution and seek immediate medical attention.**
> * **Wash hands thoroughly after fuel handling, as prolonged contact may cause irritation. Should irritation develop, seek medical attention.**
> * **Do not carry out any repairs to the fuel system with the engine running. The fuel pressure within the system can be as high as 2000 bar (29,008 lb-sq-in). Failure to follow this instruction may result in personal injury.**

### The standard CAUTIONS block — heads every §303-04A R&I procedure (pp. 497, 501, 508, 512, 515–516 of 1212)

> **CAUTIONS:**
>
> * **Diesel fuel injection equipment is manufactured to very precise tolerances and fine clearances. It is therefore essential that absolute cleanliness is observed when working with these components. Always install new blanking plugs to any open orifices or lines. Failure to follow this instruction may result in foreign matter ingress to the fuel injection system.**
> * *(Fuel Injector and Fuel Rail procedures only, pp. 497, 515–516)* **Always carry out the cleaning process before carrying out any repairs to the fuel injection system components. Failure to follow this instruction may result in foreign matter ingress to the fuel injection system.**
> * *(Fuel Injector and Fuel Rail procedures only, pp. 497, 515–516)* **Do not disconnect the fuel injector electrical connectors with the engine running. Failure to follow this instruction may result in serious damage to the engine.**
> * **Make sure the workshop area in which the vehicle is being worked on is as clean and as dust free as possible. Foreign matter from work on clutches, brakes or from machining or welding operations can contaminate the fuel system and may result in later malfunction.**

In the procedures below this pair of blocks is referred to as "the standard §303-04A WARNINGS/CAUTIONS block (above)". Anything *additional* to the block is written out verbatim in the step where it appears.

### Fuel Injection Component Cleaning — dedicated WARNINGS block (p. 495 of 1212)

Note the different pressure figure here — **1700 bar (24,656 lb-sq-in)** — and the 30-second wait:

> **WARNINGS:**
>
> * **Do not carry out any repairs to the fuel system with the engine running. The fuel pressure within the system can be as high as 1700 bar (24,656 lb-sq-in). Failure to follow this instruction may result in personal injury.**
> * **Do not smoke or carry lighted tobacco or open flame of any type when working on or near any fuel related components. Highly flammable vapors are always present and may ignite. Failure to follow these instructions may result in personal injury.**
> * **If fuel contacts the eyes, flush the eyes with cold water or eyewash solution and seek immediate medical attention.**
> * **Place the vehicle in a well ventilated, quarantined area and arrange 'No Smoking/Petrol Fumes' signs about the vehicle.**
> * **Wait at least 30 seconds after the engine stops before commencing any repair to the high-pressure fuel injection system. Failure to follow this instruction may result in personal injury.**
> * **Wash hands thoroughly after fuel handling, as prolonged contact may cause irritation. Should irritation develop, seek medical attention.**
> * **Do not carry or operate cellular phones when working on or near any fuel related components. Highly flammable vapors are always present and may ignite. Failure to follow these instructions may result in personal injury.**
>
> **CAUTIONS:**
>
> * **Before using the cleaning fluid, protect all electrical components and connectors with lint-free non-flocking material.**
> * **Make sure that all parts removed from the vehicle are placed on the lint-free non-flocking material.**
> * **Make sure that any protective clothing worn is clean and made from lint-free non-flocking material.**
> * **Make sure that clean non-plated tools are used. Clean tools using a new brush that will not lose its bristles and fresh cleaning fluid, prior to starting work on the vehicle.**
> * **Use a steel topped workbench and cover it with clean, lint-free non-flocking material.**
> * **Make sure the workshop area in which the vehicle is being worked on is as clean and as dust free as possible. Foreign matter from work on clutches, brakes or from machining or welding operations can contaminate the fuel system and may result in later malfunction.**

*(The "'No Smoking/Petrol Fumes'" apostrophe placement is printed as such in the source.)*

### Turbocharger — diagnosis WARNINGS (p. 524 of 1212)

> * **The following tests may involve working in close proximity to hot components. Make sure adequate protection is used. Failure to follow this instruction may result in personal injury.**
> * **The turbocharger can continue to rotate after the engine has stopped. Do not attempt to check the turbocharger until one minute has elapsed since the engine was switched off. Failure to follow this instruction may result in personal injury.**

### Low-pressure fuel work (§310-00 / §310-01) — standard WARNINGS block (pp. 793–798, 804–814 of 1212)

> **WARNINGS:**
>
> * **After carrying out repairs, the fuel system must be checked visually for leaks. Failure to follow this instruction may result in personal injury.** *(Low-Pressure Fuel System Bleeding, Quick Release Coupling, and all §310-01 procedures)*
> * **Do not carry or operate cellular phones when working on or near any fuel related components. Highly flammable vapors are always present and may ignite. Failure to follow these instructions may result in personal injury.**
> * **Do not smoke or carry lighted tobacco or open flame of any type when working on or near any fuel related components. Highly flammable vapors are always present and may ignite. Failure to follow these instructions may result in personal injury.**
> * **If fuel contacts the eyes, flush the eyes with cold water or eyewash solution and seek immediate medical attention.**
> * **This procedure involves fuel handling. Be prepared for fuel spillage at all times and always observe fuel handling precautions. Failure to follow these instructions may result in personal injury.** *(except Diesel Filter Water Drain-Off, which instead carries "The spilling of fuel is unavoidable during this operation. Ensure that all necessary precautions are taken to prevent fire and explosion." — p. 793)*
> * **Wash hands thoroughly after fuel handling, as prolonged contact may cause irritation. Should irritation develop, seek medical attention.**

> **CAUTIONS:**
>
> * **Diesel fuel injection equipment is manufactured to very precise tolerances and fine clearances. It is therefore essential that absolute cleanliness is observed when working with these components. Always install blanking plugs to any open orifices or lines. Failure to follow this instruction may result in foreign matter ingress to the fuel injection system.** *(note: "blanking plugs", not "new blanking plugs", in these sections)*
> * **Make sure the workshop area in which the vehicle is being worked on is as clean and as dust free as possible. Foreign matter from work on clutches, brakes or from machining or welding operations can contaminate the fuel system and may result in later malfunction.**

### Fuel Tank Draining — dedicated WARNING (p. 794 of 1212)

> * **Fuel vapour is highly flammable and in contained spaces is also explosive and toxic. Always have a fire extinguisher containing FOAM, CO2, GAS OR POWDER close at hand when handling or draining fuel.**

### Vehicle-support WARNING (used throughout §303-04B, §309, §310-01)

> * **Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.**

---

## Part 1 — §303-04A Fuel Charging and Controls — 2.4L Duratorq-TDCi HPCR (pp. 474–519 of 1212)

### System overview (Description and Operation, pp. 476–485)

The 2.4L diesel uses a **high-pressure common rail (HPCR)** system: a high-pressure pump delivers uniform pressure to a shared fuel rail serving all 4 injectors, **up to 1600 bar**, with a pilot-injection phase to reduce combustion noise. The low-pressure side comprises the **transfer pump (integral to the high-pressure pump)**, **fuel filter** and **fuel cooler**; the high-pressure side the **high-pressure pump, fuel rail, high-pressure pipes and injectors** (p. 476).

Key operating facts relevant to the procedures:

* The **fuel rail pressure sensor** is not serviceable and comes as part of a new rail **with the limiting valve**; if disconnected, the engine runs at reduced power with a DTC (p. 483).
* The **pressure limiting (relief) valve** opens at **approximately 2000 bar** as a safety device. **It operates as a disposable unit and must be replaced after a single trigger, as the valve can no longer be guaranteed leak-free.** Triggering sets a DTC and actuates the MIL (p. 483).
* Injectors are sealed into the cylinder head with **copper washers — must not be re-used** (pp. 483–484).
* After injector replacement the **16-digit identification number** (on the injector housing) must be entered into the ECM with the approved Land Rover diagnostic equipment; wrong or missing codes cause **increased black smoke formation, irregular idling, increased combustion noise** (pp. 484–485). After new ECM software is loaded, the injectors must also be configured (p. 485).
* Injector solenoid drive currents: pick-up **18 amps**, then **8 amps**, holding **4 amps** (p. 484).
* The section's own Diagnosis and Testing (visual inspection chart + DTC index covering the fuel system from filter to injectors) spans pp. 486–494 — see [04 — Troubleshooting Guide](04-troubleshooting-guide.md) for the fault-symptom side.

Torque specification table for the whole section: WSM p. 475 of 1212 — transcribed in [11 — Torques and Capacities, §303-04A](11-torques-and-capacities.md) (note the Stage 1 "Fuel rail to cylinder head" discrepancy, flagged below).

### Fuel Injection Component Cleaning — General Procedure (pp. 495–496 of 1212)

Carried out **before every repair to the fuel injection system components**. Full WARNINGS/CAUTIONS block above (p. 495).

**General equipment:** Pneumatic vacuum gun.

The WARNINGS/CAUTIONS block above precedes the steps (p. 495). In the text dump the first step prints **without its step number** (extraction artifact); numbering continues 2–3:

1. *(number lost in dump — extraction artifact)* Using a **new brush that will not lose its bristles, brush cleaning fluid onto the components being removed and onto the surrounding area** (p. 496).
2. Using the **pneumatic vacuum gun**, remove all traces of cleaning fluid and foreign material.
3. **Dispose of any used cleaning fluid and the brush** after completing the repair.

### Fuel Injector — Removal and Installation (pp. 497–500 of 1212)

Standard §303-04A WARNINGS/CAUTIONS block (p. 497). No special tools; general equipment: pneumatic vacuum gun. The procedure covers **a pair of injectors** (both fuel injectors must be removed together — see step 9).

**Removal**

1. Disconnect the battery ground cable. (Battery Disconnect and Connect, §414-01.)
2. Remove the engine cover. (§501-05 Interior Trim.)
3. Using the pneumatic vacuum gun, vacuum foreign material from the high-pressure fuel supply lines, the fuel rails and the fuel injection pump. (Fuel Injection Component Cleaning, §303-04A General Procedures.)
4. **CAUTIONS: Do not allow the unions to hit the olive ends of the high-pressure fuel supply line as this may damage the ends of the line and allow foreign matter to enter the fuel injection system. / Make sure that all openings are sealed. Use new blanking caps.** — Remove and **discard** the 2 high-pressure fuel supply lines (p. 498).
5. Release the fuel injector wiring harness — disconnect the 2 fuel injector electrical connectors; release the 2 clips.
6. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Release the fuel return line: remove the 2 clips; **remove and discard the 2 O-ring seals**.
7. Remove the fuel injector clamp cover.
8. **NOTE: Note the position of the fuel injector clamp.** — Remove the fuel injector clamp; **remove and discard the bolt**.
9. **CAUTIONS: Make sure that all openings are sealed. Use new blanking caps. / Make sure that both fuel injectors are removed. Failure to follow this instruction may result in damage to the vehicle.** — Remove the fuel injectors.
10. **Remove and discard the sealing washers from both fuel injectors** (the copper washers — see D&O note above).

**Installation**

1. If a new fuel injector is to be installed, **record the fuel injector identification code** (16-digit, p. 499).
2. Install **new sealing washers** to both fuel injectors.
3. **NOTE: Remove and discard the blanking caps.** — Install the fuel injectors.
4. **CAUTION: Make sure the fuel injector clamp is installed correctly. Failure to follow this instruction may result in damage to the vehicle.** — Install the fuel injector clamp:
   * **Stage 1: Tighten the new bolt to 6 Nm (4 lb.ft).**
   * **Stage 2: Tighten a further 180 degrees.** (p. 499)
5. Install the fuel injector clamp cover.
6. **NOTES: Remove and discard the blanking caps. / Clean the component mating faces.** — Secure the fuel return line: **install new O-ring seals**, install the clips.
7. Secure the fuel injector wiring harness: connect the fuel injector electrical connectors; secure the clips.
8. **NOTE: Remove and discard the blanking caps.** — Secure the (new) high-pressure fuel supply lines:
   * **Stage 1: Tighten the unions to 5 Nm (4 lb.ft).**
   * **Stage 2: Tighten the unions to 35 Nm (26 lb.ft).** (p. 500)
9. Install the engine cover (§501-05).
10. Connect the battery ground cable (§414-01).
11. **Carry out a fuel system leak test using the Land Rover approved diagnostic system.**
12. **Carry out the fuel injector calibration procedure using the Land Rover approved diagnostic system** (entering the 16-digit identification code(s) — see p. 485).

### Fuel Injection Pump — Removal and Installation (pp. 501–507 of 1212)

Standard §303-04A WARNINGS/CAUTIONS block (p. 501).

**Special tools**

| Tool | Number |
|---|---|
| Remover/Installer, Crankshaft Oil Seal | 303-679 |
| Locking Tool, Fuel Pump Sprocket | 303-1151 |
| Remover, Crankshaft Damper Pulley | 303-1149 |
| Remover, Fuel Pump | 303-1333 |

**Removal**

1. Disconnect the battery ground cable (§414-01).
2. Remove the accessory drive component bracket (§303-05).
3. Remove the brake vacuum pump (§206-07).
4. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle (§100-02).
5. **Drain the cooling system** (§303-03 General Procedures) — the pump shares the front cover/water pump area.
6. Release the water pump: remove the 4 bolts; **remove and discard the gasket**.
7. Release the wiring harness.
8. Using the pneumatic vacuum gun, vacuum foreign material from the high-pressure fuel supply lines, the fuel rails and the fuel injection pump (Fuel Injection Component Cleaning, §303-04A General Procedures).
9. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Release the fuel injection pump high-pressure fuel line: remove the 2 bolts; release the fuel pump high-pressure fuel line union (p. 502).
10. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Disconnect the fuel injector to fuel injection pump line.
11. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Disconnect the fuel return line.
12. Disconnect the **fuel metering valve** and the **fuel temperature sensor** electrical connectors.
13. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — **Remove and discard the fuel injection pump high-pressure fuel line** (p. 503).
14. Using the special tool, remove the fuel injection pump drive gear cover.
15. Install the special tools (crankshaft locking via 303-1149/303-679, fuel pump sprocket locking via 303-1151).
16. Release the fuel injection pump drive gear: **remove the nut; remove the 2 bolts** (p. 504).
17. Remove 2 bolts from the fuel injection pump.
18. Using the special tool (303-1333), release the fuel injection pump.
19. Remove the fuel injection pump; **remove and discard the O-ring seal**.

**Installation**

1. Install the fuel injection pump: **clean the component mating faces; install a new O-ring seal;** install the fuel injection pump bolts.
2. Secure the fuel injection pump: **tighten the bolts to 23 Nm (17 lb.ft)** (p. 505).
3. Secure the fuel injection pump drive gear:
   1. **Tighten the nut to 64 Nm (47 lb.ft).**
   2. **Tighten the bolts to 33 Nm (24 lb.ft).**
4. Remove the special tools.
5. Using the special tool, install the fuel injection pump drive gear cover.
6. **NOTE: Remove and discard the blanking caps.** — Loosely install a **new** high-pressure fuel line; loosely install the high-pressure pipe clamps.
7. Install the fuel injection pump high-pressure fuel line: **tighten to 35 Nm (26 lb.ft)** (p. 506).
8. Secure the fuel injection pump high-pressure fuel line:
   1. **Tighten to 10 Nm (7 lb.ft)** (the line bracket bolts).
   2. **Tighten to 35 Nm (26 lb.ft)** (the union).
9. Connect the fuel metering valve and the fuel temperature sensor.
10. **NOTE: Remove and discard the blanking caps.** — Connect the fuel return line.
11. Secure the wiring harness to the inlet pipe.
12. Install the water pump: **install a new gasket; tighten to 23 Nm (17 lb.ft)** (p. 507).
13. Fill and bleed the cooling system (§303-03).
14. Install the brake vacuum pump (§206-07).
15. Install the accessory drive component bracket (§303-05).
16. Connect the battery ground cable (§414-01).
17. **Using the Land Rover approved diagnostic system carry out the fuel injection pump learn procedure.**

### Fuel Metering Valve — Removal and Installation (pp. 508–511 of 1212)

Standard §303-04A WARNINGS/CAUTIONS block (p. 508). No special tools. The valve sits on the high-pressure pump; the battery (under the front seat) is disconnected first.

**Removal**

1. Open the front door.
2. Remove the front seat cushion assembly.
3. Remove the battery cover.
4. Disconnect the battery ground cable (§414-01).
5. Open the bonnet.
6. Disconnect the fuel metering valve electrical connector.
7. Remove the 2 fuel metering valve securing bolts (p. 509).
8. Remove the fuel metering valve.
9. Using the pneumatic vacuum gun, vacuum foreign material from the high-pressure fuel supply lines, the fuel rails and the fuel injection pump (Fuel Injection Component Cleaning, §303-04A General Procedures).

**Installation**

1. **Install the fuel metering valve with new seal and gasket** (p. 510).
2. Install the 2 fuel metering valve securing bolts:
   * **Stage 1: tighten bolts to 5 Nm (4 lb.ft).**
   * **Stage 2: tighten bolts to 8 Nm (6 lb.ft).**
3. Connect the fuel metering valve electrical connector.
4. Close the bonnet.
5. Connect the battery ground cable (§414-01).
6. Install the battery cover.
7. Install the front seat cushion assembly.
8. Close the front door.
9. **Using the Land Rover approved diagnostic system carry out the pump learn procedure found in the set-up and configuration section.** (p. 511)

### Fuel Pressure Relief Valve — Removal and Installation (pp. 512–514 of 1212)

Standard §303-04A WARNINGS/CAUTIONS block (p. 512). No special tools. The valve is the disposable pressure-limiting valve in the fuel rail (opens ≈2000 bar — see overview above): **a new valve is always installed; the old one is discarded, never re-used.**

**Removal**

1. Disconnect the battery ground cable (§414-01).
2. Using the pneumatic vacuum gun, vacuum foreign material from the high-pressure fuel supply lines, the fuel rails and the fuel injection pump (Fuel Injection Component Cleaning, §303-04A General Procedures).
3. Remove the fuel spigot.
4. **Remove and discard the fuel pressure relief valve.**
5. **CAUTION: Make sure no damage to the fuel rail the mating faces occurs. Failure to follow this instruction may result in damage to the components.** *(printed as such in source, p. 513)* — Remove and discard the gasket.

**Installation**

1. **CAUTION: Make sure no damage to the fuel rail the mating faces occurs. Failure to follow this instruction may result in damage to the components.** *(printed as such in source)* — Install a new gasket; clean the component mating faces.
2. Install a **new** fuel pressure relief valve: **tighten to 30 Nm (22 lb.ft)**.
3. **Draw a line on the corner of the fuel pressure relief valve (1) and on the side of the fuel rail (2)** (p. 513).
4. **Draw a line (3) 3 mm (0.11 inches) from line (2).**
5. Tighten the fuel pressure relief valve **and make sure that line (1) passes line (3)**: **tighten to 172 Nm (127 lb.ft)**.
6. **If line (1) does not pass line (3), remove the fuel pressure relief valve and inspect for contamination and thread damage to the fuel rail. Reassemble from step 2.**
7. **NOTE: Remove and discard the blanking caps.** — Install the fuel spigot: clean the component mating faces; **tighten to 20 Nm (15 lb.ft)**.
8. Connect the battery ground cable (§414-01).
9. **Carry out a fuel system leak test using the Land Rover approved diagnostic system.**

### Fuel Rail — Removal and Installation (pp. 515–519 of 1212)

Standard §303-04A WARNINGS/CAUTIONS block — printed **twice**, once before Removal (p. 515) and once before Installation (p. 516). General equipment: pneumatic vacuum gun. The FRP sensor and pressure limiting valve come with a new rail (p. 483).

**Removal**

1. Disconnect the battery ground cable (§414-01).
2. Remove the engine cover (§501-05).
3. Using the pneumatic vacuum gun, vacuum foreign material from the high-pressure fuel supply lines, the fuel rails and the fuel injection pump (Fuel Injection Component Cleaning, §303-04A General Procedures).
4. **CAUTIONS: Do not allow the unions to hit the olive ends of the high-pressure fuel supply line as this may damage the ends of the line and allow foreign matter to enter the fuel injection system. / Make sure that all openings are sealed. Use new blanking caps.** — **Remove and discard the 4 high-pressure fuel supply lines** (p. 516).
5. **CAUTIONS:** (same two as step 4) — Remove and **discard** the high-pressure fuel rail supply line: release the clips; remove the line.
6. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Disconnect the **fuel rail pressure (FRP) sensor electrical connector** and the fuel return line.
7. Remove the intake manifold (§303-01 In-vehicle Repair).
8. Remove the fuel rail: **remove the 2 bolts; remove the bracket.**

**Installation**

1. **CAUTION: Only tighten the bolts finger-tight at this stage. / NOTE: Clean the component mating faces.** — Install the fuel rail: install the bracket; loosely install the bolts (p. 517).
2. **CAUTIONS: Maintain pressure on the high-pressure fuel supply line to keep the olives in contact with the fuel injectors and the fuel rail cones while installing unions. / Do not allow the unions to hit the olive ends of the high-pressure fuel supply line as this may damage the ends of the high-pressure fuel supply line and allow foreign matter to enter the fuel injection system. / Only tighten the unions finger-tight at this stage. / NOTE: Remove and discard the blanking caps.** — Loosely install the **new** high-pressure fuel rail supply line.
3. **CAUTIONS:** (same as step 2) — **NOTE: Remove and discard the blanking caps.** — Loosely install the **new** high-pressure fuel supply lines.
4. Secure the fuel rail:
   * **Stage 1: Tighten the bolts to 8 Nm (6 lb.ft).**
   * **Stage 2: Tighten the bolts to 23 Nm (17 lb.ft).** (p. 518)
   * *(The section torque table, p. 475, prints this Stage 1 as "8 Nm / 16 lb-ft" — see flagged spot [F1](#flagged-source-spots).)*
5. Secure the high-pressure fuel supply lines:
   * **Stage 1: Tighten the unions to 5 Nm (4 lb.ft).**
   * **Stage 2: Tighten the unions to 35 Nm (26 lb.ft).**
6. Secure the high-pressure fuel rail supply line:
   * **Stage 1: Tighten the unions to 5 Nm (4 lb.ft).**
   * **Stage 2: Tighten the unions to 35 Nm (26 lb.ft).**
7. **Tighten to 10 Nm (7 lb.ft).** *(no descriptive text printed in source — by the section torque table, p. 475, the 10 Nm (7 lb.ft) figure applies to the high-pressure fuel supply line bracket bolts)*
8. Install the intake manifold (§303-01).
9. Connect the FRP sensor electrical connector.
10. **NOTE: Remove and discard the blanking caps.** — Connect the fuel return line.
11. Install the engine cover (§501-05).
12. Connect the battery ground cable (§414-01).
13. **Carry out a fuel system leak test using the Land Rover approved diagnostic system.** (p. 519)

---

## Part 2 — §303-04B Fuel Charging and Controls — Turbocharger (pp. 520–538 of 1212)

### Description and Operation (pp. 521–523)

The turbocharger is a **variable-vane (VGT) unit** fitted to the exhaust manifold — there is **no wastegate**. The guide vanes open progressively with engine speed: at low speed they close to raise gas velocity into the turbine (more boost), at moderate speed they open to maintain velocity, at maximum speed they are almost fully open (p. 522).

* A **Direct Current (DC) rotary actuator motor** operates a drive shaft connected to the vanes by an **actuating lever**; a feedback signal at the end of the drive shaft reports the angular vane position to the ECM (p. 522).
* **Fail-safe:** if a control fault occurs, **the vanes default to the fully open position to produce minimum boost**; the ECM detects stepper-motor malfunctions and generates DTCs (p. 522).
* A **barometric pressure sensor located in the ECM** protects the turbocharger at altitude by opening the vanes further to limit turbine wheel speed (the "altitude margin") (p. 523).
* **Turbocharger lubrication:** steady flow of clean oil lubricates the spindle and bearings and cools the centre housing; free oil flow through and unrestricted return to the sump are imperative, and oil must be replenished at regular service intervals with the recommended quality and quantity (p. 523).

Torque specification table: WSM p. 520 of 1212 — transcribed in [11 — Torques and Capacities, §303-04B](11-torques-and-capacities.md).

### Diagnosis and Testing (pp. 524–529)

**WARNINGS** (p. 524, verbatim — these are the actuator/handling cautions for diagnosis):

> * **The following tests may involve working in close proximity to hot components. Make sure adequate protection is used. Failure to follow this instruction may result in personal injury.**
> * **The turbocharger can continue to rotate after the engine has stopped. Do not attempt to check the turbocharger until one minute has elapsed since the engine was switched off. Failure to follow this instruction may result in personal injury.**

1. Verify the customer concern.
2. Visually inspect for obvious mechanical or electrical faults.

**Visual inspection chart** (p. 524): *Mechanical* — intake air system; hose(s)/hose connections; turbocharger; general engine condition. *Electrical* — circuit(s); electrical connections and harnesses; **turbocharger actuator**; engine control module (ECM).

3. If an obvious cause is found, correct it before proceeding.
4. Retrieve DTCs with the approved diagnostic system or scan tool before using the symptom chart or DTC index; **clear all DTCs following rectification.**

**Symptom chart** (p. 524):

| Symptom | Possible source | Action (condensed, all checks retained) |
|---|---|---|
| Poor performance (off-boost) | Low/contaminated fuel; restricted intake air system; general engine condition; ECM failure | Check fuel level and condition: **draw off approximately 1 ltr (2.11 pints) of fuel and allow to stand for 1 minute** — any separation indicates water or other liquid in the fuel. Check intake air system for restriction. Check engine condition, compressions etc. if a mechanical fault is indicated. Check for DTCs indicating a module fault. |
| No boost | Electrical connections and harnesses; restricted intake air system; charge air cooler restricted/leaking; **turbocharger actuator failure**; turbocharger failure; ECM failure | Check electrical connections and harnesses. Check intake air system for restriction/leakage. **Check the turbocharger actuator and circuits** (refer to electrical guides). Check the turbocharger for wear: disconnect the intake and outlet pipework and **turn the turbocharger by hand — any roughness indicates a fault**; check up-and-down movement in the shaft — **excessive movement indicates a fault**; if in doubt compare with a new turbocharger. Check for DTCs indicating an actuator or module fault. |
| No boost/excessive noise | Turbocharger failure | Disconnect intake and outlet pipework and turn the turbocharger by hand (roughness = fault); check shaft movement (excessive = fault); compare with a new turbocharger if in doubt. |

**DTC index** (pp. 525–529): turbocharger-related codes and their actions include —

* **P0045xx / P0046xx** turbocharger boost control solenoid circuit faults — check the turbocharger control solenoid and circuits; **install a new turbocharger if necessary** (the actuator/solenoid is not serviced separately).
* **P023400** turbocharger A over boost condition / **P029900** turbocharger A under boost condition — check turbocharger and circuits; **check turbocharger operation, check for sticking turbocharger vanes etc.; install a new turbocharger if necessary.**
* **P0235xx** turbocharger boost sensor circuit — the boost/MAP sensor is part of the MAPT sensor; check MAPT sensor and circuit; install a new MAPT sensor if necessary (§303-14).
* **P256234 / P256272 / P256372 / P256373** boost control position sensor A circuit faults — including **"actuator stuck open"** and **"actuator stuck closed"** range/performance codes — check turbocharger sensor and circuit; **install a new turbocharger if necessary.**
* **P006900** MAP/barometric correlation — function check with a data logger: with ignition on, engine NOT running, barometric and manifold readings should both be approximately atmospheric; one reading significantly off indicates a sensor fault (install a new MAPT sensor if necessary).
* Scan-tool note (p. 525): generic tools may read only 5-digit codes — match them to the first 5 digits of the 7-digit code.

### Turbocharger — Removal and Installation (pp. 531–538 of 1212)

No special tools. Removal is done from below with the vehicle raised; the catalytic converter is released in the same sequence.

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle (§100-02).
2. Remove the air cleaner outlet pipe (§303-12).
3. Disconnect the charge air cooler inlet hose — release the clip.
4. **Disconnect the turbocharger electrical connector** (the VGT actuator connector — do not lever or probe the actuator itself; the unit defaults to open-vane/minimum boost on any control fault, p. 522).
5. Remove the turbocharger heat shield — remove the 5 bolts.
6. **Remove and discard the 4 nuts** from the catalytic converter (p. 532).
7. **Remove and discard the 4 studs** from the catalytic converter.
8. Release the catalytic converter — **remove and discard the 2 nuts.**
9. Release the catalytic converter — **loosen the 4 bolts.**
10. Remove the catalytic converter bracket — remove the bolt.
11. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Disconnect the turbocharger oil supply pipe: **remove the banjo bolt; remove and discard the sealing washers** (p. 533).
12. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Release the turbocharger oil return tube: remove the 2 bolts; **remove and discard the gasket.**
13. **Remove and discard the 3 turbocharger nuts.** — **CAUTION: Make sure that all openings are sealed.** *(printed as such in source)*
14. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Remove the turbocharger: **remove and discard the stud; remove and discard the gasket** (p. 534).
15. **NOTE: Do not disassemble further if the component is removed for access only.** — Remove the turbocharger inlet duct — remove the 2 bolts.

**Installation**

1. Install the turbocharger inlet duct — **tighten to 23 Nm (17 lb.ft).**
2. **NOTE: Remove and discard the blanking caps.** — Install the turbocharger: **install a new gasket; install new studs.**
3. Install **new** turbocharger nuts — **tighten the nut to 23 Nm (17 lb.ft).** (p. 535)
4. **NOTE: Remove and discard the blanking caps.** — Secure the turbocharger oil return tube: **install a new gasket; tighten the bolts to 10 Nm (7 lb.ft).**
5. **NOTE: Remove and discard the blanking caps.** — Connect the turbocharger oil supply pipe: **install new sealing washers; tighten the banjo bolt to 35 Nm (26 lb.ft).**
6. Install the catalytic converter bracket — loosely install the bolt.
7. Install 4 **new** studs to the catalytic converter.
8. Install 4 **new** nuts to the catalytic converter — **tighten to 45 Nm (33 lb.ft).**
9. **Tighten to 30 Nm (22 lb.ft).** *(catalytic converter lower mounting bracket bolts — no descriptive text printed in source, p. 536)*
10. **Tighten to 30 Nm (22 lb.ft).** *(front muffler to catalytic converter nuts — no descriptive text printed in source)*
11. Install new nuts — **tighten to 30 Nm (22 lb.ft).**
12. **Tighten to 20 Nm (15 lb.ft).** *(turbocharger mounting bracket bolt — no descriptive text printed in source)*
13. Install the turbocharger heat shield — **tighten to 10 Nm (7 lb.ft).**
14. Connect the turbocharger electrical connector.
15. **Tighten to 3 Nm (2 lb.ft).** *(turbocharger to charge air cooler clip — no descriptive text printed in source, p. 537)*
16. Install the air cleaner outlet pipe (§303-12).

---

## Part 3 — §309 Exhaust System (pp. 782–792 of 1212)

### Overview (Description and Operation, pp. 783–785)

Stainless steel, three sections: front (with catalytic converter), centre (with centre muffler), rear (with rear muffler). Mounted on three rubbers on welded hanger bars. The front section flange attaches to the turbocharger on **4 off M10 studs/nuts**, with a location bracket from the rear two studs back to the manifold; the catalyst mounts to the engine via **2 off M8 bolts**. Rear-of-catalyst joint: flared outlet into the centre section, loose flange on 2 M10 studs secured with 2 M10 nuts; centre-to-rear joint: flange joint on 3 M10 studs/nuts (pp. 784–785). *(The component-location tables print the centre muffler as "Canter muffler" — printed as such in source, p. 783.)* Full dimension/constructor data in [11 — Torques and Capacities, §309](11-torques-and-capacities.md).

Torque specification table: WSM p. 782 of 1212 — transcribed in [11](11-torques-and-capacities.md).

### Catalytic Converter — Removal and Installation (pp. 786–790 of 1212)

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle (§100-02).
2. Remove the turbocharger heat shield — remove the 5 bolts.
3. Remove the catalytic converter heat shield — remove the 2 bolts.
4. **Remove and discard the 4 nuts** from the catalytic converter.
5. **Remove and discard the 4 studs** from the catalytic converter (p. 787).
6. **NOTE: Left-hand side shown, right-hand side similar.** — Remove the chassis cross member — remove the 8 bolts.
7. Remove the front driveshaft (§205-01).
8. Release the catalytic converter — **remove and discard the 2 nuts.**
9. Remove the catalytic converter — remove the 4 bolts.

**Installation**

1. Install the catalytic converter — loosely install the bolts.
2. Secure the catalytic converter — loosely install the **new** nuts.
3. Install 4 **new** studs to the catalytic converter.
4. Install 4 **new** nuts to the catalytic converter — **tighten to 45 Nm (33 lb.ft).** (p. 788)
5. Install the catalytic converter heat shield — **tighten to 10 Nm (7 lb.ft).**
6. Install the turbocharger heat shield — **tighten to 10 Nm (7 lb.ft).**
7. **Tighten to 30 Nm (22 lb.ft).** *(catalytic converter lower bracket bolts — no descriptive text printed in source, p. 789)*
8. **Tighten to 30 Nm (22 lb.ft).** *(no descriptive text printed in source)*
9. **Tighten to 30 Nm (22 lb.ft).** *(no descriptive text printed in source)*
10. Install the front driveshaft (§205-01).
11. **NOTE: Left-hand side shown, right-hand side similar.** — Install the chassis cross member — **tighten to 85 Nm (63 lb.ft).** (p. 790)

### Front Muffler — Removal and Installation (pp. 791–792 of 1212)

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle.
2. Release the front muffler from the catalytic converter — **remove and discard the 2 nuts.**
3. Release the front muffler from the tail pipe — **remove and discard the 3 nuts; remove and discard the gasket.**
4. Remove the intermediate pipe and muffler.

**Installation**

1. **NOTES: Install a new gasket. / Install new nuts.** — To install, reverse the removal procedure — **tighten to 30 Nm (22 lb.ft).** (p. 792)
2. **NOTE: Install new nuts.** — **Tighten to 30 Nm (22 lb.ft).**

*(The source prints the installation as two steps; the fastener groups are the catalytic-converter joint nuts and the tail-pipe joint nuts, both 30 Nm (22 lb.ft) — the same values as the §309 torque table.)*

---

## Part 4 — §310-00 Fuel System — General Procedures (pp. 793–798 of 1212)

### Diesel Filter Water Drain-Off (p. 793)

Standard low-pressure WARNINGS/CAUTIONS block (p. 793 — with "The spilling of fuel is unavoidable…" as its first warning; see above).

1. Drain the fuel filter element:
   * Attach a suitable drain tube to the fuel filter water drain off port.
   * **Loosen the water drain off port one complete turn** and allow the fuel to drain into a container.
   * Tighten the water drain off port.
   * Remove the drain tube.
   * Remove the container.
2. Bleed the fuel system — refer to Low-Pressure Fuel System Bleeding (§310-00, pp. 795–796) below.

### Fuel Tank Draining (p. 794)

Dedicated **fire-extinguisher WARNING** (p. 794, verbatim above).

1. Remove battery cover.
2. **Disconnect both leads from battery, earth lead first.**
3. **WARNING: Fuel vapour is highly flammable and in contained spaces is also explosive and toxic. Always have a fire extinguisher containing FOAM, CO2, GAS OR POWDER close at hand when handling or draining fuel.** — Using a **fuel recovery appliance**, drain the fuel from the tank into a **sealed container**; follow the manufacturer's instructions for the connection and safe use of the appliance.
4. Remove filler cap and insert hose into filler neck.
5. **Connect bowser earth line.** Drain fuel.
6. Connect battery leads.
7. Fit battery cover.

### Low-Pressure Fuel System Bleeding (pp. 795–796)

Standard low-pressure WARNINGS/CAUTIONS block (p. 795), including "After carrying out repairs, the fuel system must be checked visually for leaks."

**Special tool:** Hand pressure pump — **310-110**.

1. Disconnect the fuel injection pump supply line — refer to Quick Release Coupling (§310-00, pp. 797–798) below. Position an absorbent cloth to collect any fluid spillage.
2. Install the special tool (310-110). **Operate the hand pressure pump special tool until fuel starts to flow through the clear plastic pipe and the special tool becomes firm.**
3. Remove the special tool.
4. Connect the fuel injection pump supply line (Quick Release Coupling, §310-00). Remove the absorbent cloth.

### Quick Release Coupling (pp. 797–798)

Standard low-pressure WARNINGS/CAUTIONS block (p. 797), including the visual-leak-check warning.

1. Disconnect the fuel line quick release coupling — **push the fuel line quick release buttons and pull the 2 halves of the fuel line to disconnect.** (p. 797)
2. Connect the fuel line quick release coupling — **CAUTION: Make sure the fuel line quick release coupling clicks into place when connecting the fuel line. To make sure that the quick release coupling is fully seated pull on the 2 halves of the fuel line.** (p. 798)

---

## Part 5 — §310-01 Fuel Tank and Lines (pp. 799–815 of 1212)

### Overview (Description and Operation, pp. 800–803)

Depression-type low-pressure system: the lift/transfer pump is integral to the engine-mounted injection pump, inlet pressure **−30 to −20 kPa**. Return flow goes to the filter; a **thermostatic diverter valve (fully closed at 45 °C)** routes warmed return through the filter to prevent waxing, or back to the tank when open. Filler in the RH rear quarter panel behind an electrically-released flap; ratchet cap relieves at **≈0.12 to 0.13 bar (1.8 to 2.0 lbf/in²)** pressure and **≈0.04 bar (0.7 lbf/in²)** vacuum *(the source prints the unit as "lbf.in!" — fraction glyph missing in the text dump; see flagged spot [F4](#flagged-source-spots))* (p. 801). Tank: HDPE, rear underside between chassis longitudinals, cradle on six screws, sealed with the only internal access via the pump module flange aperture; heat shield on two scrivets (p. 801). Capacities: **90 = 56 litres (13.2 gallons); 110 = 70 litres (16.2 gallons)** — this vehicle (110): 70 L. Filter: **replaceable twist-on canister, service interval 24,000 miles** (may need reducing for poor-quality fuel markets), water drained via a screw-in cap; filter screwed to the back plate by 2 M8 bolts; a protection cover is fixed to the back cover using a **"turn fastener"** *(fraction missing in source — likely a ¼-turn fastener; see flagged spot [F5](#flagged-source-spots))* (p. 802). Full data in [11 — Torques and Capacities, §310-01](11-torques-and-capacities.md).

Torque specification table: WSM p. 799 of 1212 — transcribed in [11](11-torques-and-capacities.md) (fuel level sender locking ring 35 Nm/26 lb-ft; fuel tank support bracket bolts 45 Nm/33 lb-ft; nuts 25 Nm/18 lb-ft).

### Fuel Cooler — Removal and Installation (pp. 804–805 of 1212)

Standard low-pressure WARNINGS/CAUTIONS block (p. 804). The cooler uses engine coolant to cool fuel returning to the tank; four quick-fit connections (fuel in/out, coolant feed/return) (p. 803).

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle.
2. **Drain the cooling system** (§303-03 General Procedures).
3. **CAUTIONS: Make sure that all openings are sealed. Use new blanking caps. / Fluid loss is unavoidable, use a suitable container to collect any fluid loss.** — Disconnect the 2 fuel lines (p. 805).
4. Release the fuel return line from the clip.
5. Remove the fuel cooler — remove the 2 bolts.

**Installation**

1. Install the fuel cooler — **tighten the bolts to 23 Nm (17 lb.ft).**
2. Secure the fuel return line in the clip.
3. **NOTE: Remove and discard the blanking caps.** — Connect the fuel lines.
4. Bleed the fuel system — Low-Pressure Fuel System Bleeding, §310-00, pp. 795–796 above.
5. Fill and bleed the cooling system (§303-03).

### Fuel Filter — Removal and Installation (pp. 806–807 of 1212)

Standard low-pressure WARNINGS/CAUTIONS block (p. 806).

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle.
2. Remove the fuel filter cover — loosen the clip. *(A CAUTION begins here in the source and is interrupted by the page break — see flagged spot [F6](#flagged-source-spots).)*
3. **CAUTION: Make sure that the area around the component is clean and free of foreign material.** — Remove the fuel filter: position a container to collect the fluid spillage.

**Installation**

1. **CAUTION: Clean the component mating faces.** — Install the fuel filter; remove the container.
2. Install the fuel filter cover — tighten the clip.
3. Bleed the fuel system — Low-Pressure Fuel System Bleeding, §310-00, pp. 795–796 above.

*(The filter is retained by a clip and its cover — no torque value is given for the filter in the source. For the routine service sequence see [03 — Step-by-Step Service Guides](03-step-by-step-service-guides.md).)*

### Fuel Level Sender — Removal and Installation (pp. 808–809 of 1212)

Standard low-pressure WARNINGS/CAUTIONS block (p. 808).

**Special tool:** Wrench, Fuel tank — **310-118**.

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle.
2. Disconnect the battery ground cable (§414-01).
3. Remove the fuel tank (Fuel Tank R&I, §310-01, pp. 810–814 — below).
4. Remove the fuel level sender: **using the special tool (310-118), remove the locking ring; remove and discard the seal.** (p. 809)

**Installation**

1. **NOTE: Clean the component mating faces.** — Install the fuel level sender: **install a new seal; using the special tool, tighten the locking ring to 35 Nm (26 lb.ft).**
2. Install the fuel tank (below).
3. Connect the battery ground cable (§414-01).

### Fuel Tank — Removal and Installation (pp. 810–814 of 1212)

Standard low-pressure WARNINGS/CAUTIONS block (p. 810).

**Special tools**

| Tool | Number |
|---|---|
| Powertrain assembly jack | HTJ-1200-02 |
| Wrench, Fuel tank | 310-118 |

**Removal**

1. **WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.** — Raise and support the vehicle.
2. Disconnect the battery ground cable (§414-01).
3. **WARNING: The spilling of fuel is unavoidable during this operation. Make sure that all necessary precautions are taken to prevent fire and explosion.** — **Drain the fuel tank** — Fuel Tank Draining, §310-00, p. 794 above.
4. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Disconnect the fuel tank filler pipe — loosen the clip.
5. Release the fuel tank vent line — release from the clip; **cut the cable tie** (p. 811).
6. Using the special tool (HTJ-1200-02 powertrain assembly jack), **support the fuel tank**.
7. Lower the fuel tank — remove the 2 bolts; remove the 2 nuts.
8. **CAUTION: Make sure that all openings are sealed. Use new blanking caps.** — Disconnect the fuel filler pipe breather hose — release the clip.
9. **CAUTION: Make sure that all openings are sealed. Use new blanking caps. / NOTE: Note the fitted position of fuel lines.** — Remove the fuel tank and the fuel tank support bracket — disconnect the 2 fuel lines; disconnect the electrical connector (p. 812).
10. **NOTE: Do not disassemble further if the component is removed for access only.** — Remove the fuel tank heat shield — remove the 3 clips.
11. Remove the fuel tank vent line — release the clip.
12. Remove the fuel level sender — using the special tool (310-118), remove the locking ring; remove and discard the seal.

**Installation**

1. **NOTE: Clean the component mating faces.** — Install the fuel level sender: install a new seal; **using the special tool, tighten the locking ring to 35 Nm (26 lb.ft).**
2. Install the fuel tank vent line — secure with the clip.
3. Install the fuel tank heat shield — install the 3 clips.
4. **NOTE: Remove and discard the blanking caps.** — Using the special tool, raise the fuel tank and the fuel tank support bracket — connect the 2 fuel lines; connect the electrical connector.
5. Connect the fuel filler pipe breather hose — secure with the clip.
6. Using the special tool, install the fuel tank and the fuel tank support bracket:
   * **Tighten the bolts to 45 Nm (33 lb.ft).**
   * **Tighten the nuts to 25 Nm (18 lb.ft).** (p. 813)
7. Secure the fuel tank vent line — secure in the clip; **secure with a suitable cable tie** *(printed "a suitable cable tie ." in source)*.
8. Connect the fuel tank filler pipe — tighten the clip.
9. **WARNING: The spilling of fuel is unavoidable during this operation. Make sure that all necessary precautions are taken to prevent fire and explosion.** — Refill the fuel tank.
10. Connect the battery ground cable (§414-01).

### Fuel Tank Filler Pipe — Removal and Installation (p. 815 of 1212)

*(No WARNINGS block is printed in this procedure in the source — the tank must already have been drained per its step 1.)*

**Removal**

1. **Drain fuel tank** — Fuel Tank Draining, §310-00, p. 794 above.
2. Loosen clip securing breather hose to fuel filler neck and release hose.
3. Loosen clip securing fuel filler hose to neck and release hose.
4. Remove screw and release earth lead from filler neck.
5. Remove grommet securing filler neck to body.
6. Remove filler neck from body.

**Installation**

1. Fit filler neck to body.
2. **Coat rubber grommet with soap solution.**
3. Fit rubber grommet securing filler neck to body.
4. Connect earth lead and tighten screw.
5. Connect filler hose to neck and tighten clip.
6. Fit breather hose to filler neck and secure with clip.

---

## Special tools — summary

| Tool number | Tool | Used in |
|---|---|---|
| 303-679 | Remover/Installer, Crankshaft Oil Seal | Fuel Injection Pump R&I (p. 501) |
| 303-1151 | Locking Tool, Fuel Pump Sprocket | Fuel Injection Pump R&I (p. 501) |
| 303-1149 | Remover, Crankshaft Damper Pulley | Fuel Injection Pump R&I (p. 501) |
| 303-1333 | Remover, Fuel Pump | Fuel Injection Pump R&I (p. 501) |
| 310-110 | Hand pressure pump | Low-Pressure Fuel System Bleeding (p. 795) |
| 310-118 | Wrench, Fuel tank | Fuel Level Sender / Fuel Tank R&I (pp. 808, 810) |
| HTJ-1200-02 | Powertrain assembly jack | Fuel Tank R&I (p. 810) |

General equipment: **pneumatic vacuum gun** (Fuel Injection Component Cleaning, Fuel Injector, Fuel Rail, Fuel Metering Valve procedures).

## Diagnostic-system requirements (procedures that need the Land Rover approved diagnostic system)

* Fuel Injector: leak test + **fuel injector calibration procedure** (16-digit code entry) — p. 500.
* Fuel Injection Pump: **fuel injection pump learn procedure** — p. 507.
* Fuel Metering Valve: **pump learn procedure (set-up and configuration section)** — p. 511.
* Fuel Pressure Relief Valve / Fuel Rail: **fuel system leak test** — pp. 514, 519.
* §310-00/§310-01: visual leak check after all repairs — pp. 795–798, 804–814.

## Related sections

| WSM section | Subject | In this documentation set |
|---|---|---|
| §303-04A/§303-04B/§309/§310-01 Specification | Torque and general spec tables | [11 — Torques and Capacities](11-torques-and-capacities.md) |
| §303-01 In-vehicle Repair | Intake manifold, exhaust manifold | [01 — WSM Index](01-workshop-manual-index.md) |
| §303-03 Engine Cooling | Cooling system drain/fill/bleed (pump + cooler R&I) | [03 — Service Guides](03-step-by-step-service-guides.md) |
| §303-05 Accessory Drive | Component bracket (pump R&I) | [01 — WSM Index](01-workshop-manual-index.md) |
| §303-12 Intake Air | Air cleaner outlet pipe, charge air cooler | [01 — WSM Index](01-workshop-manual-index.md) |
| §303-14 Electronic Engine Controls | MAPT/FRP sensors, ECM | [07 — Electrical](07-electrical-wiring.md) |
| §414-01 | Battery disconnect/connect | [05 — General Info and Safety](05-general-information-and-safety.md) |
| DTC indices (§303-04A pp. 486–494, §303-04B pp. 525–529) | Fault-code diagnostics | [04 — Troubleshooting Guide](04-troubleshooting-guide.md) |

---

## Flagged source spots

The text extraction (`pdftotext`) of WSM-8935 interleaves page numbers with step text and drops a few glyphs. Every affected spot is listed here; none is silently corrected in the procedures above. Unlike doc 14, no image extracts are attached — this document was written under a single-file constraint and the spots are flagged in text only.

* **[F1] Fuel rail-to-cylinder-head Stage 1: "8 Nm / 16 lb-ft" vs "8 Nm (6 lb.ft)"** — WSM p. 475 (spec table) vs p. 518 (Fuel Rail installation step 4). The spec table prints Stage 1 as 8 Nm / **16** lb-ft, the procedure as 8 Nm (**6** lb.ft). Both transcribed as printed. The Nm value (8) is consistent; 8 Nm is approximately 6 lb-ft, so the spec table's imperial figure appears to be the misprint — the Specification block is normally authoritative, but here the procedure figure is the arithmetically consistent one. Also flagged in [11 — Torques and Capacities](11-torques-and-capacities.md).
* **[F2] Torque-only steps with no descriptive text** — several installation steps print only their torque line: Fuel Rail install step 7 (10 Nm (7 lb.ft), p. 518); Turbocharger install steps 9, 10, 11, 12 and 15 (pp. 536–537); Catalytic Converter install steps 7, 8, 9 (p. 789). The bracket/nut/clip attributions shown in this document for the turbocharger steps are inferred from the section torque table and removal sequence — treat them as inference, not source text. (Same defect class as the MT82/LT230 steps flagged in doc 14.)
* **[F3] Page-number interleaving in step text** — the dump prints e.g. "4. ofCAUTION: 1212Make sure that the fuel injector clamp is…" (p. 499), "502 of CAUTION: 1212…" (p. 502), "5104.of 1212" (p. 510): the page number "N of 1212" is spliced mid-step. These are extraction artifacts; step numbering and content are unaffected and were reconstructed normally.
* **[F4] "lbf.in!" unit** — the filler-cap valve pressures (p. 801) print as "1.8 to 2.0 lbf.in!" and "0.7 lbf.in!": the "²" superscript glyph is missing from the text layer. Transcribed here as lbf/in². Already flagged in [11](11-torques-and-capacities.md).
* **[F5] 'Quarter-turn fastener'** — the fuel filter protection cover description (p. 802) prints "using a \" turn fastener": the fraction (likely ¼) is lost in the text dump. Transcribed as "(fraction missing in source)".
* **[F6] Interrupted CAUTION, fuel filter removal step 2** — p. 806: step 2 ends "Loosen the clip." followed by the start of a CAUTION that is cut by the page break; step 3 re-opens with "CAUTION: Make sure that the area around the component is clean and free of foreign material." The caution text belonging to step 2 is not recoverable from the dump (likely identical to the step 3 caution, but that is inference).
* **[F7] "Canter muffler"** — the §309 component-location tables (p. 783) print the centre muffler as "Canter muffler". Printed as such in source; read "centre muffler" per the Overview (p. 784).
* **[F8] "Make sure no damage to the fuel rail the mating faces occurs"** — Fuel Pressure Relief Valve steps (p. 513) print this doubled article ("rail the mating faces"). Printed as such in source (read: the fuel rail mating faces).
* **[F9] §310-01 torque table caption** — p. 799: the table header line prints as "Fuel Tank and Lines - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma -" with the "Torque Specifications" caption lost in the dump; the table body (3 rows) is complete and matches [11](11-torques-and-capacities.md).
* **[F10] Front Muffler installation** — p. 792 prints the installation as two near-duplicate steps ("To install, reverse the removal procedure. Tighten to 30 Nm (22 lb.ft)." / "Tighten to 30 Nm (22 lb.ft)."); the intended groups (2 converter nuts, 3 tail-pipe nuts) are both 30 Nm (22 lb.ft) per the §309 torque table. Transcribed as printed.
