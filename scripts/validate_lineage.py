"""Checks data/lineage.json for broken references and ordering mistakes.

Usage: python3 scripts/validate_lineage.py [path/to/lineage.json]
Exits non-zero and lists every problem it finds.
"""
import json
import sys
from datetime import date


def validate(data):
    problems = []
    families = {f["id"] for f in data["families"]}
    roles = {r["id"] for r in data["roles"]}
    lines = {l["id"]: l for l in data["lines"]}
    releases = {}

    for line in data["lines"]:
        if line["family"] not in families:
            problems.append(f"line {line['id']}: unknown family {line['family']}")
        if line["role"] not in roles:
            problems.append(f"line {line['id']}: unknown role {line['role']}")

    for r in data["releases"]:
        if r["id"] in releases:
            problems.append(f"release {r['id']}: duplicate id")
        releases[r["id"]] = r
        if r["line"] not in lines:
            problems.append(f"release {r['id']}: unknown line {r['line']}")
        if r["confidence"] not in data["confidence_levels"]:
            problems.append(f"release {r['id']}: unknown confidence {r['confidence']}")
        if r["confidence"] == "sourced" and not r.get("source"):
            problems.append(f"release {r['id']}: marked sourced but has no source")
        try:
            date.fromisoformat(r["date"])
        except ValueError:
            problems.append(f"release {r['id']}: bad date {r['date']}")

    for r in data["releases"]:
        pred = r.get("predecessor")
        if pred is None:
            continue
        if pred not in releases:
            problems.append(f"release {r['id']}: unknown predecessor {pred}")
            continue
        if releases[pred]["date"] > r["date"]:
            problems.append(f"release {r['id']}: predecessor {pred} is dated later")
        pred_family = lines[releases[pred]["line"]]["family"]
        if pred_family != lines[r["line"]]["family"]:
            problems.append(f"release {r['id']}: predecessor {pred} is in another family")

    return problems


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/lineage.json"
    with open(path) as f:
        data = json.load(f)
    problems = validate(data)
    for p in problems:
        print(p)
    print(f"{len(data['releases'])} releases, {len(data['lines'])} lines, {len(problems)} problems")
    sys.exit(1 if problems else 0)
