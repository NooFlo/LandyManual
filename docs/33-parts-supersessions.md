# 33 — Parts supersessions

Supersession (part-number replacement) data for the parts used by **SALLDHMS8AA790935** —
Land Rover Defender 110 Station Wagon (5-door), 2010 MY, LHD, 2.4L Duratorq-TDCi HPCR "Puma"
(engine code S), MT82 gearbox + LT230 transfer box.

- Catalogue VIN code for this car: **AA790935** (see `docs/16` and `docs/08` §2 for how Puma
  change points work; comparisons run `7A… < 8A… < 9A… < AA… < BA… < CA…`).
- Sources: local harvest `jlr-classic-parts/l316-parts-harvest.json` (559 drawings, 10,096
  part lines, harvested 2026-11-29) **plus** a light targeted scrape of the live JLR Classic
  Parts site (13 page fetches, see §6 Method).
- **Nothing on this page is a substitute for a dealer/Microcat check against the VIN.**
  JLR's supersession chains are maintained per-VIN in the dealer Microcat system; the Classic
  Parts web shop shows only what is currently sellable. See §7 before ordering.

---

## 1. What the local harvest already contains

The harvest's per-part schema (identical on every one of the 10,096 part lines):

| Field | Content | Example |
|---|---|---|
| `variant` | Fitment/variant text, incl. VIN markers | `TO VINBA401519` |
| `part_no` | Part number as shown in the drawing table | `LR073675` |
| `name` | Product name on the shop page | `LR073675 - Land Rover Plug - Oil` |
| `price` | Price incl. VAT at harvest time | `7.67` |
| `product_id` | Shop product ID | `274765` |
| `url` | Direct shop product-page URL | `…/1013938-plug-oil.html?code=61519` |

**There is no dedicated supersession field.** What the harvest nevertheless encodes:

1. **URL-key ↔ part-number mismatches (the big one).** The shop page URL *key* is frozen at
   the number the product was first listed under, while the `part_no` shown in the drawing
   table is the number currently sold. Where they differ, the URL key is the **original**
   number and the listed number the **current** one. Worked example: sump plug listed as
   `LR073675 - Land Rover Plug - Oil` but sold on the page
   `…/1013938-plug-oil.html` → the familiar Defender sump plug **1013938 → LR073675**.
   The harvest contains **1,267 such mismatch pairs** machine-extractable this way (all
   assemblies, most of them trim/fastener/electrical lines). This is an *inference* — it was
   confirmed by scraping for the service items in §3, not verified for all 1,267.
2. **Variant-text notes** captured verbatim where the catalogue calls out a replacement:
   - `Plastic Version No Longer Available; Primed Alternatives Still Available`
     (wheelarch eyebrows MRC9377/MRC9378, ALO710010 — drawings 61328, 61372)
   - `Fuel Cooler Replaced By Bridge Pipe And Bracket Assy In Vehicles Compliant With EU5
     Level Emissions — FROM VINDA432380` (drawing 61624 area, does **not** apply to this
     pre-DA car)
   - `When Used To Replace Earlier Level, Must Be Fitted In Pairs — FROM VINCA416580`
     (rear capping finishers LR039961/LR039962, drawing 61347; later than this car)
   - `Serviced in Assembly Only` (CV joints, front-axle drawing 61280 — see §4)
3. **A single global caveat** in the harvest header: *"Vehicle applicability is stated by
   VIN. Prices as displayed at harvest time (inc VAT). Verify supersessions with a dealer
   before ordering."*

## 2. How the JLR Classic Parts site itself expresses supersessions

Scraping confirmed three mechanisms, all **server-rendered in plain HTML** (no JS needed):

1. **Product pages of superseded (NLA) parts** carry a `Supersession Information` block:
   *"This part has been superseded by one or more of the following parts"* — with links to
   the replacement product page(s), and a banner that the part is not purchasable online.
   Example scraped: `1013938-plug-oil.html` → *superseded by* **LR073675**.
2. **Drawing pages** render a `supersession-breakdown` div per affected line — the full
   chain, oldest first, with a `↳` arrow between numbers. Example scraped (drawing 61521):
   `LR004459 - Filter - Engine Oil - Element ↳ LR030778 - Filter - Engine Oil - Element`.
3. **Currently-active parts simply have no supersession block** (e.g. the LR030778 product
   page scraped clean). Absence of a block therefore means "no supersession shown on this
   page", not "never superseded".

## 3. Supersession chains relevant to this car (VIN AA790935)

Chains read oldest → current. **[S]** = scraped from the live site (2026 scrape, see §6);
**[H]** = derived from harvest URL-key/part-number mismatch; **[H+S]** = seen in both.
"Applies" = the line whose VIN range contains AA790935.

### 3.1 Engine service items (2.4 Puma, drawings 61517–61522)

| Item | Chain | Applies to this car | Price (harvest) |
|---|---|---|---|
| Engine oil filter element | LR004459 → **LR030778** [H+S] | LR030778 (£9.59) — drawing 61521 (2.4, "to BA999999") | 9.59 |
| Sump plug (M14×1.5, 13 mm head, incl. seal) | 1013938 → **LR073675** [H+S] | LR073675 | 7.67 |
| Oil pan gasket | LR004409 (to 7A999999) → LR006957 (from 8A000001) → LR032154 [H] | LR006957 page for this car; current listed number LR032154 — confirm with dealer | 19.70 |
| Oil cooler | LR004426 → **LR029928** [H+S] | LR029928 | 294.59 |
| Thermostat | LR004557 / LR005894 are *alternatives*, not a chain [S] | both offered on drawing 61521; fit as per VIN | 91.69 / 44.17 |
| Air filter element | **PHE500060** — no supersession shown [S] | PHE500060 | 30.48 |
| Air cleaner housing | PHB500320 → PHB500340 → **LR031342** [S] | LR031342 (housing only, drawing 61557) | — |
| Air cleaner cover / ducts | PHC500060 → **PHC500070**; PHD500930 → **PHD500950**; PHD500940 → **LR031365** [S] | current numbers as bolded | — |
| Fuel filter assembly | **WJN500190** — no supersession shown [S] | WJN500190 | 119.96 |
| Fuel filter element | **WJI500040** — no supersession shown [S] | WJI500040 | 47.39 |
| Oil pump drive chain | **LR004405** — no supersession shown [H] | LR004405 (drawing 61517) | 118.06 |
| Oil pump | **LR004868** — no supersession shown [H] | LR004868 | 233.81 |
| Oil pan stud | LR004354 (to 7A999999) → **LR005629** (from 8A000001) [H] | LR005629 | 2.96 |
| Sump/frame fasteners | 4558527 → **FS106206**; FS108251ML → FS108252 → **FS108256** [H+S] | current numbers as bolded | — |

**Service kit LL1539** (air + fuel + oil filter + sump plug with seal, listed in
`docs/08` §3 from the Rimmer Bros QuickFinder) is a **trade kit, not a JLR Classic Parts
product** — it does not appear anywhere in the harvest. Its components individually
supersede as above: LL1539's value is convenience, not a separate supersession chain.

### 3.2 Brakes (drawings 61467–61479)

| Item | Chain | Applies to this car | Price (harvest) |
|---|---|---|---|
| Front disc (ventilated, from VIN9A777777) | FTC902 → **LR017952** [H+S] | LR017952 | 124.57 |
| Front disc (non-ventilated, to VIN9A777776) | FRC7329 → LR017951 [S] | n/a (this car has vented) | — |
| Front pads | **SFP000260** — no supersession shown [H] | SFP000260 | 129.48 |
| Rear disc, 110 wheelbase (ABS) | SDB000330 → **LR018026** [H+S] | LR018026 | 117.85 |
| Rear pads, 110 wheelbase | **SFP000250** — no supersession shown [H] | SFP000250 | 74.34 |
| Rear pads, 90 wheelbase (n/a) | SFP000270 → LR032954 [S] | n/a | — |
| Rear disc shield RH | SMD100261 → **LR017960** [S] | LR017960 | 33.54 |
| Rear disc shield LH | SMD100271 → **LR017961** [S] | LR017961 | 33.54 |
| Shield/disc bolt M10 | UYG500030 → LR082331 (change at GA481816, later than this car) [S] | UYG500030 page applies; current listed number LR082331 | 6.60 |

### 3.3 Clutch and flywheel (drawings 61545, 61565, 61782)

| Item | Chain | Applies to this car | Price (harvest) |
|---|---|---|---|
| Clutch repair kit | LR012199 → LR037956 → LR048731 → **LR174647**; alternative start LR029894 joins at LR037956 [H+S] | this car sits in "TO VINBA401552" → the LR012199 page, current kit **LR174647** | 468.35 |
| Flywheel | LR006953 → **LR033026** [H+S] | this car < BA401519 → LR033026 | 909.05 |
| Flywheel bolt | LR004373 → **LR045965** [S] | LR045965 | — |

### 3.4 MT82 gearbox (drawings 61567–61572) and LT230 transfer box (61767–61779)

| Item | Chain | Source drawing |
|---|---|---|
| MT82 input shaft bearing | LR004982 → **LR006730** [S] | 61568 |
| MT82 case (transmission & clutch) | LR007317 → LR030058; LR005153 shown current [S] | 61567 |
| MT82 transmission case | LR006082 → **LR009013**; TRE500060 → **LR030060** [S] | 61567 |
| MT82 gearbox assembly listings | LR008129 → LR008997 → LR008998 → LR020329 → LR031752 → **LR039149**; TRC500110 → TRC500140 → TRC500150 → LR019963 → LR030744 → LR031954 → **LR033342** [S] — whole-unit listings, not service parts | 61567 |
| LT230 casing fasteners | FS108251ML → FS108252 → **FS108256**; FB110091ML → **FB110096M** [S] | 61774 |
| LT230 filler/level plug 608246, drain plug 599552, sealing washer FRC4808 | no supersession shown [H] | 61774 |

### 3.5 Cooling (drawings 61486–61488) and wipers (61462–61463)

| Item | Chain | Applies to this car | Price (harvest) |
|---|---|---|---|
| Radiator | **no supersession shown** for the radiator itself [S]; drawing 61488 shows only cowl PGK500450 → PGK500480 and decal/fastener chains | see link table | — |
| Windscreen wiper motor | DLB500170 → LR041307 → **LR055350** [H+S] | this car < CA422648 → DLB500170 page, current motor **LR055350** | 258.88 |
| Wiper blade 315 mm (to GA479883) | DKC000110PMD → LR079891 → **LR154774** [H+S] | current blade **LR154774** (LHD arm DKB000051PMD) | 66.01 |
| Wiper parking switch | 520160 → **LR057182** [H+S] | LR057182 | 32.17 |
| Wiper motor lead link | YMQ000610 → **LR016445** [S] | LR016445 (this car: "TO VIN8A999999" row) | 45.13 |
| Blanking plug (wiper) | DYB000030 → **LR014315** [S] | LR014315 | — |

## 4. NLA / "serviced in assembly only" items in the harvest

- **Front axle CV joints** (drawing 61280, Drive Shafts): all CV joint callouts link to a
  generic placeholder page `nla-joint-cv.html` marked *"Serviced in Assembly Only"* — the
  joints are not sold separately; the **drive-shaft assembly** is the service part.
  The same placeholder page is reused wherever a callout has no purchasable item (it also
  appears on the radiator-hose drawings 61486/61487 and seat drawing 61624 — treat those
  links as catalogue placeholders, not real CV-joint cross-references).
- **Black plastic wheelarch eyebrows** (MRC9377/MRC9378, ALO710010): *"Plastic Version No
  Longer Available; Primed Alternatives Still Available"* — buy primed (unpainted) and paint.

## 5. Link table — where to check current supersession/price

Direct URLs into the official JLR Classic Parts catalogue (parts.jaguarlandroverclassic.com).
Drawing pages show the full exploded view **with live supersession chains and prices**;
product pages show the current price and, for superseded items, the replacement. Prices
below are harvest-time (inc VAT) and will drift.

| # | Assembly / item | Drawing page | Key product page(s) |
|---|---|---|---|
| 1 | Engine oil filter element (LR030778, 2.4) | [61521 Oil Cooler And Filter (2.4)](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56360.61521/brand/land-rover/) | [LR030778 product page (original LR004459 key)](https://parts.jaguarlandroverclassic.com/lr004459-filter-engine-oil-element.html?code=61521) |
| 2 | Sump plug 1013938 → LR073675 | [61519 Oil Pan / Level Indicator (2.4)](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56360.61519/brand/land-rover/) | [1013938 product page with supersession block](https://parts.jaguarlandroverclassic.com/1013938-plug-oil.html?code=61519) · [LR073675 replacement](https://parts.jaguarlandroverclassic.com/lr073675-plug-oil-drain.html) |
| 3 | Oil cooler (LR029928) | [61521 as above](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56360.61521/brand/land-rover/) | [LR029928 product page (original LR004426 key)](https://parts.jaguarlandroverclassic.com/lr004426-oil-cooler.html?code=61521) |
| 4 | Thermostats (LR004557 / LR005894) | [61521 as above](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56360.61521/brand/land-rover/) | [LR004557](https://parts.jaguarlandroverclassic.com/lr004557-thermostat.html?code=61521) · [LR005894](https://parts.jaguarlandroverclassic.com/lr005894-thermostat.html?code=61521) |
| 5 | Oil pump & drive chain (LR004868, LR004405) | [61517 Oil Pump (2.4)](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56360.61517/brand/land-rover/) | [LR004868](https://parts.jaguarlandroverclassic.com/lr004868-pump-oil.html?code=61517) · [LR004405](https://parts.jaguarlandroverclassic.com/lr004405-chain-oil-pump-drive.html?code=61517) |
| 6 | Air filter element PHE500060 | [61557 Air Cleaner](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55845.56367.61557/brand/land-rover/) | [PHE500060](https://parts.jaguarlandroverclassic.com/phe500060-element-air-cleaner.html?code=61557) |
| 7 | Fuel filter assembly WJN500190 / element WJI500040 | [61560 Fuel Filter](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55845.56367.61560/brand/land-rover/) | [WJN500190](https://parts.jaguarlandroverclassic.com/wjn500190-filter.html?code=61560) · [WJI500040](https://parts.jaguarlandroverclassic.com/wji500040-element-fuel-filter.html?code=61560) |
| 8 | Front discs/pads (LR017952, SFP000260) | [61467 Front Brake Discs And Calipers](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55841.56352.61467/brand/land-rover/) | [LR017952 (original FTC902 key)](https://parts.jaguarlandroverclassic.com/ftc902-disc-brake.html?code=61467) · [SFP000260 pads](https://parts.jaguarlandroverclassic.com/sfp000260-set-pad-front-brake-system.html?code=61467) |
| 9 | Rear discs/pads, 110 (LR018026, SFP000250) | [61468 Rear Brake Discs And Calipers (ABS)](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55841.56352.61468/brand/land-rover/) | [LR018026 (original SDB000330 key)](https://parts.jaguarlandroverclassic.com/sdb000330-disc-solid-brake.html?code=61468) · [SFP000250 pads](https://parts.jaguarlandroverclassic.com/sfp000250-set-pad-rear-brake-system.html?code=61468) |
| 10 | Handbrake cable | [61470 Handbrake Cable](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55841.56353.61470/brand/land-rover/) | drawing page lists current lines |
| 11 | Handbrake lever | [61471 Handbrake Lever](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55841.56353.61471/brand/land-rover/) | drawing page lists current lines |
| 12 | Clutch repair kit (→ LR174647) | [61545 Clutch And Flywheel](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56364.61545/brand/land-rover/) | [kit page (original LR012199 key)](https://parts.jaguarlandroverclassic.com/lr012199-kit-clutch-repair.html?code=61545) |
| 13 | Flywheel (→ LR033026) | [61545 as above](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55843.56364.61545/brand/land-rover/) | [flywheel page (original LR006953 key)](https://parts.jaguarlandroverclassic.com/lr006953-flywheel.html?code=61545) |
| 14 | Clutch release mechanism (MT82) | [61565 Clutch Release Mechanism](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55846.56368.61565/brand/land-rover/) | drawing page lists current lines |
| 15 | Clutch master cylinder & pipes | [61782 Clutch Master Cylinder & Pipes](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55855.56386.61782/brand/land-rover/) | drawing page lists current lines |
| 16 | MT82 main case & internals | [61567 Manual Transaxle And Case](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55846.56368.61567/brand/land-rover/) | drawing page shows case/bearing chains |
| 17 | MT82 components | [61568 Manual Transmission Components](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55846.56368.61568/brand/land-rover/) | [input shaft bearing (original LR004982 key)](https://parts.jaguarlandroverclassic.com/lr004982-bearing-input-shaft.html?code=61568) |
| 18 | MT82 gearshift | [61570 Manual Transmission Gear Shift](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55846.56368.61570/brand/land-rover/) | drawing page lists current lines |
| 19 | LT230 main casing (plugs 608246/599552, washer FRC4808) | [61774 Main Casing](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55854.56385.61774/brand/land-rover/) | [608246](https://parts.jaguarlandroverclassic.com/608246-plug-drain-filler-level.html?code=61774) · [599552](https://parts.jaguarlandroverclassic.com/599552-plug-drain.html?code=61774) · [FRC4808](https://parts.jaguarlandroverclassic.com/frc4808-washer-sealing.html?code=61774) |
| 20 | LT230 transfer drive | [61778 Transfer Drive](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55854.56385.61778/brand/land-rover/) | drawing page lists current lines |
| 21 | LT230 transmission brake | [61779 Transmission Brake-Direct Entry Cable](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55854.56385.61779/brand/land-rover/) | drawing page lists current lines |
| 22 | Radiator | [61488 Radiator](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55842.56356.61488/brand/land-rover/) | drawing page lists current lines |
| 23 | Radiator hoses (2.4, to BA999999) | [61486 Radiator Hoses](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55842.56356.61486/brand/land-rover/) | drawing page lists current lines |
| 24 | Windscreen wiper (motor → LR055350, blade → LR154774) | [61462 Windscreen Wiper](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55840.56350.61462/brand/land-rover/) | [motor (original DLB500170 key)](https://parts.jaguarlandroverclassic.com/dlb500170-motor-windscreen-wiper.html?code=61462) · [blade 315 mm (original DKC000110PMD key)](https://parts.jaguarlandroverclassic.com/dkc000110pmd-blade-windscreen-and-backlight-wiper.html?code=61462) |
| 25 | Rear window wiper | [61463 Rear Window Wiper](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55840.56350.61463/brand/land-rover/) | [blade page (shared, original DKC000110PMD key)](https://parts.jaguarlandroverclassic.com/dkc000110pmd-blade-windscreen-and-backlight-wiper.html?code=61463) |
| 26 | Fluids (brake fluid, coolant, oils) | [61595 Hydraulic Oil & Brake Fluid](https://parts.jaguarlandroverclassic.com/parts/index/part/id/10.55848.56370.61595/brand/land-rover/) | drawing page lists current lines |

*26 rows.* The category entry point for browsing everything else:
[Defender 2007–2016 (L316) hierarchy](https://parts.jaguarlandroverclassic.com/parts/index/hierarchy/id/10/brand/land-rover/).

## 6. Method (what was actually done — read before trusting §3)

1. **Harvest analysis (offline).** `l316-parts-harvest.json` was enumerated with Python:
   field inventory (§1), grep for supersession vocabulary, and a full pass extracting
   URL-key ↔ `part_no` mismatches (1,267 pairs). The mismatch rule (URL key = original
   number, listed number = current) is an *inference* from Magento-style URL-key
   behaviour; it was **confirmed by scraping for every [S]-tagged item** but not for all
   1,267 pairs.
2. **Live scrape (light, 13 GET requests total).** `curl` with a normal desktop browser
   User-Agent; ~1 s pause between requests; no retries after any failure (there were none —
   all 13 returned HTTP 200, no blocking, no captcha). Fetched: 11 drawing pages
   (61521, 61557, 61560, 61545, 61467, 61468, 61462, 61488, 61774, 61567, 61568) and
   2 product pages (`1013938-plug-oil.html`, `lr030778-filter-engine-oil-element.html`).
   Supersession data is **server-rendered** (`supersession-breakdown` divs on drawing
   pages, `Supersession Information` blocks on NLA product pages) — no JS execution or
   JSON state parsing was needed. During the scrape two URL/code mix-ups (61567/61568
   fetched instead of 61467/61468) turned out to be the MT82 drawings and were kept as the
   MT82 data in §3.4; the brake drawings were then fetched correctly.
3. **What was NOT done.** No per-VIN filtering against the dealer Microcat; no scraping of
   the remaining ~548 drawings; no price re-verification beyond the harvest snapshot; the
   site's `application/ld+json` blocks were present but not needed and not parsed.

## 7. Before ordering — the dealer check

The JLR Classic Parts shop shows one flat supersession chain per product. The authoritative
view is the **dealer Microcat (JLR TOPIx/EPC) lookup against the full VIN**, which applies
factory change points per vehicle. Before ordering anything beyond routine service items:

1. Quote the full VIN **SALLDHMS8AA790935** (catalogue code **AA790935**) to the dealer or
   enter it in Microcat.
2. Ask specifically: *"what is the current part number and supersession chain for
   <original number>, and does the replacement require any associated parts (seals,
   brackets, matched pairs)?"* — this car sits before several catalogue change points
   (BA401519/BA401552 flywheel & clutch kit, CA422647/DA440631 wiper items, GA481816 rear
   brake bolts), so the VIN answer and the shop-page answer can legitimately differ.
3. Watch for **matched-pair rules** (e.g. the LR039961/LR039962 finishers "must be fitted
   in pairs" when replacing an earlier level) — if a supersession note says "fit in pairs",
   order both sides.
4. Cross-check availability of the *current* number — an original number with no
   supersession shown on the web shop is not a guarantee of stock (CV joints on drawing
   61280 are "serviced in assembly only"; check the assembly price before planning a joint
   replacement).

Supersession chains above are snapshot data (harvest 2026-11-29; scrape same session) and
can change without notice.
