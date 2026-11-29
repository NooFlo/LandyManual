# Build record & options for this vehicle — VIN SALLDHMS8AA790935

How to obtain the official factory build/options record for this exact car — a 2010 MY Defender 110 Station Wagon (5-door), LHD, 2.4L Duratorq-TDCi HPCR "Puma" (engine code S, EU4), MT82 6-speed + LT230 — plus everything the VIN itself already establishes, and the on-car fallbacks.

## 1. Confirmed VIN decode (summary)

Full character-by-character decode table: [16-vehicle-identity.md](16-vehicle-identity.md) (see also the VIN key in [08-parts-catalogues.md](08-parts-catalogues.md) §2). Summary for `SALLDHMS8AA790935`:

| VIN section | Code | Meaning |
|---|---|---|
| SAL | SAL | Jaguar Land Rover manufacturer ID (world-wide identifier) |
| LDH | L·D·H | Land Rover · Defender · **110** (110 in, 2,790 mm wheelbase) |
| M | M | **5-door Station Wagon** body |
| S | S | **2.4 litre Duratorq-TDCi HPCR "Puma", EU4 Euro spec** (the 2.4 was fitted up to the end of the 2011 MY; VIN change points are keyed to serial ranges, not engine serials) |
| 8 | 8 | **LHD, 6-speed manual** gearbox (7 = RHD 6-speed; MT82) |
| A | A | **2010 model year** (7=2007 … B=2011) |
| A | A | Built at **Solihull, UK** |
| 790935 | — | Serial number |

## 2. What the VIN alone already establishes

- Marque/model/body: Land Rover Defender 110, 5-door Station Wagon (hard top).
- Powertrain as designed: 2.4L Puma TDCi (EU4), 6-speed manual MT82; the LT230 transfer box is the standard fitment behind the MT82 in this period.
- Steering: **LHD** — the car was built for a left-hand-drive market (not the UK domestic market; the destination market is *not* encoded).
- Model year 2010 (approximately mid-2009 to mid-2010 build window — the *exact build date is not encoded*).
- Plant: Solihull.
- Identity anchors for parts ordering: all Puma-era parts change points are keyed to VIN, so this number is sufficient to order any part correctly (see [08-parts-catalogues.md](08-parts-catalogues.md) §2 and its extracted part numbers).

## 3. What needs the build record

The VIN encodes none of the following; only a factory record or physical inspection establishes them:

- **Exact build date** and despatch date from Solihull.
- **Destination market / first market of registration** (LHD markets include most of Europe, the Middle East, etc.).
- **Paint colour** (name + Land Rover paint code) and roof/body two-tone scheme, if any.
- **Trim/interior** specification.
- **Factory options**, e.g.: air conditioning; central locking; radio/sound system; alarm/immobiliser upgrade; towbar & towing electrics; cold-climate pack (heated screens/seats, battery blanket); heated seats/windscreen; ABS/option package variations by market; spare wheel position; seat and stowage options.

### 3.1 Official route — BMIHT Heritage Certificate (British Motor Museum, Gaydon)

The British Motor Industry Heritage Trust archive **holds the original Land Rover factory records ("Land Rover — 1948 to present day")** and issues a **Heritage Certificate**, a certified copy of the factory record showing, per the museum: **build and despatch dates, engine and body numbers, colour scheme, and details of factory-fitted equipment**. This is the recognised official provenance document for Solihull-built Land Rovers; the museum notes the amount of detail varies with what the factory actually recorded for each model.

- Order: [Heritage Certificates page](https://www.britishmotormuseum.co.uk/archive/heritage-certificates) · [Certificate shop](https://shop.britishmotormuseum.co.uk/collections/certificates)
- Cost (museum's official prices page): **Heritage Certificate £58 + p&p**; Premier (adds your uploaded photo) £72; re-issue £38; supporting letter for authorities £28; paid research questions £17 each; allow up to **28 working days**.
- Unsure whether they can research this exact vehicle? Email **certificates@britishmotormuseum.co.uk** — ask first (a cheap paid research question can confirm coverage of 2010-MY Defender build records before you order the full certificate).
- Helpful: useful for age-related registration, import/export and tax-exemption paperwork; auction houses and buyers accept it as provenance.

### 3.2 JLR Classic (Land Rover Classic)

Jaguar Land Rover Classic (Classic Works, Coventry) is the brand's official classic-vehicle department, but **no public JLR Classic "build certificate" application form exists** — searches surface parts, sales and restoration services only. Use it as a secondary lead: contact via [Land Rover Classic](https://www.landrover.com/explore-land-rover/land-rover-classic/index.html) / [jaguarlandroverclassic.com](https://www.jaguarlandroverclassic.com/) and ask whether they can supply or point to the build data for a 2010 Solihull Defender. *(Lead, clearly labelled: unverified that JLR Classic itself issues build records — the BMIHT certificate in §3.1 is the documented official factory-record route.)*

### 3.3 DVLA vehicle enquiry (only if UK-registered)

This car is LHD, so it may never have been UK-registered; if it has a UK registration mark, the free DVLA service confirms what DVLA holds (make, model, colour as registered, first UK registration date, engine size/fuel/Euro status, tax/MOT status) — registration data, **not** factory build data:

- [DVLA Vehicle Enquiry Service](https://vehicleenquiry.service.gov.uk/) (needs the UK registration mark + make)
- [Get vehicle information from DVLA (gov.uk)](https://www.gov.uk/get-vehicle-information-from-dvla)

### 3.4 Dealer Microcat / VIN parts lookup

Land Rover dealer (and many independent specialists) parts systems are **Microcat-based with a VIN lookup**: keying in `SALLDHMS8AA790935` pulls the exact as-designed parts configuration for this chassis, which reveals several "options" indirectly (A/C condenser/drier presence, central locking kit, towbar & trailer electrics, radio kit, heated screen elements, alarm kit…). No public self-service URL — ask a dealer parts department or specialist with a Microcat seat. The same VIN lookup is the correct way to resolve part-number change points (see [08-parts-catalogues.md](08-parts-catalogues.md)). The official online catalogue, [JLR Classic Parts (Defender 2007–2016 L316)](https://parts.jaguarlandroverclassic.com/parts/index/hierarchy/id/10/brand/land-rover/), is VIN/market-naive but browses the same drawings. **JLR TOPIx** ([topix.jlrext.com](https://topix.jlrext.com/)) keys workshop manuals, wiring diagrams and bulletins to the VIN for registered/subscription users — technical documentation, not an options record.

### 3.5 Build-date estimation — lrworkshop VIN decoder (owner-supplied source)

lrworkshop.com's VIN decoder includes a **build-date estimation tool** that applies to Defenders built in Solihull from 1999 — **this car qualifies** (2010 MY, Solihull, plant code A). Content below is from the lrworkshop build-date page as supplied by the vehicle owner (the site itself is Cloudflare-blocked to automated access):

- **How it works:** Defender VIN serials increment sequentially and production volumes were steady, so an estimated build date is mapped forwards/backwards from VINs with **confirmed** build dates. The decoder shows the estimate **with a ± days range** (95% of estimates fall within the stated range; typically within one month). Estimates assume Mon–Fri production; factory shutdown periods are not exactly known, so an estimate can land on a non-production day.
- **Data quality:** the tool needs ~10 confirmed build dates per production year for good accuracy; owners who know their exact build date can submit it (with the last 6 VIN digits) to improve the dataset.
- **Use it for this car:** open https://www.lrworkshop.com/vin-decoder/SALLDHMS8AA790935 in a normal browser — the decode plus the build-date estimate (± days) is shown directly. This is the fastest approximation available without ordering the Heritage Certificate.
- **National customer-care route (documented example, Feb 2021):** an owner obtained the **exact build date plus a copy of the original build sheet** by phoning Land Rover customer care in **Australia — 1800 312 828, option 2** — giving only the last 6 VIN digits, year and model. A national JLR customer-care line for the car's delivery market may do the same; worth asking before paying for a certificate.
- **Why the build date matters (lrworkshop's guidance):** a car's "year" is often its **first registration date**, not its build date — a Defender can be months to over a year older than its registration suggests (e.g. ROW-spec cars stored before sale). For this LHD EU4 car, the build date pins down whether late-2009 or 2010 running changes apply — and it settles which EWD edition printing (2009 vs 2011) the harness most likely follows (see [16-vehicle-identity.md](16-vehicle-identity.md) §3).

## 4. On-car fallback — physical build/date codes

VIN locations (per [08-parts-catalogues.md](08-parts-catalogues.md) §2): (1) stamped on the **RH side of the chassis, toward the rear of the front lashing eye**; (2) etched at the **bottom of the windscreen glass, RH side, visible externally**; (3) the **plate on the brake pedal box** in the engine compartment.

What is on the pedal-box vehicle identification plate (Defender 2007–2016):

- Vehicle certificate/type-approval number
- The full 17-character VIN
- Maximum permitted weights: laden vehicle weight, maximum towing/combination weight, maximum front-axle and rear-axle road weights

**Paint colour code** — on classic Defenders the paint code is stamped on the metal plate with the chassis number (pedal-box plate) — but for many colours nothing is stamped there; Puma-era owners also report a paint/option tag on the battery box in the cab. *(Owner-reported, forum-sourced — check both on this car.)* If found, match the code against [lrworkshop's Defender paint colours list](https://defender.lrworkshop.com/paint-colours) (Solihull colours from 1998 MY on) or the dealer paint charts.

**Build date** — the Defender has no stamped build-date plate. Fastest approximation: the lrworkshop build-date estimator (§3.5) for this VIN. Cross-check with model-year code A (2010 MY) and component date stamps on the car (seat-belt label date, glass date stamps, tyre DOT week where original), and let the Heritage Certificate (§3.1) confirm the exact date.

## 5. Link table

| Purpose | Link / contact |
|---|---|
| VIN decode + build-date estimate, this car (manual lookup — bot-blocked, open in a normal browser) | https://www.lrworkshop.com/vin-decoder/SALLDHMS8AA790935 |
| National LR customer care (build sheet example: LR Australia, Feb 2021) | Australia: 1800 312 828, option 2 — last 6 VIN digits + year/model |
| Defender paint colour codes by name | https://defender.lrworkshop.com/paint-colours |
| Heritage Certificate (official factory record) | https://www.britishmotormuseum.co.uk/archive/heritage-certificates |
| Certificate prices & delivery | https://www.britishmotormuseum.co.uk/archive/certificate-costs-and-delivery |
| Order a Heritage Certificate | https://shop.britishmotormuseum.co.uk/collections/certificates |
| Certificate queries (email) | certificates@britishmotormuseum.co.uk |
| DVLA vehicle enquiry (UK-registered only) | https://vehicleenquiry.service.gov.uk/ |
| DVLA info on gov.uk | https://www.gov.uk/get-vehicle-information-from-dvla |
| JLR Classic / Land Rover Classic (secondary lead) | https://www.landrover.com/explore-land-rover/land-rover-classic/index.html |
| JLR Classic Parts catalogue, Defender 2007–2016 | https://parts.jaguarlandroverclassic.com/parts/index/hierarchy/id/10/brand/land-rover/ |
| JLR TOPIx (VIN-keyed technical info, subscription) | https://topix.jlrext.com/ |
| Dealer Microcat VIN parts lookup | via any Land Rover dealer parts department (no public URL) |
| VIN code reference, Defender 2007–2016 | https://www.lrman.ru/en/defender/2007/main/codes/vin |
| Related internal docs | [16-vehicle-identity.md](16-vehicle-identity.md) · [08-parts-catalogues.md](08-parts-catalogues.md) |

---

*Data status: lrworkshop decode could not be scraped (Cloudflare block, HTTP 403 — see §5 note); the VIN decode above is confirmed against the VIN key in docs/08 §2, and the §3.5 build-date-estimator content was supplied by the vehicle owner from the lrworkshop build-date page (2026-11-29). Certificate prices and coverage are from the British Motor Museum's own pages (verified live). JLR Classic and Microcat routes are labelled leads where unverified.*
