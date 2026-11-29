# MT82 gearbox and LT230 transfer case — overhaul and unit repair

This document closes **Gap 7** of the coverage audit: the dedicated overhaul depth for the **MT82 6-speed manual gearbox** and the **LT230 transfer case** of the Defender 110 2.4 TDI. Everything below is extracted directly from the official **Workshop Manual Defender MY2007–ON (WSM-8935, 2010.06)** — §308-03 Manual Transmission/Transaxle (MT82), pp. 644–730, and §308-07A Transfer Case (LT230), pp. 730–778. Page citations are given at every heading so each value and step can be traced to the source.

**How to read this document**

* All values are reproduced **verbatim** — metric and imperial as printed, torque stages exactly as specified. Nothing is converted, rounded or supplied from memory.
* Every numbered step is reproduced **complete**; the many illustrations in the WSM are graphics and cannot be reproduced as text, so callouts like *Remove the 5 bolts* refer to the figures on the cited WSM page.
* **Special tools** are listed with their Land Rover tool numbers (e.g. locking tool 308-701, gear selector setting tool 308-561). Many steps cannot be performed correctly without them.
* Spots where the text extraction of the WSM is illegible or ambiguous are flagged **in place** as "(illegible in source)" or "(printed as such in source)" rather than guessed — each one is shown as an image extract from the source PDF in [Flagged source spots — extracts](#flagged-source-spots--extracts) below.
* A small number of source discrepancies (a value printed differently in a procedure and in the Specification table) are transcribed as printed and flagged where they occur — where two values exist, the Specification block is normally authoritative. These are also shown in [Flagged source spots — extracts](#flagged-source-spots--extracts).

## <a id="flagged-source-spots--extracts"></a>Flagged source spots — extracts

Every spot flagged in this document — illegible or ambiguous text, missing step descriptions, and procedure-vs-Specification discrepancies — is shown below as an image cropped directly from the source PDF (`land-rover-defender-2007-workshop-manual-wsm-8935.pdf`, rendered at 200 dpi), so the exact original can be inspected. Page numbers are the manual's printed "N of 1212"; the PDF carries one cover page, so printed page N is PDF page N+1.

### <a id="spot-unf-unc"></a>Generic torque table, UNF/UNC row with missing size — WSM p. 732

The generic fastener torque table in the LT230 Specification lists a UNF/UNC row whose size prints as **"!"** in the text layer, between "7/16 — 80 Nm (60 lbf-ft)" and "5/8 — 135 Nm (100 lbf-ft)". By position the size is **1/2** (the only standard UNF size between 7/16″ and 5/8″); the torque values **90 Nm / 65 lbf-ft** are intact. Transcribed in this document as "(illegible in source; by position likely 1/2)".

Note on the extract: on this one page the source PDF's embedded font subset is itself defective — the table's numerals and fraction glyphs fail to rasterise in every renderer tested (poppler `pdftoppm`/`pdftocairo`, macOS CoreGraphics), which is why the table body appears faint/garbled in the image while the surrounding text renders normally. The broken fraction glyph on this page is the same defect that produces the "!" in the text layer:

![WSM p. 732 extract — UNF/UNC torque table](14-source-extracts/p732-lt230-unf-unc-torque-row.png)

*Text layer (pdftotext) of the affected rows: `7/16 … 80 60` · `! … 90 65` · `5/8 … 135 100`.*

### <a id="spot-fork-finger"></a>"Differential lock selector fork finger width 7.92 to 7.9 mm" — WSM p. 731

Printed as such in the source (the imperial column reads 0.311 to 0.313 in, which implies 7.92–7.97 mm). Transcribed verbatim with "(printed as such in source)":

![WSM p. 731 extract — selector data table](14-source-extracts/p731-lt230-fork-finger-width.png)

### <a id="spot-diff-shim"></a>"Differential shim thicknesses available" — no values printed — WSM p. 731

The row carries no values; only the "In increments of 0.05 mm (0.002 in)" row below it carries data. Transcribed as "(no values printed in source)":

![WSM p. 731 extract — shim thickness rows](14-source-extracts/p731-lt230-diff-shim-thicknesses.png)

### <a id="spot-backoff"></a>Rear output shaft seal installation — parking-brake adjuster "back off 1 ! turns" — WSM p. 765

Step 6 of the installation sequence prints as "Tighten adjuster bolt to 25 Nm (18 lbf.ft) then back off 1 **!** turns." — the fraction glyph is missing from the page's font subset (the surrounding text renders normally). By context the adjuster backs off **1½ turns** (single full turn would be written "1 turn"; the fraction glyph would be "½"). Transcribed as "(illegible in source; likely 1 1/2 turns)":

![WSM p. 765 extract — adjuster back-off step](14-source-extracts/p765-lt230-rear-seal-adjuster-backoff.png)

### <a id="spot-mt82-38-39"></a>MT82 installation steps 38–39 — no description text — WSM p. 723

Steps 38 and 39 print with only "Tighten to 30 Nm (22 lb.ft)." and no descriptive text (the page's illustration E901487 shows the mounting components). By content they correspond to the transmission mount fasteners — the §308-03 torque table lists the LH/RH transmission mount nuts at 30 Nm (22 lb.ft) — but the manual does not say so; treat that attribution as inference, not source:

![WSM p. 723 extract — MT82 installation steps 38–39](14-source-extracts/p723-mt82-install-steps-38-39.png)

### <a id="spot-mt82-earth"></a>MT82 installation step 24 — RH earth-cable bolt: 12 Nm in the procedure vs 9 Nm in the torque table — WSM p. 714

The procedure prints "Tighten the nut to 12 Nm (9 lb.ft)" for the RH transfer-gearbox earth-cable bolt, while the §308-03 torque table (p. 645) lists "RH earth cables to the transfer case bolt — 9 Nm (7 lb-ft)". Both values transcribed as printed. The Specification block is normally authoritative:

![WSM p. 714 extract — MT82 installation step 24](14-source-extracts/p714-mt82-install-step-24-earth-bolt.png)

### <a id="spot-front-seal-45"></a>LT230 front output shaft seal installation step 3 — driveshaft nuts: 45 Nm in the procedure vs 47 Nm in the Specification — WSM p. 753

The procedure prints "Install new nuts. Tighten to 45 Nm (33 lb.ft)" for the front driveshaft-to-flange nuts, while the §308-07A torque table (p. 731) lists "Transfer case front drive flange to drive shaft — 47 Nm". Both values transcribed as printed; the Specification block is normally authoritative:

![WSM p. 753 extract — front output shaft seal step 3](14-source-extracts/p753-lt230-front-seal-step-3.png)

### <a id="spot-lt230-13-14"></a>LT230 installation steps 13–14 — no description text — WSM p. 776

Steps 13 and 14 print with only their torque lines ("Tighten to 12 Nm (9 lb.ft)." / "Tighten to 45 Nm (33 lb.ft).") and no descriptive text (the page's illustrations E88195/E88196 show the fasteners). Transcribed with "(No descriptive step text printed in source.)":

![WSM p. 776 extract — LT230 installation steps 13–14](14-source-extracts/p776-lt230-install-steps-13-14.png)

**Safety**

* The MT82 weighs **50.8 kg dry** and the transfer case is a similar two-person lift; the manual calls for a powertrain assembly jack (HTJ1200-02) and an assistant for several steps.
* Gearbox and transfer case work directly affects drive transmission to the wheels. Torque wrench settings must be adhered to exactly, single-use fasteners (snap rings, detents, output flange nut, gaskets) must be renewed, and post-assembly checks (MT82: 1.2 Nm max torque-to-turn in neutral; LT230: 3.4 Nm max gear-train torque to turn) must be carried out.
* Several assembly steps heat components or tools to approximately **100 °C with a hot air gun** — the WSM warnings are reproduced with those steps.

**Related sections** (cross-references used throughout this document)

| WSM section | Subject | In this documentation set |
|---|---|---|
| 308-02 | Clutch controls (slave cylinder, bleeding) | [03 — Service Guides](03-step-by-step-service-guides.md), [11 — Torques](11-torques-and-capacities.md) |
| 308-06 | External controls — gearshift lever R&I (pp. 727–730) | [01 — WSM Index](01-workshop-manual-index.md) |
| 308-07B | Four-wheel drive indicator/interlock switches | [01 — WSM Index](01-workshop-manual-index.md), [04 — Troubleshooting](04-troubleshooting-guide.md) |
| 414-01 / 501-10 / 501-12 / 205-01 | Battery disconnect, seat, console, driveshaft cross-references | [05 — General Info](05-general-information-and-safety.md), [03](03-step-by-step-service-guides.md) |

---

## Part 1 — MT82 6-speed manual transmission (WSM 308-03)

This part is a faithful conversion of Workshop Manual WSM-8935, section 308-03 Manual Transmission/Transaxle — Vehicles With: 6-Speed Manual Transmission - MT82, covering pages 644–730 of 1212. All values, step numbers, notes, cautions and warnings are reproduced from the source text; no values have been invented or converted.

### Specification (WSM-8935 p. 645 of 1212)

#### Lubricants, fluids, sealers and adhesives

| Item | Specification |
|---|---|
| Manual transmission fluid | WSD-M2C200-C |
| Super DOT 4 brake fluid | ESD-M6C57-A |
| Sealant | WSS-M2G348-A10 |
| Grease | ESD-M1C220-A |

#### Capacities

| Capacities | Litres |
|---|---|
| MT82 transmission - Initial fill | 2.4 |
| MT82 transmission - Service fill | 2.2 |

#### Torque table

| Description | Nm | lb-ft |
|---|---|---|
| Gearshift yoke securing nut | 12 | 9 |
| Clutch slave cylinder bolts | 11 | 8 |
| Reversing lamp switch | 20 | 15 |
| Transmission extension housing bolts | 25 | 18 |
| Transfer case bolts | 45 | 33 |
| Transmission bolts | 40 | 30 |
| RH transmission mount nut* | 30 | 22 |
| RH transmission mount bolts+ | 63 | 46 |
| LH transmission mount nut* | 30 | 22 |
| LH transmission mount bolts+ | 63 | 46 |
| Starter motor bolts | 35 | 26 |
| Fuel line support bracket nut | 9 | 7 |
| Clutch slave cylinder hose from the mounting bracket nut | 25 | 18 |
| Transmission wiring harness bracket nut and bolt | 47 | 35 |
| Transfer case breather pipe | 15 | 11 |
| RH earth cables to the transfer case bolt | 9 | 7 |
| LH earth cable to the transfer case nut | 45 | 33 |
| Rear driveshaft to the transfer case nut | 50 | 37 |
| Tail pipe to the intermediate pipe nut | 25 | 18 |

> **\* Footnote (vehicles built prior to VIN 732932):** If re-using nuts on vehicles built prior to VIN732932, tighten to 48 Nm. If replacing nuts, tighten to 30 Nm.
>
> **+ Footnote (vehicles built prior to VIN 732932):** If re-using bolts on vehicles built prior to VIN732932, tighten to 85 Nm. If replacing bolts, tighten to 63 Nm.

### Description and operation (WSM-8935 p. 646 of 1212)

#### Component location

| Item | Part Number | Description |
|---|---|---|
| 1 | - | Transfer box assembly |
| 2 | - | Transmission extension case |
| 3 | - | Transfer box selector lever |
| 4 | - | Gear selector lever |
| 5 | - | Transmission front casing |
| 6 | - | Breather pipe |
| 7 | - | Transmission housing |
| 8 | - | Transmission park brake |

#### Overview

The MT82 manual transmission has 6 forward gears and a reverse. It is mounted longitudinally and has a maximum torque capacity of 360Nm. The aluminium die-cast transmission housing is bolted to the transfer box via an aluminium die-cast extension case.

The 6th gear ratio has been selected as an overdrive for economy and comfort at higher vehicle speeds. Optimum gear steps ensure highly fuel-efficient utilisation of the engine torque. This 6-speed transmission provides a wide ratio spread supporting both economy and drivability (e.g. low speed maneuvering/trailer towing).

The name MT82 is derived from the distance between the 2 shafts in the transmission:

- M stands for manual
- T stands for transmission
- 82 is the distance between the 2 shafts in milimeters (mm)

The transmission is a fill for life unit and no level check is required at service unless a leak is present.

#### Technical data

| Input Torque | 1st | 2nd | 3rd | 4th | 5th | 6th | Rev | Dry Weight | Oil fill | Oil Specification |
|---|---|---|---|---|---|---|---|---|---|---|
| 360Nm | 5.441 | 2.840 | 1.721 | 1.223 | 1.00 | 0.742 | 4.935 | 50.8 kg | 2.4L | WSD-M2C200-C |

The input and output shafts are directly connected in 5th gear. This produces a gear ratio of 1:1.

#### Model plate label

| Item | Part Number | Description |
|---|---|---|
| 1 | - | Replacement part number |
| 2 | - | Place of manufacture (Halewood) |
| 3 | - | Vehicle build date |
| 4 | - | Build time |

The model plate is located on the Right Hand (RH) side of the transmission, near the driveshaft drive flange.

It is only used to identify the transmission. All spare parts orders are still made using the Vehicle Identification number (VIN).

#### Input shaft (WSM-8935 p. 647 of 1212)

| Item | Part Number | Description |
|---|---|---|
| 1 | - | 5th gear synchroniser ring |
| 2 | - | Splined synchroniser, 5th gear |
| 3 | - | Output shaft pilot bearing |
| 4 | - | Input shaft |
| 5 | - | Bearing retaining plate |
| 6 | - | Ball bearing circlip |
| 7 | - | Input shaft ball bearing |

The input shaft is rotationally mounted in the output shaft on the pilot bearing (3). In order to absorb the axial forces, the input shaft ball bearing (7) is additionally secured.

All the components on the input shaft can be serviced separately.

#### Layshaft (WSM-8935 p. 648 of 1212)

| Item | Part Number | Description |
|---|---|---|
| 1 | - | Retaining bolt |
| 2 | - | Ball bearing, layshaft |
| 3 | - | Retaining plate - bearing |
| 4 | - | Input pinion, layshaft |
| 5 | - | Gear - 6th gear |
| 6 | - | Gear wheel - 3rd gear |
| 7 | - | 3rd gear synchroniser cone |
| 8 | - | Inner synchroniser ring |
| 9 | - | Outer synchroniser ring - 3rd gear |
| 10 | - | Needle bearing |
| 11 | - | Snap ring |
| 12 | - | 3rd/4th gear synchroniser assembly |
| 13 | - | Outer synchroniser ring - 4th gear |
| 14 | - | Inner synchroniser ring |
| 15 | - | 4th gear synchroniser cone |
| 16 | - | Gear wheel - 4th gear |
| 17 | - | Needle bearing |
| 18 | - | Centre bearing, layshaft |
| 19 | - | Layshaft |
| 20 | - | Roller bearing, layshaft |
| 21 | - | Reverse gear idler |

The layshaft transfers the torque from the input shaft onto the output shaft. Gear wheels and gears and the 3rd/4th gear synchroniser assembly are located on the shaft. First, 2nd and reverse gears are an integral part of the shaft.

The layshaft gearwheels and gears can be replaced individually. Because of improved manufacturing tolerances, it is no longer necessary to change the gears and gear wheels in pairs.

The layshaft is a solid shaft. In order to prevent the shaft from moving axially, it is additionally secured with a retaining bolt (1) and a bearing retaining plate (3).

The rotational direction of the output shaft is reversed by the use of the reverse gear idler (21).

#### Output shaft (WSM-8935 p. 649 of 1212)

| Item | Part Number | Description |
|---|---|---|
| 1 | - | Snap ring |
| 2 | - | 5th/6th gear synchroniser assembly |
| 3 | - | 6th gear synchroniser ring |
| 4 | - | Splined synchroniser, 6th gear |
| 5 | - | Gear wheel - 6th gear |
| 6 | - | Needle bearing |
| 7 | - | Output shaft |
| 8 | - | Centre bearing - output shaft |
| 9 | - | Needle bearing |
| 10 | - | Gear wheel - 2nd gear |
| 11 | - | 2nd gear synchroniser cone |
| 12 | - | Inner synchroniser ring |
| 13 | - | Outer synchroniser ring - 2nd gear |
| 14 | - | Snap ring |
| 15 | - | Ball bearing, output shaft |
| 16 | - | Retaining plate - bearing |
| 17 | - | Reverse gear synchroniser assembly |
| 18 | - | Reverse gear synchroniser ring |
| 19 | - | Gear wheel - reverse gear |
| 20 | - | Needle bearing |
| 21 | - | Inner race - needle bearing |
| 22 | - | Needle bearing |
| 23 | - | Gear wheel - 1st gear |
| 24 | - | 1st gear synchroniser cone |
| 25 | - | Inner synchroniser ring - 1st gear |
| 26 | - | Outer synchroniser ring - 1st gear |
| 27 | - | 1st/2nd gear synchroniser assembly |

The output shaft transfers torque through the output flange, to an extension shaft connected to the transfer box. 1st, 2nd, 6th and reverse gear wheels are located on the output shaft. 3rd and 4th gears are an integral part of the output shaft.

In a similar way to the input shaft, there is a splined synchroniser (4) pushed on the 6th gear gear wheel. This makes it possible to transfer the torque in 6th gear.

The output shaft gearwheels and gears can be replaced individually.

#### Triple synchroniser assembly (WSM-8935 p. 650 of 1212)

| Item | Part Number | Description |
|---|---|---|
| 1 | - | 1st/2nd gear synchroniser assembly |
| 2 | - | Outer synchroniser ring |
| 3 | - | Inner synchroniser ring |
| 4 | - | Synchroniser cone |
| 5 | - | Gear wheel |
| 6 | - | Conical surface |

The Synchronisation assembly consists of 3 friction surfaces. The total friction surface of triple synchronisation is considerably increased by the additional conical surface (6). This leads to a reduction in the force needed to change into 1st or 2nd gear.

As the conical surface is part of the gear wheel, there is no need for an additional synchroniser ring.

#### Synchroniser assembly (WSM-8935 p. 651 of 1212)

| Item | Part Number | Description |
|---|---|---|
| 1 | - | Sliding block assembly |
| 2 | - | Synchroniser hub |
| 3 | - | Sliding collar |

The pressure springs and detent balls of the sliding blocks are combined in one unit.

#### Reverse gear idler (WSM-8935 p. 652 of 1212)

| Item | Part Number | Description |
|---|---|---|
| 1 | - | Mounting |
| 2 | - | Reverse gear idler shaft |
| 3 | - | Needle bearing |
| 4 | - | Reverse gear idler |
| 5 | - | Retaining bolt - reverse gear mounting |

The reverse gear idler allows the direction of rotation of the output shaft to be reversed. The reverse gear idler turns on a needle bearing, which runs on the reverse gear idler shaft. The shaft is retained by the mounting (1) and a locating bore in the transmission housing.

In order to absorb the radial forces, the reverse gear idler runs on an additional mounting.

If the reverse gear idler can be replaced as an individual unit. *(sic — sentence fragment as printed in source)*

### General procedures (WSM-8935 p. 653 of 1212)

#### Transmission draining and filling (WSM-8935 p. 653 of 1212)

1. 

   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
2. 
   > **NOTE:** The oil should be drained when the transmission is warm and the vehicle is standing on a level surface.

   Position a container to collect the oil.
3. Clean the area surrounding the transmission drain plug.
4. Remove the transmission drain plug.
   - Allow the oil to drain.
5. Clean transmission drain plug.
6. Install the transmission drain plug and clean any oil residue from the surrounding area.
   - Tighten to 50 Nm (37 lb.ft).
7. Clean the area surrounding the transmission filler plug.
8. Remove the transmission filler plug.
9. Fill the transmission with the correct grade of oil. *Refer to WSM: Specifications (308-03 Manual Transmission/Transaxle, Specifications).*
10. Install the transmission filler plug and clean any oil residue from the surrounding area.
    - Tighten to 35 Nm (26 lb.ft).
11. Remove the container.
12. Lower the vehicle.

### In-vehicle repair (WSM-8935 p. 654 of 1212)

#### Gearshift control shaft seal (WSM-8935 p. 654 of 1212)

##### Removal

1. Disconnect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures).*
2. 
   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
3. Remove the transfer case. *Refer to WSM: Transfer Case (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal).*
4. Remove the transmission extension housing.
   - Remove the 10 bolts.
5. Remove the gearshift yoke nut.
6. Using the special tool, remove the gearshift yoke.
   - Remove the pin.
7. Using the special tool, remove the gearshift control shaft seal.

##### Installation
1. Using the special tool, install the gearshift control shaft seal.
2. Install the gearshift selector yoke.
   - Tighten to 12 Nm (9 lb.ft).
3. Install the transmission extension housing.
   - Tighten to 25 Nm (18 lb.ft).
4. Install the transfer case. *Refer to WSM: Transfer Case (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Installation).*
5. Connect the battery ground cable. *Refer to WSM: Battery Connect (414-01 Battery, Mounting and Cables, General Procedures).*

#### Input shaft seal (WSM-8935 p. 656 of 1212)

| Tool | Number |
|---|---|
| Slide Hammer | 100-012 |
| Remover, Seals | 308-615 |
| Installer Input Shaft Seal | 308-605 |

##### Removal
1. Disconnect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures).*
2. 
   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
3. Drain the transmission. *Refer to WSM: Transmission Draining and Filling (308-03 Manual Transmission/Transaxle, General Procedures).*
4. Remove the clutch slave cylinder. *Refer to WSM: Clutch Slave Cylinder (308-02 Clutch Controls - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal and Installation).*
5. Install the special tool into the seal.
6. Using the special tools, remove and discard the input shaft seal.

##### Installation
1. Using the special tool, install the new input shaft seal.
2. Install the clutch slave cylinder. *Refer to WSM: Clutch Slave Cylinder (308-02 Clutch Controls - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal and Installation).*
3. Fill the transmission. *Refer to WSM: Transmission Draining and Filling (308-03 Manual Transmission/Transaxle, General Procedures).*

#### Output shaft seal (WSM-8935 p. 657 of 1212)

| Tool | Number |
|---|---|
| Slide Hammer | 100-012 |
| Seal Remover Input and Output | 308-375 |
| Slide Hammer Adaptor | 100-012-01 |
| Holding Tool, Output Flange | 308-701 |
| Installer | 205-081A |
| Long Legged Puller | 308-516 |
| Installer, Output Drive Flange Seal | 308-604 |
| Adapter Slide Hammer | 100-012-05 |

##### Removal
1. Disconnect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures).*
2. Remove the gearshift lever. *Refer to WSM: Gearshift Lever (308-06 Manual Transmission/Transaxle External Controls - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal and Installation).*
3. 
   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
4. Drain the transmission. *Refer to WSM: Transmission Draining and Filling (308-03 Manual Transmission/Transaxle, General Procedures).*
5. Remove the transfer case. *Refer to WSM: Transfer Case (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal).*
6. Remove the transmission extension shaft cover.
   - Remove and discard the tie strap.
7. Using a suitable tool, remove the transmission extension shaft.
   - Remove the seal.
8. Remove the transmission extension housing.
   - Remove the 10 bolts.
9. Using the special tool, remove the output flange securing bolt.
10. Using the special tools, remove the output flange.
11. Using the special tools, remove and discard the output shaft seal.

##### Installation
1. Using the special tool, install the output shaft seal.
2. 
   > **WARNING:** Care should be taken when using the hot air blower. Failure to follow this instruction may result in personal injury.

   > **NOTE:** Heat the output flange to approx. 100 °C using a hot air blower.

   Using the special tool, install the transmission output flange.
   - Tighten the bolt to 210 Nm (155 lb.ft).
   - Loosen the bolt.
   - Apply thread locking compound (adhesive).
   - Tighten the bolt to 180 Nm (133 lb.ft).
3. Install the transmission extension shaft.
   - Install the seal.
4. 
   > **NOTE:** Make sure that the tie strap joint is between the fingers of the extension shaft seal cover and that it has been cut flush.

   Install the transmission extension shaft cover.
   1. Install the cover.
   2. Install the tie strap.
5. Install the transmission extension housing.
   - Tighten the bolts to 25 Nm (18 lb.ft).
6. Install the transfer case. *Refer to WSM: Transfer Case (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Installation).*
7. Fill the transmission. *Refer to WSM: Transmission Draining and Filling (308-03 Manual Transmission/Transaxle, General Procedures).*
8. Install the gearshift lever. *Refer to WSM: Gearshift Lever (308-06 Manual Transmission/Transaxle External Controls - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal and Installation).*
9. Connect the battery ground cable. *Refer to WSM: Battery Connect (414-01 Battery, Mounting and Cables, General Procedures).*

### Removal and installation (WSM-8935 p. 664 of 1212)

#### Selector shaft detents (WSM-8935 p. 664 of 1212)

| Tool | Number |
|---|---|
| Slide Hammer | 100-012 |
| Remover, Detent | 308-657 |
| Adapter, Slide Hammer | 100-012-05 |

General equipment: Hammer; Soft Drift.

##### Removal
1. Remove the transmission. *Refer to WSM: Transmission (308-03 Manual Transmission/Transaxle, Removal).*
2. 
   > **CAUTION:** Make sure area surrounding component is clean.

   Assemble the special tools.
3. 
   > **CAUTION:** Make sure area surrounding component is clean.

   Using the special tools, remove the selector rod detents.

##### Installation
1. 

   > **NOTE:** If transmission is stuck in gear, carefully manipulate selector mechanism using a suitable flat bladed screwdriver.

   Make sure all gear selector rods are aligned as shown and the gear selector linkage is free to move.
2. 
   > **CAUTION:** Make sure area surrounding component is clean.

   > **NOTE:** New selector rod detents must be seated flush with transmission casing as necessary.

   Using a suitable hammer and soft drift, install the selector rod detents.
3. Install the transmission. *Refer to WSM: Transmission (308-03 Manual Transmission/Transaxle, Installation).*

### Removal — transmission (WSM-8935 p. 667 of 1212)

| Tool | Number |
|---|---|
| Powertrain Assembly Jack | HTJ1200-02 |
| Remover, Slider | 308-652 |
| Slide Hammer | 100-012 |
| Adapter Slide Hammer | 100-012-05 |

1. Open the front door.
2. Remove the front seat cushion assembly. *Refer to WSM: Front Seat Cushion (501-10 Seating, Removal and Installation).*
3. Remove the battery cover.
   - Release the clip.
4. Disconnect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures).*
5. Remove centre floor console. *Refer to WSM: Floor Console (501-12 Instrument Panel and Console, Removal and Installation).*
6. Remove the transmission cover panel carpet.
7. Release the gear selector lever gaiter.
   - Release the gear selector lever gaitor from the transmission tunnel.
   - Release the gear selector lever gaiter from the high-low selector lever.
8. 
   > **WARNING:** The gearshift lever knob will be released suddenly, keep face clear during removal. Failure to follow this instruction may result in personal injury.

   Remove the upper gear change lever.
9. Remove the gear selector lever gaiter.
10. Disconnect the reversing lamp switch electrical connector.
11. Open bonnet for access.
12. Remove the turbocharger heat shield.
    - Remove the 5 bolts.
13. Remove the 4 catalytic converter securing studs.
14. 
   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

    Raise and support the vehicle.
15. Release the high-low selector rod ball joint from the transfer gearbox.
16. Lower the vehicle.
17. Open the front door.
18. Remove the foam pad from around the selector levers.
19. Remove the 4 high-low selector lever securing bolts.
20. Remove the high-low selector lever.
21. Remove the 4 gear selector housing securing bolts.
22. 
   > **NOTE:** Left-hand side shown, right-hand side similar.

    Remove the chassis cross member.
    - Remove the 8 bolts.
23. Remove the front driveshaft. *Refer to WSM: Front Driveshaft (205-01 Driveshaft, Removal and Installation).*
24. Remove the 2 catalytic converter to intermediate pipe securing nuts.
25. Remove the 2 catalytic converter mounting bracket securing bolts.
26. Remove the catalytic converter.
27. Remove the tailpipe and muffler, to intermediate pipe securing nuts.
28. Remove the intermediate pipe and muffler.
29. Displace and reposition the rear driveshaft.
    - Mark the position of the driveshaft in relation to the drive pinion flange.
    - Remove the rear driveshaft to transfer gearbox securing nuts.
30. Using a suitable tie strap, secure the rear driveshaft to the chassis.
31. Remove the parking brake drum.
    - Remove the securing screw.
32. Remove the parking brake assembly and tie aside.
33. Disconnect the electronic speedometer drive electrical connector from the transfer gearbox.
34. Remove the nut and disconnect the LH earth cable from the transfer gearbox.
35. Remove the bolt securing the RH earth cables from the transfer gearbox.
36. Displace and reposition the high-low detection switch electrical connector away from the transfer gearbox.
    - Disconnect the high-low detection switch electrical connector.
37. Disconnect the differential lock detection switch electrical connector.
    - Release the electrical connector from the bracket.
38. Release the breather pipe from transfer gearbox.
    - Remove the securing bolt.
    - Remove and discard the 2 sealing washers.
39. Remove the transmission harness retaining bracket securing nut and bolt and reposition the harness.
40. Release the transmission wiring harness connector and bracket from the RH side of the transmission.
41. Release the transmission wiring harness securing clip from the LH side of the transmission.
42. Release the transmission wiring harness securing clip from the RH side of the transmission.
43. Release the transmission wiring harness securing clip from the top of the transmission.
44. Remove the clutch slave cylinder fluid hose mounting bracket securing nut and bolt.
    - Install a suitable pipe clamp to the clutch slave cylinder fluid hose.
45. 
   > **CAUTION:** Make sure that all openings are sealed. Use new blanking caps.

    Disconnect the clutch slave cylinder fluid hose from the clutch slave cylinder.
    - Remove the clutch slave cylinder line clip.
    - Remove and discard the O-ring seal.
46. Install the special tool HTJ1200-02 to the transmission and transfer gearbox.
47. Remove the LH transmission mount and mounting bracket.
    - Remove the LH transmission mount and mounting bracket securing nuts and bolts.
48. Remove the RH transfer gearbox mounting bracket.
    - Remove the RH transfer gearbox mount and mounting bracket securing nuts and bolts.
49. Remove the bell housing bolts.
50. Remove the gear selector housing.
    - Reposition the transmission to allow access to the gear selector housing.
    - Remove from below the vehicle.
    - Remove the rubber seal.
51. 
   > **CAUTION:** Disengage the transmission from the clutch by 30mm before lowering HTJ1200-02 to protect clutch from damage.

    Remove the transmission and transfer gearbox from the vehicle.
52. 
   > **NOTE:** Do not disassemble further if the component is removed for access only.

    Remove the transmission from the special tool.
53. With assistance, remove the transfer case.
    - Remove the 4 bolts.
    - Remove the 2 nuts.
54. Remove the transmission extension housing.
    - Remove the 10 bolts.
55. Remove the transmission extension shaft cover.
    - Remove the tie strap.
    - Remove the cover.
56. Remove the seal.
57. Using the special tools, remove the transmission extension shaft.
58. Remove the reversing lamp switch.
59. Remove the clutch slave cylinder.
    - Remove the connecting pipe securing clip.
    - Remove the connecting pipe.
    - Remove the 3 bolts.
60. Remove the gearshift yoke securing nut.
61. Using the special tool, remove the gearshift yoke.
    - Remove the pin.

### Disassembly — transmission (WSM-8935 p. 681 of 1212)

| Tool | Number |
|---|---|
| Mounting Bracket, Engine/Differential | 205-329 |
| Slide Hammer | 100-012 |
| Remover Seals | 308-615 |
| Rear Seal Remover/Replacer | 303-538 |
| Puller | 308-516 |
| Installer | 205-081A |
| Remover Slider | 308-652 |
| Remover Selector Shaft Seal | 308-621 |
| Adaptor Slide Hammer | 100-012-01 |
| Seal Remover Input & Output | 308-375 |
| Remover, Detent | 308-657 |
| Adapter for 205-071 (Thrust Pad) | 205-071-01 |
| Installer, Mainshaft Double Lip Seal | 308-150 |
| Installer, Transmission Extension Housing Bushing/Seal | 308-044 |
| Remover, Bearing/Gear | 205-310 |
| Installer, Differential Bearing | 205-082 |
| Remover, Countershaft Bearing Outer Race | 100-012-06 |
| Adapter, Slide Hammer | 100-012-05 |
| Locking Tool, Output Flange | 308-701 |

> **NOTE:** Make sure the positions of the transmission component are marked before removal.

1. Disconnect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures).*
2. 
   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
3. Drain the transmission oil. *Refer to WSM: Transmission Draining and Filling (308-03 Manual Transmission/Transaxle, General Procedures).*
4. Remove the transmission. *Refer to WSM: Transmission (308-03 Manual Transmission/Transaxle, Removal).*
5. Using the special tools, secure the transmission.
6. Using the special tool, lock the output shaft flange.
   - Remove the bolt.
7. Using the special tools, remove and discard the input shaft seal.
8. Remove and discard the input shaft snap ring.
9. Using the special tool, make a hole in the countershaft seal.
10. Using the special tools, remove and discard the countershaft seal.
11. 
   > **NOTE:** Make sure that a gear is selected.

    Remove the countershaft bolt.
12. Remove the special tool.
13. Using the special tools, remove the output shaft flange.
14. Using the special tool, remove the selector shaft seal.
15. Using the special tools, remove the output shaft seal.
16. Remove the 3 LH selector fork bolts.
17. Remove the 3 RH selector fork bolts.
18. Using the special tools, remove the 3 selector shaft detents.
19. Remove the 2 selector shaft detents.
20. Remove the 13 bolts.
21. Using the special tools, remove the transmission housing.
22. Remove the magnet.
23. Remove the reverse gear selector.
24. Remove the 1st/2nd gear selector.
    - Remove and discard the pin.
25. Using the special tools, remove the 1st and reverse gear assemblies from the output shaft.
26. Remove the 1st gear bearing.
27. Remove the 1st/2nd gear synchronizer snap ring.
28. Using the special tools, remove the 2nd gear and 1st/2nd gear synchronizer assemblies from the output shaft.
29. Remove the selector shaft locking plate.
    - Remove the 2 bolts.
    - Remove the 2 spacers.
30. Remove the centre bearing mounting plate.
    - Remove the 3 bolts.
31. Remove the centre bearings.
32. Remove the 3rd/4th gear selector from the transmission housing.
    - Release the selector fork from the selector shaft.
33. 
   > **NOTE:** Take care not to lose the 4 main selector shaft bearings.

    Remove the selectors.
    1. Remove the main selector.
    2. Remove the 5th/6th selector.
34. With an assistant, remove the shaft assemblies.
35. Remove the input shaft.
36. Remove the 2 bearing retaining plates.
    - Remove the 8 bolts.
37. Using the special tool, remove the input shaft bearing.
38. Using the special tool, remove the countershaft bearing.
39. 
   > **NOTE:** Note the positions of the components on removal.

    Remove the components in the sequence shown.
    1. Reverse gear idler mounting bolt.
    2. Reverse gear idler mounting.
    3. Reverse gear idler.
    4. Countershaft roller bearing.
40. Remove the output shaft bearing retaining plate.
    - Remove the 4 bolts.
41. Using the special tool, remove the output shaft bearing.
42. Using the special tools, remove the countershaft bearing outer race.
43. Remove the output shaft pilot bearing and the 5th gear synchronizer assembly from the output shaft.
    - Remove and discard the snap ring.
44. Using the special tool, remove the 6th gear synchronizer/hub assembly from the output shaft.
45. Using the special tool, remove the 5th gear from the countershaft.
46. Using the special tool, remove the 6th gear from the countershaft.
47. Remove the 3rd gear from the countershaft.
48. Remove the 3rd/4th gear synchronizer snap ring from the countershaft.
49. Using the special tool, remove the 4th gear and synchronizer assembly from the countershaft.

### Disassembly and assembly of subassemblies (WSM-8935 p. 697 of 1212)

#### Synchronizers (WSM-8935 p. 697 of 1212)

##### Disassembly

1. 

   > **NOTE:** Make a note of/mark the installed positions of the components before removal.

   1. Sliding collar.
   2. Sliding block assemblies.
   3. Synchronizer hub.

##### Assembly
1. 

   > **NOTE:** Make sure that the components are installed in their original positions.

   To install, reverse the removal procedure.

### Assembly — transmission (WSM-8935 p. 698 of 1212)

| Tool | Number |
|---|---|
| Installer, Front Wheel Hub Bearing Cup/Seal | 204-087 |
| Remover, Bearing/Gear | 205-310 |
| Mounting Bracket, Engine/Differential | 205-329 |
| Protector, Axle Shaft | 205-332 |
| Installer, Output Drive Flange Seal | 308-604 |
| Installer, Input Shaft Seal | 308-605 |
| Handle, Bearing Installer | 308-705 |
| Installer, Countershaft Bearing | 308-704 |
| Installer, Input Shaft Bearing | 308-703 |
| Installer, Output Shaft Bearing | 308-702 |
| Installer, Selector Shaft Seal | 308-700 |

General equipment: Tie Straps; Hot air gun; Hydraulic press.

Materials:

| Name | Specification |
|---|---|
| Transmission Fluid | WSD-M2C200-C |
| High-Temperature Grease | ESD-M1C220-A |
| Gasket Eliminator Sealant | WSK-M2G348-A5 |
| Adhesive - Loctite 243 | WSK-M2G349-A7 |

1. **NOTE:** All synchronizer rings and needle bearings should be lubricated with clean transmission fluid prior to assembly.
2. Install the 4th gear and 3rd/4th gear synchronizer assembly onto the countershaft.
3. Install the 3rd/4th gear synchronizer assembly snap ring onto the countershaft.
   - Install a new snap ring.
4. Using the special tool, install the 6th gear onto the countershaft.
5. Using the special tool, install the 5th gear.
6. Using the special tools, install the 5th/6th gear synchroniser assembly onto the output shaft.
7. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

   > **NOTE:** Heat the transmission housing to approx 100 °C (212 °F) using a hot air gun.

   Using the special tool, install the countershaft outer bearing race into the transmission housing.
8. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

   > **NOTE:** Heat the transmission housing to approx 100 °C (212 °F) using a hot air gun.

   Using the special tool, install the output shaft bearing.
9. Install the output shaft bearing retaining plate.
   - Tighten the bolts to 10 Nm (7 lb.ft).
10. 
   > **NOTE:** Install the components in the positions noted on removal.

    Install the components into the transmission housing using the following sequence.
    1. Countershaft roller bearing.
    2. Reverse gear idler.
    3. Reverse gear idler mounting.
    4. Tighten the bolt to 27 Nm (20 lb.ft).
11. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

    > **NOTE:** Heat the transmission housing to approx 100 °C (212 °F) using a hot air gun.

    Using the special tool, install the countershaft bearing.
12. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

    > **NOTE:** Heat the transmission housing to approx 100 °C (212 °F) using a hot air gun.

    Using the special tool, install the input shaft bearing.
13. Install the bearing retaining plates.
    - Tighten the bolts to 10 Nm (7 lb.ft).
14. Secure the shaft assemblies together.
    1. Use suitable tie straps at the positions shown.
    2. Make sure the input shaft does not become detached.
15. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

    > **NOTE:** Heat up the special tools with a hot air gun to around 100 °C and then transfer them to the bearings. Using the special tools, apply heat to the bearing centre races.
16. Install the output shaft and countershaft assemblies.
    - Remove and discard the tie straps.
17. Install the 3rd/4th and 5th/6th gear selectors.
    - Tighten the bolts to 37 Nm (27 lb.ft).
18. Install the main selector.
    1. Secure the bearings with grease.
    2. Install the main selector.
19. Install the centre bearings.
20. Install the centre bearing mounting plate.
    - Tighten the bolts to 24 Nm (18 lb.ft).
21. Install the selector shaft locking plate.
    - Install the spacers.
    - Tighten the bolts to 24 Nm (18 lb.ft).
22. Install the 2nd gear and bearing onto the output shaft.
23. Using the special tools, install the 1st/2nd gear synchronizer assembly onto the output shaft.
24. Install the 1st/2nd gear synchronizer snap ring.
    - Install a new snap ring.
25. Install the 1st gear needle roller bearing.
26. Install the 1st gear.
27. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

    > **NOTE:** Heat the reverse gear inner bearing race to approx 100 °C using a hot air gun.

    Install the reverse gear inner bearing race.
28. Install the reverse gear needle roller bearing.
29. Install the reverse gear onto the output shaft.
30. Using the special tool, install the reverse gear synchroniser onto the output shaft.
31. Install the 1st/2nd gear selector.
    - Install a new pin.
32. Install the reverse gear selector.
33. Select a gear.
34. Install the magnet.
35. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

    > **NOTE:** Heat up the special tool with a hot air gun to around 100 °C and then transfer it to the bearing.

    Using the special tool, apply heat to the bearing inner race.
36. Install the transmission housing.
    - Apply sealant to the mating surfaces.
    - Loosely install the transmission housing bolts.
37. Install the reverse gear selector fork mounting bolts.
    - Align the selector fork.
    - Tighten to 37 Nm (27 lb.ft).
38. Tighten the transmission housing bolts, working diagonally.
    - Tighten to 24 Nm (18 lb.ft).
39. Reposition the locating dowels.
40. Install the new selector shaft detents.
41. Move the main selector shaft to neutral.
42. Install the new selector shaft detent.
43. Using the special tool, install the main selector shaft seal.
44. Install the transmission output shaft seal.
45. 
   > **WARNING:** Care should be taken when using the hot air gun. Failure to follow this instruction may result in personal injury.

    > **NOTE:** Heat the transmission output flange to approx. 100 °C using a hot air gun.

    Using the special tool, install the transmission output flange.
    - Tighten the bolt to 210 Nm (155 lb.ft).
    - Loosen the bolt.
    - Apply thread locking compound (adhesive).
    - Tighten the bolt to 180 Nm (133 lb.ft).
46. 
   > **NOTE:** Make sure that a gear is selected.

    Install the countershaft securing bolt.
    - Tighten to 95 Nm (70 lb.ft).
47. Install the input shaft snap ring.
    - Install a new snap ring.
48. Rotate the transmission shafts and check the availability of all gears.
49. With a suitable tool attached, check the torque in neutral with the output flange blocked.
    - Torque 1.2 max Nm (1 lb.ft).
50. Using the special tool, install the transmission input shaft seal and countershaft seal.
51. Remove the transmission from the stand.
52. 
   > **WARNING:** Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

    Raise and support the vehicle.
53. Install the transmission. *Refer to WSM: Transmission (308-03 Manual Transmission/Transaxle, Removal).*
54. Fill the transmission. *Refer to WSM: Transmission Draining and Filling (308-03 Manual Transmission/Transaxle, General Procedures).*
55. Connect the battery ground cable. *Refer to WSM: Battery Connect (414-01 Battery, Mounting and Cables, General Procedures).*

### Installation — transmission (WSM-8935 p. 714 of 1212)

| Tool | Number |
|---|---|
| Powertrain Assembly Jack | HTJ1200-02 |
| Gear Selector Setting Tool | 308-561 |

> **NOTE:** If a new transmission is being fitted then the gearshift lever retaining bolts must be pre installed to the transmission to cut the threads. Failure to follow this instruction will increase the difficulty of fitting the gearshift lever to the transmission.

1. 

   > **NOTE:** Make sure the pin is fitted from Left to Right when viewed from the rear of the transmission.

   Install the gearshift yoke.
   - Install the pin.
   - Tighten the nut to 12 Nm (9 lb.ft).
2. Install the clutch slave cylinder.
   - Tighten the bolts to 11 Nm (8 lb.ft).
   - Install the connecting pipe.
   - Install the connecting pipe securing clip.
3. Install the reversing lamp switch.
   - Tighten to 20 Nm (15 lb.ft).
4. Install the seal.
5. 
   > **NOTE:** Apply anti seize grease to the splines.

   > **NOTE:** Make sure that the tie strap joint is between the fingers of the extension shaft seal cover and that it has been cut flush.

   Install the transmission extension shaft.
   - Install the cover.
   - Install the tie strap.
6. Install the transmission extension housing.
   - Tighten the bolts to 25 Nm (18 lb.ft).
7. 
   > **NOTE:** Apply sealant STC 50552 to the bolt threads.

   With assistance, install the transfer case.
   - Tighten the bolts to 45 Nm (33 lb.ft).
   - Tighten the nuts to 45 Nm (33 lb.ft).
8. 
   > **NOTE:** This step must be carried out if a new transmission is being fitted.

   Install the gear selector housing securing bolts to cut a new thread.
   - Remove the bolts.
9. 
   > **CAUTION:** Care must be taken when locating the transmission to the clutch.

   Install the transmission and transfer gearbox.
10. 
   > **NOTE:** Make sure the rubber gasket is fitted to the gearshift lever housing before installation.

    Install the gear selector housing.
11. 
   > **NOTE:** From below the vehicle.

    Install the 3 accessible gear selector housing securing bolts by hand only.
12. Position the transmission to the engine.
13. Install the bell housing bolts.
    - Tighten to 40 Nm.
14. Install the RH transfer gearbox mounting bracket.
    - Tighten the nut to 48 Nm.
    - Tighten the bolts to 85 Nm.
15. Install the LH transmission mount and mounting bracket.
    - Tighten the nut to 48 Nm.
    - Tighten the bolts to 85 Nm.
16. Remove the special tool HTJ1200-02 from the transmission and transfer gearbox.
17. Connect the clutch slave cylinder fluid hose to the clutch slave cylinder.
    - Remove the blanking plugs from the orifices.
    - Install a new clutch slave cylinder fluid hose O-ring seal.
    - Install the clutch slave cylinder line clip.
18. Install and fully tighten the clutch slave cylinder fluid hose mounting bracket securing nut and bolt.
    - Remove the pipe clamp from the clutch slave cylinder fluid hose.
    - Tighten the bolt to 25 Nm.
19. Secure the wiring harness to the transmission.
20. Reposition the transmission harness and install the transmission harness retaining bracket securing nut and bolt.
    - Tighten to 47 Nm.
21. Install the transfer gearbox breather pipe.
    - Install new sealing washers onto the transfer gearbox breather pipe securing bolt.
    - Install the securing bolt.
    - Tighten to 15 Nm.
22. Connect the differential lock detection switch electrical connector.
    - Secure the electrical connector to the bracket.
23. Reposition and secure the high-low detection switch electrical connector onto the transfer gearbox.
    - Secure the electrical connector to the bracket.
24. Install the RH transfer gearbox earth cables securing bolt.
    - Tighten to 12 Nm. *(the torque table lists this bolt at 9 Nm — both printed as such, [source extract](#spot-mt82-earth))*
25. Install the LH transfer gearbox earth cable securing nut.
    - Tighten to 45 Nm.
26. Connect the electronic speedometer electrical connector to the transfer gearbox.
27. Install the parking brake assembly.
    - Install the 4 securing bolts.
    - Tighten to 73 Nm.
28. Install the parking brake drum.
    - Install the securing screw.
29. 
   > **NOTE:** Align to the position noted on removal.

    Reposition and secure the rear driveshaft to the transfer gearbox.
    - Release the driveshaft from the chassis.
    - Install the rear driveshaft to transfer gearbox securing bolts.
    - Tighten to 47 Nm.
30. Install and secure the intermediate pipe and muffler.
    - Install a new gasket.
    - Install the tailpipe and muffler, to intermediate pipe securing nuts.
    - Tighten to 25 Nm.
31. Install the catalytic converter.
    - Clean the catalytic converter mating faces.
    - Loosely install the 2 catalytic converter mounting bracket securing bolts.
32. Secure the catalytic converter.
    - Loosely install the catalytic converter to intermediate pipe securing nuts.
33. Lower the vehicle.
34. Install 4 new catalytic converter securing studs.
35. Install 4 new securing nuts.
    - Tighten to 45 Nm.
36. Install the turbocharger heat shield.
    - Tighten to 10 Nm.
37. Close the bonnet.
38. Tighten to 30 Nm (22 lb.ft). *(step text with no description in source — [source extract](#spot-mt82-38-39))*
39. Tighten to 30 Nm (22 lb.ft). *(step text with no description in source — [source extract](#spot-mt82-38-39))*
40. Install the front driveshaft. *Refer to WSM: Front Driveshaft (205-01 Driveshaft, Removal and Installation).*
41. 
   > **NOTE:** Left-hand side shown, right-hand side similar.

    Install the chassis cross member.
    - Tighten to 85 Nm.
42. Open the front door.
43. Connect the reverse light switch electrical connector.
44. 
   > **NOTE:** Make sure that the transmission is in third gear.

    > **NOTE:** Make sure the gearshift selector lever ball joint bush and the selector yoke are centralised before installing the special tool.

    Install the gearshift lever.
    - Install the special tool 308-561 onto the gear selector lever.
45. Tighten the 4 gear selector housing securing bolts.
    - Tighten to 25 Nm.
46. Remove the special tool 308-561 from the gear selector lever.
47. Install a new differential lock pivot nut.
    - Tighten to 25 Nm.
48. Install the high-low selector lever onto the gearbox.
    - Tighten to 7 Nm.
49. Install the foam pad.
50. Install the upper gear change lever.
51. Install the gear selector lever gaiter.
    - Secure the gear selector lever gaitor to the transmission tunnel.
    - Secure the gear selector lever gaitor to the high-low selector lever.
52. Install the transmission cover panel carpet.
53. Install the floor console assembly. *Refer to WSM: Floor Console (501-12 Instrument Panel and Console, Removal and Installation).*
54. Connect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures).*
55. Install the battery cover.
56. Install the front seat cushion assembly. *Refer to WSM: Front Seat Cushion (501-10 Seating, Removal and Installation).*
57. Raise the vehicle on the lift.
58. 
   > **NOTE:** Make sure the rod is fully engaged on the ball joint and not on the foam washer.

    Install the high-low selector rod ball joint onto the transfer gearbox.
59. Bleed the clutch hydraulic system. *Refer to WSM: Clutch System Bleeding (308-00 Manual Transmission/Transaxle and Clutch - General Information, General Procedures).*
60. Lower the vehicle.

---

## Part 2 — LT230 transfer case (WSM 308-07A)

This part is a faithful conversion of Workshop Manual WSM-8935 §308-07A "Transfer Case — 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma — Vehicles With: 6-Speed Manual Transmission - MT82", covering the LT230 transfer case, from page 730 to page 778 of the manual. It reproduces the specifications, description and operation, general procedures, in-vehicle repairs, and the removal and installation of the transfer case exactly as printed in the source text, including all torque values, special tool numbers and warnings.

### Specification (WSM-8935 pp. 730–732 of 1212)

#### Lubricants

| Item | Specification |
|---|---|
| Recommended oil | API GL4 or GL5, MIL-L-2105 or MIL-L-2105B |
| Capacity | 2.3 litres, (4.0 pints) |

> CAUTION: Do not use any lubricant other than that specified

#### General Specification - LT230Q

| Item | Specification |
|---|---|
| Transfer case type | LT230QRS |
| Specification | Two speed reduction on main gearbox output, front and rear drive permanently engaged via a lockable differential |
| Ratios: High | 1.211:1 |
| Ratios: Low | 3.269:1 |

#### Transfer case data

| Item | Metric | Imperial |
|---|---|---|
| High/low selector finger width | 15.90 to 15.95 mm | 0.625 to 0.627 in |
| High/low selector fork finger width | 7.37 to 7.47 mm | 0.290 to 0.294 in |
| High/low selector shaft groove width | 16.0 to 16.1 mm | 0.63 to 0.64 in |
| High/low selector hub groove width | 7.5 to 7.6 mm | 0.295 to 0.30 in |
| Differential lock selector finger width | 15.90 to 15.95 mm | 0.625 to 0.627 in |
| Differential lock selector shaft groove width | 16.0 to 16.1 mm | 0.63 to 0.64 in |
| Differential lock selector fork finger width | 7.92 to 7.9 mm ([printed as such in source — source extract](#spot-fork-finger)) | 0.311 to 0.313 in |
| Differential lock selector spring free length | 84.58 mm | 3.33 in |
| Dog clutch selector fork groove width | 8.05 to 8.20 mm | 0.32 to 0.33 in |
| Differential front and rear half carrier gears load to turn: | | |
| Used gears | 0.45 kg | 1.0 lb |
| New gears | 1.72 kg | 3.8 lb |
| Thrust washer thicknesses available | 1.05 to 1.45 mm | 0.04 to 0.06 in |
| In increments of: | 0.10 mm | 0.004 in |
| Total load to turn - both sun gears fitted: | | |
| Used gears | 0.90 kg | 2.0 lb |
| New gears | 3.44 kg | 7.6 lb |
| Low range gear to high range hub clearance | 0.05 to 0.15 mm | 0.002 to 0.006 in |
| High range gear to high/low hub clearance | 0.05 to 0.10 mm | 0.002 to 0.004 in |
| Mainshaft input gear bearing pre-load | 0.05 mm | 0.002 in |
| Mainshaft input gear bearing shim thicknesses | 3.15 to 4.00 mm | 0.12 to 0.16 in |
| In increments of: | 0.05 mm | 0.002 in |
| Differential bearing pre-load | 0.05 mm | 0.002 in |
| Differential shim thicknesses available | (no values printed in source — [source extract](#spot-diff-shim)) | |
| In increments of | 0.05 mm | 0.002 in |
| Transfer case gear train torque to turn | 3.4 Nm max | 30 lbf.in max |

#### Torque Specifications

| Description | Nm | lb-ft |
|---|---|---|
| Drain plug | 30 | 22 |
| Transfer case breather banjo | 15 | 11 |
| Differential carrier bolts | 60 | 44 |
| Differential bearing nut | 72 | 53 |
| Differential lock selector lever nut | 25 | 18 |
| * Front output housing bolts | 25 | 18 |
| * Rear output housing bolts | 45 | 33 |
| *** Output flange nuts | 162 | 120 |
| * Differential lock selector housing bolts | 25 | 18 |
| High/low selector housing bolts | 25 | 18 |
| * Intermediate shaft retaining plate bolt | 25 | 18 |
| *** Intermediate shaft stake nut - Selective length non-collapsible spacer | 88 | 65 |
| * Bottom cover bolts | 25 | 18 |
| * Bearing housing cover plate bolts and stud nut | 25 | 18 |
| Transmission brake backplate bolts | 72 | 54 |
| Interlock solenoid cover bolts - if fitted | 10 | 8 |
| ** Neutral warning lamp switch | 25 | 18 |
| Transfer case front drive flange to drive shaft | 47 | 33 |
| Transfer case rear drive flange to drive shaft | 50 | 37 |
| Transfer case to gearbox extension case | 47 | 33 |

\* Apply Loctite 290 to threads
\*\* Apply Hylomar PL32 to threads
\*\*\* New nut must be fitted

| Item (generic torque table) | Nm | lbf-ft |
|---|---|---|
| METRIC | | |
| M5 | 6 | 5 |
| M6 | 9 | 7 |
| M8 | 25 | 18 |
| M10 | 45 | 33 |
| M12 | 90 | 65 |
| M14 | 105 | 75 |
| M16 | 180 | 130 |
| UNF/UNC | | |
| 1/4 | 9 | 7 |
| 5/16 | 25 | 18 |
| 3/8 | 40 | 30 |
| 7/16 | 80 | 60 |
| ! ([illegible in source; by position likely 1/2 — source extract](#spot-unf-unc)) | 90 | 65 |
| 5/8 | 135 | 100 |

The table above provided torque values for screws and bolts not previously specified.

### Description and operation (WSM-8935 p. 733 of 1212)

#### Component location

| Item | Description |
|---|---|
| 1 | Rear output housing |
| 2 | Main casing |
| 3 | Transfer box selector lever |
| 4 | Breather pipe |
| 5 | Front output housing |
| 6 | Selector housing |

#### Transfer case cross section

| Item | Description |
|---|---|
| 1 | Main casing |
| 2 | Front output housing |
| 3 | Rear output housing |
| 4 | Dog clutch |
| 5 | Transmission brake |
| 6 | Mainshaft input gear |
| 7 | Selective shim - input gear bearing pre-load |
| 8 | Intermediate gear cluster |
| 9 | Intermediate shaft |
| 10 | Spacer |
| 11 | Differential assembly |
| 12 | Selective shim - differential bearing pre-load |
| 13 | Low range gear |
| 14 | High/low selector sleeve and hub |
| 15 | High range gear and bush |
| 16 | Differential rear bearing |
| 17 | Front output shaft |
| 18 | Differential lock selector shaft |
| 19 | Selector fork |
| 20 | Rear output shaft |

#### Overview

The transfer box is a permanent 4-wheel drive, 2-speed ratio reducing transmission, incorporating high and low range outputs with mechanically lockable centre differential (diff-lock). High range has a ratio of 1.211:1 and low range 3.269:1.

High/low range and diff-lock selection are made via a single lever located next to the main gear lever.

The unit is mounted at the rear of the main transmission and transmits drive to the front and rear drive axle differentials via the drive shafts.

Integral with the output shafts is a differential assembly, which compensates for speed differences between the front and rear drive shafts. To improve traction and prevent all the power being transmitted to the drive axle differential offering the least traction, a diff-lock is provided. The diff-lock should only be engaged during severe off-road conditions where traction is poor and should be disengaged as soon as conditions permit, for example, when good traction is available. Selection of differential lock engages, through mechanical linkage, a dog clutch with the front output shaft, this action locks the centre differential and provides a fixed drive, giving equal power to the front and rear drive shafts.

The transfer box comprises 3 main assemblies:

- The main casing
- The front output housing
- The rear output housing

All housings and cover plates are sealed to the main casing by sealant. Output flange rotary seals are protected against mud and water ingress by mud shield flingers.

#### The main casing

| Item | Description |
|---|---|
| 1 | Main casing |
| 2 | Retaining plate |
| 3 | Bolt - retaining plate |
| 4 | Stake nut - intermediate shaft |
| 5 | Bearings and outer tracks - mainshaft input gear |
| 6 | Mainshaft input gear |
| 7 | Selective shim |
| 8 | Mainshaft input gear bearing housing |
| 9 | Cover plate/power take-off cover |
| 10 | Bolt - cover plate |
| 11 | Oil temperature switch (if fitted) |
| 12 | Bearings and outer tracks - intermediate gears |
| 13 | Collapsible spacer |
| 14 | Intermediate gears |
| 15 | Bottom cover plate |
| 16 | Bolt - bottom cover plate |
| 17 | O-rings - intermediate shaft |
| 18 | Intermediate shaft |
| 19 | Mainshaft oil seal |
| 20 | Locating dowel |
| 21 | Detent plug - high/low selector |
| 22 | Detent spring - high/low selector |
| 23 | Detent ball - high/low selector |

The main casing carries:

- the mainshaft input gear
- the intermediate gears
- the centre differential assembly

The front and rear output housings are bolted to either side of the main casing.

**Mainshaft Input Gear**

The transmission output shaft is splined into the mainshaft input gear, which is supported by taper roller bearings.

Input gear bearing pre-load is achieved by the use of a selective shim located in the bearing housing.

**Intermediate Gears**

The intermediate gear cluster is supported by the taper roller bearings located at each end of the cluster and runs on the intermediate shaft, which in turn, is supported at the front and rear by the main casing.

Intermediate gear bearing pre-load is achieved by means of a collapsible spacer positioned between the bearings, the amount of compression applied to the spacer is by means of a nut on the end of the intermediate shaft.

The bore of the intermediate gear is machined with a shoulder at each end to locate the bearings.

**Centre Differential Assembly**

| Item | Description |
|---|---|
| 1 | Retaining ring |
| 2 | Differential carrier - rear half |
| 3 | Low range gear |
| 4 | High/low hub |
| 5 | High/low selector sleeve |
| 6 | High/low selector shaft |
| 7 | High/low selector fork |
| 8 | Setscrew - high/low selector fork |
| 9 | High range gear |
| 10 | High range gear bush |
| 11 | Differential rear bearing |
| 12 | Bearing outer track |
| 13 | Bearing retaining nut |
| 14 | Dished thrust washers |
| 15 | Differential planet gears |
| 16 | Cross shafts |
| 17 | Differential side gears |
| 18 | Selective thrust washers |
| 19 | Differential carrier - front half |
| 20 | Bolt - differential carriers |
| 21 | Differential front bearing |
| 22 | Bearing outer track |
| 23 | Selective shim |

The centre differential assembly is supported at the front and rear by taper roller bearings, the front bearing outer track is located in the front output housing and the rear bearing outer track is located in the main casing by the rear output housing. Bearing pre-load is achieved by means of a selective shim located in the front output housing.

The centre differential rear shaft carries the low range gear, high/low selector sleeve and hub, high range gear and bush and the differential rear bearing; these components being secured to the shaft by a special staked nut.

The assembly comprises front and rear half carriers with integral shafts connected to differential side gears and planet gears mounted on cross shafts within the half carriers. Dished, non-selective thrust washers control the engagement of the planet gears with the differential side gears, whilst selective thrust washers are used to control engagement of the differential side gears and 'torque to turn' of the differential. The differential carrier halves are bolted together, a retaining ring providing positive location of the cross shafts.

The high/low selector shaft and fork are located at the side of the differential, movement of the shaft, fork and selector sleeve being controlled by the high/low selector finger. A spring loaded detent ball fitted in the main casing, locates in grooves in the shaft.

The selector fork is fitted with a spring assister and clips to reduce the effort required to move the selector lever.

#### Front output housing

| Item | Description |
|---|---|
| 1 | Hollow plug |
| 2 | High/low cross shaft housing |
| 3 | Bolt - high/low cross shaft housing |
| 4 | O-ring |
| 5 | High/low cross shaft and lever with cable ball end |
| 6 | Dog clutch |
| 7 | Front output shaft |
| 8 | Differential lock selector shaft |
| 9 | Front output housing |
| 10 | Spring and clips - differential lock |
| 11 | Bolt - Cover plate |
| 12 | Cover plate |
| 13 | Differential lock selector fork |
| 14 | Detent plug and spring - differential lock |
| 15 | Detent ball - differential lock |
| 16 | Bolt - front output housing |
| 17 | Plug |
| 18 | Circlip |
| 19 | Output shaft flange and mud shield |
| 20 | Steel washer |
| 21 | Self-locking nut |
| 22 | Felt washer |
| 23 | Oil seal |
| 24 | Output shaft bearing |
| 25 | Bearing spacer |
| 26 | High/low selector finger |
| 27 | Differential lock warning indicator switch |
| 28 | Differential lock selector finger and shaft |
| 29 | O-rings |
| 30 | Differential lock selector housing |
| 31 | Selector lever |
| 32 | Bolt - housing |
| 33 | Washer |
| 34 | Self-locking nut |

The front output housing carries:

- the front output shaft and flange
- the housing and selector
- the differential lock selector shaft and fork

**Front Output Shaft and Flange**

The front output shaft is supported in the housing by a single bearing and is splined into the differential front sun gear.

**Housing and Selector Assembly**

A high/low cross shaft is located in a housing bolted to the top of the output housing and is connected to the high/low selector finger, which locates in a slot in the selector shaft.

**Differential Lock Selector Shaft and Fork**

The differential lock selector housing is bolted to the top of the front output housing, the selector finger passes through the housing, locating in a slot in the differential lock selector shaft. The differential lock selector shaft passes through the selector fork, which is located beneath a plate bolted to the side of the output housing. The selector fork engages the dog clutch sleeve with the differential rear shaft when the splines of the sleeve and differential rear shaft are aligned. A spring loaded detent ball fitted in the output housing locates in grooves in the shaft.

#### Rear output housing

| Item | Description |
|---|---|
| 1 | Rear output shaft |
| 2 | Rear output housing |
| 3 | Bolt - rear output housing |
| 4 | Speedometer drive gear |
| 5 | Spacer |
| 6 | Output shaft bearing |
| 7 | Circlip |
| 8 | Oil seal |
| 9 | Mud shield |
| 10 | Output shaft flange |
| 11 | Felt washer |
| 12 | Steel washer |
| 13 | Self-locking nut |
| 14 | Transmission brake backplate |
| 15 | Bolt - transmission brake backplate |
| 16 | Transmission brake drum |
| 17 | Countersunk screw |
| 18 | Speedometer driven gear |
| 19 | O-ring |
| 20 | Speedometer driven gear housing |
| 21 | Seal |
| 22 | O-ring |
| 23 | Vehicle speed sensor (if fitted) |
| 24 | Allen screw (if fitted) |

The rear output housing carries the output shaft and flange and the speedometer drive and driven gears. A mechanically operated transmission brake is attached to the housing, the brake drum being attached to the output flange.

The rear output shaft is supported in the rear output housing by a single bearing and is splined into the differential rear shaft. The output shaft also carries the speedometer drive gear, which meshes with the speedometer driven gear located in the rear output housing.

A differential lock warning lamp switch operated by movement of the selector fork and shaft is screwed into the top of the output housing.

#### Lubrication

Lubrication is by splash, oil filler/level and drain plugs being located in the main casing.

Internal pressures caused by thermal expansion and contraction are avoided by the use of a plastic breather pipe venting the interior of the box to atmosphere. The pipe is attached to the top of the high/low selector housing and is routed in a continuously rising path into the engine compartment where the open end is secured to the engine cylinder block.

#### Operation

Power Flow - Transfer Box in LOW Range / Power Flow - Transfer Box in HIGH Range (illustrations in source).

The gearbox output shaft transmits power to the mainshaft input gear which is in constant mesh with one of the intermediate gears. The intermediate gears are in constant mesh with the high and low range output gears running on the differential rear shaft.

Power is transmitted to the output shafts via the differential assembly by locking either the high or low range gears to the differential rear shaft. This is achieved by means of the high/low selector fork, sleeve and splined hub.

### General procedures

#### Transfer case draining and filling (WSM-8935 p. 743 of 1212)

1. > WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
2. Position a container to collect the fluid.
3. > NOTE: Clean the area surrounding the transfer case filler/level plug.

   Remove the transfer case filler plug to vent the transfer case and assist with draining.
4. > NOTE: Clean the area surrounding the transfer case fluid drain plug.

   Remove the transfer case fluid drain plug.
5. Allow the fluid to drain.
6. Install the transfer case drain plug and clean any oil residue from the surrounding area.

   Tighten to 30 Nm (22 lb.ft).
7. > CAUTION: The transfer case oil filler plug must not be used as a transfer case oil level plug. Failure to follow this instruction may result in damage to the vehicle.

   Refill the transfer case with the recommended fluid. *Refer to WSM: Specifications (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Specifications)*.
8. Install the transfer case filler plug and clean any oil residue from the surrounding area.

   Tighten to 30 Nm (22 lb.ft).
9. Remove the container.

#### Transfer case high/low range selector rod adjustment (WSM-8935 p. 745 of 1212)

Special Tool(s):

| Tool | Number |
|---|---|
| Locking Tool High/Low Selector | 308-711 |

> NOTE: If carrying out this procedure after replacing the transfer case high/low range selector linkage, carry out steps 13 - 19.

1. Remove the floor console. *Refer to WSM: Floor Console (501-12 Instrument Panel and Console, Removal and Installation)*.
2. Reposition the LH carpet.
3. Remove the parking brake lever gaiter.

   Remove the 3 clips.
4. Release the parking brake lever.

   1. Disconnect the electrical connector.
   2. Remove the 2 bolts.
5. Remove the transmission cover panel floor covering.
6. > NOTE: Do not detach the gaiter from the selector knobs.

   Detach the gaiter from the transmission cover panel.
7. > WARNING: The gearshift lever knob will be released suddenly, keep face clear during removal. Failure to follow this instruction may result in personal injury.

   Release the gearshift lever knob.

   Release the 2 clips.
8. > WARNING: The high/low range selector lever knob will be released suddenly, keep face clear during removal. Failure to follow this instruction may result in personal injury.

   Remove the gaiter and selector levers.

   Detach the high/low range selector lever.
9. Remove the transmission cover panel.

   Remove the 11 screws.
10. > NOTE: Position the differential lock to the left, to reduce tension on the insulation.

    Remove the insulation pad.
11. Remove the insulation pad support bracket.
12. Disconnect the transfer case high/low range selector rod.

    Press the button to release the transfer case high/low range selector rod.
13. Release the adjuster.

    Release the locking block.
14. > WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

    Raise and support the vehicle.
15. > NOTE: It may be necessary to rotate the road wheels to confirm that high range is fully engaged.

    Make sure that high range is fully engaged on the transfer case.
16. Using the special tool, set the transfer case high/low range selector lever in high range.

    Insert the special tool.
17. > NOTE: Make sure the transfer case high/low range selector rod is fully engaged on the ball joint and not the foam washer.

    Connect the transfer case high/low range selector rod.
18. Push in the locking block.

    Fully engage the locking block.
19. Remove the special tool.
20. Install the insulation pad support bracket.
21. > NOTE: Position the differential lock to the left, to reduce tension on the insulation.

    Install the insulation pad.
22. Install the transmission cover panel.

    Install the screws.
23. Install the gaiter with the selector levers attached.

    Install the selector levers.

    Fully seat the gaiter.
24. Install the transmission cover panel floor covering.
25. Install the parking brake lever.

    Tighten to 25 Nm (18 lb.ft).
26. Install the parking brake lever gaiter.

    Install the clips.
27. Reposition the LH carpet.
28. Install the floor console. *Refer to WSM: Floor Console (501-12 Instrument Panel and Console, Removal and Installation)*.

### In-vehicle repair

#### Transfer case extension housing (WSM-8935 p. 750 of 1212)

**Removal**

1. Drain transfer case oil. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
2. Remove transfer case rear output shaft seal. *Refer to WSM: Transfer Case Rear Output Shaft Seal (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, In-vehicle Repair)*.
3. Mark extension housing to main casing for assembly purposes.
4. Note position of shoulder bolt, remove 6 bolts securing extension housing to main casing.

**Installation**

1. Clean extension housing, mating face on main casing and sealant from bolt threads.
2. Apply sealant, Part No. STC 4600 to mating flange on output shaft housing.
3. Fit extension housing to main casing ensuring that splines of output shaft are engaged in differential.
4. Apply sealant, Part No. STC 50552 to bolt threads.
5. Fit bolts and tighten by diagonal selection to 45 Nm (33 lbf.ft).
6. Fit transfer case rear output shaft seal. *Refer to WSM: Transfer Case Rear Output Shaft Seal (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, In-vehicle Repair)*.
7. Fill transfer case with oil. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.

#### Transfer case front output shaft seal (WSM-8935 p. 751 of 1212)

Special Tool(s):

| Tool | Number |
|---|---|
| Output Shaft Flange Holding Tool | 205-053 |
| General Purpose Puller | 100-005A |
| Replacer, Oil Seal | 307-479 |

**Removal**

1. > WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
2. Drain the transfer case. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
3. > NOTE: Mark the front driveshaft to transfer case drive flange.

   Release the driveshaft from the transfer case output drive flange.

   Remove and discard the 4 nuts.
4. Using the special tool, restrain the transfer case front output flange.

   Remove and discard the nut and felt washer.
5. Remove the transfer case front output flange.

   If necessary use the special tool to remove the transfer case front output flange.
6. Using a suitable tool, remove and discard the transfer case front output shaft seal.

**Installation**

1. > NOTE: Clean the component mating faces.

   > NOTE: Use end of tool marked 'FRONT' to fit seal.

   Using the special tool, install a new transfer case front output shaft seal.
2. > NOTE: Install a new felt washer.

   Install the transfer case front output flange.

   Install the washer.

   Install a new nut and tighten to 162 Nm (120 lb.ft).
3. > NOTE: Install new nuts.

   Tighten to 45 Nm (33 lb.ft). *(the Specification table lists the front drive flange to driveshaft at 47 Nm — both printed as such, [source extract](#spot-front-seal-45))*

   Align the position of the driveshaft in relation to the drive pinion flange.
4. Fill the transfer case. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.

#### Transfer case high/low range linkage (WSM-8935 p. 754 of 1212)

**Removal**

1. Remove the floor console. *Refer to WSM: Floor Console (501-12 Instrument Panel and Console, Removal and Installation)*.
2. Reposition the LH carpet.
3. Release the parking brake lever gaiter.

   Remove the 3 clips.
4. Release the parking brake lever.

   1. Disconnect the electrical connector.
   2. Remove the 2 bolts.
5. Remove the transmission cover panel floor covering.
6. > NOTE: Do not detach the gaiter from the selector knobs.

   Detach the gaiter from the transmission cover panel.
7. > WARNING: The gearshift lever knob will be released suddenly, keep face clear during removal. Failure to follow this instruction may result in personal injury.

   Release the gearshift lever knob.

   Release the 2 clips.
8. > WARNING: The high/low range lever knob will be released suddenly, keep face clear during removal. Failure to follow this instruction may result in personal injury.

   Remove the gaiter and selector levers.

   Detach the high/low range selector lever.
9. Remove the transmission cover panel.

   Remove the 11 screws.
10. > NOTE: To reduce tension on the insulation, position the differential lock lever to the left.

    Remove the insulation pad.
11. Remove the insulation pad support bracket.
12. Disconnect the high/low range selector rod.

    Press the button to release the fitting before disconnecting the rod.
13. Remove the high/low range linkage.

    Remove the 4 screws.

**Installation**

1. Install the high/low range linkage.

   Tighten to 7 Nm (5 lb.ft).

> NOTE: If adjustment of the transfer case high/low range selector linkage has changed, carry out the adjustment procedure. *Refer to WSM: Transfer Case High/Low Range Selector Rod Adjustment (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.

2. > NOTE: Make sure the rod is fully engaged on the ball joint and not on the foam washer.

   Connect the high/low range selector rod.
3. Install the insulation pad support bracket.
4. > NOTE: Position the differential lock to the left, to reduce tension on the insulation.

   Install the insulation pad.
5. Install the transmission cover panel.

   Install the screws.
6. Install the gaiter with the selector levers attached.

   Install the selector levers.

   Fully seat the gaiter.
7. Install the transmission cover panel floor covering.
8. Install the parking brake lever.

   Tighten to 25 Nm (18 lb.ft)
9. Install the parking brake lever gaiter.

   Install the clips.
10. Reposition the LH carpet.
11. Install the floor console. *Refer to WSM: Floor Console (501-12 Instrument Panel and Console, Removal and Installation)*.

#### Transfer case input shaft seal (WSM-8935 p. 759 of 1212)

Special Tool(s):

| Tool | Number |
|---|---|
| Installer, seal | 308-518 |

**Removal**

1. Disconnect the battery ground cable. *Refer to WSM: Battery Disconnect and Connect (414-01 Battery, Mounting and Cables, General Procedures)*.
2. > WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
3. Remove transfer case. *Refer to WSM: Transfer Case (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Removal)*.
4. Remove and discard the transfer case input shaft seal.

**Installation**

1. Using the special tool, install a new transfer case input shaft seal.
2. Install the transfer case. *Refer to WSM: Transfer Case (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, Installation)*.
3. Connect the battery ground cable. *Refer to WSM: Battery Connect (414-01 Battery, Mounting and Cables, General Procedures)*.

#### Transfer case lower cover (WSM-8935 p. 761 of 1212)

**Removal**

1. Raise vehicle on ramp.
2. Drain transfer case oil. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
3. Remove 10 bolts securing lower cover to transfer case and remove cover.

**Installation**

1. Clean lower cover and mating face on transfer case.
2. Clean bolt threads.
3. Apply sealant, Part No. STC 50552 to bolt threads.
4. Apply sealant, Part No. STC 4600 to lower cover sealing face.
5. Position lower cover, fit bolts and tighten to 25 Nm (18 lbf.ft).
6. Fill transfer case with oil. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
7. Lower vehicle on ramp.

#### Transfer case rear cover (WSM-8935 p. 762 of 1212)

**Removal**

1. Raise vehicle on 4 post ramp.
2. Mark rear cover to bearing housing for assembly purposes.
3. Noting fitted position of stud bolt and harness clip bracket, remove 5 bolts and stud bolt securing rear cover.
4. Collect harness clip bracket.
5. Remove rear cover.

**Installation**

1. Clean rear cover and mating face.
2. Apply sealant, Part No. STC 4600 to rear cover mating face.
3. Align reference marks, fit rear cover.
4. Clean rear cover bolts and apply sealant, Part No. STC 50552 to threads of bolts and stud nut.
5. Position clip bracket, fit stud nut and bolts, tighten by diagonal selection to 25 Nm (18 lbf.ft).
6. Check/top-up transfer case oil. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
7. Lower vehicle.

#### Transfer case rear output shaft seal (WSM-8935 p. 763 of 1212)

**Removal**

1. Loosen brake shoe adjuster bolt.
2. Remove rear drive shaft. *Refer to WSM: Rear Driveshaft (205-01 Driveshaft, Removal and Installation)*.
3. Remove screw securing brake drum.
4. Remove brake drum.
5. Restrain transfer case drive flange using LRT-51-003, remove and discard drive flange nut, remove and discard steel and felt washers.
6. Using LRT-99-500 if necessary, remove drive flange from transfer case.
7. Remove and discard rear output shaft oil seal from transfer case.

**Installation**

1. Clean seal recess.

   > CAUTION: Oil seal must be fitted dry.
2. > CAUTION: Oil seal must be fitted dry.

   Install new seal using LRT-41-012.

   > NOTE: Use end of tool marked 'REAR' to instal seal.
3. Position drive flange, instal new felt and steel washers.
4. Position LRT-51-003, instal and tighten new drive flange nut to 148 Nm (109 lbf.ft).
5. Position brake drum and tighten screw.
6. Tighten adjuster bolt to 25 Nm (18 lbf.ft) then back off 1 ! turns ([illegible in source; likely 1 1/2 turns — source extract](#spot-backoff)).
7. Check that brake drum is free to rotate.
8. Install drive shaft. *Refer to WSM: Rear Driveshaft (205-01 Driveshaft, Removal and Installation)*.
9. Top-up transfer case oil. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.

### Removal — transfer case (WSM-8935 p. 766 of 1212)

Special Tool(s):

| Tool | Number |
|---|---|
| Power train Assembly Jack | HTJ1200-02 |
| Transfer Case Support | 100-045 |

1. Release the parking brake lever gaiter.

   Release the 3 clips.
2. Remove the parking brake lever clevis pin.

   Remove the pin.
3. > WARNING: Do not work on or under a vehicle supported only by a jack. Always support the vehicle on safety stands.

   Raise and support the vehicle.
4. Release the intermediate pipe from the catalytic converter.

   Remove and discard the 2 nuts.
5. Release the tail pipe from the intermediate pipe.

   Remove and discard the 3 nuts.

   Remove and discard the gasket.
6. Remove the intermediate pipe and muffler.
7. > NOTE: Mark the front driveshaft to transfer case drive flange.

   Remove and discard the 4 nuts.

   Using a suitable tie strap, secure the driveshaft to one side.
8. Remove the 4 nuts from the rear driveshaft to transfer case.

   Mark the position of the driveshaft in relation to the drive pinion flange.
9. Using a suitable tie strap, secure the rear driveshaft to the chassis.
10. Disconnect the electronic speedometer electrical connector from the transfer case.
11. Disconnect the LH earth cable from the transfer case.

    Remove the nut.
12. Disconnect the RH earth cables from the transfer case.

    Remove the bolt.
13. > NOTE: Make sure that all openings are sealed. Use new blanking caps.

    Remove the transfer case breather pipe bolt.

    Remove and discard the sealing washers.
14. Disconnect the transmission range selector warning lamp electrical connector.

    1. Disconnect the electrical connector.
    2. Release the electrical connector from the bracket.
15. Disconnect the differential lock detection switch electrical connector.

    1. Disconnect the electrical connector.
    2. Release the electrical connector from the bracket.
16. Disconnect the transmission range selector rod.

    Press the button to release the fitting before disconnecting the rod.
17. Remove the retaining clip at the lower end of the pivot arm.
18. Remove the differential lock control operating rod.

    Remove the nut.
19. Release the transmission wiring harness.

    Remove the nut and bolt.
20. Drain the transfer case. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
21. Remove the 4 bolts.
22. Install the special tool.
23. Install the special tool.
24. > NOTE: Raise the transmission jack.

    Remove the right-hand transfer case mount.

    Remove the 4 bolts.

    Remove the nut.
25. With assistance, remove the transfer case.

    Remove the 4 bolts.

    Remove the 2 nuts.

### Installation — transfer case (WSM-8935 p. 773 of 1212)

Special Tool(s):

| Tool | Number |
|---|---|
| Powertrain Assembly Jack | HTJ1200-02 |
| Transfer Case Support | 100-045 |

Materials:

| Name | Specification |
|---|---|
| Silicone Sealant | WSE-M4G323-A4 |

1. With assistance, install the transfer case.

   Apply sealant to the bolt threads.

   Tighten the bolts to 45 Nm (33 lb.ft).

   Tighten the nuts to 45 Nm (33 lb.ft).
2. > NOTE: Lower the transmission jack.

   Install the right-hand transfer case mount.

   Tighten the bolts to 85 Nm (63 lb.ft).

   Tighten the nut 48 Nm (35 lb.ft). (Printed without "to" in source.)
3. Remove the special tool.
4. Remove the special tool.
5. Install the bolts.

   Apply sealant to the bolt threads.

   Tighten to 25 Nm (18 lb.ft).
6. Secure the transmission wiring harness.

   Tighten to 45 Nm (33 lb.ft).
7. Install the differential lock control operating rod.

   Tighten the nut to 25 Nm (18 lb.ft).
8. Install the new retaining clip at the lower end of the pivot arm.
9. > NOTE: Make sure the rod is fully engaged on the ball joint.

   Connect the high/low range selector rod.
10. Connect the differential lock detection switch electrical connector.

    1. Connect the electrical connector.
    2. Secure the electrical connector to the bracket.
11. Connect the differential lock warning lamp electrical connector.

    1. Connect the electrical connector.
    2. Secure the electrical connector to the bracket.
12. > NOTE: Remove and discard the blanking caps.

    Install the transfer case breather pipe bolt.

    Install new sealing washers.

    Tighten the bolt to 15 Nm (11 lb.ft).
13. Tighten to 12 Nm (9 lb.ft). (No descriptive step text printed in source — [source extract](#spot-lt230-13-14).)
14. Tighten to 45 Nm (33 lb.ft). (No descriptive step text printed in source — [source extract](#spot-lt230-13-14).)
15. Connect the electronic speedometer electrical connector to the transfer case.
16. > NOTE: Remove and discard the tie strap.

    Tighten to 45 Nm (33 lb.ft).

    Align the position of the driveshaft in relation to the drive pinion flange.
17. > NOTE: Install new nuts.

    > NOTE: Clean the driveshaft drive flanges and mating faces.

    Tighten to 47 Nm (35 lb.ft).

    Align the position of the driveshaft in relation to the drive pinion flange.
18. Install the intermediate pipe and muffler.
19. Secure the tail pipe to the intermediate pipe.

    Install a new gasket.

    Tighten the new nuts to 30 Nm (22 lb.ft).
20. Secure the intermediate pipe to the catalytic converter.

    Loosely install the new nuts.

    1. Tighten the new nuts to 30 Nm (22 lb.ft).
21. Fill the transfer case. *Refer to WSM: Transfer Case Draining and Filling (308-07A Transfer Case - 2.4L Duratorq-TDCi HPCR (103kW/140PS) - Puma, General Procedures)*.
22. Lower the vehicle.
23. Install the parking brake lever clevis pin.

    Install a new pin.
24. Secure the parking brake lever gaiter.

    Install the 3 clips.
