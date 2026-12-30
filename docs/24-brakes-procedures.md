# Brakes — procedures (WSM §206, all subsections)

This document gives the full repair-procedure depth for the brake system of the Defender 110 Station Wagon (2010 MY, 2.4L Puma, VIN SALLDHMS8AA790935): bleeding, front and rear disc brakes, the transfer-box parking brake, hydraulic and power actuation, and ABS/traction control. Everything below is extracted directly from the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)** — §206 Brake System, **pp. 151–208 of 1212**. Page citations ("p. N") are the manual's printed "N of 1212" page numbers.

**How to read this document**

* All torque values, wear limits, fluid specifications and step sequences are reproduced **verbatim** — metric and imperial exactly as printed, decimal commas and typos included ("printed as such in source"). Nothing is converted, rounded or supplied from memory.
* Numbered steps are condensed from the WSM but **every torque value, tightening stage and special tool number is kept**; steps that only refer to an illustration are kept as short callouts (e.g. *Remove the 2 nuts.*). The WSM illustrations are graphics and cannot be reproduced as text — callouts refer to the figures on the cited page.
* **Specification tables are not duplicated here.** Disc/pad dimensions and wear limits, brake fluid specification, PRV data and the §206-00/§206-07 torque tables are in [11 — Torques and capacities](11-torques-and-capacities.md) (sections "206-00", "206-07" and "Key procedure torques — brake system"); this document cross-references them and keeps only the values that appear inside procedure steps.
* The **4-year renewal rule** for safety-critical brake hydraulics — all hydraulic brake caliper fluid seals, flexible brake hoses and brake servo filter renewed at 48,000 mile intervals or every four years, whichever is earlier, with master cylinder and caliper working surfaces examined — is in [02 — Maintenance schedule](02-maintenance-schedule.md). It applies directly to the caliper seal work in §206-03 and the master cylinder overhaul in §206-06 below.
* Spots where the text extraction of the WSM is illegible or ambiguous are flagged **in place** as "(illegible in source…)" or "(printed as such in source)" and collected in [Flagged source spots](#flagged-source-spots) below.
* Where the WSM distinguishes 90 / 110 / 130 models, this vehicle is a **110**: the 110/130 values apply (ventilated front discs 24 mm, rear discs 298 mm × 14.1 mm). The manual notes pressure reducing valves are **not fitted to all 110 specifications** (p. 151).

**Safety**

* Safety-critical brake repairs should be carried out by a Land Rover Dealer — see [05 — General information and safety](05-general-information-and-safety.md).
* §206 contains **no dedicated brake-dust/asbestos hazard warning block**. The only related statements in the source are the pad material specifications ("Ferodo 3440 non asbestos" front/rear, "Ferodo 3611 non asbestos" parking brake, p. 151) and the maintenance instruction "Using brake cleaner, remove excessive deposits of brake dust from pads, calipers and disc shields" (WSM p. 67, §100-03). The fluid-handling warnings that §206 does print are reproduced verbatim under [206-00 — Brake system bleeding](#20600--brake-system-bleeding-general-procedures-pp-162163) below and apply to every procedure in this document.
* Caliper halves must not be separated (WARNING, p. 167).

**Related sections** (cross-references used throughout)

| WSM section | Subject | In this documentation set |
|---|---|---|
| 206-00 Specification | Fluid, disc/pad limits, torque table | [11 — Torques](11-torques-and-capacities.md) §206-00 |
| 204-01 / 204-02 | Front / rear hub removal (prerequisite for disc R&I) | [01 — WSM Index](01-workshop-manual-index.md) |
| 414-01 | Battery disconnect/connect | [01 — WSM Index](01-workshop-manual-index.md) |
| 417-01 | Stoplamp switch R&I (pedal bracket prerequisite) | [01 — WSM Index](01-workshop-manual-index.md) |
| 100-03 p. 67 | Brake dust cleaning, pad/disc service checks | [02 — Maintenance schedule](02-maintenance-schedule.md) |

---

## Special tools used in §206

§206 has no consolidated "Special Service Tools" list page; tools are named inside the procedures. The complete set:

| Tool | Used for | Page |
|---|---|---|
| **LRT-70-500** piston clamp | Pressing caliper pistons back (front pads, step 7); clamping inboard pistons and pressing home wiper seal retainers and pistons during caliper overhaul (steps 15, 22) | pp. 165, 167–168 |
| Pressure fill/bleed equipment, **max 4.5 bar (65 lb/in² — printed "65lb/in.", illegible superscript)** | Pressure bleeding | p. 162 |
| Dial indicator (DTI) | Disc run-out check, max 0.15 mm (0.006 in) | pp. 164, 170 |
| Soft jaws + suitable vice; suitable grips (pliers); small screwdriver with end rounded and polished; blunt screwdriver; suitable piece of wood; brake hose clamp; glass receptacle + bleed hose + wrench | Master cylinder overhaul; caliper overhaul; bleeding | pp. 162, 167–168, 182–184 |

No other special tools are specified for §206 procedures; everything else is standard workshop equipment.

---

## 206-00 — Brake System: General Information (pp. 151–163)

### Specification (pp. 151–152) — cross-reference

* **Brake hydraulic fluid:** SHELL DONAX YB DOT4 ESL FLUID. CAUTION (verbatim, p. 151): "*If the above fluid is not available, use a low viscosity DOT 4 brake fluid meeting ISO 4925 Class 6 and Land Rover LRES22BF03 requirements.*"
* Full general specification — calipers (AP Lockheed, four opposed pistons, hydraulic self-adjusting), disc diameters/thicknesses/wear limits/run-out, pad areas and minimum thickness (3 mm / 0.12 in), parking brake drum (254 mm / 10.0 in internal diameter, 70 mm / 2.75 in width), master cylinder (Lucas, tandem, 25.4 mm / 1.0 in diameter), booster (LSC 80), PRV cut-in data — see [11 — Torques](11-torques-and-capacities.md) §206-00. (Superscripts lost in extraction: pad/swept areas print as "58 cm! (9.0 in!)" etc. — cm²/in².)
* Torque table pp. 151–152 (brake pipe unions 15 Nm/11 lbf-ft; caliper to swivel pin housing 82 Nm/60; disc bolts 73 Nm/54 with Loctite 270; drum screw 8 Nm/6 — 25 Nm/18 if refitting old screws; drum adjuster bolt 25 Nm/18; booster to pedal box 26 Nm/19; pedal box to bulkhead 25 Nm/18; master cylinder to booster 26 Nm/19) — see [11 — Torques](11-torques-and-capacities.md) §206-00. Values reappear inline in the procedures below.

### Description and operation (pp. 153–161) — condensed

* Hydraulic circuit: two separate, independent circuits; **primary circuit = rear calipers, secondary circuit = front calipers** (p. 153). Front brakes: four-piston calipers, ventilated discs standard on 110/130 (solid on 90; vented on 90 with heavy-duty chassis). Rear: four-piston calipers, solid discs (p. 153). The master cylinder description on p. 153 prints "four piston caliper disc brakes at the front and **two piston caliper** disc brakes at the rear" — printed as such in source; the Specification (p. 151) and caliper component figures (pp. 158–159) both show four opposed pistons per rear caliper.
* Tandem master cylinder fed by a divided fluid reservoir; rear section supplies the primary (rear) circuit, front section the secondary (front) circuit. Servo: lightweight, short, compact unit mounted between pedal and master cylinder, vacuum from a pump on the RH side of the cylinder block; on vacuum failure the two push rods act as a single rod and the brakes still function with more pedal effort (p. 154).
* Reservoir filler cap carries a fluid-loss switch wired to a fascia warning lamp — illuminates as a bulb check with ignition on, extinguishes when the engine is running and the handbrake released; fluid loss from a hydraulic failure illuminates it (p. 156).
* On 90 models a **pressure reducing valve (PRV)** on the RH bulkhead regulates rear-circuit pressure, failure by-pass type. NOTE: "In some countries, a pressure reducing valve may be fitted to 110 models to conform to legal requirements" (p. 157).
* From 02MY, rear brakes were modified for longer pad life in harsh environments: new rear calipers allow thicker friction material, pads have increased leading/trailing edge chamfers, and aerodynamic deflectors forward of the rear wheels protect the calipers from dirt ingress; "fitted to 90, **10** and 130 models" (p. 160 — "10" printed as such in source, i.e. 110).
* Parking brake: mechanical, cable-operated single drum brake on the transfer gearbox output shaft, completely independent of the main system (pp. 151, 153, 160–161).
* "The brake system should be drained and flushed at the recommended service intervals" (p. 156) — see [02 — Maintenance schedule](02-maintenance-schedule.md) for the 4-year renewal rule.
* Circuit diagrams (p. 157): primary circuit (A), secondary circuit (B), PRV (C), with LH/RH rear calipers via a T-connector, servo, master cylinder and reservoir, LH/RH front calipers.

### 206-00 — Brake System Bleeding (General Procedures, pp. 162–163)

**WARNING (verbatim, p. 162):** "Do not allow brake fluid to come into contact with eyes or skin."

**CAUTIONS (verbatim, p. 162):**

> Brake fluid can damage paintwork, if spilled wash off immediately with plenty of clean water.
>
> Use only correct grade of brake fluid. If an assembly fluid is required use ONLY brake fluid. Do NOT use mineral oil, i.e. engine oil etc.
>
> Thoroughly clean all brake calipers, pipes and fittings before commencing work on any part of the brake system. Failure to do so could cause foreign matter to enter the system and cause damage to seals and pistons which will seriously impair the efficiency of the brake system. To ensure the brake system efficiency is not impaired the following warnings must be adhered to :-
>
> DO NOT use any petroleum based cleaning fluids or any proprietary fluids containing petrol.
> DO NOT use brake fluid previously bled from the system.
> DO NOT flush the brake system with any fluid other than the recommended brake fluid. The brake system should be drained and flushed at the recommended service intervals. Cover all electrical terminals carefully to make absolutely certain that no fluid enters the terminals and plugs.
> Cover all electrical terminals carefully to make absolutely certain that no fluid enters the terminals and plugs.
> During bleed procedure, brake fluid level must not be allowed to fall below the MIN mark. Keep reservoir topped up to the MAX mark.
> To bleed the hydraulic circuits, four bleed nipples are provided, one at each caliper.

The WSM states no fixed caliper bleed order — the circuit bleed is repeated "for remaining calipers" without a sequence; four nipples, one per caliper (p. 162).

**1. Two methods remove air from the system: MANUAL BLEED PROCEDURE and PRESSURE BLEED PROCEDURE** (p. 162).

**2. Pressure bleed procedure (p. 162)**

1. Purpose designed equipment for pressure filling and bleeding of hydraulic systems may be used on Land Rover vehicles. The equipment manufacturer's instructions must be followed and **the pressure must not exceed 4.5 bar, 65 lb/in²** (printed "65lb/in." — superscript lost in extraction).

**3. Manual bleed procedure — equipment required (p. 162)**

1. Clean glass receptacle
2. Bleed hose
3. Wrench
4. Approx. **2 litres (3 pts) brake fluid**

**4. Master cylinder bleed (p. 162)**

1. Disconnect battery negative lead.
2. Depress brake pedal fully and slowly **5 times**.
3. Release pedal and wait **10 seconds**.
4. Repeat until firm resistance is felt at the pedal.

**5. Complete circuit bleed (pp. 162–163)**

1. Disconnect battery negative lead.
2. Fit bleed hose to caliper bleed screw.
3. Dip free end of bleed hose into brake fluid in bleed bottle.
4. Open bleed nipple.
5. Depress brake pedal fully several times until fluid is clear of air bubbles. *(Step text split by the page marker in the text dump: "162 of 5." / "1212Depress…", p. 162.)*
6. Keeping pedal fully depressed ("fully depresses" — printed as such in source), tighten bleed nipple, then release pedal.
7. Repeat procedure for remaining calipers.
8. Fit bleed screw protection caps.
9. Check/top-up fluid level when bleeding is complete.

Cross-ref: fluid specification and the approx. 2 L bleed quantity — [11 — Torques](11-torques-and-capacities.md) "Quick reference — fluids and capacities"; renewal/flush interval rule — [02 — Maintenance schedule](02-maintenance-schedule.md).

---

## 206-03 — Front Disc Brake (pp. 164–169)

### Brake Disc — Removal and Installation (p. 164)

*Special tools: none specified; dial indicator for installation.*

**Removal**

1. Remove hub assembly. *Refer to: Front Wheel Bearing and Wheel Hub (204-01 Front Suspension, R&I).*
2. Remove **5** hub to disc bolts.
3. NOTE: On 110/130 vehicles ventilated discs are fitted as standard. Tap disc to separate from hub.

**Installation**

1. Locate disc to hub.
2. Apply **Loctite 270** to disc bolts and tighten to **73 Nm (54 lbf-ft)**.
3. Check total disc run-out with a dial indicator — **must not exceed 0.15 mm (0.006 in; printed "0,15 mm")**. If necessary reposition disc.
4. Install hub assembly. *Refer to: Front Wheel Bearing and Wheel Hub (204-01).*
5. Disc reclamation.
6. NOTE: The disc **MUST BE renewed** if the minimum running thickness stamped on the disc is recorded. Check disc thickness; may be machined to a minimum thickness of **12 mm (0.47 in) — solid discs, 22 mm (0.90 in) — ventilated discs**. Machine equal amounts off each face.

### Brake Pads — Removal and Installation (pp. 165–166)

*Special tools: piston clamp **LRT-70-500**.*

**Removal**

1. Remove front road wheels.
2. Clean exterior of calipers.
3. Remove split pin from retaining pins.
4. Remove pad retaining pins and anti-rattle springs.
5. Remove brake pads.
6. Clean exposed parts of pistons using **new brake fluid**; wipe away excess with a lint free cloth.
7. Using piston clamp **LRT-70-500**, press each piston back into its bore. **Ensure that displaced brake fluid does not overflow from reservoir.**

**Installation**

1. Install brake pads. NOTE: ensure pads are correctly fitted, with leading edge chamfer fitted as shown (p. 165).
2. Install pad retaining pins and anti-rattle springs; secure with **new split pins**.
3. Apply brake pedal several times to locate pads.
4. Install road wheels, remove chassis stands and jack; tighten wheel nuts to **130 Nm (96 lbf-ft)**.
5. Check fluid reservoir; top up if necessary using correct grade of fluid. *Refer to: Specifications (206-00) — see [11 — Torques](11-torques-and-capacities.md).*

### Brake Caliper — Removal and Installation (pp. 167–169)

This WSM procedure folds the caliper overhaul (pistons and seals) into the removal sequence; seal renewal also satisfies the 4-year rule — [02 — Maintenance schedule](02-maintenance-schedule.md).

*Special tools: piston clamp **LRT-70-500**.*

**Removal**

1. Loosen front road wheel nuts.
2. **WARNING: Support on safety stands.** Raise front of vehicle.
3. Remove road wheel.
4. Remove split pins from pad retaining pins.
5. Remove brake pad retainers and springs.
6. Remove brake pads and shim if fitted.
7. Pull back brake hose shield.
8. Clamp brake hose using a suitable clamp.
9. Position container beneath brake caliper to collect spillage.
10. Loosen brake pipe union and disconnect from caliper.
11. Plug brake pipe and caliper connections.
12. Remove **2 bolts** securing caliper.
13. Remove brake caliper. **WARNING (verbatim): "Do not separate caliper halves."**
14. Clean outer surfaces of caliper using aerosol brake cleaner.
15. Using special tool **LRT-70-500**, clamp pistons in inboard half of caliper. Gently, **keeping fingers clear**, and with CAUTION, apply air pressure to the fluid inlet port to expel pistons. It is unlikely that pistons will expel at the same time — regulate rate with a suitable piece of wood between appropriate piston and caliper.
16. Finally remove pistons, identifying them with their respective bores.
17. Remove wiper seal retainer by inserting a blunt screwdriver between retainer and seal; pry retainer carefully from mouth of bore.
18. Taking care not to damage seal grooves, extract wiper seal and fluid seal.
19. Clean bores, pistons and seal grooves **using clean brake fluid only**. If caliper or pistons are corroded, or their condition is not perfect, **new parts must be fitted**.
20. Coat new fluid seal with brake fluid; ease seal into groove in bore **using only fingers**, ensuring it is properly seated. Fluid seal and groove are not the same in section, so when the seal is seated it feels raised to touch at the edge furthest away from the mouth of the bore.
21. Coat appropriate piston with brake fluid; insert squarely into bore **by hand only**. Do not tilt the piston during insertion; leave approximately **8 mm** projecting from bore.
22. Coat new wiper seal with brake fluid and fit to new seal retainer. Slide assembly, seal first, over the protruding piston and into bore recess. Use piston clamp to press home seal retainer and piston.
23. Clamp outboard pistons and carry out the same procedure for removing and fitting outboard pistons and seals.

**Installation**

1. Clean caliper to hub mating faces.
2. Position caliper to hub, install bolts and tighten to **82 Nm (60 lbf-ft)**.
3. Remove plugs from pipe to caliper connections and wipe.
4. Connect pipe to caliper; tighten union to **15 Nm (11 lbf-ft)**.
5. Apply a light film of grease to rear of brake pads.
6. Install pads to calipers. From 02MY, ensure pads are correctly fitted, with leading edge chamfer fitted as shown.
7. Install pad retainers and springs.
8. Install split pins to retainers.
9. Remove brake hose clamp. *(Page marker prints "1689.of 1212" here — extraction artifact.)*
10. Bleed brakes. *Refer to: Brake System Bleeding (206-00) above.*
11. Depress brake pedal to seat pads onto discs.
12. Install road wheels, remove axle stands and tighten nuts to **130 Nm (96 lbf-ft)**.

---

## 206-04 — Rear Disc Brake (p. 170)

### Brake Disc — Removal and Installation (p. 170)

*Special tools: none specified; dial indicator for installation.*

**Removal**

1. Remove rear wheel bearing and hub assembly. *Refer to: Wheel Bearing and Wheel Hub (204-02 Rear Suspension, R&I).*
2. Remove disc bolts.
3. Remove disc from rear hub.

**Installation**

1. Install disc to rear hub.
2. Install disc bolts; tighten to **73 Nm (54 lbf-ft)**.
3. Check total disc run-out — **must not exceed 0.15 mm (0.006 in; printed "0,15 mm")**. If necessary reposition disc.
4. Install rear wheel bearing and hub assembly. *Refer to: Wheel Bearing and Wheel Hub (204-02).*
5. Disc reclamation.
6. NOTE: the brake disc **MUST BE renewed** if the minimum running thickness stamped on the disc is recorded. Check disc thickness; may be machined to a minimum thickness of **12 mm**. Machine equal amounts off each face.

*Rear caliper pad/anchor service (pad retaining springs, retracting pins, deflectors) has no dedicated R&I procedure in §206-04 — pads follow the front-pad pattern; components listed at pp. 158–160.*

---

## 206-05 — Parking Brake and Actuation (pp. 171–176)

Parking brake: mechanical, cable operated drum brake on the transfer gearbox output shaft; drum 254 mm (10.0 in) internal diameter, shoes 70 mm (2.75 in) wide, Ferodo 3611 non-asbestos linings (p. 151 — see [11 — Torques](11-torques-and-capacities.md) §206-00). Component figure (23 items: shoes, hold-down pins/springs/dished washers, adjuster slides/nut/bolt, cable lever, abutment and back plates, pull-off springs) at pp. 160–161 and 172.

### Parking Brake Shoe and Lining Adjustment (General Procedures, p. 171)

*Special tools: none specified.*

NOTE (verbatim): "The parking brake should be fully operational on third notch of ratchet."

1. Raise one rear wheel clear of ground and support on axle stand.
2. Release parking brake lever.
3. Tighten brake adjuster to **25 Nm (18 lbf-ft)** to fully expand shoes to drum.
4. Back off adjuster **"1! turns"** — illegible in source (fraction glyph missing); the equivalent cable and shoe procedures print **1.5 turns** (pp. 173, 175). Check that drum is free to rotate.
5. **CAUTION (verbatim): "Cable adjustment must ONLY be used for initial setting and to compensate for cable stretch. It MUST NOT be used to take up brake shoe wear, which MUST be adjusted at brake drum."** Check operation of parking brake lever to give pawl **2 notches free movement** on ratchet before being fully operational on **third notch** of ratchet. Adjust parking brake accordingly if lever travel exceeds this tolerance.
6. Remove axle stand and wheel chock.

### Parking Brake Cable — Removal and Installation (pp. 172–174)

*Special tools: none specified.*

**Removal**

1. Park vehicle on level ground, chock road wheels and release parking brake (or raise on ramp).
2. Remove 3 trim studs and lift up parking brake gaiter.
3. Remove split pin, clevis pin, washer and disconnect cable from parking brake lever.
4. Slacken off transmission brake drum adjusting screw.
5. Disconnect drive shaft from output flange.
6. Remove retaining screw and withdraw brake drum.
7. Release parking brake cable clevis from abutment on cable lever (see J6337) and pull through aperture in back plate.
8. Pull cable from heelboard and remove from vehicle.

**Installation**

1. Feed new cable through heelboard, ensuring rubber grommet is correctly located.
2. Position cable over guide plate, insert through backplate and connect to cable lever.
3. Install cable to parking brake lever and secure with clevis pin and split pin.
4. Install parking brake gaiter.
5. Install brake drum; tighten screw to **25 Nm (18 lbf-ft)**.
6. Screw in and tighten adjuster bolt until brake drum will not rotate by hand.
7. Tighten adjuster bolt further to **25 Nm (18 lbf-ft)** to ensure brake drum is locked.
8. Slacken off adjuster bolt by **1.5 turns** to give brake shoes running clearance. Check drum is free to rotate.
9. Slacken locknut and adjust cable to give the parking brake pawl **two notches free movement** on the ratchet before being fully operational on **third notch** (brake shoes fully expanded against drum).
10. Install drive shaft to output flange; tighten fixings to **46 Nm (34 lbf-ft)**.
11. Remove wheel chocks and check operation of parking brake.

NOTE (verbatim, p. 173): "Cable adjustment is for a new cable or to compensate for cable stretch. Cable adjustment must not be used to take up brake shoe wear."

### Shoes — Removal and Installation (p. 175)

*Special tools: none specified.*

**Removal**

1. Park vehicle on level ground, chock road wheels and release parking brake (or raise on a ramp).
2. Disconnect rear propeller shaft from transmission output flange at brake drum.
3. Slacken off parking brake drum adjustment bolt.
4. Remove single screw securing brake drum to output flange.
5. Withdraw drum to expose brake assembly.
6. Release top and bottom springs from brake shoes (see J6337). *Refer to: Parking Brake Cable (206-05, R&I).*
7. Grip dished washer with a pair of pliers, depress washer and turn through **90°**.
8. Remove dished washer, complete with hold down spring and pin, from both shoes.
9. Move brake shoes out from adjuster slides, release from abutment plate and remove from backplate.
10. Check springs are satisfactory for continued use. **If new brake shoes are to be fitted, the springs should also be renewed.**

**Installation**

1. Locate RH brake shoe in slide and secure brake shoe and lever assembly to backplate with hold down pin, spring and dished washer.
2. Locate LH brake shoe in slide and fit abutment plate between both brake shoes. Secure LH shoe with hold down pin, spring and dished washer.
3. Install pull-off springs to brake shoes.
4. Install brake drum; tighten screw to **25 Nm (18 lbf-ft)**.
5. Check hand brake lever is released.
6. Screw in and tighten adjuster bolt until brake drum will not rotate by hand.
7. Tighten adjuster bolt to **25 Nm (18 lbf-ft)** to ensure brake drum is locked.
8. Slacken off adjuster bolt by **1.5 turns** to give shoes a running clearance. Check drum is free to rotate.
9. Install propeller shaft to output flange; tighten fixings to **46 Nm (34 lbf-ft)**.
10. Remove wheel chocks and check operation of parking brake.

### Parking Brake Switch — Removal and Installation (p. 176)

*Special tools: none specified.*

**Removal**

1. Release cover from parking brake lever.
2. Remove 2 bolts and release parking brake lever from body.
3. Release connector from parking brake switch.
4. Remove 2 screws securing parking brake switch to parking brake lever and remove switch.

**Installation**

1. Install parking brake switch to parking brake lever and tighten screws.
2. Install connector to parking brake switch.
3. Position parking brake lever and tighten bolts to **22 Nm (16 lbf-ft)**.
4. Position cover to parking brake lever.

---

## 206-06 — Hydraulic Brake Actuation (pp. 177–185)

### Brake Master Cylinder — Removal and Installation (p. 177)

*Special tools: none specified.*

**Removal**

1. Disconnect battery negative lead.
2. **CAUTION (verbatim): "Do not allow brake fluid to contact paint finished surfaces as paint may be damaged. If spilled, remove fluid and clean are with clean warm water."** *(sic — "clean are".)* Place a container under the master cylinder to collect any brake fluid spillage.
3. Clean area around master cylinder ports.
4. Loosen **2 unions** securing brake pipes to master cylinder ports.
5. Disconnect both brake pipes from master cylinder. **Cover, not plug, pipe ends** to prevent entry of dirt.
6. Release 2 connectors from reservoir cap.
7. Remove **2 nuts** securing master cylinder to brake booster.
8. Withdraw master cylinder from booster and remove.
9. Carefully ease reservoir from master cylinder by rolling it from seals.
10. NOTE: master cylinder to reservoir seals are different sizes. Remove seals from master cylinder.

**Installation**

1. Install **NEW seals** to master cylinder, ensuring seals are fitted to correct ports.
2. Install reservoir to master cylinder.
3. Ensuring the water ingress seal is in position, install master cylinder to booster.
4. Install nuts securing master cylinder to booster and tighten to **26 Nm (19 lbf-ft)**.
5. Connect brake pipes to master cylinder and tighten unions to **15 Nm (11 lbf-ft)**.
6. Install connectors to reservoir cap.
7. Fill reservoir with recommended brake fluid. *Refer to: Specifications (206-00) — [11 — Torques](11-torques-and-capacities.md).*
8. Bleed the brake system. *Refer to: Brake System Bleeding (206-00) above.*

### Brake Pedal and Bracket — Removal and Installation (pp. 178–180)

*Special tools: none specified.*

**Removal**

1. Disconnect the battery ground cable. *Refer to: Battery Disconnect and Connect (414-01).*
2. Remove the brake booster. *Refer to: Brake Booster (206-07, R&I) below.*
3. Remove the stoplamp switches. *Refer to: Stoplamp Switch (417-01 Exterior Lighting, R&I).*
4. Remove the floor covering — remove the 2 clips.
5. Release the interior lamp switch — remove the screw.
6. Remove the interior lamp switch — disconnect the electrical connector.
7. Release the front door aperture seal.
8. Remove the A-pillar trim panel — remove the 2 screws.
9. Release the floor covering away from the bulkhead.
10. Remove the stoplamp switch support bracket — remove the 2 bolts.
11. Release the brake pedal and bracket — remove the **6 bolts**.
12. Remove the brake pedal and bracket.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 25 Nm (18 lb-ft).** *(No descriptive text printed in source — by position the 6 pedal-box/bulkhead bolts; the §206-00 table lists "Pedal box to bulkhead 25 Nm / 18".)*
2. **Tighten to 9 Nm (7 lb-ft).** *(No descriptive text printed in source — the illustration on p. 180 carries the callout; by position the stoplamp switch support bracket bolts. Not in the §206-00 torque table — treat the attribution as inference, not source.)*
3. Connect the battery ground cable. *Refer to: Battery Connect (414-01).*

### Brake Pressure Control Valve — Removal and Installation (p. 181)

Applicability: see the note above — PRVs are not fitted to all 110 specifications (p. 151).

*Special tools: none specified.*

**Removal**

1. Disconnect battery.
2. Clean area around brake pressure control valve ports.
3. Place a container under valve to catch escaping brake fluid.
4. Disconnect primary circuit pipe unions 'A' from brake pressure control valve.
5. Disconnect secondary circuit pipe unions 'B' from brake pressure control valve.
6. Cover pipes to prevent ingress of dirt.
7. Remove single retaining nut and bolt securing brake pressure control valve to engine bulkhead.
8. Remove brake pressure control valve.

**Installation**

1. Fit brake pressure control valve to engine bulkhead; tighten bolt to **15 Nm (11 lbf-ft; printed "lbf/ft")**.
2. Connect primary and secondary circuit pipes to brake pressure control valve; tighten unions to **16 Nm (12 lbf-ft)**.
3. Fill brake reservoir with recommended brake fluid. *Refer to: Specifications (206-00).*
4. Bleed the brake system. *Refer to: Brake System Bleeding (206-00) above.*
5. Reconnect battery and road test vehicle.

### Brake Master Cylinder — Disassembly and Assembly (pp. 182–185)

Overhaul components figure (18 items incl. water ingress seal, transfer housing, vacuum seal, guide ring, retaining ring, O-ring seal, primary plunger assembly, 'L' seal, secondary plunger, washer, recuperating seal, seal retainer, springs, swirl tube, master cylinder body, reservoir seals, reservoir, low fluid level switch and cap) at pp. 154–155.

*Special tools: soft jaws and a suitable vice; a suitable pair of grips; small screwdriver with end rounded and polished. Cleaning: "Gilling cleaning fluid" or unused brake fluid (printed as such in source, p. 184 — i.e. Girling).*

**Disassembly**

1. Disconnect battery and remove master cylinder from booster. *Refer to: Battery Disconnect and Connect (414-01) and Brake Master Cylinder (206-06, R&I) above.*
2. Before commencing overhaul, thoroughly clean the master cylinder and inspect outer surfaces for damage and condition; **renew complete assembly if necessary**.
3. The reservoir is a push fit in the master cylinder, secured by seals. Carefully ease reservoir from master cylinder by rolling it from seals.
4. Using soft jaws, one either side of the master cylinder flange, clamp the flange in a suitable vice. Remove water ingress O-ring seal from master cylinder to booster flange and **discard**.
5. Hold outside of transfer housing with a suitable pair of grips; carefully pull, working the pliers in a backwards and forwards rocking motion to ease housing off master cylinder. **Discard housing and vacuum seal.**
6. Withdraw **2 reservoir seals** from master cylinder and note their positions in inlet ports for reassembly. **Discard both seals.**
7. Remove retaining ring and O-ring seal from machined outer surface of master cylinder; **discard both seal and retaining ring**.
8. Remove guide ring from mouth of master cylinder which supports the primary plunger assembly and place to one side — **this component is not part of the master cylinder service kit and is to be refitted on assembly**.
9. Pull primary plunger assembly out of master cylinder. NOTE: the primary plunger assembly **cannot be broken down any further and is serviced as a complete unit. Discard assembly.**
10. The secondary plunger assembly will remain at the bottom of the bore; it can be expelled by tapping the assembly on a piece of timber until the plunger appears at the cylinder mouth; carefully pull plunger from master cylinder.
11. If the swirl tube was not expelled at the same time as the secondary plunger, repeat the operation to expel it; **discard**.
12. Clean all parts with Gilling cleaning fluid or unused brake fluid and place cleaned parts on a clean sheet of paper. Inspect cylinder bore and plungers for corrosion, ridges and score marks. **Provided working surfaces are in perfect condition, new seals from a Gilling Service repair kit may be used.**
13. Remove the following components from the secondary plunger and discard: A — springs; B — seal retainer; C — recuperating seal (primary cup); D — washer; E — 'L' seal. NOTE: a small screwdriver with end rounded and polished is required to remove the 'L' seal. **DO NOT damage the secondary plunger.**
14. Coat new seals in unused brake fluid and firstly install the 'L' seal to the plunger.
15. Install washer followed by recuperating seal; install seal retainer and springs, ensuring springs are correctly seated.

**Assembly**

**CAUTION (verbatim, p. 185):** "It is important that the following instructions are carried out precisely, otherwise damage could be caused to new seals when inserting plungers into cylinder bore. Generous amounts of new brake fluid should be used to lubricate parts during assembly."

NOTE (verbatim): "Thoroughly check that no debris is lodged in fluid passageways and drillings. If debris is found, carefully remove, re-clean cylinder and re-check."

1. Install **new swirl tube** to bottom of cylinder bore.
2. Lubricate secondary plunger and cylinder bore. Offer plunger assembly to cylinder until the recuperation seal is resting centrally in mouth of bore. Gently introduce plunger with a **circular rocking motion**, ensuring the seal does not become trapped; ease seal into bore and slowly push plunger down bore in **one continuous movement**.
3. Install primary plunger assembly using the same method; push plunger down bore.
4. Install the **original guide ring** to support primary plunger.
5. Coat a **new O-ring** with brake fluid and install to its respective groove on outer location surface of master cylinder. CAUTION (verbatim): "O-ring should not be rolled down outer location surface of master cylinder but should be slightly stretched and eased down cylinder and into its groove. Do not over stretch seal."
6. Install a **new retaining ring** on outer surface of master cylinder, ensuring the **serrations of the ring face the mounting flange**.
7. Install **two new reservoir seals** in their respective ports.
8. Install a **new vacuum seal** to either the primary plunger or the bottom of the transfer housing bore, **open face of seal towards the primary plunger guide ring**.
9. Lubricate vacuum seal with brake fluid; install transfer housing to master cylinder, push housing fully up to cylinder mounting flange. **Do not adjust transfer housing after fitting.**
10. Lubricate a **new water ingress seal** with brake fluid; slightly stretch seal and ease it down housing until the seal is in correct position between housing and flange.
11. Roll reservoir into top of master cylinder, reversing the removal procedure (instruction 3).
12. Install master cylinder to booster. *Refer to: Brake Master Cylinder (206-06, R&I) above.*
13. Reconnect battery and road test vehicle.

---

## 206-07 — Power Brake Actuation (pp. 186–192)

Specification torque table (p. 186, printed at the head of the section — see [11 — Torques](11-torques-and-capacities.md) §206-07): brake vacuum pump bolts **23 Nm (17 lb-ft)**; brake booster nuts **14 Nm (10)**; brake master cylinder nuts **26 Nm (19)**.

### Brake Booster — Removal and Installation (pp. 187–189)

*Special tools: none specified.*

**Removal**

1. Disconnect the battery ground cable. *Refer to: Battery Disconnect and Connect (414-01).*
2. Release the air conditioning (A/C) high-pressure pipe — remove the bolt.
3. Release the brake booster vacuum hose.
4. Disconnect the 2 electrical connectors from the brake fluid low level warning indicator.
5. Release the brake master cylinder — remove the **2 nuts**.
6. NOTE: RH shown, LH similar. Remove the **2 grommets** from the brake pedal box.
7. Remove the brake booster clevis pin — remove and **discard the split pin**.
8. NOTE: RH shown, LH similar. Remove the brake booster — remove the **2 nuts**.

**Installation**

1. To install, reverse the removal procedure. **Tighten to 14 Nm (10 lb-ft).** *(No descriptive text printed in source — the 2 booster nuts; the §206-07 table lists "Brake booster nuts 14 Nm / 10".)*
2. **Tighten to 26 Nm (19 lb-ft).** *(No descriptive text printed in source — by position the master cylinder nuts; §206-07 table lists "Brake master cylinder nuts 26 Nm / 19".)*
3. Connect the battery ground cable. *Refer to: Battery Connect (414-01).*

### Brake Booster Non-Return Valve — Removal and Installation (p. 190)

*Special tools: none specified; Lucas Girling rubber grease for installation.*

**Removal**

1. Disconnect brake vacuum hose from booster non-return valve.
2. Carefully prise valve out with a screwdriver blade between valve and grommet; take care not to exert too much pressure on the vacuum chamber.
3. Remove rubber grommet but be careful not to allow it to fall into the vacuum chamber.
4. Check the valve for correct operation: **it should not be possible to pass air through into the booster in direction of arrow. Do not use compressed air.**

**Installation**

1. Install rubber grommet.
2. Smear ribs of the valve with Lucas Girling rubber grease to assist assembly, and push valve fully home.
3. Connect vacuum hose to the valve.
4. Road test vehicle.

### Brake Vacuum Pump — Removal and Installation (pp. 191–192)

*Special tools: none specified.*

**Removal**

1. Remove the cooling fan upper shroud — release the **6 screws**.
2. NOTE: cooling fan shown removed for clarity. Release the tension from the accessory drive belt — rotate the accessory drive belt tensioner clockwise; displace the accessory drive belt from the brake vacuum pump pulley.
3. Disconnect the brake vacuum pump vacuum pipe.
4. **CAUTIONS (verbatim): "Make sure that all openings are sealed. Use new blanking caps." / "Note position of fixing bolts for installation."** Remove the brake vacuum pump — remove the **3 bolts**; **remove and discard the gasket**.

**Installation**

1. **CAUTION (verbatim): "Install fixing bolts to previously noted positions."** NOTE: remove and discard the blanking caps; clean the component mating faces; **install a new gasket**. Install the brake vacuum pump — **tighten to 23 Nm (17 lb-ft)**.
2. Connect the brake vacuum pump vacuum pipe.
3. NOTE: cooling fan shown removed for clarity. Install the accessory drive belt — rotate the accessory drive belt tensioner clockwise.
4. Install the cooling fan upper shroud — secure the **6 screws**.

---

## 206-09 — Anti-Lock Control / Traction Control (pp. 193–208)

### Diagnosis and Testing (pp. 193–201)

**Inspection and verification (p. 193)**

1. Verify the customer concern.
2. Visually inspect for obvious signs of mechanical or electrical damage.
3. If an obvious cause for an observed or reported concern is found, correct the cause (if possible) before proceeding to the next step.
4. If the cause is not visually evident, check for Diagnostic Trouble Codes (DTCs) and refer to the DTC index.

**DTC index — preamble notes (verbatim, p. 193)**

> If the control module/HCU is suspect and the vehicle remains under manufacturer warranty, refer to the Warranty Policy and Procedures manual (section B1.2), or determine if any prior approval programme is in operation, prior to the installation of a new module/HCU.
>
> Generic scan tools may not read the codes listed, or may read only five digit codes. Match the five digits from the scan tool to the first five digits of the seven digit code listed to identify the fault (the last two digits give additional information read by the manufacturer approved diagnostic system).
>
> When performing electrical voltage or resistance tests, always use a digital multimeter (DMM) accurate to three decimal places, and with an up-to-date calibration certificate. When testing resistance, always take the resistance of the DMM leads into account.
>
> Check and rectify basic faults before beginning diagnostic routines involving pinpoint tests.
>
> Inspect connectors for signs of water ingress, and pins for damage and/or corrosion.
>
> If DTCs are recorded and, after performing the pinpoint tests, a fault is not present, an intermittent concern may be the cause. Always check for loose connections and corroded terminals.

**DTC index (condensed from pp. 193–201; circuit references are connector-pin numbers in the electrical guides).** Wheel speed sensor nominal resistance **950 ± 80 ohms** wherever a sensor circuit is suspect.

| DTC | Description (as printed) | Action (condensed) | Page |
|---|---|---|---|
| 12 | Pump failure 1 — high level at C0504-8 without pump actuation | Check C0504-8 ABS pump monitor circuit for short to power; check ABS pump relay for stuck closed contacts | 193 |
| 13 | Pump failure 2 — low level at C0504-8 during pump actuation | Check for ABS pump relay fuse failure; check C0504-8 for short to ground; check C0508-3 ABS pump relay battery supply circuit for open circuit | 193 |
| 14 | Pump failure 3 — pump sticks (pump is part of the ABS modulator assembly) | Refer to warranty policy manual if ABS pump/modulator suspect | 193 |
| 15 | Pump failure 4 — sticking pump relay | Check C0506-15 ABS pump relay coil circuit for short to power; check relay for stuck closed contacts | 193 |
| 16 | Failure of the shuttle valve switch (switch integral to ABS modulator) | Check resistance C0506-3 to C0506-6: pedal not pressed expected **3 K ohms** (both shuttle valve switches open), pedal pressed expected **1 K ohm** (both closed); check reference ground sense C0506-3/C0501-8 and switch circuit C0506-6/C0501-9 for open circuit/high resistance; refer to warranty manual if modulator suspect | 193–194 |
| 17 | Valve relay failure 1 — permanently powered on (can't be switched off) | Internal failure — refer to warranty policy manual if ABS pump/modulator suspect | 194 |
| 20 | Valve relay failure 2 — no output (can't be switched on) | Internal failure — refer to warranty policy manual if ABS pump/modulator suspect | 194 |
| 21 | Failure of the throttle position signal | Check between C0504-10 and C0872-B1 for open circuit (torque/throttle engine I.D. circuit) | 194 |
| 22 | Reference earth C0506-3 not connected to ground | Check C0506-3 reference ground sense circuit for open circuit | 194 |
| 23 | Gear info not plausible | Check between C0504-10 and C0872-B1 for open circuit | 194 |
| 24 / 25 / 26 / 27 | Sensor offset voltage out of range — RH front / LH rear / LH front / RH rear | Check the affected wheel speed sensor for correct air gap; check its circuit for high resistance; check sensor resistance for nominal **950 ± 80 ohms**; suspect sensor (output may be intermittent) | 194–195 |
| 30 / 31 / 32 / 33 | Inlet / outlet valve RH front — power amp with electrical connection interrupted | Check C0506-5 (RH front inlet) / C0506-4 (RH front outlet) / C0506-2 (LH front inlet) / C0506-1 (LH front outlet) modulator valve circuit for open circuit | 195–196 |
| 34 / 35 / 36 / 37 | Inlet / outlet valve RH rear / LH rear — power amp with electrical connection interrupted | Check C0506-11 (RH rear inlet) / C0506-10 (RH rear outlet) / C0506-8 (LH rear inlet) / C0506-7 (LH rear outlet) modulator valve circuit for open circuit | 196 |
| 40 | Pump relay — power amp with electrical connection interrupted | Check C0506-15 ABS pump relay coil circuit for open circuit | 196 |
| 44 / 45 / 46 / 47 | Sensor air gap too large — RH front / LH rear / LH front / RH rear | Check the affected wheel speed sensor for correct air gap | 196 |
| 50 / 51 / 52 / 53 | Inlet / outlet valve RH front / LH front — power amp with short circuit to ground | Check the same modulator valve circuits as DTC 30–33 for short circuit to ground | 196–197 |
| 54 / 55 / 56 / 57 | Inlet / outlet valve RH rear / LH rear — power amp with short circuit to ground | Check the same modulator valve circuits as DTC 34–37 for short circuit to ground | 197 |
| 60 | Pump relay — power amp with short circuit to ground | Check C0506-15 ABS pump relay coil circuit for short circuit to ground | 197 |
| 64 / 65 / 66 / 67 | Sensor DC-failure — RH front / LH rear / LH front / RH rear | Check the affected wheel speed sensor circuit for open circuit, short to ground, short to power; check sensor resistance for nominal **950 ± 80 ohms**; suspect sensor failure | 197–198 |
| 70 / 71 / 72 / 73 | Inlet / outlet valve RH front / LH front — power amp with short circuit to "Uvent" (printed as such — i.e. reference ground) | Check harness for short between the affected modulator valve circuit and C0506-3 reference ground sense; suspect internal valve failure — refer to warranty manual if modulator suspect | 198 |
| 74 / 75 / 76 / 77 | Inlet / outlet valve RH rear / LH rear — power amp with short circuit to Uvent | Check harness for short between the affected rear modulator valve circuit and C0506-3 reference ground sense; suspect internal valve failure — refer to warranty manual | 198–199 |
| 80 | Pump relay — power amp with short circuit to Uvent | Check harness for short circuit between C0506-15 ABS pump relay coil circuit and C0506-3 reference ground sense circuit | 199 |
| 84 / 85 / 86 / 87 | Intermittent sensor output during driving — RH front / LH rear / LH front / RH rear | Check affected sensor for correct air gap; check circuit for high resistance/open circuit; check sensor resistance for nominal **950 ± 80 ohms** | 199–200 |
| 90 / 91 / 92 / 93 | Inlet / outlet valve RH front / LH front — power amp with short circuit to "Ubatt" | Check the same modulator valve circuits as DTC 30–33 for short circuit to power | 200–201 |
| 94 / 95 / 96 / 97 | Inlet / outlet valve RH rear / LH rear — power amp with short circuit to Ubatt | Check the same modulator valve circuits as DTC 34–37 for short circuit to power | 201 |
| 100 | Pump relay — power amp with short circuit to Ubatt | Check C0506-15 ABS pump relay coil circuit for short circuit to power | 201 |
| 104 / 105 / 106 / 107 | No sensor output at all — RH front / LH rear / LH front / RH rear (sensor extremely large air gap; tone ring broken/missing) | Check the affected wheel speed sensor for correct air gap; **check tone ring is not damaged or missing** | 201 |

### ABS Module — Removal and Installation (pp. 202–203)

*Special tools: none specified.*

**Removal**

1. Disconnect the battery ground cable. *Refer to: Battery Disconnect and Connect (414-01).*
2. Remove the RH front seat cushion. *Refer to: Front Seat Cushion (501-10 Seating, R&I).*
3. Remove the anti-lock brake system (ABS) module cover — release the clip.
4. Disconnect the **3 electrical connectors** from the ABS module.
5. Remove the ABS module — remove the **3 bolts**.

**Installation**

1. Install the ABS module — tighten the bolts to **10 Nm (7 lb-ft)**.
2. Connect the ABS module electrical connectors.
3. Install the ABS module cover — secure with the clip.
4. Install the RH front seat cushion. *Refer to: Front Seat Cushion (501-10).*
5. Connect the battery ground cable. *Refer to: Battery Connect (414-01).*

### Hydraulic Control Unit (HCU) — Removal and Installation (p. 204)

*Special tools: none specified.*

**Removal**

1. Position cloth under modulator to absorb any fluid spillage.
2. Disconnect **2 inlet** brake pipe unions from pump side of modulator.
3. **CAUTION (verbatim): "Plug the connections."** Disconnect **4 outlet** brake pipe unions from top of modulator.
4. Disconnect 2 multiplugs from rear of modulator.
5. Loosen nut securing rear of modulator to mounting bracket.
6. Remove 2 nuts securing front of modulator to mounting bracket.
7. Release modulator from mounting bracket.
8. Disconnect multiplug from base of modulator.
9. Remove modulator.
10. Remove 3 mounting rubbers from old modulator and fit to new.

**Installation**

1. Position modulator to mounting bracket and connect multiplug.
2. Install modulator to mounting bracket and tighten nuts to **9 Nm (7 lbf-ft)**.
3. Connect 2 multiplugs to rear of modulator.
4. Remove plugs from brake pipes and modulator.
5. Clean brake pipe unions.
6. Connect brake pipe unions to modulator, **ensuring pipes are connected to their correct ports**.
7. Tighten all unions to **14 Nm (10 lbf-ft)**.
8. NOTE (verbatim): "To ensure correct operation, the ABS system MUST be tested using TestBook." Bleed brake system. *Refer to: Brake System Bleeding (206-00) above.*

### Front Wheel Speed Sensor — Removal and Installation (pp. 205–206)

*Special tools: none specified; grease for installation.*

**Removal**

**CAUTION (verbatim, printed twice on p. 205):** "The sensor is not to be replaced without first removing the sensor, cleaning it, repositioning and retesting."

1. Raise vehicle on a 2 post ramp.
2. Carefully prise ABS sensor from front hub.
3. Release clip securing ABS sensor harness to brake pipe.
4. Release clip securing ABS sensor harness to inner wing.
5. Lower vehicle.
6. Release second clip securing ABS harness to inner wing.
7. Disconnect sensor harness multiplug.
8. Remove sensor and harness.

**Installation**

1. Connect sensor harness multiplug.
2. Position sensor harness and secure to inner wing with clip.
3. Raise vehicle.
4. Secure harness to inner wing and brake pipe with clips.
5. Apply grease to sensor. **CAUTION (verbatim): "Ensure sensors are thoroughly cleaned before fitting."**
6. Carefully install sensor to hub assembly.
7. Lower vehicle.

### Rear Wheel Speed Sensor — Removal and Installation (pp. 207–208)

*Special tools: none specified; grease and cable ties for installation.*

**Removal**

**CAUTION (verbatim, p. 207):** "The sensor is not to be replaced without first removing the sensor, cleaning it, repositioning and retesting."

1. Raise vehicle on a 2 post ramp.
2. Remove both rear wheels.
3. Remove **3 bolts** securing each brake disc backplate to hub assemblies.
4. Remove both back plates.
5. Remove 2 cable ties securing sensor harness to outer ends of axle.
6. Carefully prise both sensors from hub assemblies.
7. Release **4 clips** securing sensor harness to axle.
8. Release cable tie securing harness to differential.
9. Release 3 cable ties securing harness to chassis longitudinal.
10. Disconnect sensor multiplug.
11. Remove harness and sensor assembly.

**Installation**

1. Position harness and sensor assembly to vehicle and connect multiplug.
2. Apply grease to both sensors. **CAUTION (verbatim): "Ensure sensors are thoroughly cleaned before fitting."** Carefully install both sensors to hub assemblies.
3. Secure harness to axle and differential with cable ties.
4. Secure harness to axle with clips.
5. Secure harness to chassis with cable ties.
6. Install both back plates to hub assemblies and secure with bolts.
7. Install rear wheels and tighten to **130 Nm (95 lbf-ft)**. *(Printed as such in source, p. 208; the front procedures print 130 Nm (96 lbf-ft) — see [Flagged source spots](#flagged-source-spots).)*
8. Lower vehicle.

---

## <a id="flagged-source-spots"></a>Flagged source spots

Every illegible or ambiguous spot found in the text extraction of §206, collected here (no image extracts in this document; all are readable in `land-rover-defender-2007-workshop-manual-wsm-8935.pdf` at the cited printed page; the PDF carries one cover page, so printed page N is PDF page N+1):

1. **Parking brake adjuster "back off 1! turns" — p. 171.** The fraction glyph is missing from the page's font subset. The equivalent cable and shoe procedures print **1.5 turns** (pp. 173, 175), so by cross-reference the value is 1½ turns. Transcribed as "(illegible in source; the same step prints 1.5 turns at pp. 173 and 175)".
2. **Pressure bleed limit "4.5 bar, 65lb/in." — p. 162.** The ² superscript is lost in extraction (65 lb/in²). The bleed procedure pages (162–163) also sit in a two-column layout in the dump; the circuit-bleed step 5 text is split by the page marker ("162 of 5." / "1212Depress…") and has been re-joined.
3. **Superscript losses in the Specification — p. 151.** Areas print as "58 cm! (9.0 in!)", "801.3 cm! (124.2!)", "30.5 cm! (4.37 in!)", "36.2 cm! (5.61 in!)", "694 cm! (106.98 in!)" — all cm²/in². PRV cut-in pressures print "24 bar (360 lbf/in!)" and "43 bar (645 lbf/in!)" — lbf/in².
4. **"Gilling cleaning fluid" / "Gilling Service repair kit" — p. 184.** Printed as such in source; almost certainly "Girling". Transcribed verbatim.
5. **Decimal comma "0,15 mm" — pp. 164, 170.** Disc run-out limits print with a comma decimal (0.15 mm / 0.006 in). Transcribed as printed.
6. **"Instal" and other typos — throughout pp. 163–185.** The manual prints "Instal" for "Install" in many steps (e.g. "Instal pad retaining pins", p. 165), "clean are with clean warm water" (p. 176), "keeping pedal fully depresses" (p. 162), "pully" (p. 191), "Retraining pins" for "Retaining pins" (rear caliper components, p. 158). Transcribed as printed.
7. **Master cylinder description "two piston caliper" rear — p. 153.** Printed as such in source; the Specification (p. 151) and caliper component figures (pp. 158–159) show the rear calipers as four opposed piston units. Both readings transcribed where they occur.
8. **Rear deflectors "fitted to 90, 10 and 130 models" — p. 160.** "10" printed as such in source (i.e. 110).
9. **Pedal-and-bracket installation steps without descriptive text — p. 180.** "Tighten to 25 Nm (18 lb.ft)." and "Tighten to 9 Nm (7 lb.ft)." print with no step description (illustrations carry the callouts). The 25 Nm value matches the §206-00 table's "Pedal box to bulkhead"; the 9 Nm value is not in any §206 torque table — attribution to the stoplamp switch support bracket is positional inference, not source.
10. **Rear wheel torque "130 Nm (95 lbf-ft)" — p. 208** (rear wheel speed sensor installation) vs **"130 Nm (96 lbf-ft)"** at pp. 166 and 169 (front procedures). Both transcribed as printed; also flagged in [11 — Torques](11-torques-and-capacities.md) "Key procedure torques — brake system".
11. **Page-marker corruptions in the dump** — "1689.of 1212" (p. 168, caliper installation step 9) and "162 of 5." (p. 162, circuit bleed step 5). Step texts are intact after re-joining; no content lost.
12. **DTC table column interleaving — pp. 193–201.** The three-column DTC table is heavily interleaved in the dump (description/cause/action columns inter-wrapped across page breaks, e.g. code 16 splits across pp. 193–194). The condensed table above was reconstructed carefully; wording of the long "possible cause" columns is therefore paraphrase-level for the repetitive valve/sensor families, but every DTC number, circuit reference, resistance value and action is as printed.
