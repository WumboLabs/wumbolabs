+++
title = "Ministral 3 8B Instruct 2512"
description = "Tested configurations, results, and original evidence for Ministral 3 8B Instruct 2512."
template = "lab_model.html"
weight = 10

[extra]
kind = "model"
model_id = "ministral-3-8b-instruct-2512"
vendor = "Mistral AI"
findings_first = true
catalog_artifact = "GGUF · Q5_K_M"
catalog_profile_id = "ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-14
opening_condition = "Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-capabilities">Capabilities</a>
<a href="#evaluation-performance">Performance</a>
<a href="#evaluation-context">Context</a>
<a href="#tested-profiles">Configurations</a>
<a href="#limitations">Limitations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.



## Capabilities {#evaluation-capabilities}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Model/Core {#model-core-4}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>37</strong> PASS</li><li class="is-fail"><strong>22</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:37"></span><span class="is-fail" style="flex-grow:22"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13">2026-12-14 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

</div>

## Performance {#evaluation-performance}

**2026-12-14 · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 554 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>83.91–84.28 tok/s</dd>
<dt>Substantial workload · 4,394 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>75.96–76.27 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 554 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.154–0.157 s</dd>
<dt>Substantial workload · 4,394 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.579–1.58 s</dd>
</dl></div>
</div>

[View the full measurements](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

One slot configured for 16,384 tokens; no claim of a measured maximum.

<p class="evaluation-card-source"><a href="#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13">2026-12-14 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="ministral-3-8b-instruct-2512-rtx5070-cuda-batch13">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-14">2026-12-14</time>
<h3><a href="#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13">Model/Core</a></h3>
<p class="evaluation-condition">Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 37 PASS · 22 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 2 FAIL · Context 2 FAIL · Instruction following 4 FAIL · Reasoning 5 FAIL · Reliability 6 FAIL · Structured output 2 FAIL · Tool use 1 FAIL</li>
<li class="evaluation-brief-note">One slot configured for 16,384 tokens; no claim of a measured maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/ac532f8df894649766645f98877f90a0bad23ede/models/ministral-3-8b-instruct-2512/events/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13/REPORT.md">Original report</a>
<a href="#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-12-14). Event: ministral-3-8b-instruct-2512-rtx5070-cuda-batch13. Configuration: ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14. Original evidence: https://github.com/WumboLabs/evaluations/blob/ac532f8df894649766645f98877f90a0bad23ede/models/ministral-3-8b-instruct-2512/events/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13/REPORT.md.</p>
<p><a href="#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** Finalized independent section findings
- **Classification:** NOT_ASSIGNED
- **Methodology snapshot:** model-baseline/4

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### baseline (model-baseline/4)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>37</strong> PASS</li><li class="is-fail"><strong>22</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:37"></span><span class="is-fail" style="flex-grow:22"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 39 PASS, 22 FAIL.

**Negative or limited outcomes:** 22 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-debug-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

- Coverage status: PARTIALLY_COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 3 | 2 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 11 | 4 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 0 | 0 | PARTIALLY_COMPLETE |
| reasoning | 1 | 5 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 0 | 2 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |


<a id="ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 554 input tokens</span><span class="lab-repeat-value">83.91–84.28 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.906695754321%;--plot-width:0.371252920408%"></b><i style="--plot-x:84.100752701737%;--plot-y:25.000000000000%"></i><i style="--plot-x:83.906695754321%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.277948674729%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,394 input tokens</span><span class="lab-repeat-value">75.96–76.27 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:75.956097375717%;--plot-width:0.312826851107%"></b><i style="--plot-x:75.956097375717%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.268924226824%;--plot-y:50.000000000000%"></i><i style="--plot-x:76.126674786845%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 554 input tokens</span><span class="lab-repeat-value">0.154–0.157 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.697544599068%;--plot-width:0.150797949755%"></b><i style="--plot-x:7.848342548823%;--plot-y:25.000000000000%"></i><i style="--plot-x:7.710851301090%;--plot-y:50.000000000000%"></i><i style="--plot-x:7.697544599068%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,394 input tokens</span><span class="lab-repeat-value">1.579–1.58 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.972562550916%;--plot-width:0.049819800188%"></b><i style="--plot-x:78.987569449237%;--plot-y:25.000000000000%"></i><i style="--plot-x:79.022382351104%;--plot-y:50.000000000000%"></i><i style="--plot-x:78.972562550916%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 554 input tokens</span><span class="lab-repeat-value">3,675–3,705 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:91.868478830451%;--plot-width:0.766226076178%"></b><i style="--plot-x:91.868478830451%;--plot-y:25.000000000000%"></i><i style="--plot-x:92.634704906630%;--plot-y:50.000000000000%"></i><i style="--plot-x:92.620456749256%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,394 input tokens</span><span class="lab-repeat-value">2,817–2,820 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:70.433101056913%;--plot-width:0.054414599849%"></b><i style="--plot-x:70.487515656763%;--plot-y:25.000000000000%"></i><i style="--plot-x:70.433101056913%;--plot-y:50.000000000000%"></i><i style="--plot-x:70.485480376034%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 554 input tokens</strong> (Native timing): 84.10075270173668, 83.9066957543212, 84.27794867472925 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 4,394 input tokens</strong> (Native timing): 75.95609737571684, 76.26892422682378, 76.12667478684531 tok/s</li>
<li><strong>Time to first token · Short workload · 554 input tokens</strong> (Recorded TTFT): 0.15696685097645968, 0.1542170260217972, 0.15395089198136702 s</li>
<li><strong>Time to first token · Substantial workload · 4,394 input tokens</strong> (Recorded TTFT): 1.5797513889847323, 1.5804476470220834, 1.5794512510183267 s</li>
<li><strong>Prompt processing · Short workload · 554 input tokens</strong> (Native prefill): 3,674.7391532180504, 3,705.388196265183, 3,704.818269970241 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 4,394 input tokens</strong> (Native prefill): 2,819.500626270508, 2,817.3240422765316, 2,819.4192150413514 tok/s</li>
</ul></details>


<a id="ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Model/Core performance: 0/2 required workloads fully measured. Unavailable measurements are not zero.
- perf-short: unavailable measurements include sampled device memory.
- perf-substantial: unavailable measurements include sampled device memory.
- perf-short: The frozen deployment profile did not configure a deployment-side per-attempt memory observer. All three native timing observations are retained.
- perf-substantial: The frozen deployment profile did not configure a deployment-side per-attempt memory observer. All three native timing observations are retained.
- Supported conclusions: The exact tested deployment produced 59 definitive Core capability outcomes and six valid, replay-verified native timing observations with semantic sanity preserved.
- Not established: Per-attempt memory consumption, complete performance coverage, and conclusions that depend on missing memory observations are not established. Campaign-wide and LocalMaxxing telemetry do not fill the gap.

<details>
<summary>LocalMaxxing record (as recorded)</summary>

- Status as recorded: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

</details>

**Context profile:** envelope complete: NO.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/ac532f8df894649766645f98877f90a0bad23ede/models/ministral-3-8b-instruct-2512/events/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14` |
| Model | ministral-3-8b-instruct-2512 |
| Producer (model catalog) | Mistral AI |
| Tested artifact | ministral-3-8b-instruct-2512 |
| Precision | Q5_K_M |
| Artifact SHA-256 | `7a5454127ec772e2389f0e71a77fedb88b83d4366d8a69facd0cfd0898f04d35` |
| Campaign | `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13` |
| Record date | 2026-12-14 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | not recorded |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-14: Ministral 3 8B Instruct 2512: Model/Core

HUMAN_ACCEPTED: partial performance coverage

Configuration: Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA · `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- Performance is deployment-attributed, never model-quality credit. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- Model/Core performance: 0/2 required workloads fully measured. Unavailable measurements are not zero. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- perf-short: unavailable measurements include sampled device memory. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- perf-substantial: unavailable measurements include sampled device memory. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- perf-short: The frozen deployment profile did not configure a deployment-side per-attempt memory observer. All three native timing observations are retained. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- perf-substantial: The frozen deployment profile did not configure a deployment-side per-attempt memory observer. All three native timing observations are retained. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- Supported conclusions: The exact tested deployment produced 59 definitive Core capability outcomes and six valid, replay-verified native timing observations with semantic sanity preserved. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).
- Not established: Per-attempt memory consumption, complete performance coverage, and conclusions that depend on missing memory observations are not established. Campaign-wide and LocalMaxxing telemetry do not fill the gap. [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q5_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14`.
- Status: current.
- Deployment topology (as recorded): One slot, 16,384 configured tokens; Standard, reasoning control not configurable; full 35/35 GPU layer residency.
- Artifact (as recorded): mistralai/Ministral-3-8B-Instruct-2512-GGUF; revision 0102285ad796bd99af90f58de616092e5630e970; Ministral-3-8B-Instruct-2512-Q5_K_M.gguf; 6059268512 bytes; SHA-256 7a5454127ec772e2389f0e71a77fedb88b83d4366d8a69facd0cfd0898f04d35
- Artifact revision: 0102285ad796bd99af90f58de616092e5630e970.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/ca506316496e053d8acf8af08182243eb3665883/models/ministral-3-8b-instruct-2512/profiles/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14/profile.json)

Events on this configuration:

- [Ministral 3 8B Instruct 2512: Model/Core (2026-12-14)](/evaluations/ministral-3-8b-instruct-2512#ministral-3-8b-instruct-2512-rtx5070-cuda-batch13); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/ca506316496e053d8acf8af08182243eb3665883/models/ministral-3-8b-instruct-2512)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-14 Model/Core</summary>

- Campaign: `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13`
- Export disposition: WEBSITE_READY; publication date 2026-12-14
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/ac532f8df894649766645f98877f90a0bad23ede/models/ministral-3-8b-instruct-2512/events/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-15
- Historical acceptance basis (including publication scope at the time, not current site status): Accept the verified Ministral 3 8B deployment's 37 PASS and 22 FAIL Core capability outcomes and six valid native performance observations with PARTIALLY_COMPLETE performance coverage. Advanced Tool Use did not advance and was not run. No missing memory values are accepted or inferred.
- Review source SHA-256: `1c12e73c6db8f0ff0439889f85b020c9f58a6b186669bcbbc4eb16716683c412`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `ef85d2c8779ab72ac187a0d2ee2fa41d0497c165cb638fafa51c9bce3e68919e` |

- Artifact revision: 0102285ad796bd99af90f58de616092e5630e970
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-14`, event_id `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13`, event_type `welp-recharacterization`, model_id `ministral-3-8b-instruct-2512`, profile_id `ministral-3-8b-instruct-2512-rtx5070-cuda-batch13-not-configurable-2026-12-14`
- Export source pin: repository-cache WumboLabs/evaluations @ `ac532f8df894649766645f98877f90a0bad23ede` path models/ministral-3-8b-instruct-2512/events/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13/website-publication.json sha256 `8704020c80a544100be3a4aaa64072922f2347ccf110828ba99c5a7178ada53f`

<p><small>Historical publication provenance note (as recorded): Manifest-bound partial-coverage owner acceptance; WELP Stable v1.7.2.</small></p>

</details>
