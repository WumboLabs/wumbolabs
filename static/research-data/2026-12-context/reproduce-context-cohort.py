"""Reproduce the December practical-context descriptive cohort from a pinned site checkout."""
import collections
import hashlib
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
pin = json.loads((root / "data/evaluations-source.json").read_text())
assert pin["commit"] == "e593dd48de04f7df7e7926c0365e0f6abd2a851a"
assert pin["sha256"] == "f78e5e8d55ed993a711ca3e67bc2c3318112a047d4ca178aa423f0eb0a5e29bb"
registry = json.loads((root / "data/labs-registry.json").read_text())
assert registry["source_pin"]["commit"] == pin["commit"]
models = {m["model_id"]: m for m in registry["models"]}
fixture = "e1cfa829be0c8affbb299b0f19777fa34235a9c8e701d6f9b35475d8890d7c9b"
expected = [
    f"context-family-a-v3-{length}-seed-{seed}"
    for length in (3072, 4096, 8192) for seed in (314159, 42)
] + [f"context-multidocument-v3-{length}-seed-42" for length in (6144, 8192)]
total, by_unit, implementations = collections.Counter(), collections.defaultdict(collections.Counter), collections.Counter()
rows = []

def classify(unit):
    assert unit["attempted"] and unit["execution"] == "VALID" and unit["technical_applicability"] == "APPLICABLE"
    if unit["outcome"] == "PASS":
        assert unit["scoring"] == "SCORED_PASS"
        return "PASS"
    if unit["outcome"] == "FAIL":
        assert unit["scoring"] == "SCORED_FAIL"
        return "FAIL"
    assert unit["reason"] == "BUDGET_LIMITED" and unit["scoring"] == "NOT_SCOREABLE"
    return "BUDGET_LIMITED"

for event in registry["records"]:
    source = event.get("source", {})
    file = (root / source.get("file", "NONE")).resolve()
    if event.get("publication_state") != "published" or source.get("kind") != "repository-cache" or not file.is_file() or file.suffix != ".json":
        continue
    assert file.is_relative_to(root / "data/generated/evaluations-exports")
    raw = file.read_bytes()
    export = json.loads(raw)
    matches = [s for s in export.get("welp_sections", []) if s.get("section") == "baseline"
               and s.get("methodology") == "model-baseline/4" and s.get("evidence_kind") == "REAL_MODEL"
               and s.get("fixture_sha256") == fixture]
    if not matches or export.get("context", {}).get("configured_capacity_tokens") != 16384:
        continue
    assert len(matches) == 1 and hashlib.sha256(raw).hexdigest() == source["sha256"]
    assert export["scientific_acceptance"]["decision"] == "HUMAN_ACCEPTED"
    section = matches[0]
    assert export["scientific_acceptance"]["section_manifests"]["baseline"] == section["manifest_sha256"]
    identity = export["identity"]
    assert event["event_id"] == identity["event_id"]
    units = {u["unit_id"]: u for u in section["units"] if u["unit_id"].startswith("context-")}
    assert set(units) == set(expected)
    results = {name: classify(units[name]) for name in expected}
    counts = collections.Counter(results.values())
    coverage = section["coverage"]["categories"]["context"]
    assert coverage["planned"] == coverage["applicable"] == coverage["measured"] == 8
    assert [counts[k] for k in ("PASS", "FAIL", "BUDGET_LIMITED")] == [coverage[k] for k in ("pass", "fail", "budget_limited")]
    total.update(counts)
    for key, outcome in results.items():
        by_unit[key].update([outcome])
    implementations[section["implementation_sha256"]["source"]] += 1
    rows.append({
        "name": models[identity["model_id"]]["display_name"],
        "model_id": identity["model_id"], "event_id": identity["event_id"], "date": identity["event_date"],
        "profile_id": identity["profile_id"], "hardware": export["hardware"]["gpu"],
        "artifact": export["artifact"], "runtime": export["runtime"],
        "section_manifest_sha256": section["manifest_sha256"], "implementation_sha256": section["implementation_sha256"],
        "context_capacity": export["context"]["configured_capacity_tokens"],
        "profile_conditions": export.get("profile_conditions"),
        "unit_results": results, "counts": {k: counts[k] for k in ("PASS", "FAIL", "BUDGET_LIMITED")},
        "source_commit": source["ref"], "source_path": source["path"], "source_sha256": source["sha256"],
        "source_url": f'https://github.com/{source["repo"]}/blob/{source["ref"]}/{source["path"]}'
    })
rows.sort(key=lambda row: row["name"].casefold())
assert len(rows) == len({row["event_id"] for row in rows}) == len({row["profile_id"] for row in rows}) == 14
assert dict(total) == {"PASS": 90, "FAIL": 19, "BUDGET_LIMITED": 3}
assert len({row["implementation_sha256"]["fixtures"] for row in rows}) == 1
summary = {
    "registry": pin, "methodology": "model-baseline/4", "fixture_sha256": fixture,
    "event_count": len(rows), "total": dict(total),
    "all_eight_pass": sum(row["counts"]["PASS"] == 8 for row in rows),
    "implementation_source_pins": dict(implementations),
    "units": {key: {outcome: by_unit[key][outcome] for outcome in ("PASS", "FAIL", "BUDGET_LIMITED")} for key in expected},
    "rows": rows
}
print(json.dumps(summary, indent=2, ensure_ascii=False))
