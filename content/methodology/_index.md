+++
title = "WELP: Evaluation Methodology"
description = "How WELP evaluates local model deployments: independent test sections, evidence verification, scientific review and limits on interpretation."
template = "methodology.html"

[extra]
back_label = "Back to Home"
back_url = "/"
+++

WELP is WumboLabs' evaluation framework for local language models. It measures what a specific model deployment can do, how it performs on the tested hardware and where the evidence stops. Tests use defined tasks, settings, budgets and scoring rules rather than a universal model ranking.

**Current framework:** [WELP v1.9.2 Stable](https://github.com/WumboLabs/welp/releases/tag/v1.9.2) · [Specification](https://github.com/WumboLabs/welp/blob/v1.9.2/SPEC.md) · [GitHub release history](https://github.com/WumboLabs/welp/releases).

## Eight independent sections

| Section | What it measures |
|---|---|
| Model/Core | Standardized baseline covering reliability, instruction following, assistant quality, practical context, real work and capability probes. |
| Coding | Advanced construction and repair, with independently executed sandbox checks. |
| Reasoning | Multi-constraint reasoning, grounded evidence and revised conditions. |
| Long Context | Retrieval, synthesis, retention and updates at fixed context checkpoints. |
| Tool Use | Tool selection, authorization compliance and recovery using actual tool feedback. |
| Agentic | Independent harness readiness and bounded repository, system and research tasks. |
| HelicopterBench | One-shot HTML5 helicopter-game construction and objective gameplay checks, supplemented by captured gameplay. |
| Runtime Performance | Deployment-attributed latency, throughput and available memory observations under documented conditions. |

Each section answers a different question. Not every model needs to run every section.

## Baseline first; advancement from evidence

Ordinary evaluations start with Model/Core. The current default, `model-baseline/5`, uses a fixed inventory of 59 capability tasks and two separate performance workloads. Capability evidence guides which Advanced sections are eligible; execution still requires appropriate authorization and a qualified deployment. Deferrals, unsupported interfaces and exploratory runs remain visible. Agentic readiness and results are independent of Model findings.

Ordinary Core requires qualified native tool support. The opt-in `model-baseline-text/1` profile evaluates deployments without that interface using 58 capability tasks and two performance workloads. Textual tool proxies do not establish native Tool Use or unlock ordinary Advanced advancement or scored Agentic execution.

{{ welp_workflow() }}

Each run records the deployment configuration and generation budget. Native context checks account for the prepared request and generation reserve; Advanced Tool Use rechecks each exchange with accumulated tool feedback. Context or metering faults are technical dispositions, not model failures.

Capability-selected native token-ID metering (`context-meter-tokens/1`) requires a qualified context margin and exact agreement with generation prompt-token accounting. When the native runtime cannot report an absolute artifact path, a hashed deployment identity binds the served alias to the exact artifact and launch configuration. An alias alone is insufficient; a contradictory absolute path is rejected. These compatibility checks leave methodology, fixtures, scoring and advancement unchanged.

## Original evidence and valid negative results

Tasks, scoring and budgets are fixed before measurement. Original requests, responses, attempt accounting and configuration attribution are retained. Finalized sections carry manifests and support independent offline reconstruction under their recorded methodology and implementation. The [release-validation guide](https://github.com/WumboLabs/welp/blob/v1.9.2/docs/release-validation.md) documents supported replay and verification. Public-safe evidence omits private operational material and reviewer identities, not unfavorable findings.

Objective coding checks execute untrusted submissions in an isolated worker; a separate trusted controller owns tests and verdicts. Where the rubric requires judgment, a qualified human or attributed stateless AI reviewer evaluates blinded evidence against fixed calibration and review rules. Judgments include rationale and evidence quotations. Ambiguous results allow at most one additional independent review; unresolved judgments remain indeterminate. These safeguards do not establish broad reviewer reliability or independent human validation.

- **FAIL:** A genuine task failure or low score is a valid finding.
- **BUDGET_LIMITED:** Exhausting a declared token, turn or time budget is not an invented semantic failure.
- **INVALID:** A technical or evidence-integrity defect prevents the affected measurement from supporting scientific credit.

HelicopterBench v2 reports raw objective points and a normalized score, not a subjective visual score. Gameplay footage supplements the objective evidence. Historical v1 results retain their original scoring and attribution.

## Attribution and comparison limits

A result belongs to the measured model artifact and quantization, reasoning profile, runtime and backend, context, sampler, budgets, GPU and documented host conditions. Different deployment profiles are reported separately. Hardware metadata is not independent machine attestation.

Model capability and serving performance are separate questions. Report latency, throughput and available memory measurements with their conditions. Missing observations remain unknown; start/end memory samples do not establish peak usage. Matched runtime comparisons are distinct from comparisons between broader deployment stacks.

Core is a diagnostic inventory, not a comprehensive measure of model capability. Construct validity, prompt sensitivity, broader reviewer calibration, contamination, behavioral uncertainty and practical predictive validity remain open. Qualification of the evaluation software is not proof of general model capability or compatibility with untested deployments.

There is no universal overall score, combined Model/Agentic verdict or cross-model leaderboard. Scores using different methodology revisions are not directly comparable without accounting for their different contracts.

## Review to publication

Before publication, the evidence must pass verification, the findings must receive scientific acceptance and the record must meet public-safety and provenance requirements. Valid negative and budget-limited findings can be published on the same basis as positive findings. Evidence-integrity failures, unresolved review, unsafe content and technical invalidity compromising required coverage must be corrected before publication.

For an explicitly accepted partial baseline, the structured receipt binds the authentic owner decision and its original source digest to the exact profile and section manifests. Clear natural-language approval is sufficient; ambiguous approval is not. It preserves coverage gaps, reasons for unavailable metrics and supported and unsupported conclusions. Acceptance does not erase missing evidence or waive public-safety checks. See the [scientific acceptance and publication requirements](https://github.com/WumboLabs/welp/blob/v1.9.2/docs/publication.md).

The [public scientific registry](https://github.com/WumboLabs/evaluations) records each event with fixed repository, commit and artifact path citations. [Evaluations](/evaluations/) organizes results by model, while [Research](/records/) archives technical reports.

## Historical boundary

[WELP v1.0.0](https://github.com/WumboLabs/welp/tree/v1.0.0) is the original scientifically accepted release. Earlier Core methodologies (`/2`, `/3`, `/4`), historical Advanced executions and other testing workflows retain their original evidence, scoring rules and implementation pins. A new software release does not rescore, invalidate or imply retesting of those results. Consult each event's methodology snapshot and corresponding release before comparing results.
