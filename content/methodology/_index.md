+++
title = "WELP: Evaluation Methodology"
description = "How WELP v1.12.0 tests local deployments (Model/Core and Text Core) and Hosted API endpoints, separates capability from performance and verifies evidence."
template = "methodology.html"

[extra]
back_label = "Back to Home"
back_url = "/"
+++

WELP tests a specific local deployment or a provider's API as observed during an evaluation. It asks which tasks succeeded, how long the responses took and what the evidence cannot establish. The three baseline families have separate denominators. WELP never switches families automatically or combines them into a ranking.

**Current framework:** [WELP v1.12.0 Stable](https://github.com/WumboLabs/welp/releases/tag/v1.12.0) · [README](https://github.com/WumboLabs/welp/blob/v1.12.0/README.md) · [Specification](https://github.com/WumboLabs/welp/blob/v1.12.0/SPEC.md) · [Release history](https://github.com/WumboLabs/welp/blob/v1.12.0/docs/release-history.md) · [GitHub releases](https://github.com/WumboLabs/welp/releases).

## Eight independent sections

| Section | What it measures |
|---|---|
| Model/Core, Text Core or Hosted API | Reliability, instruction following, assistant quality, practical context, real work and capability probes under the selected baseline contract. |
| Coding | Advanced construction and repair, with independently executed sandbox checks. |
| Reasoning | Multi-constraint reasoning, grounded evidence and revised conditions. |
| Long Context | Retrieval, synthesis, retention and updates at fixed context checkpoints. |
| Tool Use | Tool selection, authorization compliance and recovery using actual tool feedback. |
| Agentic | Independent harness readiness and bounded repository, system and research tasks. |
| HelicopterBench | One-shot HTML5 helicopter-game construction and objective gameplay checks, supplemented by captured gameplay. |
| Runtime Performance | Deployment-attributed latency, throughput and available memory observations under documented conditions. |

Each section answers a different question. Not every model needs to run every section.

## Baseline first; advancement from evidence

**Model/Core** (`model-baseline/6`, default) has 61 identities: 59 capability checks and two separate local performance workloads. It requires a qualified native deployment, prompt metering and verification that tool results are associated with the right calls in the rendered input. A dependent action must use information available from an earlier assistant turn. A recovery attempt must follow observation of the failure.

**Text Core** (`model-baseline-text/2`) has 60 identities: 58 capability checks and two separate local performance workloads. It requires qualified native text generation and metering, but not native tool execution. Textual tool-selection and permission proxies earn no native tool credit. The native recovery check is absent.

**Hosted API** (`hosted-baseline/1`) has 60 identities: 58 capability checks and two separate API performance workloads. The subject is the provider endpoint, requested model and reasoning configuration during the recorded window, not a verified local artifact. Completion allowances are 4,096 tokens for standard and reasoning tasks and 12,288 for coding.

These counts describe the inventory, not the number scored. Only scored passes and failures enter the capability denominator. Performance workloads are never capability points.

Capability evidence guides eligible Advanced sections, with separate authorization and deployment qualification. Text Core /2 can earn advancement to Advanced Coding, Advanced Reasoning and Advanced Long Context, but not native Advanced Tool Use or Agentic progression. Historical Text Core /1 remains baseline-only. Deferrals, unsupported interfaces and exploratory runs remain visible; Agentic readiness and results are independent of Model findings.

The default Advanced Tool Use methodology, `tool-use-advanced/2`, permits legitimate parallel calls while rejecting dependent actions that speculate on results not yet observed. Prohibited requests are accounted for even if unexecuted. It distinguishes proactive discovery, error-driven recovery and parallel hedged discovery; the first and last are not evidence of recovery from an observed error.

{{ welp_workflow() }}

## Local deployment checks

Each local run records the deployment configuration and generation budget. Native context checks account for the prepared request and generation reserve; Advanced Tool Use rechecks each exchange with accumulated tool feedback. Context or metering faults are technical dispositions, not model failures.

Capability-selected native token-ID metering (`context-meter-tokens/1`) requires a qualified context margin and exact agreement with generation prompt-token accounting. When the native runtime cannot report an absolute artifact path, a hashed deployment identity binds the served alias to the exact artifact and launch configuration. An alias alone is insufficient; a contradictory absolute path is rejected. These compatibility checks leave methodology, fixtures, scoring and advancement unchanged.

## What Hosted API observations mean

The [Hosted API contract](https://github.com/WumboLabs/welp/blob/v1.12.0/docs/hosted-api.md) separates what the client measures from what the provider reports and what WELP calculates.

- **Measured:** End-to-end latency, time to first reasoning output and time to first visible content are client observations. Effective completion throughput uses the whole request duration. It is not GPU decode or prefill speed.
- **Provider-reported:** Input, cached input, completion and reasoning tokens come from usage reports. Cached input is part of input. Missing counts are unknown, not zero. A revision or fingerprint, when exposed, does not verify the weights.
- **Derived:** WELP calculates expenditure from usage and the dated pricing schedule. This is not an invoice. Runs require explicit financial authorization. Before dispatch, strict credit-only runs must reserve against contractual bounds for the request and campaign and preserve protected credit. A byte estimate or prepaid balance alone cannot enforce those limits.
- **Unknown:** The endpoint alone does not establish backend hardware, weights, parameter count, quantization, inference engine or exact tokenizer.

Practical context uses frozen UTF-8 byte bands (`hosted-practical-context/1`, 12,288–32,768 bytes). Request acceptance, input integrity and successful retrieval are different observations. The largest accepted byte count and highest provider-reported input token count each belong to their own source task, which may differ. Neither establishes a usable context ceiling.

Hosted tool qualification (`hosted-tool-correlation/1`) tests behavior, including whether the endpoint associates reordered results with the right call IDs. It cannot verify native rendering. Textual proxies alone do not qualify tool use. WELP v1.12.0 supports independently qualified Hosted Advanced Coding, Reasoning and Long Context. Hosted Advanced Tool Use and Hosted Agentic are not implemented; the separate tool-result association qualification can establish only the tested behavioral contract. Eligibility is not execution. Each continuation has its own evaluation window, methodology, frozen fixture, authorization, acceptance and result.

| Hosted section | Independent scope |
|---|---|
| `hosted-baseline/1` | 58 capability identities and 2 API performance workloads. |
| `hosted-coding-advanced/1` | 3 construction/repair tasks; independent isolated coding oracle. |
| `hosted-reasoning-advanced/1` | 3 scored tasks across 4 nominal dispatches; deterministic visible-answer and revision checks. |
| `hosted-long-context-advanced/1` | 4 tasks in 48 / 48 / 72 / 128 KiB target bands; independent corpus reconstruction and scoring. |

The results are not pooled. Demonstrably infeasible long-context bands remain unrun; an operational byte estimate of inadequate headroom does not establish provider incapability. Separate evaluation windows and observed interface continuity do not prove unchanged opaque backend weights. Original execution and verification implementations remain independently attributed.

## Original evidence and valid negative results

Tasks, scoring and budgets are fixed before measurement. Original requests, responses, attempt accounting and configuration attribution are retained. Finalized sections carry manifests and support independent offline replay under their recorded methodology and implementation. Hosted replay checks recorded exchanges, scores, blinded review bindings and expenditure arithmetic. It cannot reproduce the provider's backend. See the [release-validation guide](https://github.com/WumboLabs/welp/blob/v1.12.0/docs/release-validation.md). Public-safe evidence omits private operational material and reviewer identities, not unfavorable findings.

Objective coding checks execute untrusted submissions in an isolated worker; a separate trusted controller owns tests and verdicts. Where the rubric requires judgment, a qualified human or attributed stateless AI reviewer evaluates blinded evidence against fixed calibration and review rules. New qualitative reviews use a 15-case calibration corpus, including evidence grounding, temporal attribution and factual consistency; applicable task-review definitions are bound to reviewer submissions. Historical reviews retain their original contracts. Judgments include rationale and evidence quotations. Ambiguous results allow at most one additional independent review; unresolved judgments remain indeterminate. These safeguards do not establish broad reviewer reliability or independent human validation.

- **FAIL:** A genuine task failure or low score is a valid finding.
- **BUDGET_LIMITED:** Exhausting a declared token, turn or time budget is not an invented semantic failure.
- **INVALID:** A technical or evidence-integrity defect prevents the affected measurement from supporting scientific credit.
- **INDETERMINATE:** The evidence cannot support a resolved verdict.
- **NOT_RUN:** The task was not executed; the recorded reason distinguishes a technical constraint from an estimate or other deferral.

HelicopterBench v2 reports raw objective points and a normalized score, not a subjective visual score. Gameplay footage supplements the objective evidence. Historical v1 results retain their original scoring and attribution.

## Attribution and comparison limits

A local result belongs to the measured model artifact and quantization, reasoning profile, runtime and backend, context, sampler, budgets, GPU and documented host conditions. Different deployment profiles are reported separately. Hardware metadata is not independent machine attestation.

Model capability and serving performance are separate questions. Report latency, throughput and available memory measurements with their conditions. Missing observations remain unknown; start/end memory samples do not establish peak usage. Matched runtime comparisons are distinct from comparisons between broader deployment stacks.

Core is a diagnostic inventory, not a comprehensive measure of model capability. Construct validity, prompt sensitivity, broader reviewer calibration, contamination, behavioral uncertainty and practical predictive validity remain open. Qualification of the evaluation software is not proof of general model capability or compatibility with untested deployments.

There is no universal overall score, combined Model/Agentic verdict or cross-model leaderboard. Results from different methodology revisions or evaluation scopes require interpretation under their recorded contracts. Do not combine incompatible denominators or treat Text Core as ordinary native-tool coverage.

## Review to publication

Before publication, the evidence must pass verification, the findings must receive scientific acceptance and the record must meet public-safety and provenance requirements. Valid negative and budget-limited findings can be published on the same basis as positive findings. Evidence-integrity failures, unresolved review, unsafe content and technical invalidity compromising required coverage must be corrected before publication.

For an explicitly accepted partial ordinary baseline, the structured receipt binds the authentic owner decision and its original source digest to the exact profile and section manifests. Clear natural-language approval is sufficient; ambiguous approval is not. It preserves coverage gaps, reasons for unavailable metrics and supported and unsupported conclusions. Acceptance does not erase missing evidence or waive public-safety checks. Text Core requires its complete mandatory inventory and both performance measurements; the partial-performance exception does not apply.

A public-safe Hosted API export is not publication approval. Hosted findings require separate scientific acceptance (`welp-hosted-scientific-acceptance/1`) and disclosure authorization (`welp-hosted-disclosure-authorization/1`). Multi-section publication requires distinct combined authorization binding the exact sections and derivative content. Only a verified `PUBLICATION_READY` derivative (`welp.hosted-public-export/2`) can enter the public registry. Synthetic runs are never publishable. Private source evidence remains outside the website. See the [scientific acceptance and publication requirements](https://github.com/WumboLabs/welp/blob/v1.12.0/docs/publication.md).

The [public scientific registry](https://github.com/WumboLabs/evaluations) records each event with fixed repository, commit and artifact path citations. [Evaluations](/evaluations/) organizes results by model, while [Research](/records/) archives technical reports.

## Historical boundary

[WELP v1.0.0](https://github.com/WumboLabs/welp/tree/v1.0.0) is the original scientifically accepted release. Earlier Core methodologies (`/2` through `/5`), historical Text Core /1 and Advanced executions and other testing workflows retain their original evidence, scoring rules and implementation pins. A new software release does not rescore, invalidate or imply retesting of those results. Consult each event's methodology snapshot and corresponding release before comparing results.
