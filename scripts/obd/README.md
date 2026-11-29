# OBD capture & context-join pipeline — Defender 110 2.4 TDI (Puma)

Two scripts turn the Defender's OBD socket into a data source for this
documentation library: what the car reports gets joined, line by line,
with what the workshop manual says it means.

```
USB adapter in the OBD socket (connector C0040, behind the LH instrument panel)
        │  (any ELM327-compatible USB adapter — HS-CAN only at this socket)
        ▼
capture.py ──► JSONL logs (live PIDs, DTCs) ──► obd_context.py
                                                    │  reads docs/13 (DTC table),
                                                    │  docs/07b (connector data),
                                                    │  WSM/Battery Care specs
                                                    ▼
                                        context report (markdown)
```

## Hardware

Any ELM327-compatible **USB** adapter works with `capture.py`. Guidance
(docs/14 has the full comparison):

- A cloned ELM327 v1.5 USB with FT232 chip (~€10–15) is sufficient for
  standard-PID capture; leave any HS/MS-CAN switch on HS — this vehicle
  only exposes the high-speed CAN bus at the diagnostic socket.
- OBDLink EX USB (STN chip) is the premium wired choice if you later add
  FORScan-class enhanced diagnostics on the Ford-derived ECM.

## Setup

    pip install obd

Plug the adapter into the OBD socket, ignition to position II, then:

    python3 capture.py --supported        # what does THIS Defender answer?
    python3 capture.py --dtc              # read stored + pending DTCs
    python3 capture.py --out drive1.jsonl # live-capture the standard PID set

## Joining with the library

    python3 obd_context.py P0115 P0299            # DTC -> manual context
    python3 obd_context.py --log drive1.jsonl      # log -> out-of-spec findings
    python3 obd_context.py P0403 --out report.md   # save a report

For each DTC the report gives: the WSM's description (parsed live from
docs/13 §2.3, so it can't drift), the affected sensor, its **connector
IDs and physical locations** from the ERL pin tables (docs/07b), the WSM
sections for pinpoint tests, and standing advice (water-ingress checks,
generic-tool 5-digit-code limits). Log analysis flags readings outside
WSM/Battery-Care-Manual thresholds (over-temperature, charging voltage,
idle speed vs the 900 rpm spec).

Then bring the log and the report into a Vibe session — with the repo
open, the agent already has docs 04/07a/07b/11/12/13 as context and can
plan the next diagnostic step against the manual.

## Files

- `capture.py` — python-OBD capture; `--supported`, `--dtc`, live JSONL
- `pids_defender.txt` — the PID set to poll (edit freely)
- `obd_context.py` — context-join tool; standard library only, no
  dependencies; the docs are its database
- `sensor_map.json` — DTC→sensor and sensor→connector mapping (ERL 2011)
  plus the cited specs/thresholds; edit when the docs change

## Limits (be honest with yourself)

- Generic tool = generic data: the first 5 digits of DTCs and the
  standardised PIDs only. Live oil pressure, EGT, gearbox temperature,
  the ABS (OBD pin 7) and alarm (pin 8) modules need a T4-class tool —
  see docs/13 §2.2 and §3.6.
- PID availability is vehicle-dependent; `--supported` is the truth.
- CSV import is best-effort (headed CSV; FORScan exports).
