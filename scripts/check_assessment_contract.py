#!/usr/bin/env python3
"""Check Methodology 0.3.3-0.3.10 assessment artifact structural completeness."""
from __future__ import annotations
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

FUNCTIONS = (("s1","S1"),("s2","S2"),("s3","S3"),("s3_star","S3*"),("s4","S4"),("s5","S5"))
COMMON = ("State","Function","Disturbance / variety regulated","Decisive decision or feedback right","Decision owner","Supporting / enforcement mechanisms","Closure path","Why this is / is not agent-owned","Evidence","Basis","Confidence","Caveats")
POSITIVE = {"A","A(P)","C","C(P)","P"}
COMPOSITE = {"A(P)","C(P)"}
SUPPORTED = {"0.3.3", "0.3.4", "0.3.5", "0.3.6", "0.3.7", "0.3.8", "0.3.9", "0.3.10"}
BOUNDARY_035 = ("Credited operating / distribution surfaces", "Adjacent first-party surfaces excluded from ownership")
BOUNDARY_METHODS = {"0.3.5", "0.3.6", "0.3.7", "0.3.8", "0.3.9", "0.3.10"}
EXTRA = {
 "s2": ("Distinct S1 units","Inter-S1 disturbance","Attenuating coordination relation","Feedback into subsequent S1 behaviour","Why this is S2-specific rather than generic communication / routing / sequencing / shared state / delegation"),
 "s3": ("Whole-system current view","Current-control decision scope"),
 "s3_star": ("Claim being audited","Ordinary reporting path","Complementary access path","Independence boundary","Who acts on findings"),
 "s4": ("External distinction","Future / prospective distinction","Adaptation option generated","Path back into current capability / S3"),
 "s5": ("Identity / ultimate-policy issue","Ultimate authority in each claimed mode","Return-to-operation path"),
}
ABSENCE = ("Surfaces inspected","Plausible first-party paths checked","Why no material first-party path remains")
PARENT = COMPOSITE | {"P"}
BODY_HEADINGS = ("Repository architecture", "Operational model", "Recursion",
                 "Variety and escalation", "Evidence gaps")
MATRIX_HEADER = ["Mode", "Decisive owner", "Trigger", "Closure", "Evidence"]
H2 = re.compile(r"^##[ \t]+([^\r\n]+)(.*?)(?=^#{1,2}[ \t]|\Z)", re.M | re.S)
FUNCTION_HEADING = re.compile(r"^(S3\*|S[1-5])(?:[ \t]|$)")
KEYS = {title: key for key, title in FUNCTIONS}
LABELS = (*COMMON, *ABSENCE, *BOUNDARY_035, "Boundary reachability",
          *(label for labels in EXTRA.values() for label in labels))
FIELD_PREFIXES = tuple(f"- {label}:" for label in LABELS)
GITHUB_REF = re.compile(
    r"https?://github\.com/[\w.-]+/[\w.-]+/(?:blob|tree)/([0-9a-f]{40,})"
    r"(?=[/#?\s)\]]|$)[^\s)\]]*",
    re.I,
)
ORIGIN_FIELDS = ("generated_profile_version", "generated_assessment_procedure_version")


def frontmatter(text):
    if not text.startswith("---\n"):
        return {}
    raw, sep, _ = text[4:].partition("\n---\n")
    if not sep:
        return {}
    out = {}
    for line in raw.splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            if key.strip() in out:
                return {}
            out[key.strip()] = val.strip()
    return out


def blocks(text):
    # The next top-level section always ends this one, including after S5.
    return [(m[1].strip(), m[0]) for m in H2.finditer(text)]


def review_boundary(text):
    return next((s for name, s in blocks(text) if name == "Review boundary"), None)


def sections(text):
    return {KEYS[m[1]]: s for name, s in blocks(text)
            if (m := FUNCTION_HEADING.match(name))}


def filled(raw):
    return raw.strip().strip("`").strip() not in {"", "...", "…", "TBD", "TODO"}


def value(section, label):
    # Never consume another field when a label ends in horizontal whitespace.
    m = re.search(rf"^- {re.escape(label)}:[ \t]*([^\r\n]*)", section, re.M)
    if not m:
        return None
    raw = m[1].strip()
    if not raw:
        # Keep indented continuation lines (including lists of source links).
        continuation = re.match(r"\r?\n[ \t]+([^\r\n]+)", section[m.end():])
        if continuation and not continuation[1].lstrip().startswith(FIELD_PREFIXES):
            raw = continuation[1].strip()
    return raw if filled(raw) else None


def cells(line):
    """Split a pipe row, retaining escaped pipes inside a Markdown cell."""
    line = line.strip()
    if not line.startswith("|") or not line.endswith("|"):
        return []
    return [s.strip() for s in re.split(r"(?<!\\)\|", line[1:-1])]


def matrix_errors(section, state):
    lines = section.splitlines()
    headers = [i for i, line in enumerate(lines) if cells(line) == MATRIX_HEADER]
    if len(headers) != 1:
        return ["expected exactly one mode matrix header"]
    i = headers[0] + 1
    divider = cells(lines[i]) if i < len(lines) else []
    if len(divider) != 5 or not all(re.fullmatch(r":?-+:?", s) for s in divider):
        return ["invalid mode matrix separator"]
    errors = []
    for offset, mode in enumerate((f"Base (`{state[0]}`)", "Parent (`P`)"), 1):
        row = cells(lines[i + offset]) if i + offset < len(lines) else []
        if len(row) != 5 or row[0] != mode:
            errors.append(f"expected a five-cell {mode} row")
            continue
        for label, item in zip(MATRIX_HEADER[1:], row[1:]):
            if not filled(item):
                errors.append(f"missing {mode} {label}")
    if i + 3 < len(lines) and cells(lines[i + 3]):
        errors.append("unexpected extra mode matrix row")
    return errors


def visible(text):
    # Do not let commented-out fields or fenced examples satisfy the template.
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S)
    return re.sub(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?(?:^ {0,3}\1[ \t]*$|\Z)",
                  "", text, flags=re.M | re.S)


def validate(path, fm, body, warnings):
    failures = []
    methodology = fm["assessment_procedure_version"]
    status = fm.get("status")
    # Older assessments may have no recorded generation pair. Do not infer it
    # from the current versions, which can legitimately differ after review.
    if any(field in fm for field in ORIGIN_FIELDS) and not all(fm.get(f) for f in ORIGIN_FIELDS):
        failures.append(f"{path}: incomplete generation provenance pair")
    # A long hex ref can also be a branch name. Warn without fetching it or
    # treating historical links to another commit as incorrect.
    for link in GITHUB_REF.finditer(body):
        size = len(link[1])
        if size not in (40, 64):
            warnings.append(f"{path}: check {size}-digit GitHub ref in {link[0]}")
    for key, title in FUNCTIONS:
        state = fm.get(f"autonomy_{key}")
        if state is not None and state not in POSITIVE and state not in {"—", "?"}:
            failures.append(f"{path}: {title} has unsupported state {state!r}")
        if state in PARENT and key not in {"s3", "s4", "s5"}:
            failures.append(f"{path}: {title} cannot publish {state!r}")

    headings = {}
    for name, section in blocks(body):
        match = FUNCTION_HEADING.match(name)
        title = match[1] if match else name
        if match or title == "Review boundary":
            if title in headings:
                failures.append(f"{path}: duplicate ## {title} section")
            fields = Counter(re.findall(r"^- ([^:\r\n]+):", section, re.M))
            for label, count in fields.items():
                if label in LABELS and count > 1:
                    reports = failures if label == "State" else warnings
                    reports.append(f"{path}: {title} repeats '{label}:' {count} times")
            if match:
                state = fm.get(f"autonomy_{KEYS[title]}")
                if state is not None and (status == "included" or fields["State"]):
                    if value(section, "State") != state:
                        failures.append(f"{path}: {title} State differs from frontmatter {state!r}")
        headings[title] = section

    if status == "excluded-no-agentic-vsm":
        # The format permits a short exclusion explanation in free text.
        prose = re.sub(r"^#{1,6}[ \t].*$", "", body, flags=re.M)
        if not filled(prose):
            failures.append(f"{path}: missing exclusion body")
        if any(fm.get(f"autonomy_{k}") in POSITIVE for k, _ in FUNCTIONS):
            warnings.append(f"{path}: positive states on excluded record, review disposition")
        return failures
    if status != "included":
        return failures + [f"{path}: unsupported/missing canonical status"]

    for name in BODY_HEADINGS:
        contents = headings.get(name, "").partition("\n")[2]
        if not filled(contents):
            warnings.append(f"{path}: missing or empty standalone ## {name}")

    def require(section, labels, where):
        for label in labels:
            if value(section, label) is None:
                failures.append(f"{path}: {where} missing/non-substantive '{label}:'")

    if methodology in BOUNDARY_METHODS:
        if "Review boundary" not in headings:
            failures.append(f"{path}: Methodology {methodology} missing ## Review boundary section")
        else:
            require(headings["Review boundary"], BOUNDARY_035, f"Methodology {methodology}")
    for key, title in FUNCTIONS:
        section = headings.get(title)
        if section is None:
            failures.append(f"{path}: missing ## {title} section")
            continue
        state = fm.get(f"autonomy_{key}")
        if state is None:
            failures.append(f"{path}: missing autonomy_{key} frontmatter")
            continue
        require(section, COMMON, title)
        if state == "—":
            scope = re.search(r"^### Absence scope(?:[ \t][^\n]*)?\n(.*?)(?=^### |\Z)",
                              section, re.M | re.S)
            if not scope:
                failures.append(f"{path}: {title}=— missing '### Absence scope'")
            else:
                require(scope[1], ABSENCE, f"{title}=—")
        elif state in POSITIVE:
            require(section, EXTRA.get(key, ()), f"positive {title}")
            if methodology in BOUNDARY_METHODS:
                require(section, ("Boundary reachability",), f"positive {title}")
        if state in COMPOSITE:
            failures.extend(f"{path}: {title}={state} {e}" for e in matrix_errors(section, state))
    return failures


def inspect_file(path, expected=None):
    if not path.is_file():
        return [f"{path}: not a file"], [], None
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if not fm:
        return [f"{path}: missing/malformed frontmatter"], [], None
    method = fm.get("assessment_procedure_version")
    if expected is not None and method != expected:
        return [f"{path}: expected Methodology {expected}, found {method or 'unknown'}"], [], None
    if method not in SUPPORTED:
        return [], [], f"{path}: skipped (unsupported Methodology {method or 'unknown'})"
    warnings = []
    body = visible(text[4:].partition("\n---\n")[2])
    return validate(path, fm, body, warnings), warnings, None


def check(path):
    """Keep the original list-of-failures API for compatible corpus callers."""
    failures, warnings, skipped = inspect_file(path)
    if skipped:
        print(skipped)
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expect-methodology", choices=sorted(SUPPORTED),
                        help="fail on missing or mismatched current Methodology")
    parser.add_argument("paths", type=Path, nargs="+")
    args = parser.parse_args(argv)
    passed = failed = skipped = warned = 0
    for path in args.paths:
        errors, warnings, skip = inspect_file(path, args.expect_methodology)
        if skip:
            skipped += 1
            print(skip)
            continue
        for warning in warnings:
            print(f"warning: {warning}", file=sys.stderr)
        warned += bool(warnings)
        if errors:
            failed += 1
            print("\n".join(errors), file=sys.stderr)
        else:
            passed += 1
    print(f"Structural checks: passed={passed} failed={failed} skipped={skipped} "
          f"files_with_warnings={warned}")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
