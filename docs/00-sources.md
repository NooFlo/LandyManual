# Workshop documentation — sources

All technical content in this documentation set for the **Land Rover Defender 110 Station Wagon (5-door) 2.4 TDI, 2010 model year** (VIN **SALLDHMS8AA790935**, LHD) is derived exclusively from the official Land Rover workshop documentation listed below. No information has been taken from forums, owner anecdote, or third-party guides.

## 1. Workshop Manual — Defender MY2007–ON (WSM-8935)

- **Title:** Workshop Manual — Defender MY2007–ON
- **Publication reference:** WSM-8935 (revision 2010.06)
- **Publisher:** Land Rover Ltd., Banbury Road, Lighthorne, Warwick, CV35 0RG
- **Size:** 5 sections, 1212 pages
- **Coverage:** Defender (2.4L Duratorq-TDCi HPCR "Puma" engine), all models from 2007 model year onward — this includes this 2010 MY Defender 110 Station Wagon 2.4 (VIN SALLDHMS8AA790935).

The manual is structured into five sections:

| Section | Name | Starts at page |
|---|---|---|
| 1 | General Information | 20 |
| 2 | Chassis | 77 |
| 3 | Powertrain | 269 |
| 4 | Electrical | 816 |
| 5 | Body and Paint | 985 |

Publicly readable text mirrors of this manual (used for initial extraction):
- [pdfcoffee.com — Land Rover 2.4L Td4 Puma Duratorq (WSM text)](https://pdfcoffee.com/land-rover-24l-td4-puma-duratorq-3-pdf-free.html)
- [scribd.com — Land Rover 2010.06 Defender MY07 Workshop Manual Complete](https://www.scribd.com/document/657993030/Land-Rover-2010-06-Defender-My07-Workshop-Manual-Complete)
- [fuddymuckers.co.uk — DEF_MY12_Workshop_Manual.pdf (68 MB full copy)](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_MY12_Workshop_Manual.pdf) — blocked to automated fetch; use a browser

**Primary extraction source (local):** the complete PDF was supplied locally as `land-rover-defender-2007-workshop-manual-wsm-8935.pdf` (80 MB, 1212 pages, text-extractable with `pdftotext -layout`). All torque, capacity and specification data in 11-torques-and-capacities.md, the water-leak diagnosis in 04, the jacking/lifting/recovery data in 05, and the complete MT82/LT230 overhaul procedures in 14-mt82-lt230-overhaul.md (WSM-8935 §308-03 pp. 644–730 and §308-07A pp. 730–778) were transcribed from this copy, with page citations ("p. N of 1212") throughout.

## 1a. Wiring publications (supplied locally)

The following official publications were also supplied as local PDFs and fully extracted:

| Publication | Part No. | Local file | Extracted into |
|---|---|---|---|
| Defender Electrical Reference Library (1a), VIN 412051 > | JLR 16 25 21_1E (2011) | `DEF_JLR-16-25-21-1E-2011_Defender_VIN_412051_On_Electrical_Reference_Library_1a.pdf` (53 MB) | 07b-connector-pin-tables.md — all 303 connectors, 1,687 wire rows |
| Defender Electrical Wiring Diagrams (LHD), VIN 760595 > | JLR 14 46 21_1E (03 2009) | `DEF_JLR-14-46-21-1E-200903__Electrical_Wiring_Diagrams_LHD_VIN_760595_on_1M.pdf` | 07a-wiring-circuit-extracts.md — per-circuit sheet extracts |
| Defender Electrical Wiring Diagrams (LHD), VIN 412051 > | JLR 16 26 21_1E (10/2011) | `DEF_JLR-16-26-21-1E-2011_Defender_Electric_Wiring_Diagrams_LHD_VIN_412051_On.pdf` | 07a — differences section vs the 2009 edition |
| Defender Water Ingress Rectification manual ("Service Rectification Processes") | — (scanned service manual) | `ilide.info-water-ingress-manual-*.pdf` (image-only; OCR'd with tesseract) | 12-water-ingress-rectification.md — curated OCR; illustrations are images in the source |

Extraction/verification method for the ERL: text-extracted with `pdftotext -layout`; every connector is printed twice in the publication and both printings were parsed independently and cross-checked (all 303 matched exactly). See the method note in 07b.

## 2. Defender (2.4D) Maintenance Check Sheet

- **Title:** DEFENDER (2.4D) (ALL MODELS FROM 07MY ON) MAINTENANCE CHECK SHEET
- **Publication reference:** JLR12 63 10_1E (dated 18/1/2007)
- **Publisher:** Jaguar Land Rover
- **Note:** The check sheet itself states: *"For full details regarding the operations contained in this maintenance check sheet, please refer to the workshop manual."*

Source: [defender2.net gallery — Defender 2.4D Maintenance Check Sheet (miles)](https://www.defender2.net/gallery/albums/userpics/11337/Defender%202.4D%20Maintenance%20Check%20Sheet%20-%20miles.pdf)

## 3. Owner's Handbook (LRL 10 02 51 801, 2007)

- Working mirror URL: [fuddymuckers.co.uk — DEF_LRL-10-02-51-801-2007_Defender_Owner's_Handbook.pdf](https://www.fuddymuckers.co.uk/rtfm/Defender/DEF_LRL-10-02-51-801-2007_Defender_Owner's_Handbook.pdf) — the previously recorded URL 404s; this mirror verified working 2026-11-29. The handbook is being extracted into docs/19.

## 1b. Device documentation (non-vehicle sources)

[13-obd-port-and-ultragauge.md](13-obd-port-and-ultragauge.md) additionally references the UltraGauge manufacturer's own documentation — the UltraGauge EM Plus User Manual (v1.03, ultra-gauge.com) and the UltraGauge MX 1.3 supplement — for device capabilities, menu structure and X-Gauge/EM model distinctions. These are cited only for the behaviour of the scan tool itself; every vehicle fact in doc 13 comes from the Land Rover publications above.

## Extraction status and honesty note

The full WSM is a 1212-page copyrighted publication. This repository:

- Reproduces the **complete section/procedure index** of the WSM so any task can be located in the source manual.
- Reproduces service interval data, cautions and scheduling rules **verbatim where extracted** from the official documents above.
- Provides **task guides** that map each mechanical job to the exact WSM section and procedure names.

Torque wrench settings, fluid capacities and dimensional specifications live in the **Specification block of each WSM section**. The complete set of Specification-block values for the 2.4 TDI (torques with staged sequences, fluid capacities and specifications, wear limits) is now reproduced in [11-torques-and-capacities.md](11-torques-and-capacities.md), transcribed with page citations from the local WSM-8935 PDF. Per the manual: *"Torque wrench setting figures, where given, must be adhered to."*
