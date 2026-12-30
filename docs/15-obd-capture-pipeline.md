# OBD capture and context-join pipeline

How the documentation set and the vehicle's OBD port are wired together: a small script pipeline captures real readings from the diagnostic socket and joins them with this library — DTC descriptions, sensor connector locations, WSM pinpoint-test pointers and specifications — so a generic scan tool becomes a manual-aware diagnostic step.

The scripts live in [`scripts/obd/`](../scripts/obd/); see its [README](../scripts/obd/README.md) for usage.

## 1. Why a second device alongside the UltraGauge

The UltraGauge EM Plus (see [13-obd-port-and-ultragauge.md](13-obd-port-and-ultragauge.md)) is a display device with **no data output** — no USB, no serial, no logging. It is an early-warning monitor, not a data source. A **wired USB OBD adapter** plugged into the same socket turns the readings into files that can be stored, versioned alongside this repo and analysed.

## 2. Architecture

```text
USB adapter in the diagnostic socket (C0040, behind the LH instrument panel)
   │   any ELM327-compatible USB adapter; this socket carries only HS-CAN
   ▼
scripts/obd/capture.py  (python-OBD)
   │   --supported   probe what this ECM answers
   │   --dtc         stored + pending trouble codes
   │   --out F.jsonl live PID capture (pids_defender.txt)
   ▼
JSONL / JSON log files
   ▼
scripts/obd/obd_context.py  — the join layer
   │   docs/13 §2.3     DTC descriptions (parsed live from the doc)
   │   sensor_map.json   DTC→sensor, sensor→ERL connector/location (docs/07b)
   │   thresholds        WSM specs + Battery Care Manual limits
   ▼
context report (markdown) → agent session with this repo open = manual-aware diagnosis
```

The library **is** the database: the DTC descriptions are parsed out of doc 13 at run time rather than duplicated, so the scripts cannot drift out of sync with the documentation.

## 3. Hardware guidance (device, not vehicle, information)

| Adapter | Notes |
|---|---|
| Cloned ELM327 v1.5 **USB** with FT232 chip (~€10–15) | Sufficient for this pipeline. Leave any HS/MS-CAN switch on **HS** — per EWD 418-00 this vehicle exposes only the high-speed CAN bus at the diagnostic socket (pins 6/14); there is no MS-CAN to reach |
| OBDLink EX USB (STN chip) | Premium wired option: faster, more stable, electronic bus switching; the recommended companion if adding FORScan-class enhanced diagnostics on the Ford-derived Duratorq ECM |
| Bluetooth ELM327 | Works with the same software, but the wired USB link is preferred for logging sessions: no pairing/dropouts, no battery-drain concern when the laptop is removed |

Software: [python-OBD](https://python-obd.readthedocs.io/) (open source, ELM327-compatible, Raspberry Pi-suitable) — `pip install obd`. The context-join script is Python standard library only.

FORScan (Ford-oriented diagnostic software) is reported by the community to work on the Puma 2.4 (the Duratorq ECM is Ford-derived, as used in the Transit); this is **community information, not from Land Rover documentation** — verify on the vehicle. Its CSV exports can be analysed by the join script.

## 4. What the join produces

For a DTC (example: `P0115`):

- WSM description and DTC group — parsed from doc 13 §2.3
- Affected sensor(s), each with **ERL connector ID, description and physical location** (e.g. the coolant/CHT temperature sensor at connector C2256, front LH side of the engine compartment)
- WSM section references for the pinpoint tests (303-14 DTC index, pp. ~601–616)
- Standing advice: water-ingress inspection of connectors (WSM p. 451, cross-linking [12-water-ingress-rectification.md](12-water-ingress-rectification.md)), intermittent-fault guidance, and the generic-tool 5-digit-code limitation

For a capture log: min/mean/max per PID plus out-of-spec findings against cited thresholds — coolant temperature vs the 75–115 °C normal band (110 °C early warning, 120 °C dash red segment), charging voltage vs the Battery Care Manual OCV/charging-test levels, mean idle vs the specified 900 rpm.

## 5. Honest limits

- A generic adapter reads **standardised data only**: the first 5 digits of DTCs (WSM p. 451) and standard PIDs. Live oil pressure, EGT, gearbox temperature, and the ABS (OBD pin 7) / alarm ECU (pin 8) modules remain T4-class territory — see [13-obd-port-and-ultragauge.md](13-obd-port-and-ultragauge.md) §2.2 and §3.6.
- PID availability on this ECM must be verified on the vehicle (`capture.py --supported`).
- The join layer is a research aid: diagnosis decisions follow the WSM pinpoint tests, not the script's output.

## Sources

- Vehicle facts: as cited in [13-obd-port-and-ultragauge.md](13-obd-port-and-ultragauge.md) (WSM-8935, EWD 418-00, ERL 2011, Battery Care Manual).
- Device/tool guidance: manufacturer documentation (python-OBD, UltraGauge) and clearly-marked community reports; the repository's official-LR-sourcing rule governs vehicle information only.
