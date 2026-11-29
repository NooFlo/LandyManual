#!/usr/bin/env python3
"""OBD context-join tool — Defender 110 2.4 TDI (Puma).

Joins real OBD readings against the LandyManual documentation library:

  * DTC codes  -> description (parsed live from docs/13-obd-port-and-ultragauge.md
                  section 2.3), affected sensor(s), ERL connector IDs and
                  locations (scripts/obd/sensor_map.json), WSM pinpoint-test
                  pointers, and the relevant specifications.
  * capture logs -> out-of-range analysis of live PID readings against
                  WSM/Battery-Care-Manual thresholds.

The documentation library IS the database: nothing in this script duplicates
vehicle facts that already live in the docs; the DTC descriptions are parsed
from doc 13 at run time, so they never drift out of sync.

Usage:
  python3 obd_context.py P0115 P0299          # DTC context report
  python3 obd_context.py --log drive.jsonl     # analyse a capture.py log
  python3 obd_context.py --log forscan.csv     # analyse a FORScan-style CSV export
  python3 obd_context.py P0403 --out report.md # save report to a file

Input notes:
  * Codes may be given in any generic-scan-tool form (P0115, p0115,
    P01152F) — the first 5 characters are used, matching the WSM note
    that generic tools read the first 5 digits of the 7-digit codes
    (WSM-8935, DTC Index preamble, p. 451).
  * JSONL logs come from capture.py in this folder. CSV support is
    best-effort: a header row is required and column names containing
    RPM, ECT/Coolant, IAT/Intake, MAP, MAF, TP/Throttle, VOLT are used.

Vehicle facts are cited from WSM-8935 / ERL 2011 / Battery Care Manual
through the docs in this repository. Standard library only — no
dependencies.
"""

import argparse
import csv
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC13 = REPO_ROOT / "docs" / "13-obd-port-and-ultragauge.md"
SENSOR_MAP = Path(__file__).resolve().parent / "sensor_map.json"

WSM_DTC_POINTERS = {
    "engine": "WSM-8935 303-14 DTC Index (pp. ~601-616) — pinpoint tests; diagnose with docs/04-troubleshooting-guide.md",
    "cooling": "WSM-8935 303-03 DTC Index (p. 451)",
}

STANDING_NOTES = [
    "WSM standing DTC-index advice (p. 451): check and rectify basic faults before pinpoint tests; "
    "inspect connectors for water ingress and pins for damage/corrosion (see docs/12-water-ingress-rectification.md); "
    "if no fault is found after the pinpoint tests, suspect an intermittent concern — check for loose connections "
    "and corroded terminals.",
    "Generic scan tools read the first 5 digits of the WSM's 7-digit codes; the last 2 digits and module-level "
    "diagnostics (ABS via OBD pin 7, alarm ECU via pin 8) need the T4-class approved diagnostic system (docs/13 section 3.6).",
]


def load_sensor_map():
    with open(SENSOR_MAP, encoding="utf-8") as f:
        return json.load(f)


def parse_doc13_dtcs():
    """Parse the DTC cross-reference table out of doc 13 (section 2.3).

    Returns {code: (description, group)} where group is the bold group
    header row (e.g. 'Fuel and injectors') or None.
    """
    if not DOC13.exists():
        sys.exit(f"Could not find {DOC13} — run this from a checkout of the LandyManual repo.")
    table = {}
    group = None
    in_table = False
    for line in DOC13.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("| Code |"):
            in_table = True
            continue
        if not in_table:
            continue
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if len(cells) >= 2 and re.fullmatch(r"[PBU][0-9]{4}", cells[0]):
                table[cells[0]] = (cells[1].rstrip(" ;,|"), group)
            elif len(cells) >= 2 and cells[0].startswith("**") and cells[0].endswith("**"):
                group = cells[0].strip("*")
            elif cells[0].startswith(("P0201/", "P0261/")):
                # combined rows like "P0201/P0202/P0203/P0204 | Injector circuit — cylinders 1–4"
                desc = cells[1].rstrip(" ;,|")
                for code in re.findall(r"[PBU][0-9]{4}", cells[0]):
                    table.setdefault(code, (desc, group))
        else:
            in_table = False
    return table


def normalise_code(raw):
    m = re.search(r"([PBU][0-9]{4})", raw.upper())
    return m.group(1) if m else None


def code_context(code, dtc_table, smap):
    lines = []
    desc, group = dtc_table.get(code, ("not in the extracted WSM DTC index — see the full WSM DTC indices", None))
    lines.append(f"## {code} — {desc}")
    if group:
        lines.append(f"- **Group:** {group} (docs/13 §2.3 DTC cross-reference)")
    sensors = smap["dtc_to_sensors"].get(code, [])
    if sensors:
        lines.append("- **Affected sensor(s)/component(s):**")
        for key in sensors:
            s = smap["sensors"][key]
            lines.append(f"  - {s['name']}")
            for c in s.get("connectors", []):
                lines.append(f"    - Connector **{c['id']}** — {c['desc']} · Location: {c['loc']} (ERL 2011; docs/07b)")
            if s.get("wsm"):
                lines.append(f"    - WSM: {s['wsm']}")
    pointer = WSM_DTC_POINTERS["cooling"] if code == "P0480" or code.startswith(("P01", "P00")) and "cooling" in desc.lower() else WSM_DTC_POINTERS["engine"]
    lines.append(f"- **Pinpoint tests:** {pointer}")
    return lines


def pct_stats(values):
    return min(values), max(values), sum(values) / len(values)


def parse_ts(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def analyse_log(path, smap):
    """Analyse a capture.py JSONL log (or best-effort CSV) against thresholds."""
    thresholds = smap["thresholds"]
    lines = [f"## Log analysis — {Path(path).name}", ""]
    rows = []
    suffix = Path(path).suffix.lower()
    if suffix in (".csv", ".txt"):
        with open(path, newline="", encoding="utf-8", errors="replace") as f:
            reader = csv.reader(f)
            header = next(reader, None)
            if not header:
                return ["(CSV log has no header row — cannot analyse)"]
            col_map = {}
            for i, h in enumerate(header):
                hl = h.lower()
                if "rpm" in hl: col_map[i] = "RPM"
                elif "coolant" in hl or "ect" in hl or "engine coolant" in hl: col_map[i] = "COOLANT_TEMP"
                elif "intake air" in hl or hl.strip() == "iat": col_map[i] = "INTAKE_TEMP"
                elif "manifold" in hl or hl.strip() == "map": col_map[i] = "INTAKE_PRESSURE"
                elif hl.strip() == "maf": col_map[i] = "MAF"
                elif "throttle" in hl: col_map[i] = "THROTTLE_POS"
                elif "volt" in hl or hl.strip() == "v": col_map[i] = "CONTROL_MODULE_VOLTAGE"
            for r in reader:
                for i, pid in col_map.items():
                    if i < len(r):
                        try:
                            rows.append({"pid": pid, "value": float(r[i]), "ts": None, "unit": ""})
                        except ValueError:
                            pass
    else:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if rec.get("unit") == "Celsius": rec["unit"] = "degC"
                rows.append(rec)

    by_pid = {}
    for r in rows:
        by_pid.setdefault(r["pid"], []).append(r)

    if not by_pid:
        return ["(no readable records in the log — expected capture.py JSONL or a headed CSV)"]

    warnings = []
    lines.append("| PID | Samples | Min | Mean | Max | Unit |")
    lines.append("|---|---|---|---|---|---|")
    for pid in sorted(by_pid):
        vals = [r["value"] for r in by_pid[pid] if isinstance(r.get("value"), (int, float))]
        if not vals:
            continue
        lo, hi, mean = pct_stats(vals)
        unit = by_pid[pid][0].get("unit") or ""
        lines.append(f"| {pid} | {len(vals)} | {lo:.1f} | {mean:.1f} | {hi:.1f} | {unit} |")
        t = thresholds.get(pid)
        if t and "warn_c" in t and max(vals) >= t["warn_c"]:
            warnings.append(f"**{pid} reached {max(vals):.0f} °C** — above the {t['warn_c']} °C early-warning level. "
                            f"Basis: {t['basis']}.")
        if pid == "RPM":
            rt = thresholds["RPM_IDLE_EXPECTED"]
            idle = [v for v in vals if rt["value"] - 400 <= v <= rt["value"] + 400]
            if idle:
                lo2, hi2, mean2 = pct_stats(idle)
                if abs(mean2 - rt["value"]) > rt["tolerance"]:
                    warnings.append(f"**Mean idle RPM {mean2:.0f}** deviates from the specified {rt['value']} rpm "
                                    f"by more than ±{rt['tolerance']} — basis: {rt['basis']}.")
        if pid == "CONTROL_MODULE_VOLTAGE":
            vt = thresholds
            # classify voltage samples as engine-running vs off using the RPM sample nearest in time
            rpm_samples = [(parse_ts(r.get("ts")), r["value"]) for r in by_pid.get("RPM", [])
                           if isinstance(r.get("value"), (int, float))]
            rpm_samples = [(t, v) for t, v in rpm_samples if t is not None]
            running_vals, off_vals = [], []
            for r in by_pid[pid]:
                if not isinstance(r.get("value"), (int, float)):
                    continue
                ts = parse_ts(r.get("ts"))
                if rpm_samples and ts is not None:
                    nearest = min(rpm_samples, key=lambda s: abs((s[0] - ts).total_seconds()))
                    (running_vals if nearest[1] > 800 else off_vals).append(r["value"])
                elif rpm_samples:
                    running_vals.append(r["value"])  # no timestamp pairing available — assume running
                else:
                    running_vals.append(r["value"])
            if running_vals and max(running_vals) < vt["CONTROL_MODULE_VOLTAGE_RUNNING_MIN"]["value"]:
                warnings.append(f"**System voltage never exceeded {max(running_vals):.1f} V while running** — below "
                                f"{vt['CONTROL_MODULE_VOLTAGE_RUNNING_MIN']['value']} V. Basis: {vt['CONTROL_MODULE_VOLTAGE_RUNNING_MIN']['basis']}.")
            if off_vals and min(off_vals) < vt["CONTROL_MODULE_VOLTAGE_OFF_MIN"]["value"]:
                warnings.append(f"**System voltage {min(off_vals):.1f} V with the engine off** — below the "
                                f"{vt['CONTROL_MODULE_VOLTAGE_OFF_MIN']['value']} V OCV level. Basis: {vt['CONTROL_MODULE_VOLTAGE_OFF_MIN']['basis']}.")
    if warnings:
        lines += ["", "### Out-of-spec findings"]
        lines += [f"- {w}" for w in warnings]
    else:
        lines += ["", "No readings outside the documented thresholds."]
    return lines


def main():
    ap = argparse.ArgumentParser(description="Defender OBD context-join tool (LandyManual)")
    ap.add_argument("codes", nargs="*", help="DTC code(s), any generic-scan-tool form (e.g. P0115)")
    ap.add_argument("--log", help="capture.py JSONL log or headed CSV to analyse")
    ap.add_argument("--out", help="write the report to this file instead of stdout")
    args = ap.parse_args()

    smap = load_sensor_map()
    report = [f"# OBD context report — {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}", ""]

    if args.codes:
        dtc_table = parse_doc13_dtcs()
        if not dtc_table:
            sys.exit("Could not parse the DTC table from docs/13 — the doc format may have changed.")
        for raw in args.codes:
            code = normalise_code(raw)
            if not code:
                report += [f"## {raw}", "- not a recognised DTC code format", ""]
                continue
            report += code_context(code, dtc_table, smap) + [""]

    if args.log:
        report += analyse_log(args.log, smap) + [""]

    if not args.codes and not args.log:
        ap.print_help()
        return

    report += ["## Standing advice"] + [f"- {n}" for n in STANDING_NOTES]
    report += ["", "---",
               "Sources: docs/13-obd-port-and-ultragauge.md (DTC cross-reference, parsed live), "
               "scripts/obd/sensor_map.json (ERL 2011 connector data per docs/07b, WSM-8935 and Battery Care Manual specs)."]

    text = "\n".join(report) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Report written to {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
