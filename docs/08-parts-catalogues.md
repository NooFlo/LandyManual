# Parts catalogues and exploded drawings — Defender 110 Station Wagon 2.4 TDI (2010 MY)

Where to find assembly/exploded drawings with part numbers for every assembly, plus VIN-based part identification (essential on the Puma Defender) and extracted genuine part numbers.

## 1. Official JLR parts source — Defender 2007–2016 (L316)

**[Jaguar Land Rover Classic Parts — Defender 2007–2016 (L316)](https://parts.jaguarlandroverclassic.com/parts/index/hierarchy/id/10/brand/land-rover/)** is the official online parts catalogue for this vehicle. **A full local harvest of this catalogue (all 19 categories, 559 exploded drawings) exists at [`../jlr-classic-parts/`](../jlr-classic-parts/README.md); its 19 category part tables + structured harvest JSON are mirrored in this repo at [`parts-harvest/`](../parts-harvest/README.md) (the 552 official SVG drawings are local-only — see `../MANIFEST.md`).** Browsing hierarchy (each category opens exploded-view drawings with callout IDs and genuine part numbers):

| Category | Category |
|---|---|
| Accessories | Axles & Suspension |
| Body & Chassis | Body Electrics |
| Braking Systems | Cooling & Heating |
| Engine | Exhaust Systems |
| Fuel & Emission Systems | Gearbox |
| Interior Trim | Lubricants & Cleaners |
| Paint & Car Care | Seats |
| Special Vehicle Options | Steering |
| Stowage | Transfer Box |
| Vehicle & Engine Controls | |

Dealer/workshop parts lookup for the same vehicle is the Microcat-based JLR system; the same exploded diagrams and supersession chains apply.

## 2. VIN identification — how Puma part change points work

> On 2007-on Defenders, major-unit serial numbers have little significance for parts ordering. **All powertrain and drivetrain change points are documented by VIN only** in Land Rover parts catalogues. Example: the 2.4 litre engine was fitted up to the end of the 2011 model year — shown in catalogues as "up to (VIN) BA999999" / "from (VIN) CA000001 on".

VIN breakdown (17 characters):

| Position | Meaning | Codes |
|---|---|---|
| 1–3 | Manufacturer | SAL = Jaguar Land Rover |
| 4 | Marque | L = Land Rover |
| 5 | Model | D = Defender |
| 6 | Class | H = 110 · K = 130 · V = 90 · B = 110 extra heavy duty · W = 90 extra heavy duty |
| 7 | Body style | A = Regular · B = 3-door station wagon · F = 4-door crew cab (not HiCap) · H = HiCap ± crew cab · L = Soft top · M = 5-door station wagon · N = Hard top · R = Single cab pick-up · S = Double cab pick-up · T = 2-door HiCap pick-up · V = Crew cab HiCap pick-up · W = 2-door chassis cab · X = 4-door chassis cab · Y = 5-door utility station wagon |
| 8 | **Engine** | **S = 2.4 litre, EU4 Euro spec.** · T = 2.4 litre, rest of world (EU2) · N = 2.4 EU4 military 24V · W = 2.4 ROW military 24V · P = 2.2 EU5 · R = 2.2 ROW |
| 9 | Steering & gearbox | 7 = RHD 6-speed manual · 8 = LHD 6-speed manual |
| 10 | **Model year** | 7=2007 · 8=2008 · 9=2009 · A=2010 · **B=2011** · C=2012 … F=2015 |
| 11 | Manufacturing plant | A = Solihull UK · C = Zimbabwe · D = Thailand · F = Knocked-down kit · J = Malaysia · K = Kenya · P = Pakistan · W = Turkey |
| 12–17 | Serial number | e.g. 444247 |

Example: `SALLDHMP7DA444247` = Defender 110, 5-door station wagon, 2.2 EU5, RHD 6-speed manual, 2013 MY, Solihull. **This vehicle — VIN `SALLDHMS8AA790935` — is a 2010 MY car (model-year code A, not B) with engine code S (2.4 EU4), position 9 = 8 (LHD 6-speed manual), body M (5-door station wagon), built Solihull; it sits BEFORE the BA→CA (2.4→2.2) and DA444246 change points.** VIN locations: stamped RH side of chassis toward the rear of the front lashing eye; bottom of the windscreen glass (RH side, visible externally); plate on the brake pedal box in the engine compartment.

## 3. Free PDF catalogue — Rimmer Bros QuickFinder (Defender 2007 on, Edition 2.1)

Download: [rimmerbros.com — Defender 2007 on QuickFinder (PDF)](https://rimmerbros.com/images/PDFs/Defender_07_Catalogue_2018_new.pdf)

Assembly-by-assembly contents: Service Kits · Filtration · Wipers · Windscreen & Rear Window Washers · Lighting · Bulbs · Drive Belts · Glow Plugs · Brakes · Suspension Kits · Front Suspension · Rear Suspension · Steering · Clutch · Transmission · Cooling · Heating & Air Conditioning · Engine Electrics · Engine Gaskets · Engine Oil Seals · EGR · Engine & Gearbox Mountings · Window Regulators · Wheel Fittings · Paints.

Part-number key: plain number = Genuine (Land Rover boxed); `P1` suffix = OEM; `P` suffix = aftermarket.

### Extracted genuine part numbers (2.4-relevant — apply to this 2010 MY car, VIN SALLDHMS8AA790935)

**Service kit** (air + fuel + oil filter + sump plug with seal):
- 2.4L & 2.2L up to VIN DA444246 (element-type oil filter): **LL1539** (Land Rover), LL1539BM (Bearmach)
- 2.2L from VIN DA444247 on (spin-on oil filter): LL1539BPLATE (Britpart)

**Filtration:**

| Item | Application | Part No. |
|---|---|---|
| Oil filter (element type) | 2.4L & 2.2L up to VIN DA444246 | **LR030778** (Land Rover) |
| Oil filter (spin-on) | 2.2L from VIN DA444247 on | LR104384 |
| Engine sump plug & washer | all | **1013938** (Land Rover) |
| Air filter | 2.4/2.2 TDCi | **PHE500060** (Land Rover) |
| Fuel filter head & spin-on cartridge assembly | 2.4/2.2 TDCi | **WJN500190** (Land Rover) |
| Fuel filter cartridge only | 2.4/2.2 TDCi | **WJI500040** (Land Rover) |

**Wipers (windscreen):** blade **LR079891**; wiper arm RHD **DKB000061PMD** / LHD **DKB000051PMD**; arm-nut cap LR058466; arm nut DLP500010; wheelbox **DKU500010**; wiper motor assembly **LR082012**; parking switch LR057182; gear & link DLW000020; carbon brush set DLZ000010; retaining strap DLC500010; seating pad DKE000010.

**Rear door wiper:** blade LR079891; arm **LR033006**; motor assembly **LR078424**; motor seal DKK500010; arm nut NH108041L.

**Windscreen/rear window washers:** reservoir single-pump **DMB500130** (without rear wash) / two-pump **DMB500120** (with rear wash); filler cap DMG10001L; windscreen pump **DMC100550**; rear pump DMC100540; pump seal LR027687; non-return valve AMR6676; windscreen jet **LR061677**; rear jet LR061678; washer hose DNC101720.

*(Sections from Lighting onwards — brakes, suspension, steering, clutch, transmission, cooling, HVAC, engine — are in the linked PDF; fetch reached the washer section before the extraction limit. Contact me with the assemblies you need most and I'll extract them in targeted follow-ups.)*

## 4a. Gap 3 — documents with exploded/assembly drawings (audit)

**Update (2026-11-29): Gap 3 is now CLOSED — a full harvest of the JLR Classic Parts catalogue exists locally at [`../jlr-classic-parts/`](../jlr-classic-parts/README.md) (559 exploded drawings, including 552 official SVG vector files, 19 category part tables, and the structured `l316-parts-harvest.json`). A VIN-filtered parts list for this car (A790935) is produced as `docs/17-vin-filtered-parts.md`.** The original audit finding is kept below for the record.

**Finding: there is no freely downloadable official Land Rover PDF parts catalogue for the Puma (L316) Defender.** The official exploded-view drawings with callout IDs and part numbers for this vehicle live in the Microcat-based **JLR Classic Parts** website as interactive diagrams (specification data, schematic diagrams and supersession information per assembly). Free downloadable documents that cover assemblies:

1. **JLR Classic Parts (official, interactive):** the assembly tree is bot-fetchable per category. URL pattern: `https://parts.jaguarlandroverclassic.com/parts/index/hierarchy/id/<model.category[.subcategory]>/brand/land-rover/`. Verified example — **Front Axle** (`id/10.55838.56333/`) lists the exploded-drawing groups with VIN applicability: Case Assembly Front, Crownwheel & Pinion (Front 2-Pin / Front 4-Pin), Differential Assembly, Drive Shafts, Front Axle Assembly (90/110/130 wheelbase), Front Axle Hub, Swivel Pin Housing — all `((V)FROM7A000001)`. Each group opens the drawing with callout IDs and part numbers in a browser. Category IDs found: Axles & Suspension `10.55838` (Front Axle `…56333`), Body & Chassis `10.55839` (Chassis `…56339`).
2. **Rimmer QuickFinder (free PDF, integrated above):** per-assembly line illustrations with genuine part numbers — the best free PDF document for 2007-on assemblies.
3. **landrover-club.net — "defender 90 110 parts catalogue.pdf" (33.6 MB, tagged Defender L316 90/110):** free download at `https://en.landrover-club.net/manual_download.php?id=518` — the download page works in a normal browser but is bot-blocked. Verify on download whether it is the L316-era catalogue.
4. **Rovers North 2016 Defender Parts Guide (free PDF):** `https://blog.roversnorth.com/pdf-viewer/2016/2016-Defender-Parts-Guide.pdf` — organised by assembly (engine, cooling, suspension, brakes…), but NAS-market oriented (V8/Tdi/Td5-era listings): useful only for carry-over chassis/body assemblies.
5. **Older official PDF parts catalogues** (section 4 below): freely downloadable official Land Rover exploded-view catalogues, but pre-Puma — carry-over parts only.

## 4. Older official PDF parts catalogues (fuddymuckers.co.uk mirror)

These pre-date the Puma and are only valid for carry-over chassis/body assemblies — cross-check every number against a L316/VIN-based source:

- [Ninety Parts Catalogue 1994-08 (RTC9868CF)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_RTC9868CF1994-08_Land_Rover_Ninety_Parts_Catalogue.pdf)
- [One Ten Parts Catalogue 1987MY on (RTC9932CE)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_RTC9932CE-199408_Parts_Catalogue_Land_Rover_One_Ten_1987MY_On.pdf)
- [Defender 90/110 NAS Parts Catalogue (RTC9962FP)](https://www.fuddymuckers.co.uk/rtfm/Defender/RTC9962FP.pdf)
- [Defender XD & Ambulance commercial Parts Catalogue 1999](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_2320D-128-721-1999_Defender_XD_and_Ambulance_commercial_Parts_Catalogue.pdf)
- [Full document index](https://www.fuddymuckers.co.uk/rtfm/Defender/)

## How to order the right part for this Defender 110 (2010 MY 2.4, VIN SALLDHMS8AA790935)

1. Read your **VIN** (three locations listed above). Confirm model year A (2010) and engine S (2.4) — this car's VIN decodes: H = 110, M = 5-door station wagon, S = 2.4 litre EU4, 8 = LHD 6-speed manual, A = 2010 MY, A = Solihull, serial 790935.
2. Identify the assembly in the Workshop Manual index ([01-workshop-manual-index.md](01-workshop-manual-index.md)) to name the component precisely.
3. Look up the exploded drawing: JLR Classic Parts (L316) category → diagram → callout ID → part number, or the QuickFinder PDF assembly section.
4. Respect the **VIN change points** (e.g. DA444246 boundary for oil-filter type; BA→CA boundary for the 2.4→2.2 engine change) — this 2010 MY 2.4 (A790935) sits before these.
5. Check supersessions with the supplier; genuine Land Rover parts are recommended (see [05-general-information-and-safety.md](05-general-information-and-safety.md)).
