#!/usr/bin/env python3
"""
VIN-filtered parts list for the exact car documented in this library:
  Land Rover Defender 110 Station Wagon (5-door), 2010 MY, LHD
  VIN SALLDHMS8AA790935, 2.4L Puma (Duratorq-TDCi), MT82 + LT230

Catalogue VIN codes
-------------------
The JLR Classic Parts harvest (jlr-classic-parts/l316-parts-harvest.json)
states applicability with VIN codes of the form [model-year][plant][serial],
i.e. VIN characters 10..17, e.g. 7A000001 (2007, Solihull, #000001),
CA000001 (2012, ...). For this car (model-year A = 2010, plant A = Solihull,
serial 790935) the code is therefore AA790935 — referred to in the task and
file names by its short form "A790935". Codes sort as plain alphanumeric
strings, so 7A... < 8A... < 9A... < AA... < BA... < CA... (digits sort below
letters). Both forms give identical classifications against every 8-character
code present in the harvest (verified by the script at run time).

Outputs
-------
  scripts/vin_parts_A790935.json  - full classified dataset
  docs/17-vin-filtered-parts.md   - human-readable report

Classification statuses
-----------------------
  APPLIES            VIN markers (own or inherited from the drawing title)
                     are present and satisfied for AA790935
  APPLIES_NO_MARKER  no VIN marker anywhere; generic for the L316 range
  DOES_NOT_APPLY     excluded by VIN range or by title/variant qualifiers
                     (90/130 wheelbase, 2.2L engine, other body style, RHD,
                     special-edition package)
  UNKNOWN            a marker format that cannot be ordered against the
                     catalogue code space (non 8-character codes)
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent          # landymanual/scripts
REPO = BASE.parent                              # landymanual
ROOT = REPO.parent                              # "Landy Manual"
HARVEST = ROOT / "jlr-classic-parts" / "l316-parts-harvest.json"
OUT_JSON = BASE / "vin_parts_A790935.json"
OUT_MD = REPO / "docs" / "17-vin-filtered-parts.md"

VIN = "SALLDHMS8AA790935"
TARGET = VIN[9:17]          # "AA790935": model-year A, plant A, serial 790935
TARGET_SHORT = "A790935"    # short form used in the task/file names

# Model-year characters used by the harvest's VIN codes (Defender L316, 2007-2016)
VALID_YEAR_CHARS = set("789ABCDEFG")
# Manufacturing-plant characters (docs/08 §2: A Solihull, C Zimbabwe, D Thailand,
# F knocked-down kit, J Malaysia, K Kenya, P Pakistan, W Turkey)
VALID_PLANT_CHARS = set("ACDFJKPW")


def odd_code(code):
    """True if an 8-char code's year or plant character is outside the
    documented L316 ranges (flagged for review, but still compared normally)."""
    return code[0] not in VALID_YEAR_CHARS or code[1] not in VALID_PLANT_CHARS

# Named special-edition packages (Special Vehicle Options subcategories).
# These drawings carry no VIN markers; they are catalogued for specific
# limited editions, not for a standard 2010 110 Station Wagon.
EDITION_SUBCATS = {
    "60th Anniversary - Svx",
    "Ab Le",
    "Collectors Edition",
    "Defender Lxv Le",
    "Defender Raw Le",
    "Fire And Ice Le",
}

# --- qualifier vocabulary -------------------------------------------------

WB_TOKENS = ("90 Wheelbase", "110 Wheelbase", "130 Wheelbase")
WB_MATCH = "110 Wheelbase"

BODY_EXCLUDE = (
    "Station Wagon - 3 Door",
    "Station Wagon Utility",
    "Hard Top",
    "Soft Top",
    "Pick Up",
    "Pick-Up",
    "Crew Cab",
    "Chassis Cab",
    "High Capacity Pick Up",
)
BODY_MATCH = "Station Wagon - 5 Door"

ENG_EXCLUDE = "2.2L"
ENG_MATCH = "2.4L"

# Option/equipment distinctions that a VIN filter cannot resolve on its own.
# These do NOT change the classification; they are recorded as review notes.
OPTION_PATTERNS = [
    (r"(?i)4 Wheel Anti-Lock Braking System", "ABS (4-wheel)"),
    (r"(?i)Less Anti-Lock Braking System", "non-ABS"),
    (r"(?i)Air Conditioning", "air conditioning"),
    (r"(?i)Engine Traction Control", "engine traction control"),
    (r"(?i)Anti-Spin", "anti-spin differential"),
    (r"(?i)Axle Code", "axle code"),
    (r"(?i)Taurus Leather|Windsor Leather|Lux Leather|Defender Cloth / Leather|County \(Grey\) Vinyl", "trim level"),
    (r"(?i)Seat Configuration", "seat configuration"),
    (r"(?i)Drivers Seat - Sports", "sports driver seat"),
    (r"(?i)Sunroof", "sunroof"),
    (r"(?i)Headlamp Levelling", "headlamp levelling"),
    (r"(?i)Floor Covering|Rubber Mat|Carpet", "floor covering"),
    (r"(?i)Seat Belt Warning", "seat belt warning"),
    (r"(?i)Bulkhead", "bulkhead"),
    (r"(?i)Requires VIN To Order", "requires VIN to order"),
    (r"(?i)Map Pockets", "map pockets"),
    (r"(?i)With Rear Seats|Less Rear Seats", "rear seats"),
    (r"(?i)High Capacity Tailgate", "tailgate type"),
    (r"(?i)Side Runners", "side runners"),
    (r"(?i)Xenon", "xenon headlamps"),
    (r"(?i)Partition", "partition"),
]

APPLIES = "APPLIES"
APPLIES_NO_MARKER = "APPLIES_NO_MARKER"
DOES_NOT_APPLY = "DOES_NOT_APPLY"
UNKNOWN = "UNKNOWN"

# ---------------------------------------------------------------------------
# text preparation helpers
# ---------------------------------------------------------------------------

def reason_key(reason):
    """Canonical bucket for a DOES_NOT_APPLY reason string."""
    r = reason.strip()
    if r.startswith("wheelbase"):
        return "wheelbase (90/130 only)"
    if r.startswith("body"):
        return "body style"
    if r.startswith("engine"):
        return "engine (2.2L only)"
    if r.startswith("steering"):
        return "steering (RHD)"
    if r.startswith("special-edition"):
        return "special-edition package"
    if r.startswith("VIN range (title markers"):
        return "VIN range (drawing-level marker)"
    if r.startswith("VIN range"):
        return "VIN range (line-level marker)"
    return r


def normalise(text):
    """Normalise wheelbase phrases and strip 'Will Not Fit ...' warnings so
    they cannot be mistaken for body-style qualifiers."""
    t = re.sub(r"(?i)\b(90|110|130) And (90|110|130) Wheelbase",
               r"\1 Wheelbase, \2 Wheelbase", text or "")
    t = re.sub(r"(?i)will not fit[^—,;]*", "", t)
    return t


def title_plain(title):
    """Drawing title without its ((V)...) marker block."""
    return re.sub(r"\(\(V\).*?\)\)?\s*$", "", title or "").strip()


def scan_options(text):
    notes = []
    for pat, label in OPTION_PATTERNS:
        if re.search(pat, text):
            notes.append(label)
    return sorted(set(notes))


def qualifier_exclusions(text):
    """Return exclusion reasons found in a title or variant string for the
    target car (110 wheelbase, 5-door Station Wagon, 2.4L, LHD)."""
    t = normalise(text)
    reasons = []
    wbs = [w for w in WB_TOKENS if w in t]
    if wbs and WB_MATCH not in wbs:
        reasons.append("wheelbase: " + ", ".join(wbs))
    bodies = [b for b in BODY_EXCLUDE if b in t]
    if bodies and BODY_MATCH not in t:
        reasons.append("body: " + ", ".join(sorted(set(bodies))))
    if ENG_EXCLUDE in t and ENG_MATCH not in t:
        reasons.append("engine: 2.2L only")
    if re.search(r"\bRHD\b", t) and not re.search(r"\bLHD\b", t):
        reasons.append("steering: RHD only")
    return reasons


# ---------------------------------------------------------------------------
# VIN marker parsing / evaluation
# ---------------------------------------------------------------------------

TITLE_MARKER_RE = re.compile(r"\(\s*V\s*\)\s*(FROM|TO)\s*([0-9A-Z]+)", re.IGNORECASE)
LINE_MARKER_RE = re.compile(r"\b(FROM|TO)\s+VIN\s*([0-9A-Z]+)", re.IGNORECASE)
CODE_RE = re.compile(r"^[0-9A-Z]{8}$")


def eval_markers(markers, target=TARGET):
    """markers: list of (kind, code). Returns (result, details)

    `target` may be the full 8-char code (AA790935, the catalogue format) or
    the short 7-char form (A790935) — in the latter case 8-char catalogue codes
    are compared with their plant character stripped ([year][serial]), which
    yields identical verdicts because the plant is 'A' throughout this
    harvest."""
    unknown_codes, odd_codes = [], []
    cmp_markers = []
    for kind, code in markers:
        if not CODE_RE.match(code):
            unknown_codes.append(code)
            cmp_markers.append((kind, code))
            continue
        if odd_code(code):
            odd_codes.append(code)
        if len(target) == 7 and len(code) == 8:
            cmp_markers.append((kind, code[0] + code[2:]))  # strip plant char
        else:
            cmp_markers.append((kind, code))
    if unknown_codes:
        return "unknown", {"unknown_codes": unknown_codes, "odd_codes": odd_codes}
    for kind, code in cmp_markers:
        if kind == "FROM" and not (target >= code):
            return "not_satisfied", {"unknown_codes": unknown_codes, "odd_codes": odd_codes}
        if kind == "TO" and not (target <= code):
            return "not_satisfied", {"unknown_codes": unknown_codes, "odd_codes": odd_codes}
    return "satisfied", {"unknown_codes": unknown_codes, "odd_codes": odd_codes}


# ---------------------------------------------------------------------------
# main classification
# ---------------------------------------------------------------------------

def classify_drawing(d):
    title = d.get("title") or ""
    plain = title_plain(title)
    reasons = []

    if (d.get("subcategory") or "") in EDITION_SUBCATS:
        return DOES_NOT_APPLY, ["special-edition package (%s) - catalogued for a "
                                "named limited edition, not a standard 2010 110 SW"
                                % d["subcategory"]], plain

    q_reasons = qualifier_exclusions(plain)
    if q_reasons:
        return DOES_NOT_APPLY, q_reasons, plain

    markers = [(m.group(1).upper(), m.group(2).upper())
               for m in TITLE_MARKER_RE.finditer(title)]
    if markers:
        res, det = eval_markers(markers)
        if res == "unknown":
            return UNKNOWN, ["unclassifiable title marker: %s"
                             % ", ".join(det["unknown_codes"])], plain
        if res == "satisfied":
            return APPLIES, [], plain
        return DOES_NOT_APPLY, ["VIN range (title markers: %s)"
                                % " ".join("%s %s" % m for m in markers)], plain

    return APPLIES_NO_MARKER, [], plain


def classify_line(drawing_status, drawing_markers, variant):
    """Classify one part line. Returns (status, reasons, marker_source, markers)."""
    v = variant or ""
    q_reasons = qualifier_exclusions(v)
    if q_reasons:
        return DOES_NOT_APPLY, q_reasons, "line", []

    markers = [(m.group(1).upper(), m.group(2).upper())
               for m in LINE_MARKER_RE.finditer(v)]
    if markers:
        res, det = eval_markers(markers)
        if res == "unknown":
            return UNKNOWN, ["unclassifiable marker format: %s"
                             % ", ".join(sorted(set(det["unknown_codes"])))], "line", markers
        if res == "satisfied":
            return APPLIES, [], "line", markers
        return DOES_NOT_APPLY, ["VIN range: %s" % " ".join("%s VIN%s" % m for m in markers)], "line", markers

    if drawing_markers:
        # fallback: drawing-title marker governs lines without their own marker
        return APPLIES, [], "drawing", drawing_markers
    return APPLIES_NO_MARKER, [], None, []


def build():
    data = json.loads(HARVEST.read_text(encoding="utf-8"))
    drawings = data["drawings"]

    results = []
    summary_draw = Counter()
    summary_lines = Counter()
    line_reasons = Counter()
    unknown_lines = []      # (drawing, part, marker text) for manual review
    odd_code_hits = set()   # 8-char codes with unusual year/plant characters (filled below)
    marker_diffs = 0       # AA790935 vs A790935 equivalence check

    for d in drawings:
        title = d.get("title") or ""
        d_status, d_reasons, plain = classify_drawing(d)
        d_markers = [(m.group(1).upper(), m.group(2).upper())
                     for m in TITLE_MARKER_RE.finditer(title)]
        d_options = scan_options(plain)

        lines_out = []
        for c in (d["data"].get("callouts") or []):
            for p in (c.get("parts") or []):
                variant = p.get("variant")
                if d_status == DOES_NOT_APPLY:
                    l_status, l_reasons, src = d_status, list(d_reasons), "drawing"
                    l_markers = []
                else:
                    l_status, l_reasons, src, l_markers = classify_line(
                        d_status, d_markers, variant)
                l_options = scan_options(normalise(variant or ""))

                # equivalence check: short marker A790935 must give same verdicts
                if l_markers or d_markers:
                    ms = l_markers if l_markers else d_markers
                    if eval_markers(ms, TARGET)[0] != eval_markers(ms, TARGET_SHORT)[0]:
                        marker_diffs += 1

                for kind, code in l_markers + d_markers:
                    if not CODE_RE.match(code) and l_status == UNKNOWN:
                        unknown_lines.append({
                            "drawing": plain, "code": d.get("code"),
                            "drawing_id": d.get("drawing_id"),
                            "part_no": p.get("part_no"), "part_name": p.get("name"),
                            "callout": c.get("no"), "variant": variant,
                            "markers": ["%s VIN%s" % m for m in l_markers],
                        })

                rec = {
                    "callout": c.get("no"),
                    "callout_name": c.get("name"),
                    "part_no": p.get("part_no"),
                    "part_name": p.get("name"),
                    "variant": variant,
                    "status": l_status,
                    "reasons": l_reasons,
                    "marker_source": src,
                    "markers": ["%s VIN%s" % m for m in l_markers],
                    "option_notes": l_options,
                }
                lines_out.append(rec)
                summary_lines[l_status] += 1
                if l_status == DOES_NOT_APPLY:
                    for r in l_reasons:
                        line_reasons[reason_key(r)] += 1

        summary_draw[d_status] += 1
        results.append({
            "drawing_id": d.get("drawing_id"),
            "code": d.get("code"),
            "category": d.get("category"),
            "subcategory": d.get("subcategory"),
            "title": title,
            "title_plain": plain,
            "url": d.get("url"),
            "status": d_status,
            "reasons": d_reasons,
            "title_markers": ["%s VIN%s" % m for m in d_markers],
            "option_notes": d_options,
            "n_lines": len(lines_out),
            "lines": lines_out,
        })

    # full-harvest scan for unusual year/plant characters, independent of
    # classification (a code on a line inside an excluded drawing is still
    # worth flagging)
    odd_hits = {}

    def note_odd(code, drawing, callout=None, part_no=None, variant=None):
        if CODE_RE.match(code) and odd_code(code):
            odd_hits.setdefault(code, []).append({
                "drawing": title_plain(drawing.get("title") or ""),
                "code": drawing.get("code"),
                "callout": callout, "part_no": part_no,
                "variant": variant,
            })

    for d in drawings:
        for m in TITLE_MARKER_RE.finditer(d.get("title") or ""):
            note_odd(m.group(2).upper(), d, variant="(drawing title marker)")
        for c in (d["data"].get("callouts") or []):
            for p in (c.get("parts") or []):
                for m in LINE_MARKER_RE.finditer(p.get("variant") or ""):
                    note_odd(m.group(2).upper(), d, c.get("no"),
                             p.get("part_no"), p.get("variant"))

    odd_code_hits = set(odd_hits)
    summary = {
        "drawings_total": len(drawings),
        "drawings": dict(summary_draw),
        "lines_total": sum(summary_lines.values()),
        "lines": dict(summary_lines),
        "line_does_not_apply_reasons": dict(line_reasons),
        "marker_equivalence_AA790935_vs_A790935_diffs": marker_diffs,
        "odd_year_codes": sorted(odd_code_hits),
        "odd_code_occurrences": odd_hits,
        "unknown_marker_lines": unknown_lines,
    }
    return results, summary, data


# ---------------------------------------------------------------------------
# JSON output
# ---------------------------------------------------------------------------

def write_json(results, summary, harvest_meta):
    doc = {
        "vehicle": {
            "description": "Land Rover Defender 110 Station Wagon (5-door), 2010 MY, "
                           "LHD, 2.4L Puma (Duratorq-TDCi), MT82 + LT230",
            "vin": VIN,
            "catalogue_vin_code": TARGET,
            "vin_code_short": TARGET_SHORT,
        },
        "source": {
            "file": "jlr-classic-parts/l316-parts-harvest.json",
            "harvested": harvest_meta.get("harvested"),
            "url": harvest_meta.get("source"),
            "model": harvest_meta.get("model"),
        },
        "status_legend": {
            APPLIES: "VIN markers present (own or inherited) and satisfied for %s" % TARGET,
            APPLIES_NO_MARKER: "no VIN marker anywhere; generic for the L316 range",
            DOES_NOT_APPLY: "excluded by VIN range or title/variant qualifiers",
            UNKNOWN: "marker format that cannot be ordered against the catalogue code space",
        },
        "summary": summary,
        "drawings": results,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=1), encoding="utf-8")


# ---------------------------------------------------------------------------
# markdown report
# ---------------------------------------------------------------------------

STATUS_LABEL = {
    APPLIES: "VIN-confirmed",
    APPLIES_NO_MARKER: "generic (no marker)",
    DOES_NOT_APPLY: "does not apply",
    UNKNOWN: "unknown",
}
STATUS_LABEL_LINE = dict(STATUS_LABEL)
STATUS_LABEL_LINE[APPLIES] = "applies"
STATUS_LABEL_LINE[APPLIES_NO_MARKER] = "applies (no marker)"


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def md(results, summary):
    cats = []
    for r in results:
        if r["category"] not in cats:
            cats.append(r["category"])

    out = []
    w = out.append
    w("# 17 — VIN-filtered parts list")
    w("")
    w("Official JLR Classic Parts catalogue drawings filtered to **%s** — " % VIN)
    w("Land Rover Defender 110 Station Wagon (5-door), 2010 MY, LHD, 2.4L Puma, MT82 + LT230.")
    w("")
    w("- Catalogue VIN code for this car: **%s** (model-year `A` = 2010, plant `A` = Solihull, " % TARGET)
    w("  serial `790935`; short form **A790935** as used in the file names). Codes compare as plain")
    w("  alphanumeric strings: `7A000001 < 8A000001 < 9A000001 < AA000001 < AA790935 < BA000001 < CA000001`.")
    w("- Source: `jlr-classic-parts/l316-parts-harvest.json` — 559 exploded drawings harvested %s." % summary.get("_harvested", ""))
    w("  Machine-readable result: `scripts/vin_parts_A790935.json`.")
    w("- VIN decode and change-point background: see `docs/16` (VIN decode) and `docs/08-parts-catalogues.md`")
    w("  (§2 — how Puma part change points work; e.g. 2.4→2.2 change at the BA→CA VIN boundary).")
    w("")
    w("## 1. Summary")
    w("")
    dw = summary["drawings"]
    ln = summary["lines"]
    w("### Drawings (559)")
    w("")
    w("| Classification | Count |")
    w("|---|---:|")
    w("| Applies — VIN-confirmed | %d |" % dw.get(APPLIES, 0))
    w("| Applies — generic, no VIN marker | %d |" % dw.get(APPLIES_NO_MARKER, 0))
    w("| Does not apply | %d |" % dw.get(DOES_NOT_APPLY, 0))
    w("| Unknown / needs review | %d |" % dw.get(UNKNOWN, 0))
    w("")
    w("### Part lines (%d)" % summary["lines_total"])
    w("")
    w("| Classification | Count |")
    w("|---|---:|")
    w("| Applies (own marker) | %d |" % ln.get(APPLIES, 0))
    w("| Applies (no marker, generic) | %d |" % ln.get(APPLIES_NO_MARKER, 0))
    w("| Does not apply | %d |" % ln.get(DOES_NOT_APPLY, 0))
    w("| Unknown / needs review | %d |" % ln.get(UNKNOWN, 0))
    w("")
    w("Line exclusions by reason: " + ", ".join(
        "`%s` × %d" % (k, v) for k, v in sorted(summary["line_does_not_apply_reasons"].items())))
    w("")
    w("## 2. Parsing rules applied")
    w("")
    w("1. **VIN markers** — `FROM VIN<x>` / `TO VIN<x>` on part lines, and `(V)FROM<x>` / `(V)TO<x>`")
    w("   blocks on drawing titles (e.g. `((V)FROM7A000001)`), parsed case-insensitively; combined")
    w("   `TO VIN<x> FROM VIN<y>` is a range. The car's code `%s` must satisfy every marker" % TARGET)
    w("   (`>=` every FROM, `<=` every TO) by plain string comparison.")
    w("2. **Fallback** — a part line with no marker of its own inherits the drawing-title marker.")
    w("3. **Wheelbase** — titles/variants listing `90 Wheelbase` or `130 Wheelbase` without")
    w("   `110 Wheelbase` are classified *does not apply* (90-only / 130-only). `90 And 110 Wheelbase`")
    w("   style phrases count as both. Bare numbers (e.g. bolt `M10 x 110`) are ignored.")
    w("4. **Engine** — `2.2L 16V TC I4 DSL 122PS PUMA` titles/variants (without `2.4L`) are")
    w("   classified *does not apply* (2.2-only); `2.4L Duratorq-TDCi HPCR(140PS)-Puma` matches this car.")
    w("5. **Body style** — variants listing body styles (`Hard Top`, `Soft Top`, `Pick Up`,")
    w("   `Crew Cab`, `Chassis Cab`, `High Capacity Pick Up`, `Station Wagon - 3 Door`,")
    w("   `Station Wagon Utility`) without `Station Wagon - 5 Door` are classified *does not apply*.")
    w("6. **Steering** — `RHD`-only variants are classified *does not apply* (this car is LHD).")
    w("7. **`Will Not Fit …` warnings** in variant strings are stripped before scanning so they are")
    w("   not mistaken for body-style qualifiers.")
    w("8. **Special Vehicle Options** — drawings in named limited-edition subcategories (SVX, AB LE,")
    w("   Collectors Edition, LXV LE, RAW LE, Fire And Ice LE) carry no VIN markers and are classified")
    w("   *does not apply* as edition packages; the generic `Defender Upgrade Kit` subcategory is kept.")
    w("9. **Option-dependent distinctions** (ABS, air conditioning, trim, seat configuration, axle code,")
    w("   sunroof, headlamp levelling, ETC…) cannot be resolved from the harvest alone; they do **not**")
    w("   change the classification but are recorded as `option_notes` and listed in §5.3.")
    w("10. **Marker formats that could not be classified** — codes that are not 8 characters of")
    w("    `[0-9A-Z]` cannot be ordered against the catalogue code space and make the line")
    w("    *unknown* (§5.1). 8-character codes whose model-year character (`7`-`9`, `A`-`G` for")
    w("    2007–2016) or plant character is outside the documented ranges are compared normally")
    w("    but flagged in §5.2.")
    w("")
    w("Equivalence check: evaluating every marker against the short code `%s` instead of `%s` " % (TARGET_SHORT, TARGET))
    w("changes **%d** of %d line/drawing verdicts (the plant character never affects the outcome" % (
        summary["marker_equivalence_AA790935_vs_A790935_diffs"], summary["lines_total"]))
    w("for any code in this harvest).")
    w("")
    w("## 3. Applicable drawings by category")
    w("")
    w("Drawings that apply to %s (VIN-confirmed or generic). Part numbers are the " % TARGET)
    w("applicable lines of each drawing, de-duplicated; lines that do not apply or need review are omitted")
    w("and flagged in *Notes*. Full per-line detail is in `scripts/vin_parts_A790935.json`.")
    w("")
    for cat in cats:
        rs = [r for r in results if r["category"] == cat and r["status"] in (APPLIES, APPLIES_NO_MARKER)]
        all_cat = [r for r in results if r["category"] == cat]
        w("### %s — %d of %d drawings apply" % (cat, len(rs), len(all_cat)))
        w("")
        if not rs:
            w("_No applicable drawings in this category._")
            w("")
            continue
        w("| Drawing | Code | Status | Applicable part numbers | Notes |")
        w("|---|---|---|---|---|")
        for r in rs:
            partnos, seen = [], set()
            notes = []
            for line in r["lines"]:
                if line["status"] in (APPLIES, APPLIES_NO_MARKER) and line["part_no"] not in seen:
                    seen.add(line["part_no"])
                    partnos.append(line["part_no"])
                if line["status"] == UNKNOWN:
                    notes.append("callout %s (%s): marker %s unclassified"
                                 % (line["callout"], line["part_no"], ", ".join(line["markers"])))
                if line["status"] == DOES_NOT_APPLY and line["marker_source"] == "line" and line["reasons"] and line["reasons"][0].startswith("VIN"):
                    notes.append("callout %s (%s): %s" % (line["callout"], line["part_no"], line["reasons"][0]))
            if r["option_notes"]:
                notes.append("options: " + ", ".join(r["option_notes"]))
            title = r["title_plain"] or r["title"]
            st = STATUS_LABEL[r["status"]]
            if r["title_markers"]:
                st += " (%s)" % ", ".join(r["title_markers"])
            w("| %s | %s | %s | %s | %s |" % (
                esc(title), r["code"], esc(st),
                esc(", ".join(partnos)) if partnos else "—",
                esc("; ".join(notes)) if notes else ""))
        w("")
    w("## 4. Drawings that do not apply")
    w("")
    w("| Category | Drawing | Code | Reason |")
    w("|---|---|---|---|")
    for r in results:
        if r["status"] != DOES_NOT_APPLY:
            continue
        w("| %s | %s | %s | %s |" % (
            esc(r["category"]), esc(r["title_plain"] or r["title"]), r["code"],
            esc("; ".join(r["reasons"]))))
    w("")
    w("## 5. Ambiguous — needs manual review")
    w("")
    w("### 5.1 Unclassifiable marker formats")
    w("")
    w("These lines carry VIN markers that are not 8-character catalogue codes, so no ordering")
    w("against `%s` is possible:" % TARGET)
    w("")
    w("| Drawing | Code | Callout | Part | Marker | Variant |")
    w("|---|---|---|---|---|---|")
    for u in summary["unknown_marker_lines"]:
        w("| %s | %s | %s | %s | %s | %s |" % (
            esc(u["drawing"]), u["code"], u["callout"], esc(u["part_no"]),
            esc(", ".join(u["markers"])), esc(u["variant"] or "")))
    w("")
    w("### 5.2 Unusual year/plant characters in otherwise 8-character codes")
    w("")
    w("Codes whose model-year character is outside the L316 range (`7`-`9`, `A`-`G` for 2007–2016)")
    w("or whose plant character is outside the documented plant codes (`A`,`C`,`D`,`F`,`J`,`K`,`P`,`W`")
    w("— see docs/08 §2) are compared by the normal string ordering (FROM/TO bounds outside the car's")
    w("code still order correctly), but the codes themselves are unusual and worth eyeballing:")
    w("")
    w("| Code | Occurrence | Effect for %s |" % TARGET)
    w("|---|---|---|")
    for code in summary["odd_year_codes"]:
        hits = summary.get("odd_code_occurrences", {}).get(code, [])
        occ = []
        verdicts = set()
        for h in hits:
            occ.append("%s — %s (drawing %s%s): %s" % (
                h["drawing"], h["part_no"] or "(title marker)", h["code"],
                ", callout %s" % h["callout"] if h["callout"] else "",
                h["variant"] or ""))
            st = None
            for r in results:
                if r["code"] != h["code"]:
                    continue
                for line in r["lines"]:
                    if line["callout"] == h["callout"] and line["part_no"] == h["part_no"] \
                            and any(m.endswith(code) for m in line["markers"]):
                        st = line["status"]
            verdicts.add(st or "DOES_NOT_APPLY (drawing-level exclusion)")
        w("| `%s` | %s | %s |" % (
            code, esc(" • ".join(occ[:4])),
            esc(", ".join(sorted(verdicts)))))
    w("")
    w("### 5.3 Option-dependent drawings (VIN filter cannot pick the variant)")
    w("")
    w("These drawings apply at VIN level, but the harvest splits them by equipment/option")
    w("(ABS, air conditioning, trim, seats, …) that the VIN alone does not resolve — confirm the")
    w("car's equipment before ordering:")
    w("")
    w("| Category | Drawing | Code | Option distinctions |")
    w("|---|---|---|---|")
    for r in results:
        opts = set(r["option_notes"])
        for line in r["lines"]:
            opts.update(line["option_notes"])
        if r["status"] in (APPLIES, APPLIES_NO_MARKER) and opts:
            w("| %s | %s | %s | %s |" % (
                esc(r["category"]), esc(r["title_plain"] or r["title"]), r["code"],
                esc(", ".join(sorted(opts)))))
    w("")
    w("### 5.4 Special-edition packages")
    w("")
    w("All %d drawings under the named limited-edition subcategories of *Special Vehicle Options*"
        % sum(1 for r in results if any("special-edition package" in x for x in r["reasons"])))
    w("(SVX 60th Anniversary, AB LE, Collectors Edition, LXV LE, RAW LE, Fire And Ice LE) carry no VIN")
    w("markers in the harvest. They are classified *does not apply* on the understanding that this car")
    w("is a standard 2010 110 Station Wagon, not one of those editions. If that is ever in doubt,")
    w("review the category manually.")
    w("")
    w("## 6. Cross-references")
    w("")
    w("- `docs/16` — VIN decode for %s (model-year/plant/serial breakdown)." % VIN)
    w("- `docs/08-parts-catalogues.md` — §2 explains VIN change points (e.g. 2.4→2.2 at `BA999999`/`CA000001`,")
    w("  element→spin-on oil filter at `DA444246`/`DA444247`); those boundaries are exactly what the")
    w("  `FROM`/`TO` markers filtered here encode.")
    w("- `scripts/vin_parts_A790935.json` — the full machine-readable dataset (every drawing and line")
    w("  with its classification, reason and markers).")
    w("")
    return "\n".join(out)


def main():
    if not HARVEST.exists():
        sys.exit("harvest not found: %s" % HARVEST)
    results, summary, data = build()
    summary["_harvested"] = data.get("harvested", "")
    write_json(results, summary, data)
    OUT_MD.write_text(md(results, summary), encoding="utf-8")

    dw, ln = summary["drawings"], summary["lines"]
    print("drawings: applies=%d generic=%d no=%d unknown=%d" % (
        dw.get(APPLIES, 0), dw.get(APPLIES_NO_MARKER, 0),
        dw.get(DOES_NOT_APPLY, 0), dw.get(UNKNOWN, 0)))
    print("lines:    applies=%d generic=%d no=%d unknown=%d" % (
        ln.get(APPLIES, 0), ln.get(APPLIES_NO_MARKER, 0),
        ln.get(DOES_NOT_APPLY, 0), ln.get(UNKNOWN, 0)))
    print("marker equivalence diffs (AA790935 vs A790935): %d" %
          summary["marker_equivalence_AA790935_vs_A790935_diffs"])
    print("wrote %s (%d drawings, %d lines)" % (OUT_JSON, len(results), summary["lines_total"]))
    print("wrote %s" % OUT_MD)


if __name__ == "__main__":
    main()
