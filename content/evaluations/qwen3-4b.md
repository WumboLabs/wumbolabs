+++
title = "Qwen3-4B"
description = "Tested configurations, results, and original evidence for Qwen3-4B."
template = "lab_model.html"
weight = 12

[extra]
kind = "model"
model_id = "qwen3-4b"
vendor = "Qwen"
findings_first = true
catalog_artifact = "GGUF · Q5_K_M"
catalog_profile_id = "qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-14
opening_condition = "Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off"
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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>45</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:45"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen3-4b-rtx5070-cuda-batch12-cont">2026-12-14 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 45 PASS · 13 FAIL</span><span class="lab-chart-source">2026-12-14 · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>2</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>3</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored<small>1 measured, not scored</small></span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-14 · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>127.2–134 tok/s</dd>
<dt>Substantial workload · 3,571 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>112.8–117 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.03186–0.03334 s</dd>
<dt>Substantial workload · 3,571 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9249–0.9281 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen3-4b-rtx5070-cuda-batch12-cont-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

6/8 bounded Practical Context probes passed. The configured 16,384 tokens are not a validated useful maximum.

<p class="evaluation-card-source"><a href="#qwen3-4b-rtx5070-cuda-batch12-cont">2026-12-14 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen3-4b-rtx5070-cuda-batch12-cont">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-14">2026-12-14</time>
<h3><a href="#qwen3-4b-rtx5070-cuda-batch12-cont">Model/Core</a></h3>
<p class="evaluation-condition">Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 45 PASS · 13 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 2 FAIL · Context 2 FAIL · Reasoning 3 FAIL · Reliability 6 FAIL</li>
<li class="evaluation-brief-note">6/8 bounded Practical Context probes passed. The configured 16,384 tokens are not a validated useful maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/REPORT.md">Original report</a>
<a href="#qwen3-4b-rtx5070-cuda-batch12-cont-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen3-4b-rtx5070-cuda-batch12-cont-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-12-14). Event: qwen3-4b-rtx5070-cuda-batch12-cont. Configuration: qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14. Original evidence: https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/REPORT.md.</p>
<p><a href="#qwen3-4b-rtx5070-cuda-batch12-cont" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>45</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:45"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 47 PASS, 13 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 13 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `coding-comprehension-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-debug-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-gpu` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-python-bool` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 3 | 2 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 3 | 3 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 2 | 0 | 3 | 2 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **5.51 GiB** (5,911,871,488 bytes).


<a id="qwen3-4b-rtx5070-cuda-batch12-cont-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">127.2–134 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:63.584917657532%;--plot-width:3.416757384344%"></b><i style="--plot-x:63.584917657532%;--plot-y:25.000000000000%"></i><i style="--plot-x:66.751218209732%;--plot-y:50.000000000000%"></i><i style="--plot-x:67.001675041876%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,571 input tokens</span><span class="lab-repeat-value">112.8–117 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:56.423856006319%;--plot-width:2.059096213109%"></b><i style="--plot-x:56.423856006319%;--plot-y:25.000000000000%"></i><i style="--plot-x:58.373708481700%;--plot-y:50.000000000000%"></i><i style="--plot-x:58.482952219428%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">0.03186–0.03334 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.185581599246%;--plot-width:0.148298701970%"></b><i style="--plot-x:3.333880301216%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.185581599246%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.231745999074%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,571 input tokens</span><span class="lab-repeat-value">0.9249–0.9281 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:92.494869901566%;--plot-width:0.318683095975%"></b><i style="--plot-x:92.494869901566%;--plot-y:25.000000000000%"></i><i style="--plot-x:92.813552997541%;--plot-y:50.000000000000%"></i><i style="--plot-x:92.611398498411%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.25</span><span>0.5</span><span>0.75</span><span>1</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">2,671–2,745 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:66.787314719062%;--plot-width:1.833191744547%"></b><i style="--plot-x:66.787314719062%;--plot-y:25.000000000000%"></i><i style="--plot-x:68.620506463609%;--plot-y:50.000000000000%"></i><i style="--plot-x:67.227619708536%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,571 input tokens</span><span class="lab-repeat-value">3,959–3,970 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:98.965394536866%;--plot-width:0.278230637387%"></b><i style="--plot-x:99.243625174253%;--plot-y:25.000000000000%"></i><i style="--plot-x:98.965394536866%;--plot-y:50.000000000000%"></i><i style="--plot-x:99.122745658418%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 31 input tokens</strong> (Native timing): 127.16983531506327, 133.50243641946466, 134.00335008375208 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,571 input tokens</strong> (Native timing): 112.84771201263895, 116.74741696339969, 116.96590443885607 tok/s</li>
<li><strong>Time to first token · Short workload · 31 input tokens</strong> (Recorded TTFT): 0.03333880301215686, 0.03185581599245779, 0.0323174599907361 s</li>
<li><strong>Time to first token · Substantial workload · 3,571 input tokens</strong> (Recorded TTFT): 0.9249486990156583, 0.9281355299754068, 0.9261139849841129 s</li>
<li><strong>Prompt processing · Short workload · 31 input tokens</strong> (Native prefill): 2,671.492588762496, 2,744.82025854436, 2,689.1047883414294 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,571 input tokens</strong> (Native prefill): 3,969.745006970121, 3,958.615781474654, 3,964.9098263367277 tok/s</li>
</ul></details>


<a id="qwen3-4b-rtx5070-cuda-batch12-cont-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.

<details>
<summary>LocalMaxxing record (as recorded)</summary>

- Status as recorded: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

</details>

**Context profile:** envelope complete: NO.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14` |
| Model | qwen3-4b |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen3-4b |
| Precision | Q5_K_M |
| Artifact SHA-256 | `aca596860e8cb40af6539e3f2ea40df305f42515deac56d49c08d39a02e6533f` |
| Campaign | `qwen3-4b-rtx5070-cuda-batch12-cont` |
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

#### 2026-12-14: Qwen3-4B: Model/Core

HUMAN_ACCEPTED: exact tested deployment

Configuration: Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA · `qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Qwen3-4B: Model/Core (2026-12-14)](#qwen3-4b-rtx5070-cuda-batch12-cont).
- Performance is deployment-attributed, never model-quality credit. [Qwen3-4B: Model/Core (2026-12-14)](#qwen3-4b-rtx5070-cuda-batch12-cont).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Qwen3-4B: Model/Core (2026-12-14)](#qwen3-4b-rtx5070-cuda-batch12-cont).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q5_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14`.
- Status: current.
- Deployment topology (as recorded): One slot, 16,384 configured tokens. Non-thinking arm of the original dual-mode model, FlashAttention off, 37/37 layers reported offloaded.
- Artifact (as recorded): Qwen/Qwen3-4B-GGUF; revision bc640142c66e1fdd12af0bd68f40445458f3869b; Qwen3-4B-Q5_K_M.gguf; 2889513184 bytes; SHA-256 aca596860e8cb40af6539e3f2ea40df305f42515deac56d49c08d39a02e6533f
- Artifact revision: bc640142c66e1fdd12af0bd68f40445458f3869b.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e593dd48de04f7df7e7926c0365e0f6abd2a851a/models/qwen3-4b/profiles/qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14/profile.json)

Events on this configuration:

- [Qwen3-4B: Model/Core (2026-12-14)](/evaluations/qwen3-4b#qwen3-4b-rtx5070-cuda-batch12-cont); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e593dd48de04f7df7e7926c0365e0f6abd2a851a/models/qwen3-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-14 Model/Core</summary>

- Campaign: `qwen3-4b-rtx5070-cuda-batch12-cont`
- Export disposition: WEBSITE_READY; publication date 2026-12-14
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-15
- Historical acceptance basis (including publication scope at the time, not current site status): Owner acceptance was conditional on reviewer attribution; four sealed blinded judgments and all 11 calibration cases verified. The stateless OMP default route is recorded; backing provider and model are unknown. This was not independent human adjudication. Core: 45 passes, 13 failures and one budget-limited recovery capability; Advanced Tool Use did not run.
- Review source SHA-256: `66f118a164d1a0b990364d5c9aa8cc5ae633d8b26dd4472ac07763a978cd24b0`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `b28c100704f0dccf000d9bdeff0ce0f20c3478fb31317269306d6497366f3497` |

- Artifact revision: bc640142c66e1fdd12af0bd68f40445458f3869b
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-14`, event_id `qwen3-4b-rtx5070-cuda-batch12-cont`, event_type `welp-recharacterization`, model_id `qwen3-4b`, profile_id `qwen3-4b-rtx5070-cuda-batch12-cont-off-2026-12-14`
- Export source pin: repository-cache WumboLabs/evaluations @ `644a214e9fdbded1efdc7e59a0c539e77ab6fc45` path models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/website-publication.json sha256 `567c93a7c631d139e73baebeefc6b383a71eec894de439ba2f3e0468fe59cec4`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; original implementation: v1.7.1 Core.</small></p>

</details>
