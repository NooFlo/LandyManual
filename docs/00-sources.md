# Workshop documentation — sources

All technical content in this documentation set for the **Land Rover Defender 110 2.4 TDI (2011 model year)** is derived exclusively from the official Land Rover workshop documentation listed below. No information has been taken from forums, owner anecdote, or third-party guides.

## 1. Workshop Manual — Defender MY2007–ON (WSM-8935)

- **Title:** Workshop Manual — Defender MY2007–ON
- **Publication reference:** WSM-8935 (revision 2010.06)
- **Publisher:** Land Rover Ltd., Banbury Road, Lighthorne, Warwick, CV35 0RG
- **Size:** 5 sections, 1212 pages
- **Coverage:** Defender (2.4L Duratorq-TDCi HPCR "Puma" engine), all models from 2007 model year onward — this includes the 2011 Defender 110 2.4 TDI.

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

**Primary extraction source (local):** the complete PDF was supplied locally as `land-rover-defender-2007-workshop-manual-wsm-8935.pdf` (80 MB, 1212 pages, text-extractable with `pdftotext -layout`). All torque, capacity and specification data in 11-torques-and-capacities.md, the water-leak diagnosis in 04, and the jacking/lifting/recovery data in 05 were transcribed from this copy, with page citations ("p. N of 1212") throughout.

## 2. Defender (2.4D) Maintenance Check Sheet

- **Title:** DEFENDER (2.4D) (ALL MODELS FROM 07MY ON) MAINTENANCE CHECK SHEET
- **Publication reference:** JLR12 63 10_1E (dated 18/1/2007)
- **Publisher:** Jaguar Land Rover
- **Note:** The check sheet itself states: *"For full details regarding the operations contained in this maintenance check sheet, please refer to the workshop manual."*

Source: [defender2.net gallery — Defender 2.4D Maintenance Check Sheet (miles)](https://www.defender2.net/gallery/albums/userpics/11337/Defender%202.4D%20Maintenance%20Check%20Sheet%20-%20miles.pdf)

## Extraction status and honesty note

The full WSM is a 1212-page copyrighted publication. This repository:

- Reproduces the **complete section/procedure index** of the WSM so any task can be located in the source manual.
- Reproduces service interval data, cautions and scheduling rules **verbatim where extracted** from the official documents above.
- Provides **task guides** that map each mechanical job to the exact WSM section and procedure names.

Torque wrench settings, fluid capacities and dimensional specifications live in the **Specification block of each WSM section**. The complete set of Specification-block values for the 2.4 TDI (torques with staged sequences, fluid capacities and specifications, wear limits) is now reproduced in [11-torques-and-capacities.md](11-torques-and-capacities.md), transcribed with page citations from the local WSM-8935 PDF. Per the manual: *"Torque wrench setting figures, where given, must be adhered to."*
