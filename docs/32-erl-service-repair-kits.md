# Service Repair Kits — per connector — Defender (LHD) VIN 412051 > (2011 ERL)

The **Service Repair Kit (SRK) tables** from the official **Electrical Reference Library (ERL), Defender VIN 412051 >, publication JLR 16 25 21_1E (2011)** — the tables that [07b — Connector pin-out tables](07b-connector-pin-tables.md) had to leave out because they do not text-extract with the plain layout reader. They are recovered here by a purpose-built extraction (see [Method and verification](#method-and-verification)).

Each ERL connector page carries its SRK table beneath the connector details. In the ERL's words (p. 5): *"Service Repair Kits (where applicable) — Gives details of all harness repair kits applicable to the connector. If a connector has different types of cavity, more than one service repair kit will be required."*

**The working rule stands** (see [07 — Electrical wiring](07-electrical-wiring.md)): harness repairs should only be undertaken for connectors where a Service Repair Kit is available; before commencing any repair, refer to the appropriate SRK table (ERL p. 7) and the harness-repair method on the same page. Connectors without a kit table are listed separately at the end — on those the ERL's printed pages show only *"Refer to Harness Repair information"*.

## Coverage

| | |
|---|---|
| Connectors with SRK tables | **194** (of 301 connectors with text-extractable detail pages) |
| Connectors without SRK tables | **107** — no kit exists, no connector repair |
| Cavity groups (terminal families) covered | 330 |
| Distinct repair-kit part numbers | 97 (`VUB…`/`YMI…` group kits) |
| Distinct kit item part numbers | 111 (`418-…`, `YMI…`) — all quantity 1 as printed |

Applicability: this car (2010 MY Defender 110 Station Wagon, LHD, VIN SALLDHMS8AA790935) is inside the ERL's VIN 412051 > range. Note C0030 and C1964 are each printed twice in the ERL (two illustration locations); both printings carry identical data. The ERL's index also lists C0007L, C0007R, C0008, C0009, C0011 and C0029R — their detail pages are image-only (no text layer), so their kit status is **not covered here; read those from the PDF**.

## How to read the tables

The ERL groups each connector's cavities by terminal family. For every group it prints:

- the **CSA group** — the wire cross-section range the kit suits;
- the **cavities** the group covers (cavity numbering as in the 07b wire charts);
- the **repair kit part number** (`VUB…`/`YMI…`) — the Service Repair Kit to order for that group;
- the **kit items** with the description exactly as printed (qty is 1 for every item on every connector).

Item meanings stated by the ERL itself (Table 1, p. 7 — sample for a `YPL101910` 0.75 CSA terminal):

| Item | Meaning per ERL p. 7 |
|---|---|
| `418-549-04` | Pre-terminated lead (p. 6: "connector pins with 90mm wire 'pig tails'") |
| `418-112` | Identification rings (small) |
| `418-107` | Splice (red, CSA; 0.25–1.6) |
| `418-117` | Wire cutter/stripper |
| `418-116A` | Applicator (crimping) |
| `418-616`, `418-595` | Extract tools |

The other recurring items print only a family/colour tag in the tables: `418-104` **R/B**, `418-108` **PIDG BLUE**, `418-109` **PIDG YELLOW** (splice connectors colour-matched to the crimping-tool jaws — ERL p. 7 step 6), `418-113`/`418-114` (identification rings, size not stated), `418-105` **Y**; `418-549-xx`/`418-411-xx`/`418-548-42`/`418-587-xx` pre-terminated leads in the printed terminal family (ECONOSEAL, MQS, MULTILOCK 040/070, LUCAR, POSI-LOCK, JPT, DS090, ETN250/HM250, 090, 187SERIES, 2.5MM SYSTEM etc.), and `YMI9xxxxx` terminal items. Where the ERL gives no description the item is listed bare. Nothing below is invented — every part number and family name is printed in the source.

## Method and verification

- **Extraction**: `pdftotext -bbox` (word coordinates) over the whole ERL PDF; a dedicated parser reassembles the SRK column (part numbers wrap over 2–3 stacked lines and can even split across a page break, e.g. `418-` | `549-` | `49`), the printed item descriptions, quantities and the per-group kit number. Every connector appears **twice** in the publication's text layer; both printings were parsed independently — **all 301 connectors matched exactly between the two copies** (608 table blocks, 0 mismatches).
- **Cross-check against the previous parse**: every Service Repair Kit token in the pre-existing `erl_final.json` dataset appears in these tables (its `549-xx` entries are the `418-549-xx` leads with the wrapping prefix lost), and the set of 107 kit-less connectors is identical.
- **Cross-check against the printed page**: a 20-connector sample across the book (C0001, C0002, C0012, C0026L, C0041, C0127, C0163, C0175, C0190, C0501L, C0536L, C0570J, C1082, C1265, C1624L, C1988, C2518, C3765, C0667L, C0030) was validated by rendering the actual printed pages (`pdftoppm` + `tesseract`): ~94% of part numbers confirmed verbatim, every remaining miss being an OCR artifact of the small wrapped digits (verified by eye); **no render contradicted any extracted number**. C0030 (no kit) was confirmed kit-less on its printed pages.

> **Page references** are PDF page numbers of the 2011 ERL file. The file interleaves "screen" text pages and "print" image pages; the numbers cited are the pages whose text layer carries the connector's table, and a table may continue onto the top of the following page. On screen-view pages the PDF renders blank — the printed appearance is on the neighbouring page.

---

## Connectors with Service Repair Kits (194)

### C0001 — Turn signal indicator/ hazard warning lamp-Front LH

`WING LH HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF pp. 24–25

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.20-0.50 | 1 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0002 — Turn signal indicator/ hazard warning lamp-Front RH

`WING RH HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF pp. 27–28

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.20-0.50 | 1 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0003 — Horn-LH

`WING LH HARNESS` · housing YPC110600 · WATERBLUE · 2WY · ERL PDF p. 30

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0004 — Horn-RH

`WING RH HARNESS` · housing YPC110600 · WATERBLUE · 2WY · ERL PDF p. 32

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0012 — Lamp-Side repeater-Front-RH

`WING RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 34–35

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0013 — Lamp-Side repeater-Front-LH

`WING LH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF p. 38

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0021 — Pump-Washer-Rear screen

`WING LH HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF p. 44

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0026L — Switch-Brake-fluid level

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 46

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0026R — Switch-Brake-fluid level

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 48

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0029L — Switch-Brake pedal

`MAIN LH + RH HARNESS` · housing YPC10225 · BLACK · 2WY · ERL PDF pp. 54–56

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.50 | 1,2 | **VUB002000** | 418-549-61 (MULTILOCK 040 FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0031L — Switch-Brake-fluid level

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 62

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0031R — Switch-Brake-fluid level

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 64

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0041 — Lighting control switch

`MAIN LH + RH HARNESS` · housing AFU3855 · NATURAL · 4WY · ERL PDF pp. 72–73

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.75-3.00 | 1,4 | **VUB001780** | 418-549-52 (ETN250/HM250/250 SEALED FAMILY 3.0CSA), 418-114, 418-105 (Y), 418-109 (PIDG YELLOW), 418-117, 418-116A |
| 1.75-3.00 | 1,4 | **VUB001790** | YMI000430 (ETN250/HM250/250 SEALED FAMILY 2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.75-1.50 | 2 | **VUB001770** | 418-549-51 (ETN250 FAMILY 1.5CSA SEALED), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0049L — Transponder coil

`MAIN LH + RH HARNESS` · housing YPC10069 · BLACK · 2WY · ERL PDF p. 78

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0049R — Transponder coil

`MAIN LH + RH HARNESS` · housing YPC10069 · BLACK · 2WY · ERL PDF p. 80

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0051 — Switch-Blower motor

`MAIN LH + RH HARNESS` · housing YPC802860 · NATURAL · 2WY · ERL PDF p. 82

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0053 — Generator

`ENGINE DIESEL HARNESS` · housing YPC913000 · BLACK · 2WY · ERL PDF p. 84

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.22-0.50 | 1 | **VUB902900** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902430 |

### C0056R — Motor-Blower-Front

`MAIN LH + RH HARNESS` · housing YPC900890 · DARK GREY · 2WY · ERL PDF pp. 86–87

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,2 | **VUB900590** | 418-411-18 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1,2 | **VUB902930** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902340 |

### C0057L — ECU-Alarm

`MAIN LH + RH HARNESS` · housing YPC10531 · GREEN · 12WY · ERL PDF p. 89

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.50 | 1-8,11,12 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0057R — ECU-Alarm

`MAIN LH + RH HARNESS` · housing YPC10531 · GREEN · 12WY · ERL PDF p. 91

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.50 | 1-8,11,12 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0061L — ECU-Alarm

`MAIN LH + RH HARNESS` · housing YPC110050 · GREY · 26WY · ERL PDF pp. 95–96

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,13,14,25,26 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |
| 0.30-0.50 | 3,5,7,9,10,16,17,20 | **VUB002000** | 418-549-61 (MULTILOCK 040 FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0061R — ECU-Alarm

`MAIN LH + RH HARNESS` · housing YPC110050 · GREY · 26WY · ERL PDF pp. 98–99

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.50 | 3,5,7,9,10,16,17,20 | **VUB002000** | 418-549-61 (MULTILOCK 040 FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |
| 0.30-0.51 | 1,13,14,25,26 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0068L — Resistor-Blower-motor

`MAIN LH + RH HARNESS` · housing YPC10181 · LIGHT GREY · 3WY · ERL PDF p. 103

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0068R — Resistor pack

`MAIN LH + RH HARNESS` · housing YPC10181 · LIGHT GREY · 3WY · ERL PDF p. 105

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0072 — Switch-Heated-rear screen

`MAIN LH + RH HARNESS` · housing YPC10525 · BLUE · 5WY · ERL PDF p. 111

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0073 — Switch-Washer-Rear screen

`MAIN LH + RH HARNESS` · housing YPC10525 · BLUE · 5WY · ERL PDF p. 113

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0075L — Switch-Brake pedal

`MAIN LH + RH HARNESS` · housing YPC801290 · LIGHT GREY · 2WY · ERL PDF pp. 117–118

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,2 | **VUB900580** | 418-411-17 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1,2 | **VUB902360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901870 |

### C0075R — Switch-Brake pedal

`MAIN LH + RH HARNESS` · housing YPC801290 · LIGHT GREY · 2WY · ERL PDF pp. 120–121

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,2 | **VUB900580** | 418-411-17 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1,2 | **VUB902360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901870 |

### C0079 — Switch-Wiper-Rear

`MAIN LH + RH HARNESS` · housing YPC10524 · WHITE · 5WY · ERL PDF p. 123

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2,4 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0090L — Switch-Ignition

`MAIN LH + RH HARNESS` · housing YPC10245 · RED · 1WY · ERL PDF p. 127

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0090R — Switch-Ignition

`MAIN LH + RH HARNESS` · housing YPC10245 · RED · 1WY · ERL PDF p. 129

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0091 — Switch-Handbrake

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 131

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0092 — Radio-CD player

`MAIN LH + RH HARNESS` · housing YPC10191 · BROWN · 8WY · ERL PDF pp. 133–134

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.50 | 1,2-8 | **VUB500570** | 418-549-65 (JPT FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-116A |
| 0.50-1.50 | 1,2-8 | **VUB901930** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901450 |
| 0.50-1.50 | 1,2-8 | **VUB901940** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901460 |

### C0093 — Switch-Headlamp-levelling

`MAIN LH + RH HARNESS` · housing YPC10004 · NATURAL · 6WY · ERL PDF p. 136

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.50 | 2,3-5 | **VUB001770** | 418-549-51 (ETN250 FAMILY 1.5CSA SEALED), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0094L — Switch-Ignition

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 138

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0094R — Switch-Ignition

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 140

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0096 — Switch-Hazard-warning

`MAIN LH + RH HARNESS` · housing AFU3731 · NATURAL · 10WY · ERL PDF pp. 142–143

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 3,6 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.20-0.50 | 1,2,4,5,7-9 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0098 — Radio-CD player

`MAIN LH + RH HARNESS` · housing YPC10190 · GREY · 8WY · ERL PDF pp. 145–146

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.50 | 4,6,7 | **VUB500570** | 418-549-65 (JPT FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-116A |
| 0.50-1.50 | 4,6,7 | **VUB901930** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901450 |
| 0.50-1.50 | 4,6,7 | **VUB901940** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901460 |

### C0099L — Switch-Ignition

`MAIN LH + RH HARNESS` · housing YPC115690 · GREEN · 1WY · ERL PDF p. 148

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0099R — Switch-Ignition

`MAIN LH + RH HARNESS` · housing YPC115690 · GREEN · 1WY · ERL PDF p. 150

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0100 — Switch-Buckle-Driver

`MAIN LH + RH HARNESS` · housing AFU3584 · NATURAL · 2WY · ERL PDF p. 152

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1,2 | **VUB500580** | YMI500070 (HW090/HM090 SEALED FAMILY 1.0CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0104 — Switch-Door-Rear-LH

`C/POST ASSY REAR SIDE DOORS HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 154

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0108 — Switch-Door-Rear-RH

`C/POST ASSY REAR SIDE DOORS HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 156

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0114 — Unit-Fuel Tank

`CHASSIS HARNESS` · housing YPC803510 · BLACK · 6WY · ERL PDF pp. 158–159

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.75 | 1,2 | **VUB900990** | 418-411-58 (0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.75 | 1,2 | **VUB901950** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901470 |
| 1.00-2.50 | 3,4 | **VUB902670** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902190 |

### C0115 — Unit-Fuel Tank

`CHASSIS HARNESS` · housing YPC803510 · BLACK · 6WY · ERL PDF pp. 162–163

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.75 | 1,2 | **VUB900990** | 418-411-58 (0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.75 | 1,2 | **VUB901950** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901470 |
| 1.00-2.50 | 3,4 | **VUB902670** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902190 |

### C0121 — Tail lamp unit-LH

`CHASSIS HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 166

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2,3 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0123 — Switch-Override-Inertia switch

`MAIN LH + RH HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 168

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,3 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0124 — Relay-Rear-wiper

`TAILDOOR HARNESS` · housing YPP10001 · BLACK · 9WY · ERL PDF p. 170

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 2,4-6,8 | **VUB001530** | 418-548-42 (250 LUCAR FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0125 — Tail lamp unit-RH

`CHASSIS HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 172

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2,3 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0127 — Clutch-Compressor-Air-conditioning (A/C)

`ENGINE DIESEL HARNESS` · housing YPC500750 · BLACK · 2WY · ERL PDF p. 174

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.00 | 1,2 | **VUB900500** | 418-411-09 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0131 — Switch-Heated-front screen

`MAIN LH + RH HARNESS` · housing YPC10524 · WHITE · 5WY · ERL PDF p. 176

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0162 — Engine harness to main harness

`ENGINE DIESEL HARNESS` · housing YPC908090 · BLACK · 12WY · ERL PDF pp. 186–188

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 4 | **VUB900590** | 418-411-18 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 4 | **VUB902930** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902340 |
| 0.35-0.50 | 1,2,5-8 | **VUB900490** | 418-411-08 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 1,2,5-8 | **VUB902790** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902320 |
| 0.75-1.00 | 3,9,10 | **VUB902840** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902370 |
| 0.75-1.00 | 3,9,10 | **VUB902850** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902380 |

### C0163 — Switch-Reverse-lamp

`MAIN LH + RH HARNESS` · housing YPC500750 · BLACK · 2WY · ERL PDF p. 192

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.00 | 1,2 | **VUB900500** | 418-411-09 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0175 — Sensor-Throttle-position (TP)

`ENGINE DIESEL HARNESS` · housing YPC800150 · BLACK · 6WY · ERL PDF p. 196

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 2,3,6 | **VUB500280** | 418-549-23 (MQS GOLD FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0176 — Sensor-Camshaft-position (CMP)

`ENGINE DIESEL HARNESS` · housing YPC903430 · GREY · 3WY · ERL PDF pp. 198–199

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.00 | 1,2,3 | **VUB900520** | 418-411-11 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 3 | **VUB902980** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902510 |

### C0187 — Switch-Oil pressure

`ENGINE DIESEL HARNESS` · housing YPC909180 · BLACK · 1WY · ERL PDF p. 205

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.00 | 1 | **VUB903040** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902570 |

### C0190 — ECU-Glow plug

`MAIN LH + RH HARNESS` · housing YPC804150 · GREY · 5WY · ERL PDF pp. 209–210

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 6.00-6.00 | 5 | **VUB903110** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902640 |
| 0.50-1.00 | 1,2-4 | **VUB901090** | 418-411-68 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-1.00 | 1,2,3 | **VUB903070** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902600 |

### C0195 — Speed transducer

`MAIN LH + RH HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 215

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2,3 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0232 — Clock-Analogue

`MAIN LH + RH HARNESS` · housing YPC909280 · BLACK · 6WY · ERL PDF p. 217

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 2,5,6 | **VUB500080** | 418-549-04 (MQS FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A, 418-616 (MQ FAMILY), 418-595 (MPQ FAMILY) |

### C0237 — Heated seat-LH

`SEAT LINK HARNESS` · housing YPC111740 · BLACK · 2WY · ERL PDF p. 219

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500080** | 418-549-04 (MQS FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A, 418-616 (MQ FAMILY), 418-595 (MPQ FAMILY) |

### C0242 — Switch-Window-Front-RH

`MAIN LH + RH HARNESS` · housing YPC113220 · WHITE · 6WY · ERL PDF p. 221

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1-4,6 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0247 — Heated windshield

`MAIN LH + RH HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 223

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C0249 — Switch-Heater-Seat-RH

`MAIN LH + RH HARNESS` · housing YPC10523 · BLACK · 5WY · ERL PDF p. 225

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0250 — Switch-Heater-Seat-LH

`MAIN LH + RH HARNESS` · housing YPC10523 · BLACK · 5WY · ERL PDF p. 227

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0259 — Roof harness to main harness

`ROOF FRONT HARNESS` · housing YPC10544 · LIGHT GREY · 10WY · ERL PDF pp. 229–230

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.50 | 1-4,8-10 | **VUB001650** | 418-549-46 (DS090 FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.00 | 5,6 | **VUB001660** | 418-549-47 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0266L — Switch-Door-LH

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 232

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0266R — Switch-Door-LH

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 234

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0275 — Switch pack-Air-conditioning (A/C)

`MAIN LH + RH HARNESS` · housing YPC10526 · GREEN · 5WY · ERL PDF p. 238

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.50 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0278 — Switch-Wash/wipe-Windscreen

`MAIN LH + RH HARNESS` · housing YPC10038 · NATURAL · 6WY · ERL PDF p. 240

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 1,2-6 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0280A — Fan-Condenser

`MAIN LH + RH HARNESS` · housing YPC110300 · BLACK · 2WY · ERL PDF p. 242

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.01-2.50 | 1,2 | **VUB500200** | 418-549-16 (2.5MM SYSTEM FAMILY 2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A, 418-613 (2.5MM SYSTEM ROUND FAMILY) |

### C0285 — Header

`MAIN LH + RH HARNESS` · housing YQC10004 · YELLOW · 20WY · ERL PDF pp. 248–249

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1-11,13-15 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.00 | 17,18,19 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0286 — Header

`MAIN LH + RH HARNESS` · housing YQC10002 · GREY · 20WY · ERL PDF pp. 252–253

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1-11,13-18 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0287 — Header

`MAIN LH + RH HARNESS` · housing YQC10005 · BLUE · 20WY · ERL PDF pp. 255–256

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.51-1.25 | 1-6,9-20 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.00 | 7,8 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0288 — Header

`MAIN LH + RH HARNESS` · housing YQC10003 · ORANGE · 20WY · ERL PDF pp. 259–260

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1-4,7,12,15,17,18,20 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.00 | 5,6,8,10,11,13,14,16 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0289 — Header

`MAIN LH + RH HARNESS` · housing YQC10002 · GREY · 20WY · ERL PDF pp. 263–264

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 1-4,10-12,20 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.20-0.50 | 5-9,13-18 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0306 — Differential lock unit

`MAIN LH + RH HARNESS` · housing AFU3584 · NATURAL · 2WY · ERL PDF p. 271

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1,2 | **VUB500580** | YMI500070 (HW090/HM090 SEALED FAMILY 1.0CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0309 — Rear Speaker-RH

`CHASSIS HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 275

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0311 — Rear Speaker-LH

`CHASSIS HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 279

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0321 — Switch-Window-Front-LH

`MAIN LH + RH HARNESS` · housing YPC113220 · WHITE · 6WY · ERL PDF p. 281

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.51 | 1-4,6 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C0336 — Driver door harness to main harness

`DOORS FRONT HARNESS` · housing YPC110750 · BLACK · 4WY · ERL PDF pp. 289–290

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.25-0.50 | 3,4 | **VUB901200** | 418-587-03 (0.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 0.75-0.75 | 1,2 | **VUB902800** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902330 |

### C0338 — Driver door harness to main harness

`DOORS FRONT HARNESS` · housing YPC110710 · BLACK · 2WY · ERL PDF p. 292

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB902800** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902330 |

### C0355 — Lamp-Interior-Front

`ROOF FRONT HARNESS` · housing YPC10026 · NATURAL · 3WY · ERL PDF p. 298

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.50 | 1,3 | **VUB001820** | 418-549-54 (HMDC FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0356 — Lamp-Interior-Rear

`ROOF FRONT HARNESS` · housing YPC10026 · NATURAL · 3WY · ERL PDF p. 300

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.50 | 1,3 | **VUB001820** | 418-549-54 (HMDC FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0357 — Lamp-Interior-Rear

`ROOF FRONT HARNESS` · housing YPC10026 · NATURAL · 3WY · ERL PDF p. 302

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.50 | 1,3 | **VUB001820** | 418-549-54 (HMDC FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0369 — Front Speaker-RH

`MAIN LH + RH HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 308

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1 | **VUB001540** | 418-549-43 (250 POSI-LOCK FAMILY 2.5CSA), 418-113, 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0376 — Main harness to chassis harness

`MAIN LH + RH HARNESS` · housing YPC803280 · GREY · 24WY · ERL PDF pp. 310–313

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,13 | **VUB900580** | 418-411-17 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1,13 | **VUB902360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901870 |
| 0.75-1.00 | 8-11,21,22 | **VUB900540** | 418-411-13 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-0.75 | 2,3,5-7,14-17 | **VUB901480** | 418-411-45 (2.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 12,23 | **VUB901550** | 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 12,23 | **VUB902470** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901890 |
| 0.35-0.50 | 24 | **VUB900870** | 418-411-46 (0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 24 | **VUB902320** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901850 |

### C0381 — Heated rear window (HRW)

`TAILDOOR HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 317

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1 | **VUB001540** | 418-549-43 (250 POSI-LOCK FAMILY 2.5CSA), 418-113, 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0382 — Heated rear window (HRW)

`TAILDOOR HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 319

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1 | **VUB001540** | 418-549-43 (250 POSI-LOCK FAMILY 2.5CSA), 418-113, 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0390 — Chassis harness to main harness

`CHASSIS HARNESS` · housing YPC803300 · GREY · 24WY · ERL PDF pp. 323–326

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 2,3,5-7,14-17 | **VUB901210** | 418-411-47 (0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-0.75 | 2,3,5-7,14-17 | **VUB903340** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901640 |
| 1.50-1.50 | 8,9,11,12,21-23 | **VUB901060** | 418-411-65 (1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 8,9,11,12,21-23 | **VUB903350** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901570 |
| 0.75-1.00 | 24 | **VUB900560** | 418-411-15 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.50 | 1,13 | **VUB900570** | 418-411-16 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.75-1.00 | 10 | **VUB900530** | 418-411-12 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.75-1.00 | 10 | **VUB903300** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901590 |

### C0411 — Engine control-module (ECM)

`ENGINE DIESEL HARNESS` · housing YPC914120 · GREY · 48WY · ERL PDF pp. 330–332

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 1-10,13-22,25,26,28-32,34,40-46 | **VUB902290** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901820 |
| 1.00-2.00 | 11,12,23,24,35,36,48 | **VUB902500** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902030 |
| 1.00-2.00 | 11,12,23,24,35,36,48 | **VUB902510** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902040 |

### C0448 — Main harness to engine harness

`MAIN LH + RH HARNESS` · housing YPC908110 · BLACK · 12WY · ERL PDF pp. 337–339

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 3,4,9 | **VUB900600** | 418-411-19 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.35-0.50 | 1,2,5-8 | **VUB900500** | 418-411-09 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 1,2,5-8 | **VUB902970** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902500 |
| 0.75-1.00 | 10 | **VUB901140** | 418-411-73 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.75-1.00 | 10 | **VUB902960** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902490 |

### C0459 — Main harness to front door harness

`MAIN LH + RH HARNESS` · housing YPC800590 · BLACK · 4WY · ERL PDF pp. 342–343

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2-4 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 3,4 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 3,4 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0460 — Main harness to door harness

`MAIN LH + RH HARNESS` · housing YPC800590 · BLACK · 4WY · ERL PDF pp. 346–347

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2-4 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 3,4 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 3,4 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0461 — Main harness to front door harness

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF p. 350

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0462 — Door harness to main harness

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF p. 352

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0488 — Main harness to roof harness

`MAIN LH + RH HARNESS` · housing YPC10534 · LIGHT GREY · 10WY · ERL PDF p. 368

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1-6,8-10 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0489 — Tail lamp unit-RH

`CHASSIS HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 370

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2,3 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0490 — Tail lamp unit-LH

`CHASSIS HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 372

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2,3 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0501L — Modulator-ABS

`MAIN LH + RH HARNESS` · housing YPC804060 · BLACK · 38WY · ERL PDF pp. 376–377

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 25,38 | **VUB903360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902790 |
| 0.50-1.00 | 6,7,14,16,18-20,22,24,26,29-35,37 | **VUB903250** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902780 |
| 4.00-4.00 | 1,13 | **VUB903240** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902770 |

### C0501R — Modulator-ABS

`MAIN LH + RH HARNESS` · housing YPC804060 · BLACK · 38WY · ERL PDF pp. 380–381

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 6,7,14,16,18-20,22,24,26,29-35,37 | **VUB903250** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902780 |
| 4.00-4.00 | 1,13 | **VUB903240** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902770 |
| 1.50-2.50 | 25,38 | **VUB903360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902790 |

### C0502 — Wheel speed Sensor-Rear-LH

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 384–385

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0503 — Wheel speed Sensor-Rear-RH

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 388–389

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0516L — Wheel speed Sensor-Front-LH

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 392–393

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0516R — Wheel speed Sensor-Front-LH

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 396–397

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0517 — Wheel speed Sensor-Front-RH

`MAIN LH + RH HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 400–401

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C0520 — Unit-Sounder-Alarm

`WING LH HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF p. 404

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0530 — Front Tweeter-LH

`MAIN LH + RH HARNESS` · housing YPC800840 · BLACK · 3WY · ERL PDF p. 414

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 1,3 | **VUB901480** | 418-411-45 (2.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0531 — Front Tweeter-RH

`MAIN LH + RH HARNESS` · housing YPC800840 · BLACK · 3WY · ERL PDF p. 416

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 1,3 | **VUB901480** | 418-411-45 (2.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0536L — Relay-Hazard-warning

`MAIN LH + RH HARNESS` · housing YPP10001 · BLACK · 9WY · ERL PDF p. 418

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 2,4 | **VUB001530** | 418-548-42 (250 LUCAR FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0536R — Relay-Hazard-warning

`MAIN LH + RH HARNESS` · housing YPP10001 · BLACK · 9WY · ERL PDF p. 420

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 2,4 | **VUB001530** | 418-548-42 (250 LUCAR FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0537 — Lamp-Side-Front-RH

`WING RH HARNESS` · housing YPC10187 · WHITE · 2WY · ERL PDF pp. 422–423

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.70-2.00 | 1 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0538 — Lamp-Side-Front-LH

`WING LH HARNESS` · housing YPC10187 · WHITE · 2WY · ERL PDF p. 425

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB001690** | 418-549-50 (ECONOSEAL FAMILY 0.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0543 — ECU-Lamp-Fog-guard-Rear

`MAIN LH + RH HARNESS` · housing YPC10002 · NATURAL · 4WY · ERL PDF p. 427

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.50 | 1,2-4 | **VUB001820** | 418-549-54 (HMDC FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0550 — Header-Earth

`MAIN LH + RH HARNESS` · housing YPC10611 · LIGHT GREY · 10WY · ERL PDF pp. 429–430

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.00-3.00 | 2,3,6,8-10 | **VUB001180** | 418-549-41 (187SERIES FAMILY 3.0CSA), 418-114, 418-105 (Y), 418-109 (PIDG YELLOW), 418-117, 418-116A |
| 0.50-1.50 | 1,4,7 | **VUB001170** | 418-549-40 (187SERIES FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0570E — Junction box-Battery

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YQE800160 · RED · ?WY · ERL PDF pp. 450–451

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 1-3,5,6 | **VUB901690** | 418-587-16 (1.00CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.50 | 7,8,10 | **VUB902590** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902100 |

### C0570F — Junction box-Battery

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YQE800160 · RED · ?WY · ERL PDF pp. 453–454

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 3,5 | **VUB902590** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902100 |
| 0.50-1.00 | 1,2,6-8,10 | **VUB901690** | 418-587-16 (1.00CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0570G — Junction box-Battery

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YQE800160 · RED · ?WY · ERL PDF pp. 456–457

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 2,3,5,8,10 | **VUB902590** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902100 |
| 3.00-6.00 | 6 | **VUB902580** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902110 |
| 0.50-1.00 | 1,7 | **VUB901690** | 418-587-16 (1.00CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0570H — Junction box-Battery

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YQE800160 · RED · ?WY · ERL PDF pp. 459–460

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 2,3,5,7,8,10 | **VUB902590** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902100 |
| 0.50-1.00 | 1,6 | **VUB901690** | 418-587-16 (1.00CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0570J — Junction box-Battery

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YQE800160 · RED · ?WY · ERL PDF pp. 462–463

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 3,5,7,8,10 | **VUB902590** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902100 |
| 0.50-1.00 | 1,2,6 | **VUB901690** | 418-587-16 (1.00CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C0615 — Switch-Luggage compartment-Tail door

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 479

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0666 — Sounder-Battery backed

`WING LH HARNESS` · housing YPC108930 · BROWN · 4WY · ERL PDF pp. 485–486

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.50 | 1,3 | **VUB500570** | 418-549-65 (JPT FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-116A |
| 0.50-1.50 | 1,3 | **VUB901930** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901450 |
| 0.50-1.50 | 1,3 | **VUB901940** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901460 |

### C0667L — Switch-Clutch pedal

`MAIN LH + RH HARNESS` · housing YPC107790 · BLACK · 2WY · ERL PDF p. 488

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 1,2 | **VUB500300** | 418-549-25 (JPT FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A, 418-617 (JPT ASYMMETRICAL FAMILY), 418-618 (JPT SYMMETRICAL FAMILY) |

### C0667R — Switch-Clutch pedal

`MAIN LH + RH HARNESS` · housing YPC107790 · BLACK · 2WY · ERL PDF p. 490

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 1,2 | **VUB500300** | 418-549-25 (JPT FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A, 418-617 (JPT ASYMMETRICAL FAMILY), 418-618 (JPT SYMMETRICAL FAMILY) |

### C0685 — Switch-Transmision-High-Low

`MAIN LH + RH HARNESS` · housing YPC10181 · LIGHT GREY · 3WY · ERL PDF p. 492

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1,3 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0704 — Chassis harness to tail door harness

`CHASSIS HARNESS` · housing AFU3563 · NATURAL · 6WY · ERL PDF p. 494

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 3,4 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0751 — Seat link harness to main harness

`SEAT LINK HARNESS` · housing YPC116820 · BLACK · 2WY · ERL PDF p. 504

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C0837 — Turn signal indicator/ hazard flasher lamp-Rear-RH

`CHASSIS HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF p. 516

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0872 — Engine control-module (ECM)

`MAIN LH + RH HARNESS` · housing YPC804160 · BLACK · 53WY · ERL PDF pp. 518–520

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 7,9-13,15,16,19-23,25,32,33,38-40,44-46,48-50,52 | **VUB902290** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901820 |
| 0.75-1.00 | 2,3 | **VUB903080** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902610 |
| 1.00-2.00 | 17,29 | **VUB902500** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902030 |
| 1.00-2.00 | 17,29 | **VUB902510** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902040 |
| 1.50-2.50 | 5 | **VUB903100** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902620 |

### C0928 — Turn signal indicator/ hazard flasher lamp-Rear-LH

`CHASSIS HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF p. 523

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C0929 — Chassis harness to trailer harness

`CHASSIS HARNESS` · housing YPC114850 · GREY · 9WY · ERL PDF pp. 525–526

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.00-3.00 | 6,9 | **VUB902340** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901750 |

### C1040L — Instrument cluster

`MAIN LH + RH HARNESS` · housing YPC901800 · BLACK · 32WY · ERL PDF pp. 532–533

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 1,2,5,8,11-32 | **VUB500080** | 418-549-04 (MQS FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A, 418-616 (MQ FAMILY), 418-595 (MPQ FAMILY) |

### C1040R — Instrument cluster

`MAIN LH + RH HARNESS` · housing YPC901800 · BLACK · 32WY · ERL PDF pp. 536–537

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 1,2,5,8,11-17,19-32 | **VUB500080** | 418-549-04 (MQS FAMILY 0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A, 418-616 (MQ FAMILY), 418-595 (MPQ FAMILY) |

### C1042 — Switch-Column

`MAIN LH + RH HARNESS` · housing AFU3574 · NATURAL · 8WY · ERL PDF pp. 540–541

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 1,3,5-8 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.20-0.50 | 2,4 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1082 — Lighting control switch

`MAIN LH + RH HARNESS` · housing AFU3855 · NATURAL · 4WY · ERL PDF pp. 543–544

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.75-3.00 | 1,4 | **VUB001780** | 418-549-52 (ETN250/HM250/250 SEALED FAMILY 3.0CSA), 418-114, 418-105 (Y), 418-109 (PIDG YELLOW), 418-117, 418-116A |
| 1.75-3.00 | 1,4 | **VUB001790** | YMI000430 (ETN250/HM250/250 SEALED FAMILY 2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.75-1.50 | 2 | **VUB001770** | 418-549-51 (ETN250 FAMILY 1.5CSA SEALED), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1102 — Tail door harness to chassis harness

`TAILDOOR HARNESS` · housing AFU3585 · NATURAL · 6WY · ERL PDF p. 547

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 2-4,6 | **VUB500580** | YMI500070 (HW090/HM090 SEALED FAMILY 1.0CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C1105 — Switch-Park-Rear wiper

`TAILDOOR HARNESS` · housing YPC10068 · BLACK · 3WY · ERL PDF p. 549

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2,3 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1209 — Lamp-Interior-Rear

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 553

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1210 — Lamp-Interior-Front

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 555

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1264L — Main harness to LH fender harness

`MAIN LH + RH HARNESS` · housing YPC10549 · GREY · 14WY · ERL PDF pp. 557–558

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1,4-11,13,14 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1264R — Main harness to LH fender harness

`MAIN LH + RH HARNESS` · housing YPC10549 · GREY · 14WY · ERL PDF pp. 559–560

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 4-11,13,14 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1265 — LH fender harness to main harness

`WING LH HARNESS` · housing YPC10469 · GREY · 14WY · ERL PDF pp. 561–562

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 4,5-14 | **VUB500580** | YMI500070 (HW090/HM090 SEALED FAMILY 1.0CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C1266 — Main harness to RH fender harness

`MAIN LH + RH HARNESS` · housing YPC10633 · GREY · 10WY · ERL PDF p. 564

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 4,5-8 | **VUB001120** | 418-549-39 (090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1267 — RH fender harness to main harness

`WING RH HARNESS` · housing YPC10468 · GREY · 10WY · ERL PDF pp. 566–567

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 4,5-8 | **VUB500580** | YMI500070 (HW090/HM090 SEALED FAMILY 1.0CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C1305 — Chassis harness to trailer harness

`CHASSIS HARNESS` · housing YPC114850 · GREY · 9WY · ERL PDF pp. 569–570

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.00-3.00 | 6,9 | **VUB902340** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901750 |

### C1401 — Main harness to link harness

`MAIN LH + RH HARNESS` · housing YPC110710 · BLACK · 2WY · ERL PDF pp. 574–575

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1 | **VUB902800** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902330 |
| 0.25-0.50 | 2 | **VUB901200** | 418-587-03 (0.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C1403 — Main harness to link harness

`MAIN LH + RH HARNESS` · housing YPC110710 · BLACK · 2WY · ERL PDF pp. 577–578

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1 | **VUB902800** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902330 |
| 0.25-0.50 | 2 | **VUB901200** | 418-587-03 (0.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C1492 — Front Speaker-LH

`MAIN LH + RH HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 584

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1 | **VUB001540** | 418-549-43 (250 POSI-LOCK FAMILY 2.5CSA), 418-113, 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1510 — Main harness to front wash/wipe harness

`MAIN LH + RH HARNESS` · housing YPC10018 · NATURAL · 6WY · ERL PDF p. 586

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 1,2-5 | **VUB001660** | 418-549-47 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1511 — Front wash/wipe harness to main harness

`WIPER MOTOR LINK-LH HARNESS` · housing YPC10038 · NATURAL · 6WY · ERL PDF pp. 588–589

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.51-1.25 | 1-3,5 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.00 | 4 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1559 — Sensor-Heated-oxygen (HO2S)

`MAIN LH + RH HARNESS` · housing YPC910470 · BLACK · 6WY · ERL PDF p. 593

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 1,2-6 | **VUB903190** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902720 |

### C1624L — Unit-Timer-Heated-front screen

`MAIN LH + RH HARNESS` · housing YPP10001 · BLACK · 9WY · ERL PDF p. 601

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 2,4-6,8 | **VUB001530** | 418-548-42 (250 LUCAR FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1624R — Unit-Timer-Heated-front screen

`MAIN LH + RH HARNESS` · housing YPP10001 · BLACK · 9WY · ERL PDF p. 603

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-1.00 | 2,4-6,8 | **VUB001530** | 418-548-42 (250 LUCAR FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1656L — Sensor-Yaw Rate

`MAIN LH + RH HARNESS` · housing YPC800590 · BLACK · 4WY · ERL PDF pp. 607–608

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2-4 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2-4 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2-4 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C1656R — Sensor-Yaw Rate

`MAIN LH + RH HARNESS` · housing YPC800590 · BLACK · 4WY · ERL PDF pp. 611–612

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2-4 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2-4 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2-4 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C1739 — Switch-Column

`MAIN LH + RH HARNESS` · housing AFU3574 · NATURAL · 8WY · ERL PDF pp. 619–620

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 1,3,5-8 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.20-0.50 | 2,4 | **VUB001640** | 418-549-45 (DS090 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1740 — Switch-Wash/wipe-Windscreen

`MAIN LH + RH HARNESS` · housing YPC10038 · NATURAL · 6WY · ERL PDF p. 622

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.00 | 1,2-6 | **VUB001670** | 418-549-48 (DS090 FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1741 — Switch-Fog guard-lamp-Rear

`MAIN LH + RH HARNESS` · housing YPC10523 · BLACK · 5WY · ERL PDF p. 624

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.50 | 1,2,4,5 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C1745 — Turn signal indicator/ hazard flasher lamp-Rear-LH

`CHASSIS HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF p. 626

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1756 — Turn signal indicator/ hazard flasher lamp-Rear-RH

`CHASSIS HARNESS` · housing YPC10070 · BLACK · 2WY · ERL PDF p. 628

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1759 — Chassis harness to main harness

`CHASSIS HARNESS` · housing YPC803300 · GREY · 24WY · ERL PDF pp. 630–632

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-1.50 | 8-12,21-23 | **VUB901060** | 418-411-65 (1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 8-12,21-23 | **VUB903350** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901570 |
| 0.75-1.00 | 24 | **VUB900560** | 418-411-15 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-0.75 | 2,3,5-7,14-17 | **VUB901210** | 418-411-47 (0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-0.75 | 2,3,5-7,14-17 | **VUB903340** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901640 |
| 1.50-2.50 | 1,13 | **VUB900570** | 418-411-16 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C1763 — Chassis harness to main harness

`CHASSIS HARNESS` · housing YPC803300 · GREY · 24WY · ERL PDF pp. 636–638

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 5-7,16 | **VUB901210** | 418-411-47 (0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-0.75 | 5-7,16 | **VUB903340** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901640 |
| 1.50-2.50 | 1,13 | **VUB900570** | 418-411-16 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-1.50 | 8-12,21,22 | **VUB901060** | 418-411-65 (1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 8-12,21,22 | **VUB903350** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901570 |

### C1988 — Tailgate harness to interior lamp harness

`TAILDOOR HARNESS` · housing AFU3584 · NATURAL · 2WY · ERL PDF p. 655

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.25 | 1,2 | **VUB500580** | YMI500070 (HW090/HM090 SEALED FAMILY 1.0CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |

### C1989 — Main harness to rear door link harness

`C/POST ASSY REAR SIDE DOORS HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 657–658

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C1990 — Rear door link harness to main harness

`REAR DOOR HARNESS` · housing YPC110710 · BLACK · 2WY · ERL PDF p. 661

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-0.75 | 1,2 | **VUB902800** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902330 |

### C1991 — Lamp-Interior-Rear

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 663

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1992 — Switch-Luggage compartment-Tail door

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 665

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1993 — Switch-Luggage compartment-Tail door

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 667

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C1994 — Switch-Luggage compartment-Tail door

`ROOF FRONT HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 669

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C2004 — Main harness to rear door link harness

`MAIN LH + RH HARNESS` · housing YPC10272 · WHITE · 3WY · ERL PDF pp. 673–674

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.50 | 1,2,3 | **VUB002050** | 418-549-64 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |
| 0.75-1.50 | 1,3 | **VUB902030** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901550 |
| 0.75-1.50 | 1,3 | **VUB902040** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901560 |

### C2005 — Rear door link harness to main harness

`C/POST ASSY REAR SIDE DOORS HARNESS` · housing YPC10227 · WHITE · 3WY · ERL PDF p. 677

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.50 | 1,2,3 | **VUB002010** | 418-549-62 (MULTILOCK 070 FAMILY 1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-116A |

### C2006 — Heated windshield

`MAIN LH + RH HARNESS` · housing AAU1010 · BLACK · 1WY · ERL PDF p. 679

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 2.50-4.00 | 1 | **VUB901880** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901400 |

### C2007 — Switch-Door-RH

`MAIN LH + RH HARNESS` · housing ADU8339 · NATURAL · 1WY · ERL PDF p. 681

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-0.81 | 1 | **VUB001560** | 418-549-44 (250 POSI-LOCK FAMILY 1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |

### C2008 — Main harness to rear door link harness

`C/POST ASSY REAR SIDE DOORS HARNESS` · housing YPC500360 · BLACK · 2WY · ERL PDF pp. 683–684

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.20-0.50 | 1,2 | **VUB500150** | 418-549-11 (MQS FAMILY 0.75CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.20-0.50 | 1,2 | **VUB902880** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902410 |
| 0.20-0.50 | 1,2 | **VUB902890** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902420 |

### C2119 — Lamp-Fog-reverse-RH

`CHASSIS HARNESS` · housing YPC10208 · BLUE · 2WY · ERL PDF p. 687

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C2120 — Lamp-Fog-reverse-RH

`CHASSIS HARNESS` · housing YPC10208 · BLUE · 2WY · ERL PDF p. 689

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C2121 — Lamp-Fog-reverse-LH

`CHASSIS HARNESS` · housing YPC10208 · BLUE · 2WY · ERL PDF p. 691

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C2122 — Lamp-Fog-reverse-LH

`CHASSIS HARNESS` · housing YPC10208 · BLUE · 2WY · ERL PDF p. 693

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.70-2.00 | 1,2 | **VUB001680** | 418-549-49 (ECONOSEAL FAMILY 2.0CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C2256 — Sensor Engine Coolant Temperature(ECT)

`ENGINE DIESEL HARNESS` · housing YPC909170 · GREY · 2WY · ERL PDF pp. 697–698

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.30-1.00 | 1,2 | **VUB902080** | 418-549-66 (ECONOSEAL LC MK3 FAMILY 1.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.30-1.00 | 1,2 | **VUB903020** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902550 |

### C2257 — Sensor-Oil temperature-level

`ENGINE DIESEL HARNESS` · housing YPC910250 · BLACK · 3WY · ERL PDF p. 700

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.40-0.75 | 1,2,3 | **VUB902710** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902240 |

### C2518 — Engine control-module (ECM)

`MAIN LH + RH HARNESS` · housing YPC804170 · BROWN · 53WY · ERL PDF pp. 704–705

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 8,9,11,13-16,19,20,22,24,27,33,34,37,38,44,45,47 | **VUB902290** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901820 |
| 0.75-1.00 | 3 | **VUB903080** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902610 |

### C2741 — Sensor-Differential pressure

`MAIN LH + RH HARNESS` · housing YPC903360 · DARK GREY · 3WY · ERL PDF pp. 711–712

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 1,2,3 | **VUB900520** | 418-411-11 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 1,3 | **VUB902980** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902510 |

### C3565 — Heater-Engine breather pipe

`MAIN LH + RH HARNESS` · housing YPC904130 · DARK GREY · 2WY · ERL PDF pp. 728–729

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.75-1.00 | 1,2 | **VUB901140** | 418-411-73 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.75-1.00 | 1,2 | **VUB902960** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902490 |

### C3690 — Sensor-Pressure-Air Conditioning

`MAIN LH + RH HARNESS` · housing YPC910930 · BLACK · 3WY · ERL PDF pp. 731–732

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.51-1.00 | 1,2,3 | **VUB901090** | 418-411-68 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.51-1.00 | 1,2,3 | **VUB902920** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902450 |

### C3691 — Sensor-Temperature-Exhaust gas-1

`MAIN LH + RH HARNESS` · housing YPC903360 · DARK GREY · 3WY · ERL PDF pp. 734–735

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 1,3 | **VUB900500** | 418-411-09 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 1,3 | **VUB902970** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902500 |

### C3692 — Sensor-Temperature-Exhaust gas-2

`MAIN LH + RH HARNESS` · housing YPC500550 · BLACK · 2WY · ERL PDF pp. 737–738

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 1,2 | **VUB900500** | 418-411-09 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 1,2 | **VUB902970** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902500 |

### C3693 — Sensor-Temperature-Exhaust gas-3

`MAIN LH + RH HARNESS` · housing YPC903110 · DARK GREY · 2WY · ERL PDF pp. 740–741

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.35-0.50 | 1,2 | **VUB900500** | 418-411-09 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.35-0.50 | 1,2 | **VUB902970** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI902500 |

### C3762 — Main harness to engine compartment harness

`MAIN LH + RH HARNESS` · housing YPC911980 · GREY · 4WY · ERL PDF pp. 743–744

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1 | **VUB900940** | 418-411-53 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1 | **VUB902660** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI902150 |
| 2.51-4.00 | 2 | **VUB901010** | 418-411-60 (4.0CSA), 418-114, 418-105 (Y), 418-109 (PIDG YELLOW), 418-117, 418-116A |
| 2.51-4.00 | 2 | **VUB902630** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902160 |

### C3763 — Engine compartment harness to main harness

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YPC803390 · LIGHT GREY · 4WY · ERL PDF pp. 747–748

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 4.00-4.00 | 2 | **VUB902190** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI901720 |
| 1.50-2.50 | 1 | **VUB902220** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901710 |

### C3764 — Main harness to engine compartment harness

`MAIN LH + RH HARNESS` · housing YPC803370 · LIGHT GREY · 8WY · ERL PDF pp. 750–751

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,2-8 | **VUB900580** | 418-411-17 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1,2-8 | **VUB902360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901870 |

### C3765 — Engine compartment harness to main harness

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YPC804550 · LIGHT GREY · 8WY · ERL PDF p. 753

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,2-8 | **VUB900570** | 418-411-16 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |

### C3766 — Main harness to engine compartment harness

`MAIN LH + RH HARNESS` · housing YPC803270 · BLACK · 24WY · ERL PDF pp. 755–757

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 0.50-0.75 | 2-7,14-17 | **VUB901480** | 418-411-45 (2.50CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 0.75-1.00 | 8-10,21 | **VUB900540** | 418-411-13 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-2.50 | 1,13,24 | **VUB900580** | 418-411-17 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 1.50-2.50 | 1,13,24 | **VUB902360** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901870 |
| 1.50-1.50 | 12,22,23 | **VUB901550** | 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 12,22,23 | **VUB902470** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901890 |

### C3767 — Engine compartment harness to main harness

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YPC803290 · BLACK · 24WY · ERL PDF pp. 761–764

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 1.50-2.50 | 1,13 | **VUB900570** | 418-411-16 (2.5CSA), 418-113, 418-104 (R/B), 418-108 (PIDG BLUE), 418-117, 418-116A |
| 0.75-1.00 | 8-11,21 | **VUB900530** | 418-411-12 (1.0CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 0.75-1.00 | 8-11,21 | **VUB903300** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901590 |
| 0.50-0.75 | 2-7,14-17 | **VUB901210** | 418-411-47 (0.75CSA), 418-112, 418-107 (PIDG RED), 418-117, 418-116A |
| 0.50-0.75 | 2-7,14-17 | **VUB903340** | 418-104 (R/B), 418-107 (PIDG RED), 418-112, 418-116A, 418-117, YMI901640 |
| 1.50-1.50 | 12,22,23 | **VUB901060** | 418-411-65 (1.5CSA), 418-112, 418-104 (R/B), 418-107 (PIDG RED), 418-117, 418-116A |
| 1.50-1.50 | 12,22,23 | **VUB903350** | 418-104 (R/B), 418-108 (PIDG BLUE), 418-113, 418-116A, 418-117, YMI901570 |

### C3768 — Main harness to engine compartment harness

`MAIN LH + RH HARNESS` · housing YPC800050 · DARK GREY · 4WY · ERL PDF p. 768

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 4.00-4.00 | 1,2-4 | **VUB902820** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902350 |

### C3769 — Engine compartment harness to main harness

`ENGINE COMPARTMENT FUSE BOX HARNESS` · housing YPC800070 · DARK GREY · 4WY · ERL PDF p. 770

| CSA group | Cavities | Repair kit | Kit items (qty 1 each, as printed) |
|---|---|---|---|
| 4.00-4.00 | 1,2-4 | **VUB903000** | 418-105 (Y), 418-109 (PIDG YELLOW), 418-114, 418-116A, 418-117, YMI902530 |

## Connectors without Service Repair Kits (107) — no connector repair

Per the ERL/EWD rule, no harness repair is to be undertaken at these connectors; their printed pages show no kit table (the print pages carry only the note *"Refer to Harness Repair information"*). Any wire fault here means harness replacement/overlay, not a connector repair (see ERL p. 6 "Never attempt to repair" and 07-electrical-wiring.md).

| Connector | Description | Location | Harness |
|---|---|---|---|
| C0028L | Switch-Ignition | Behind steering column cowl | MAIN LH + RH HARNESS |
| C0028R | Switch-Ignition | Behind steering column cowl | MAIN LH + RH HARNESS |
| C0030 | Motor-Wiper-Windscreen | Behind RH side of Instrument panel | WIPER MOTOR LINK-LH HARNESS |
| C0034 | Generator | RH side of engine | ENGINE DIESEL HARNESS |
| C0040L | Diagnostic socket | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0040R | Diagnostic socket | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0045 | Battery | Beneath LH Front seat | BATTERY NEGATIVE HARNESS |
| C0058 | Switch-Blower motor | Instrument panel-Center | MAIN LH + RH HARNESS |
| C0064 | Switch-Fog guard-lamp-Rear | Instrument panel-Center | MAIN LH + RH HARNESS |
| C0070 | Motor-Headlamp-levelling-RH | Behind RH headlamp | WING RH HARNESS |
| C0071 | Motor-Headlamp-levelling-LH | Behind LH headlamp | WING LH HARNESS |
| C0074 | Cigar lighter-Front | Instrument panel-Center | MAIN LH + RH HARNESS |
| C0089 | Cigar lighter-Front | Instrument panel-Center | MAIN LH + RH HARNESS |
| C0138 | License plate lamp | Base of 'D' post LH side | CHASSIS HARNESS |
| C0139 | License plate lamp | Base of 'D' post LH side | CHASSIS HARNESS |
| C0140 | License plate lamp | Base of 'D' post LH side | CHASSIS HARNESS |
| C0149 | Sensor-Mass air-flow (MAF) | RH side of engine compartment | ENGINE DIESEL HARNESS |
| C0168 | Sensor-Crankshaft-position (CKP) | RH side of engine | ENGINE DIESEL HARNESS |
| C0178 | Starter motor | LH side of engine | ENGINE DIESEL HARNESS |
| C0179 | Starter motor | LH side of engine | ENGINE DIESEL HARNESS |
| C0189 | ECU-Glow plug | Rear LH side of engine compartment | ENGINE DIESEL HARNESS |
| C0192 | Battery | Beneath LH Front seat | BATTERY TO FUSEBOX HARNESS |
| C0272 | Throttle-EGR-Inlet | LH side of engine | ENGINE DIESEL HARNESS |
| C0282L | Relay-Headlamp | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0282R | Relay-Headlamp | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0303L | ECU-Delay-Windscreen-wiper | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0303R | ECU-Delay-Windscreen-wiper | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0308 | Rear Speaker-RH | Behind RH rear trim panel | CHASSIS HARNESS |
| C0310 | Rear Speaker-LH | Base of 'D' post LH side | CHASSIS HARNESS |
| C0322 | Passenger door harness to main harness | RH 'A' post | DOORS FRONT HARNESS |
| C0326 | Motor-Window-Front | Behind front door trim panel | DOORS FRONT HARNESS |
| C0327 | Motor-Central door-locking-Passenger | Behind passenger door trim panel | DOORS FRONT HARNESS |
| C0340 | Front Speaker-LH | Instrument panel-left-lower | MAIN LH + RH HARNESS |
| C0342 | Motor-Central door-locking-Driver | Behind driver door trim panel | DOORS FRONT HARNESS |
| C0359 | Sensor-Ultrasonic | Behind headlining top of RH 'B' post | ROOF FRONT HARNESS |
| C0361 | Earth-Radio | Behind center of Instrument panel | MAIN LH + RH HARNESS |
| C0388 | Motor-Wiper-Rear screen | Center of taildoor, behind trim panel | TAILDOOR HARNESS |
| C0434 | Earth-ABS modulator | Rear RH side of engine compartment | MAIN LH + RH HARNESS |
| C0463L | Main harness to passenger door harness | LH 'A' post | MAIN LH + RH HARNESS |
| C0463R | Main harness to passenger door harness | LH 'A' post | MAIN LH + RH HARNESS |
| C0464 | Main harness to door harness | RH 'A' post | MAIN LH + RH HARNESS |
| C0476 | Glow plug | LH side of engine | GLOWPLUG LINK HARNESS |
| C0477 | Glow plug | LH side of engine | GLOWPLUG LINK HARNESS |
| C0478 | Glow plug | LH side of engine | GLOWPLUG LINK HARNESS |
| C0479 | Glow plug | LH side of engine | GLOWPLUG LINK HARNESS |
| C0499 | Trailer pick-up | Behind towing bracket | TOWING HARNESS |
| C0522 | Fuel injector-No.1 | Top of engine | ENGINE DIESEL HARNESS |
| C0523 | Fuel injector-No.2 | Top of engine | ENGINE DIESEL HARNESS |
| C0524 | Fuel injector-No.3 | Top of engine | ENGINE DIESEL HARNESS |
| C0525 | Fuel injector-No.4 | Top of engine | ENGINE DIESEL HARNESS |
| C0556 | Ground point | Rear LH side of engine compartment | MAIN LH + RH HARNESS |
| C0557 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C0558 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C0559 | Ground point | Rear LH side of engine compartment | MAIN LH + RH HARNESS |
| C0564 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C0565 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C0570B | Junction box-Battery | Beneath RH Front seat | ENGINE COMPARTMENT FUSE BOX HARNESS |
| C0570C | Junction box-Battery | Beneath RH Front seat | ENGINE COMPARTMENT FUSE BOX HARNESS |
| C0570D | Junction box-Battery | Beneath RH Front seat | ENGINE COMPARTMENT FUSE BOX HARNESS |
| C0580L | Junction box-Central | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0580R | Junction box-Central | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0581L | Junction box-Central | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0581R | Junction box-Central | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0582L | Junction box-Central | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0582R | Junction box-Central | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0617 | Motor-Lock-Tail door | Center of taildoor, behind trim panel | TAILDOOR HARNESS |
| C0632 | Junction box-Battery | Beneath RH Front seat | BATTERY TO FUSEBOX HARNESS |
| C0718 | Trailer harness to chassis harness | Below RH rear wheelarch | TOWING HARNESS |
| C0719 | Sensor-Ultrasonic | Behind headlining top of RH 'B' post | ROOF FRONT HARNESS |
| C0731L | Relay-Sounder-Alarm | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0731R | Relay-Sounder-Alarm | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C0787 | Sensor-Position-Accelerator pedal | Beneath footwell carpet - RH side | MAIN LH + RH HARNESS |
| C0807 | Ground point | Rear RH side of engine compartment | MAIN LH + RH HARNESS |
| C0809 | Ground point | Rear RH side of engine compartment | MAIN LH + RH HARNESS |
| C0823 | Starter motor | Lower rear of engine - LH side | BATTERY TO STARTER MOTOR HARNESS |
| C0832 | Lamp-High mounted stop | Rear screen - lower | TAILDOOR HARNESS |
| C0994L | Relay-Heated front-screen | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C0994R | Relay-Heated front-screen | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C1136 | Aerial | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |
| C1398 | Ground point | Behind center of Instrument panel | MAIN LH + RH HARNESS |
| C1412 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C1413 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C1558 | Sensor-Temperature and Manifold-Absolute Pressure (TMAP) | LH side of engine | ENGINE DIESEL HARNESS |
| C1577 | Front Speaker-RH | Instrument panel-right-lower | MAIN LH + RH HARNESS |
| C1582 | Aerial | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C1589 | Sensor-Position-Accelerator pedal | Beneath footwell carpet - LH side | MAIN LH + RH HARNESS |
| C1641 | Battery | Beneath LH Front seat | BATTERY TO STARTER MOTOR HARNESS |
| C1661 | Ground point | Lower LH front of engine compartment | BATTERY NEGATIVE HARNESS |
| C1671 | Switch-Thermostatic | Behind center of Instrument panel | MAIN LH + RH HARNESS |
| C1947 | Ground point | Rear LH side of engine compartment | MAIN LH + RH HARNESS |
| C1964 | Ground point | Rear LH side of engine compartment | MAIN LH + RH HARNESS |
| C1967 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C1968 | Ground point | RH side of transfer box | CHASSIS HARNESS |
| C1984 | Motor-Lock-Tail door | Base of 'D' post RH side | ROOF FRONT HARNESS |
| C1986 | Rear interior lamp harness to tailgate harness | Base of 'D' post RH side | ROOF FRONT HARNESS |
| C1996 | Motor-Central door locking-Rear | Behind rear door trim panel | REAR DOOR HARNESS |
| C2251 | Fuel rail temperature sensor | LH side of engine | ENGINE DIESEL HARNESS |
| C2467 | Sensor-Pressure-Fuel rail | Top of engine - LH side | ENGINE DIESEL HARNESS |
| C2519 | Actuator-Vane VGT | RH side of engine | ENGINE DIESEL HARNESS |
| C2583 | Engine harness to glow plug harness | Top of engine - LH side | ENGINE DIESEL HARNESS |
| C2870L | Sensor-Temperature-Air charge | LH side of engine compartment | MAIN LH + RH HARNESS |
| C2870R | Sensor-Temperature-Air charge | LH side of engine compartment | MAIN LH + RH HARNESS |
| C3307 | Earth-Gearbox | LH side of gearbox | BATTERY NEGATIVE HARNESS |
| C3355 | Glow plug harness to engine harness | LH side of engine | GLOWPLUG LINK HARNESS |
| C3356 | Valve-Control-Fuel volume | LH side of engine | ENGINE DIESEL HARNESS |
| C3416L | Relay-Window-lift | Behind LH side of Instrument panel | MAIN LH + RH HARNESS |
| C3416R | Relay-Window-lift | Behind RH side of Instrument panel | MAIN LH + RH HARNESS |

---

*Source: Electrical Reference Library, Defender VIN 412051 >, JLR 16 25 21_1E (2011), `DEF_JLR-16-25-21-1E-2011_Defender_VIN_412051_On_Electrical_Reference_Library_1a.pdf` — connector detail pages pp. 24–770 (PDF page numbers), harness-repair method pp. 6–8. All part numbers, cavity lists, CSA ranges, kit numbers and item descriptions are printed verbatim in the source; the 6 image-only connectors (C0007L, C0007R, C0008, C0009, C0011, C0029R) are not covered and must be read from the PDF.*
