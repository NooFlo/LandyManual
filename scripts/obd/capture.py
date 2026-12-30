#!/usr/bin/env python3
"""OBD-II capture script for the Defender 110 2.4 TDI (Puma).

Streams standardised OBD-II PIDs and DTCs from the diagnostic socket
(connector C0040, behind the LH instrument panel) via any
ELM327-compatible USB adapter, writing structured JSONL logs that
obd_context.py (this folder) can join against the documentation library.

Requires:  pip install obd           (python-OBD; pulls in pyserial)
           pip install pyserial      (usually automatic)

Usage:
  python3 capture.py --supported              # probe which PIDs this vehicle answers
  python3 capture.py --dtc                   # read stored DTCs, print + save JSON
  python3 capture.py --out drive1.jsonl      # live-capture the PID set below
  python3 capture.py --out drive1.jsonl --duration 600 --interval 1.0
  sudo python3 capture.py --port /dev/ttyUSB0 --out drive1.jsonl   # Linux, explicit port
  python3 capture.py --port COM3 --out drive1.jsonl                # Windows

Then analyse:  python3 obd_context.py --log drive1.jsonl
Or with DTCs:  python3 obd_context.py P0115 P0299

Notes for this vehicle (docs/13-obd-port-and-ultragauge.md):
  * The socket carries only the high-speed CAN bus (pins 6/14) — any
    HS/MS-CAN switch on the adapter stays on HS-CAN.
  * Pin 16 is battery power via fuse F30 (10 A); pins 4/5 ground.
  * Gauge availability is vehicle-dependent; --supported tells you the
    truth. PIDs this ECM does not expose (live oil pressure, EGT,
    gearbox temperature) cannot be added from a generic tool.
"""

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

try:
    import obd  # python-OBD
except ImportError:
    sys.exit("python-OBD is not installed. Run:  pip install obd")

DEFAULT_PID_FILE = Path(__file__).resolve().parent / "pids_defender.txt"


def load_pids(path):
    pids = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#")[0].strip()
        if line:
            pids.append(line)
    return pids


def cmd_by_name(name):
    try:
        return obd.commands[name]
    except KeyError:
        return None


def connect(port):
    if port:
        print(f"Connecting on {port} ...")
        return obd.OBD(port)
    print("Scanning for adapter ...")
    return obd.OBD()  # auto-scan


def main():
    ap = argparse.ArgumentParser(description="Defender OBD-II capture (python-OBD)")
    ap.add_argument("--port", help="serial port of the adapter (default: auto-scan)")
    ap.add_argument("--pids-file", default=str(DEFAULT_PID_FILE), help="PID names file (python-OBD command names)")
    ap.add_argument("--out", help="output JSONL file for the live capture")
    ap.add_argument("--interval", type=float, default=0.5, help="seconds between full PID sweeps (default 0.5)")
    ap.add_argument("--duration", type=float, help="stop after this many seconds (default: run until Ctrl-C)")
    ap.add_argument("--supported", action="store_true", help="probe supported PIDs and exit")
    ap.add_argument("--dtc", action="store_true", help="read stored (mode 03) and pending (mode 07) DTCs and exit")
    args = ap.parse_args()

    connection = connect(args.port)
    if not connection.is_connected():
        sys.exit("Could not connect to the vehicle. Check: ignition on (position II), adapter seated in the "
                 "OBD socket behind the LH instrument panel, adapter power (fuse F30 10 A), correct --port.")

    print(f"Connected. Protocol: {connection.protocol_name()}")

    if args.dtc:
        result = {"timestamp": datetime.now(timezone.utc).isoformat(), "stored": [], "pending": []}
        r = connection.query(obd.commands.GET_DTC)
        if not r.is_null():
            result["stored"] = [list(c) if isinstance(c, tuple) else c for c in r.value]
        if hasattr(obd.commands, "GET_FREEZE_DTC"):
            r = connection.query(obd.commands.GET_FREEZE_DTC)
            if not r.is_null():
                result["pending"] = [list(c) if isinstance(c, tuple) else c for c in r.value]
        print(json.dumps(result, indent=2))
        out = Path(args.out) if args.out else Path("dtc_read.json")
        out.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"Saved to {out}")
        codes = ["{}{:04X}".format(*c) if isinstance(c, (tuple, list)) else str(c) for c in result["stored"]]
        if result["stored"]:
            print("Next step:  python3 obd_context.py " + " ".join(f"P{c[1:]}" if c and c[0].upper() in "PBUC" else c for c in codes))
        return

    pids = load_pids(args.pids_file)
    commands = []
    for name in pids:
        cmd = cmd_by_name(name)
        if cmd is None:
            print(f"  ! unknown PID name in {args.pids_file}: {name} (skipped)")
            continue
        if connection.supports(cmd):
            commands.append((name, cmd))
        else:
            print(f"  - not supported by this vehicle: {name}")

    print(f"Supported PIDs to capture: {len(commands)}")
    if args.supported:
        for name, _ in commands:
            print(f"  {name}")
        return
    if not commands:
        sys.exit("No supported PIDs — cannot capture.")
    if not args.out:
        sys.exit("Live capture needs --out FILE.jsonl (or use --supported / --dtc).")

    out_path = Path(args.out)
    print(f"Capturing to {out_path} every {args.interval}s — Ctrl-C to stop.")
    started = time.time()
    samples = 0
    try:
        with open(out_path, "a", encoding="utf-8") as fh:
            while True:
                if args.duration and (time.time() - started) >= args.duration:
                    break
                ts = datetime.now(timezone.utc).isoformat()
                for name, cmd in commands:
                    r = connection.query(cmd)
                    if r.is_null():
                        continue
                    v = r.value
                    if hasattr(v, "magnitude"):
                        value, unit = v.magnitude, getattr(v, "units", "")
                        if hasattr(unit, "units"):  # pint Unit -> str
                            unit = str(unit)
                    elif isinstance(v, bool):
                        value, unit = int(v), ""
                    else:
                        value, unit = v, ""
                    rec = {"ts": ts, "pid": name, "value": value, "unit": str(unit)}
                    fh.write(json.dumps(rec) + "\n")
                    samples += 1
                fh.flush()
                time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    mins = (time.time() - started) / 60
    print(f"Captured {samples} samples in {mins:.1f} min -> {out_path}")
    print("Next step:  python3 obd_context.py --log", out_path)


if __name__ == "__main__":
    main()
