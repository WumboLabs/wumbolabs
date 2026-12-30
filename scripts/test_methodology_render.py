"""Synthetic presentation regressions; never a public evaluation record."""
from copy import deepcopy
from sync_labs import catalog_evidence, render_model_page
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


def hosted_fixture():
    """Synthetic subset of export_hosted_public, not a local welp_sections envelope."""
    observations = {
        "byte-task": {"band_label": "32768B", "accepted_request_utf8_bytes": 32768,
                      "provider_reported_input_tokens": 8100, "scientific_retrieval_outcome": "PASS"},
        "token-task": {"band_label": "24576B", "accepted_request_utf8_bytes": 24576,
                       "provider_reported_input_tokens": 8249, "input_integrity_classification": "USAGE_DISCREPANCY",
                       "scientific_retrieval_outcome": "RETRIEVAL_FAILURE"},
    }
    return {
        "schema": "welp.hosted-public-export/1", "evaluation_family": "Hosted API",
        "methodology": "hosted-baseline/1", "synthetic": True,
        "evidence_kind": "SYNTHETIC_HOSTED_TEST", "disposition": "NOT_FOR_PUBLICATION",
        "provider": {"name": "Synthetic provider", "id": "test-provider", "protocol": "openai-chat-completions/1"},
        "model": {"requested_model_id": "fixture-model", "model_key": "fixture", "exposed_revision": "rev-3",
                  "advertised_context_tokens": {"value": 262144, "provenance": "PROVIDER_REPORTED"}},
        "evaluation_window": {"started_utc": "2026-01-01T01:00:00Z", "reported_utc": "2026-01-01T02:00:00Z"},
        "reasoning": {"arm": "ON", "controls": {"reasoning_effort": "medium"}},
        "capability_totals": {"capability_identities": 58, "pass": 52, "fail": 3,
                              "indeterminate": 1, "budget_limited": 2, "invalid": 0},
        "performance_totals": {"workloads": 2, "complete": 1},
        "categories": {"reasoning": {"scored": 5, "pass": 3, "fail": 2, "indeterminate": 1,
                                       "budget_limited": 0, "invalid": 0},
                       "performance": {"pass": 1, "fail": 0, "scored": 0}},
        "api_performance": {
            "perf-short": {"samples": [{"sample": 1, "end_to_end_latency_s": 0.512345,
                                        "time_to_first_reasoning_delta_s": 0.001237,
                                        "time_to_first_visible_content_s": 0.097521,
                                        "effective_completion_tps": 13.662667}]},
            "perf-substantial": {"samples": [{"sample": 1, "time_to_first_reasoning_delta_s": None}]},
        },
        "token_usage": {"metered_exchanges": 64, "prompt_tokens": 187324, "cached_tokens": 480,
                        "completion_tokens": 8294, "reasoning_tokens": 320, "provenance": "PROVIDER_REPORTED"},
        "financial": {"currency": "USD", "pricing_schedule_version": "synthetic-pricing-3",
                      "pricing_effective_date": "2025-12-01", "pricing_provenance": "PROVIDER_REPORTED",
                      "calculated_expenditure_usd": "0.000000000019", "provider_confirmed_usd": "0",
                      "provider_confirmed_billing_available": False, "unresolved_usd": "0"},
        "context_summary": {
            "max_accepted_utf8_input": dict(observations["byte-task"], unit_id="byte-task"),
            "max_provider_reported_input": dict(observations["token-task"], unit_id="token-task"),
            "maxima_originated_from_same_request": False,
        },
        "context_observations": observations,
        "advancement_eligibility": {"decisions": {
            "coding": {"decision": "ADVANCE_ELIGIBLE", "reason": "coding witness satisfied"},
            "tool-use": {"decision": "NOT_APPLICABLE", "reason": "tool_result_association state is UNSUPPORTED"},
            "agentic": {"decision": "DEFERRED", "reason": "outside baseline"},
        }},
    }


def check_hosted(check):
    entry = dict(ENTRY, slug="synthetic", model_id="fixture", authoring="generated",
                 publication_state="evidence-pending-human-gate", event_type="initial-evaluation")
    model = {"model_id": "fixture", "display_name": "Synthetic model"}
    export = hosted_fixture()
    original = deepcopy(export)
    page = render_model_page(model, [entry], {"synthetic": export}, 1)
    check(export == original, "Hosted evidence was mutated")
    for fact in (
        "### Hosted API {#hosted-api-1}", "<strong>Hosted API:</strong>", "Hosted API (hosted-baseline/1)",
        "NOT_FOR_PUBLICATION", "Synthetic provider", "fixture-model", "rev-3", "fingerprint: UNKNOWN",
        "2026-01-01T02:00:00Z", "Reasoning: ON", "reasoning_effort", "medium",
        "55 scored of 58 capability checks: 52 PASS · 3 FAIL", "2 budget-limited", "1 indeterminate",
        "1 of 2 workloads complete (not scored)", 'id="synthetic-methodology-measurements"',
        "Capability category", 'reasoning</th><td>5</td><td>3</td><td>2</td>',
        "Advertised context (tokens): 262144 · provenance PROVIDER_REPORTED",
        "0.512345", "0.001237", "0.097521", "13.662667", "perf-substantial · 1</th><td>UNKNOWN",
        "input 187324 (cached subset 480)", "completion 8294, reasoning 320",
        "synthetic-pricing-3", "2025-12-01", "derived, not billed", "USD 0.000000000019",
        "Provider-confirmed billing: USD UNKNOWN", "Unresolved: USD 0.",
        "Maximum accepted UTF-8 bytes: 32768 · task byte-task · band 32768B",
        "Maximum provider-reported input tokens: 8249 · task token-task · band 24576B",
        "USAGE_DISCREPANCY", "RETRIEVAL_FAILURE", "usable context ceiling: UNKNOWN",
        "coding: ADVANCE_ELIGIBLE", "tool-use: NOT_APPLICABLE", "tool_result_association state is UNSUPPORTED",
        "agentic: DEFERRED", "behavioral only", "not native GPU decode or prefill",
    ):
        check(fact in page, f"Hosted presentation missing {fact!r}")
    check('performance</th><td>' not in page, "Performance accidentally included in capability categories")
    check(not any(s in page for s in ("Model/Core", "Text Core", "Native prefill", "Generation throughput",
                                      "Tested artifact", "GPU not recorded", "Provider-confirmed billing: USD 0")),
          "Hosted overlay inherited a local result or unconfirmed invoice")
    export["token_usage"] = {"prompt_tokens": 22, "completion_tokens": 0}
    export["financial"].update(provider_confirmed_billing_available=True, provider_confirmed_usd="0.000000012345")
    export["context_summary"].pop("max_accepted_utf8_input")
    export["capability_totals"].pop("fail")
    export["model"].pop("exposed_revision")
    export["reasoning"]["controls"] = {"test": "<script>unsafe</script>"}
    partial = render_model_page(model, [entry], {"synthetic": export}, 1)
    for fact in ("UNKNOWN scored", "revision: UNKNOWN", "cached subset UNKNOWN",
                 "completion 0, reasoning UNKNOWN", "Provider-confirmed billing: USD 0.000000012345",
                 "Maximum accepted UTF-8 bytes: UNKNOWN · task UNKNOWN",
                 "8249 · task token-task", "&lt;script&gt;"):
        check(fact in partial, f"Hosted missing data, escaping or precision: {fact!r}")
    check("<script>" not in partial, "Hosted reasoning controls injected active markup")


def check_methodology_rendering():
    failures = []
    def check(condition, message):
        if not condition:
            failures.append("methodology presentation: " + message)
    check_hosted(check)
    for method in [f"model-baseline/{i}" for i in range(2, 7)] + [
            "model-baseline-text/1", "model-baseline-text/2", None, "unknown/1"]:
        section = baseline_fixture(method)
        if method is None:
            section.pop("methodology")
        original = deepcopy(section)
        text = method in {"model-baseline-text/1", "model-baseline-text/2"}
        count = 58 if text else 59
        title = "Text Core" if text else "Model/Core"
        card = cards_fixture([section])
        detail = "\n".join(section_lines(section))
        brief = "\n".join(event_result_brief(ENTRY, {"welp_sections": [section]}, ""))
        check(section_title(section, ENTRY) == title, f"{method}: title")
        _, badges = catalog_evidence(dict(ENTRY, publication_state="published"), {"welp_sections": [section]})
        check(badges == [title], f"{method}: catalog family")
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
