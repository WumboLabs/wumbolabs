"""Synthetic presentation regressions; never a public evaluation record."""
from copy import deepcopy
from labs_findings_render import (
    _finding_cards, event_title, event_result_brief, section_lines, section_title,
    scored_coverage, separated_baseline_coverage,
)

ENTRY = {"event_id": "synthetic-methodology", "event_date": "2026-01-01",
         "profile_id": "synthetic", "event_title": "Synthetic fixture"}


def baseline_fixture(methodology):
    text = methodology in {"model-baseline-text/1", "model-baseline-text/2"}
    count = 58 if text else 59
    tool_count = 2 if text else 3
    tool_category = "textual tool proxies" if text else "tool_use"
    units = [
        {"unit_id": f"synthetic-task-{i}", "outcome": "PASS", "scoring": "SCORED_PASS"}
        for i in range(count)
    ]
    units[0].update(outcome="FAIL", scoring="SCORED_FAIL")
    units[1].update(outcome="BUDGET_LIMITED", scoring="NOT_SCOREABLE", reason="BUDGET_LIMITED")
    units.extend({"unit_id": uid, "outcome": "COMPLETE", "scoring": "NOT_SCOREABLE"}
                 for uid in ("perf-short", "perf-substantial"))
    categories = {
        "reliability": {"pass": count-tool_count-2, "fail": 1,
                        "scored": count-tool_count-1, "measured": count-tool_count},
        tool_category: {"pass": tool_count, "fail": 0, "scored": tool_count, "measured": tool_count},
        "performance": {"pass": 0, "fail": 0, "scored": 0, "measured": 2},
    }
    return {"section": "baseline", "methodology": methodology, "units": units,
            "coverage": {"categories": categories},
            "performance_observations": [
                {"unit_id": uid, "timings": {"ttft_seconds": 0.1, "tokens_per_second": {"generation": 10}}}
                for uid in ("perf-short", "perf-substantial")
            ]}


def advanced_fixture(name, method):
    return {"section": name, "methodology": method,
            "units": [{"unit_id": "synthetic-advanced", "outcome": "PASS", "scoring": "SCORED_PASS"}],
            "advancement": {"decision": "ELIGIBLE", "baseline_methodology": "model-baseline-text/2"}}


def cards_fixture(sections):
    return "\n".join(line for _, card in _finding_cards(
        ENTRY, {"welp_sections": sections}, "Synthetic display fixture", {}, only_lane="capability")
                     for line in card)


def check_methodology_rendering():
    failures = []
    def check(condition, message):
        if not condition:
            failures.append("methodology presentation: " + message)
    for method in [f"model-baseline/{i}" for i in range(2, 7)] + [
            "model-baseline-text/1", "model-baseline-text/2", None, "unknown/1"]:
        section = baseline_fixture(method)
        original = deepcopy(section)
        text = method in {"model-baseline-text/1", "model-baseline-text/2"}
        count = 58 if text else 59
        title = "Text Core" if text else "Model/Core"
        card = cards_fixture([section])
        detail = "\n".join(section_lines(section))
        brief = "\n".join(event_result_brief(ENTRY, {"welp_sections": [section]}, ""))
        check(section_title(section, ENTRY) == title, f"{method}: title")
        check(event_title(ENTRY, {"welp_sections": [section]}) == title, f"{method}: event title")
        check(f"### {title}" in card and f"<strong>{title}:</strong>" in brief,
              f"{method}: card and event summary")
        check(scored_coverage(section) == (count-2, 1, count-1, 3), f"{method}: scored coverage")
        split = separated_baseline_coverage(section, section["units"])
        check(split is not None and len(split[0]) == count and split[1:] == (2, 2),
              f"{method}: separated performance inventory")
        for rendered in (card, detail, brief):
            check(f"{count-1} scored" in rendered, f"{method}: actual scored denominator")
            check("Performance: 2 of 2 workloads measured (not scored)." in rendered
                  and "1 budget-limited capability check" in rendered,
                  f"{method}: explicit performance/budget separation")
        check(("native tool execution not measured." in card) == text, f"{method}: scope card")
        check(("native tool execution not measured." in detail) == text, f"{method}: scope detail")
        if text:
            check(f"Text Core /{method[-1]}: textual tool proxies only" in card and
                  "textual tool proxies" in detail and "Tool_use" not in detail,
                  f"{method}: proxy attribution")
            check(f"{{#text-core-{method[-1]}}}" in card, f"{method}: fragment")
        check("2 COMPLETE." in detail and "2 COMPLETE;" not in detail,
              f"{method}: completed performance must not be listed among negative outcomes")
        check(section == original, f"{method}: input evidence mutated")
    for name, method, title in [
        ("coding", "coding-advanced/2", "Advanced Coding"),
        ("advanced-reasoning", "reasoning-advanced/1", "Advanced Reasoning"),
        ("advanced-long-context", "long-context-advanced/1", "Advanced Long Context"),
    ]:
        section = advanced_fixture(name, method)
        check(section_title(section, ENTRY) == title, f"{name}: established Advanced heading")
        for rendered in (cards_fixture([section]), "\n".join(section_lines(section))):
            check("Advanced from Text Core (`model-baseline-text/2`)" in rendered,
                  f"{name}: baseline attribution")
            check("native tool support not established." in rendered, f"{name}: native boundary")
    for strategy, label in [
        ("proactive_discovery", "Proactive discovery (not error-driven recovery)"),
        ("error_driven_recovery", "Error-driven recovery"),
        ("parallel_hedged_discovery", "Parallel hedged discovery (not error-driven recovery)"),
    ]:
        sec = {"section": "advanced-tool-use", "methodology": "tool-use-advanced/2",
               "units": [{"unit_id": "synthetic-recovery", "outcome": "PASS",
                          "scoring": "SCORED_PASS", "strategy": strategy}]}
        details = "\n".join(section_lines(sec))
        check(label in details and "not a separate score" in details, f"{strategy}: exact attribution")
        check(section_title(sec, ENTRY) == "Advanced Tool Use", f"{strategy}: heading unchanged")
    return failures


if __name__ == "__main__":
    errors = check_methodology_rendering()
    print("\n".join(errors) if errors else "PASS: methodology headings, scope, denominators and attribution")
    raise SystemExit(bool(errors))
