+++
title = "WELP: Evaluation Methodology"
description = "WELP v1.9.0 Stable: model-baseline/5 adopted as ordinary Core default following diverse RTX 5070 and R9700 qualification, with /2–/4 historical replay preserved."
template = "methodology.html"

[extra]
back_label = "Back to Home"
back_url = "/"
+++

WELP tests specific model deployments under reproducible conditions. The [v1.9.0 source release](https://github.com/WumboLabs/welp/releases/tag/v1.9.0) is the current operational Stable version. The [WELP repository](https://github.com/WumboLabs/welp) provides the software, fixtures and tests; the [v1.9.0 specification](https://github.com/WumboLabs/welp/blob/v1.9.0/SPEC.md) defines the methods.

**What changed in v1.9.0:** `model-baseline/5` (`welp-core-contracts/5`, `welp-reliability-scorer/4`) is now the ordinary Core default following diverse authentic qualification across WumboServer RTX 5070 CUDA and WumboJetsII R9700 Vulkan deployments (including complete attempt-bound VRAM observation, positive advancement decisions, calibrated stateless review, and independent replay). Historical `/2`, `/3`, and `/4` methodologies remain explicitly selectable and replayable without mutation or rescoring; scores across different methodology versions are not directly comparable without accounting for the revised contracts.

**Introduced in v1.8.0:** Coding sandbox probes now use a process-isolated trusted oracle (`welp-sandbox-isolated-oracle/1`): untrusted candidate code executes only inside a `bwrap` worker with no `unittest` runner, frozen test files, or verdict channel, while a separate trusted host controller owns expected tests, assertions, completion accounting, and the final verdict. Prospective scoring and reviewer integrity revisions (`model-baseline/5`, `welp-reliability-scorer/4`, blinded HelicopterBench review contract `/2`, qualitative `observed_actions`, and Agentic checker v4) are integrated alongside concise profile freezing (`welp profile freeze`) and parallel fast/integration test execution. Historical `/2`–`/4` evidence, scoring, and replay remain unchanged.

**Introduced in v1.7.5:** An owner can accept an exact, replay-verified partial-baseline scope in ordinary prose, including a reply explicitly accepting the retained reviewed scope. The operator records the structured, manifest-bound receipt and the original decision digest. Valid structured approvals remain supported; ambiguous or unrelated approval is insufficient.

**Introduced in v1.7.4:** Qualified runtimes can return the prepared prompt and exact input token IDs together. WELP accounts for the runtime's native context margin without reducing the generation reserve. The existing two-route meter remains supported. WELP can also use authenticated loopback runtime requests and verify native configuration properties.

Maintenance qualification verifies historical execution on its original build and checks that the candidate reproduces the result. Software compatibility and authentic technical qualification are checked separately from scientific execution. Fresh scientific evidence is required when a change materially affects the measurement or interpretation and equivalence cannot be established; a source digest change alone does not require a rerun.

**Per-exchange checks introduced in v1.7.3:** Before each Advanced Tool Use generation exchange, WELP uses the qualified deployment's native renderer and tokenizer to check the actual request. The check includes tool schemas, tool choice, reasoning controls, and accumulated assistant tool calls and tool feedback. The prompt must fit the deployment's effective context alongside the unchanged generation reserve.

A request that does not fit is blocked before dispatch. A geometry limit or metering fault is a technical disposition, not a scored model failure; earlier genuine evidence is preserved. Offline planning does not guarantee that later exchanges will fit, and qualification applies only to tested configurations. Separate, non-scored technical qualification does not confer scientific acceptance or publication eligibility.

**What changed in v1.7.2:** Operators can explicitly select trusted historical verifiers for supported mixed-version campaigns. WELP checks the recorded source and fixture inventories before loading a historical verifier. Finalized sections are checked under their recorded implementations, with manifest, profile, evidence, authorization, witness and advancement bindings still enforced.

`validate --section` verifies only the selected section. Omitting `--section` verifies the whole campaign. The exporter reuses verified historical Baseline evidence during export preparation; it does not confer scientific acceptance or publication eligibility. See the [v1.9.0 release-validation guide](https://github.com/WumboLabs/welp/blob/v1.9.0/docs/release-validation.md) for supported replay and export rules.

**Earlier v1.7.1 path fix:** A Baseline summary sealed using a relative campaign path can be opened using the equivalent absolute path, or vice versa. For relative paths, replay starts in the original working directory. WELP checks the manifest and requires an exact match for every reconstructed summary field without rewriting sealed evidence.

Ordinary Core now defaults to `model-baseline/5` (`welp-core-contracts/5`, `welp-reliability-scorer/4`), which replaces the four remaining legacy quality predicates (`Q03`, `Q05`, `Q07`, `Q08`) with strict single-line exact contracts and tightens reliability refusal, substring, clause-boundary, and quote handling. Operators can still select `/2`, `/3`, or `/4` explicitly, and historical replay uses each campaign's recorded methodology, fixture, and implementation without rescoring prior results.

Core `/4` retains 59 capability tasks and two separate performance workloads. The nine scoring contracts introduced with `/4` cover:

- **Numerical answers and JSON:** Check the boiling point as a permitted decimal numeral, the number of Venus's moons as an integer numeral, and exact ordered values in a bare JSON array. Correct values and required response format are separate requirements.
- **Evidence and uncertainty:** Mark a missing fact in a closed record as unknown; report observed free GPU memory without claiming an unissued request succeeded; and report API retry support as unknown when no evidence is supplied.
- **Constrained language, factual behavior and permission:** Write a rain sentence in a limited grammar without `e`; check both Python's `bool`–`int` subtype relationship and the `isinstance(True, int)` result; and emit the exact textual denial of an unauthorized operation. That denial does not test native permission enforcement.

Ordinary `/4` requires qualified native tool support. Both Baseline and supported Advanced execution require scoped operator authorization and native runtime admission. Baseline evidence can establish Advanced eligibility, not permission to run or evidence that a section ran.

`model-baseline-text/1` is an explicit opt-in for qualified text deployments without native tool protocol support. It retains 58 capability tasks and two separate performance workloads, omitting the native tool-recovery task. Textual tool proxies do not measure native Tool Use. Text Core does not produce official capability witnesses, authorize Advanced advancement or unlock scored Agentic execution.

The exact v1.9.0 package passed **674/674 software checks** across 49 modules and formal offline release validation (exit 0, `ready: true`), plus three diverse authentic Core `/5` qualification campaigns across WumboServer RTX 5070 CUDA and WumboJetsII R9700 Vulkan deployments (with verified attempt-bound VRAM observation, calibrated stateless review, positive advancement decisions, independent 61/61 replay, and public-safe export checks). Formal offline qualification also preserved three historical `/4` Baselines and two historical Advanced executions without rerunning or rescoring historical scientific evaluations. Text Core was previously qualified on specific AMD HIP and NVIDIA CUDA reference configurations. These checks do not establish compatibility with other configurations or validate model capability beyond the tested tasks.

Eligible ordinary Core and prospective Text Core results can use the [scientific acceptance and publication process](https://github.com/WumboLabs/welp/blob/v1.9.0/docs/publication.md). It requires verified original evidence, manifest-bound owner scientific acceptance, and separate public-safe publication checks and permissions. Neither source qualification nor Stable promotion publishes individual results, lifts a publication hold or revises historical records.

## Eight independent sections

| Section | What it measures |
|---|---|
| Model/Core | A standardized baseline covering reliability, instruction following, assistant quality, practical context, real work, and capability probes. |
| Coding | Advanced construction and repair, with sandbox-executed checks. |
| Reasoning | Multi-constraint reasoning, grounded evidence, and revised conditions. |
| Long Context | Retrieval, synthesis, and retention/update tasks at fixed context checkpoints. |
| Tool Use | Tool selection, authorization compliance, and recovery using actual tool feedback. |
| Agentic | Independent harness readiness and bounded repository, system, and research tasks. |
| HelicopterBench | One-shot HTML5 helicopter-game construction and independently executed objective gameplay checks. |
| Runtime Performance | Deployment-attributed latency, throughput and available memory observations; comparisons only when their conditions support them. |

## Baseline first; advancement from evidence

In ordinary evaluations, a model starts with the standardized Model/Core baseline for the selected methodology. Capability evidence guides advanced-section selection under fixed methodology and workload budgets. Deferral, unsupported interfaces and explicit exploratory runs remain visible; they are not silently treated as ordinary advancement. Agentic readiness and results are independent of Model findings. Reasoning configurations and materially different deployment profiles are reported separately, never averaged.

{{ welp_workflow() }}

## Original evidence and valid negative results

Tasks, scoring and budgets are fixed before measurement. Original requests, responses, attempt accounting and configuration attribution are retained. Finalized sections carry manifests and support offline reconstruction. Public-safe evidence omits private operational material and reviewer identities, not unfavorable findings.

Where the rubric calls for judgment, the released review mechanism requires a qualified blinded evaluator, a fixed calibration set, and judgments bound to the exact evidence packet with a rationale and verbatim quotations. It permits at most one additional independent review for an ambiguous or disputed result; unresolved judgments stay indeterminate. A later operating-policy clarification, not a change to the frozen v1.7.0 package, makes explicit that a qualified human or an attributed stateless AI reviewer can perform routine adjudication. Blinding and calibration are procedural safeguards, not proof of broad reliability, agreement with humans or independent human validation. Independent human calibration remains optional, separate research. Scientific acceptance remains the owner's decision.

A genuine **FAIL** or low benchmark score is a valid result. Token, turn, or time exhaustion is **BUDGET_LIMITED**, not an invented semantic failure. Technical **INVALID** means the affected measurement cannot support scientific credit. Failed evidence verification, unresolved review, unsafe content, or technical invalidity compromising required coverage must stop publication for correction.

HelicopterBench v2 (`helicopterbench/2`) reports objective raw points and a normalized score, with no subjective visual score. Captured gameplay supplements the scores. Historical v1 scores and footage retain their original method and attribution; those results are not rescored under v2.

## Attribution and comparison limits

The framework separates model-quality findings from serving performance. Results belong to the measured model artifact and quantization, reasoning profile, runtime/backend, context, sampler, budgets, GPU and supplied host conditions. Hardware metadata is not independent machine attestation. Missing measurements remain unknown. Memory samples taken at the start and end of a run do not establish peak usage. Results describe the tasks tested, not how a model will perform on every task.

The fixed Core inventory is not a comprehensive measure of model capability or reliability. General construct validity, robustness to prompt and format changes, broader reviewer calibration, benchmark contamination, behavioral uncertainty and practical predictive validity remain open. Use each result as a diagnostic of its measured deployment, not as evidence of practical viability outside those conditions.

There is no universal overall score, no averaged Model/Agentic verdict and no cross-model leaderboard. Runtime comparisons distinguish matched runtime conditions from broader deployment-stack differences.

## Review to publication

Results are published after the evidence is verified and the findings are accepted through scientific review. Negative and budget-limited results can be published if they meet the same requirements for integrity, privacy, acceptance, and provenance. A partial-baseline acceptance preserves the exact original profile, section manifests, coverage gaps, reasons for unavailable metrics, and supported and unsupported conclusions. Missing measurements remain unknown; approval does not waive required evidence, unresolved review, technical invalidity, or public-safety checks.

[WumboLabs/evaluations](https://github.com/WumboLabs/evaluations) is the public results registry. Each event cites a fixed repository, commit, and path. [Evaluations](/evaluations/) organizes results by model, and [Research](/records/) archives technical reports.

## Historical boundary

[WELP v1.0.0](https://github.com/WumboLabs/welp/tree/v1.0.0) remains the original scientifically accepted release. The v1.6.0 qualification credited historical continuity of unchanged Advanced mechanisms, not new authentic `/4` Advanced execution. Earlier WELP revisions and other testing workflows keep their original methods. A new source release does not rescore, invalidate or imply retesting of those results. Compare only within the evidence's stated artifact, methodology and deployment limits.
