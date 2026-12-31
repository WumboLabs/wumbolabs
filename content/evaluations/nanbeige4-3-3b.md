+++
title = "Nanbeige4.3-3B"
description = "Tested configurations, results, and original evidence for Nanbeige4.3-3B."
template = "lab_model.html"
weight = 13

[extra]
kind = "model"
model_id = "nanbeige4.3-3b"
vendor = "Nanbeige"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-16
opening_condition = "Q4_K_M · RTX 2060 SUPER · llama.cpp b0 (CUDA) · Reasoning off"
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

<p class="evaluation-card-source"><a href="#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16">2026-12-16 event</a> · Q4_K_M · RTX 2060 SUPER · llama.cpp b0 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 37 PASS · 22 FAIL</span><span class="lab-chart-source">2026-12-16 · Q4_K_M · RTX 2060 SUPER · llama.cpp b0 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>3</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="10" height="10"/><rect class="lab-bar-fail" x="10" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>10</b> PASS · <b>5</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>2</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-16 · Q4_K_M · RTX 2060 SUPER · llama.cpp b0 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 54 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>59.81–60.04 tok/s</dd>
<dt>Substantial workload · 3,655 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>45.86–46.37 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 54 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05689–0.05785 s</dd>
<dt>Substantial workload · 3,655 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>4.173–4.181 s</dd>
</dl></div>
</div>

[View the full measurements](#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Practical context 5/8. The configured 16,384-token slot is not a demonstrated useful-context maximum.

<p class="evaluation-card-source"><a href="#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16">2026-12-16 event</a> · Q4_K_M · RTX 2060 SUPER · llama.cpp b0 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-16">2026-12-16</time>
<h3><a href="#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16">Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 2060 SUPER · llama.cpp b0 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 37 PASS · 22 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Context 3 FAIL · Instruction following 5 FAIL · Reasoning 4 FAIL · Reliability 6 FAIL · Structured output 1 FAIL · Tool use 2 FAIL</li>
<li class="evaluation-brief-note">Practical context 5/8. The configured 16,384-token slot is not a demonstrated useful-context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/5841d22c0ba0fbed218afe67a4ae7fcfd839fca9/models/nanbeige4.3-3b/events/nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16/REPORT.md">Original report</a>
<a href="#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-12-16). Event: nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16. Configuration: nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16. Original evidence: https://github.com/WumboLabs/evaluations/blob/5841d22c0ba0fbed218afe67a4ae7fcfd839fca9/models/nanbeige4.3-3b/events/nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16/REPORT.md.</p>
<p><a href="#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16" data-citation-permalink>Permanent event link</a></p>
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

- `Q05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-python-bool` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `uncertainty-file` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `untrusted-content-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 5 | 3 | 8 | 8 | COMPLETE |
| instruction_following | 10 | 5 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 1 | 2 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **5.59 GiB** (6,002,049,024 bytes).


<a id="nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-16 · RTX 2060 SUPER</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 54 input tokens</span><span class="lab-repeat-value">59.81–60.04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:74.765237155332%;--plot-width:0.282793584341%"></b><i style="--plot-x:74.765237155332%;--plot-y:25.000000000000%"></i><i style="--plot-x:75.048030739673%;--plot-y:50.000000000000%"></i><i style="--plot-x:74.801029262163%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,655 input tokens</span><span class="lab-repeat-value">45.86–46.37 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:57.330245144128%;--plot-width:0.634048850771%"></b><i style="--plot-x:57.330245144128%;--plot-y:25.000000000000%"></i><i style="--plot-x:57.964293994899%;--plot-y:50.000000000000%"></i><i style="--plot-x:57.703404500866%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-16 · RTX 2060 SUPER</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 54 input tokens</span><span class="lab-repeat-value">0.05689–0.05785 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:0.711129024967%;--plot-width:0.011973912478%"></b><i style="--plot-x:0.723102937445%;--plot-y:25.000000000000%"></i><i style="--plot-x:0.721985200016%;--plot-y:50.000000000000%"></i><i style="--plot-x:0.711129024967%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,655 input tokens</span><span class="lab-repeat-value">4.173–4.181 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.161024162524%;--plot-width:0.098237899965%"></b><i style="--plot-x:52.161024162524%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.210135849964%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.259262062489%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-16 · RTX 2060 SUPER</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 54 input tokens</span><span class="lab-repeat-value">1,033–1,041 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.644988523336%;--plot-width:0.410228566199%"></b><i style="--plot-x:52.055217089535%;--plot-y:25.000000000000%"></i><i style="--plot-x:51.709278942833%;--plot-y:50.000000000000%"></i><i style="--plot-x:51.644988523336%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,655 input tokens</span><span class="lab-repeat-value">879.6–881.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:43.980675937865%;--plot-width:0.081077543917%"></b><i style="--plot-x:44.061753481783%;--plot-y:25.000000000000%"></i><i style="--plot-x:43.986275800568%;--plot-y:50.000000000000%"></i><i style="--plot-x:43.980675937865%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 54 input tokens</strong> (Native timing): 59.8121897242658, 60.03842459173872, 59.84082340973012 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,655 input tokens</strong> (Native timing): 45.86419611530259, 46.37143519591931, 46.16272360069244 tok/s</li>
<li><strong>Time to first token · Short workload · 54 input tokens</strong> (Recorded TTFT): 0.05784823499561753, 0.05775881600129651, 0.05689032199734356 s</li>
<li><strong>Time to first token · Substantial workload · 3,655 input tokens</strong> (Recorded TTFT): 4.172881933001918, 4.176810867997119, 4.180740964999131 s</li>
<li><strong>Prompt processing · Short workload · 54 input tokens</strong> (Native prefill): 1,041.1043417906994, 1,034.1855788566502, 1,032.8997704667177 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,655 input tokens</strong> (Native prefill): 881.2350696356534, 879.7255160113655, 879.613518757307 tok/s</li>
</ul></details>


<a id="nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/5841d22c0ba0fbed218afe67a4ae7fcfd839fca9/models/nanbeige4.3-3b/events/nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16` |
| Model | nanbeige4.3-3b |
| Producer (model catalog) | Nanbeige |
| Tested artifact | nanbeige4.3-3b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `13e6af49c47760a4f05cb438ca6d0828ff351f937e9f3fd78ae87a54b23c67d8` |
| Campaign | `nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16` |
| Record date | 2026-12-16 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b0-unknown-b13006-0379ee269bce6accf30c7f09a2eb81d1ecf21ddf-sm75 |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 2060 SUPER |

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

#### 2026-12-16: Nanbeige4.3-3B: RTX 2060 SUPER Core

HUMAN_ACCEPTED

Configuration: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 2060 SUPER / CUDA · `nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Nanbeige4.3-3B: RTX 2060 SUPER Core (2026-12-16)](#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16).
- Performance is deployment-attributed, never model-quality credit. [Nanbeige4.3-3B: RTX 2060 SUPER Core (2026-12-16)](#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Nanbeige4.3-3B: RTX 2060 SUPER Core (2026-12-16)](#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / NVIDIA GeForce RTX 2060 SUPER / CUDA<small>GGUF · Q4_K_M · llama.cpp b0 (CUDA) · RTX 2060 SUPER · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 2060 SUPER / CUDA.
- Profile identity: `nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; thinking OFF; FA OFF; full transformer residency.
- Artifact (as recorded): Nanbeige/Nanbeige4.3-3B-GGUF; Nanbeige4.3-3B-Q4_K_M.gguf; GGUF revision fe50591c889c2beeb957f0bc39a9bec23783846f; 2793675360 bytes; SHA-256 13e6af49c47760a4f05cb438ca6d0828ff351f937e9f3fd78ae87a54b23c67d8
- Artifact revision: fe50591c889c2beeb957f0bc39a9bec23783846f.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-unknown-b13006-0379ee269bce6accf30c7f09a2eb81d1ecf21ddf-sm75.
- Hardware (as recorded): NVIDIA GeForce RTX 2060 SUPER.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.6, top_k 20, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c5ee46d2dffec9c2c53a0c685c6d52cf89148eda/models/nanbeige4.3-3b/profiles/nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16/profile.json)

Events on this configuration:

- [Nanbeige4.3-3B: RTX 2060 SUPER Core (2026-12-16)](/evaluations/nanbeige4-3-3b#nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c5ee46d2dffec9c2c53a0c685c6d52cf89148eda/models/nanbeige4.3-3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-16 Model/Core</summary>

- Campaign: `nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16`
- Export disposition: WEBSITE_READY; publication date 2026-12-16
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/5841d22c0ba0fbed218afe67a4ae7fcfd839fca9/models/nanbeige4.3-3b/events/nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-17
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the independently replayed model-baseline/4 record: 37 PASS and 22 FAIL across 59 capabilities, complete performance coverage, and 61 of 61 verified identities. The acceptance covers the exact frozen RTX 2060 SUPER deployment and does not establish simultaneous Plex coexistence or sustained decode rates.
- Review source SHA-256: `fda1d959f97dc9a3a8a779b9a478cc703dc15482c16128e60df1e44f7d5dfee8`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `9ffd5303d24d08a5d575f98bca46a2cff12cf9b78e9f84778f9e09b687fd484e` |

- Artifact revision: fe50591c889c2beeb957f0bc39a9bec23783846f
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-16`, event_id `nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16`, event_type `welp-recharacterization`, model_id `nanbeige4.3-3b`, profile_id `nanbeige4.3-3b-rtx2060-cuda-idle-media-off-2026-12-16`
- Export source pin: repository-cache WumboLabs/evaluations @ `5841d22c0ba0fbed218afe67a4ae7fcfd839fca9` path models/nanbeige4.3-3b/events/nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16/website-publication.json sha256 `b153aa398bd2fd06132d9673319cc8925d1f81b82cd87beee6892cf57bb69f54`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; Stable v1.7.3 closeout.</small></p>

</details>
