+++
title = "Qwen3-8B"
description = "Tested configurations, results, and original evidence for Qwen3-8B."
template = "lab_model.html"
weight = 16

[extra]
kind = "model"
model_id = "qwen3-8b"
vendor = "Qwen"
findings_first = true
catalog_artifact = "GGUF · Q5_K_M"
catalog_profile_id = "qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-15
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

### Advanced Tool Use {#advanced-tool-use-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

<p class="evaluation-card-source"><a href="#qwen3-8b-rtx5070-cuda-batch14">2026-12-15 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-4}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>41</strong> PASS</li><li class="is-fail"><strong>18</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:41"></span><span class="is-fail" style="flex-grow:18"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen3-8b-rtx5070-cuda-batch14">2026-12-15 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 41 PASS · 18 FAIL</span><span class="lab-chart-source">2026-12-15 · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="8" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>8</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>5</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-15 · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>87.8–90.65 tok/s</dd>
<dt>Substantial workload · 3,571 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>80.52–83.14 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.04047–0.04162 s</dd>
<dt>Substantial workload · 3,571 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.165–1.179 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen3-8b-rtx5070-cuda-batch14-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Practical Context 0/8 on the tested suite. The configured 16,384-token capacity is not a demonstrated useful-context maximum.

<p class="evaluation-card-source"><a href="#qwen3-8b-rtx5070-cuda-batch14">2026-12-15 event</a> · Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen3-8b-rtx5070-cuda-batch14">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-15">2026-12-15</time>
<h3><a href="#qwen3-8b-rtx5070-cuda-batch14">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">Q5_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li><strong>Model/Core:</strong> 41 PASS · 18 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 8 FAIL · Instruction following 1 FAIL · Reasoning 5 FAIL · Reliability 4 FAIL</li>
<li class="evaluation-brief-note">Practical Context 0/8 on the tested suite. The configured 16,384-token capacity is not a demonstrated useful-context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/REPORT.md">Original report</a>
<a href="#qwen3-8b-rtx5070-cuda-batch14-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen3-8b-rtx5070-cuda-batch14-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-12-15). Event: qwen3-8b-rtx5070-cuda-batch14. Configuration: qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15. Original evidence: https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/REPORT.md.</p>
<p><a href="#qwen3-8b-rtx5070-cuda-batch14" data-citation-permalink>Permanent event link</a></p>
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

##### advanced-tool-use (tool-use-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/4)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>41</strong> PASS</li><li class="is-fail"><strong>18</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:41"></span><span class="is-fail" style="flex-grow:18"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 43 PASS, 18 FAIL.

**Negative or limited outcomes:** 18 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-3072-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-3072-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-gpu` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 0 | 8 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 1 | 5 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **7.87 GiB** (8,445,231,104 bytes).


<a id="qwen3-8b-rtx5070-cuda-batch14-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-15 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">87.8–90.65 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.800166820317%;--plot-width:2.845228393606%"></b><i style="--plot-x:87.800166820317%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.563303749321%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.645395213923%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,571 input tokens</span><span class="lab-repeat-value">80.52–83.14 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.518539393695%;--plot-width:2.624258361449%"></b><i style="--plot-x:80.518539393695%;--plot-y:25.000000000000%"></i><i style="--plot-x:83.059927737863%;--plot-y:50.000000000000%"></i><i style="--plot-x:83.142797755144%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-15 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">0.04047–0.04162 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.023435648880%;--plot-width:0.057727750391%"></b><i style="--plot-x:2.081163399271%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.028313852497%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.023435648880%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,571 input tokens</span><span class="lab-repeat-value">1.165–1.179 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:58.250928498455%;--plot-width:0.685058601084%"></b><i style="--plot-x:58.250928498455%;--plot-y:25.000000000000%"></i><i style="--plot-x:58.784425750491%;--plot-y:50.000000000000%"></i><i style="--plot-x:58.935987099539%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-15 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">1,922–1,977 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:48.050096100192%;--plot-width:1.382229451536%"></b><i style="--plot-x:48.050096100192%;--plot-y:25.000000000000%"></i><i style="--plot-x:49.004110022131%;--plot-y:50.000000000000%"></i><i style="--plot-x:49.432325551729%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,571 input tokens</span><span class="lab-repeat-value">3,085–3,097 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:77.130628311152%;--plot-width:0.296409010804%"></b><i style="--plot-x:77.427037321957%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.280856508212%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.130628311152%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 31 input tokens</strong> (Native timing): 87.80016682031696, 90.56330374932078, 90.64539521392314 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,571 input tokens</strong> (Native timing): 80.5185393936954, 83.05992773786286, 83.14279775514446 tok/s</li>
<li><strong>Time to first token · Short workload · 31 input tokens</strong> (Recorded TTFT): 0.041623267985414714, 0.04056627704994753, 0.04046871297759935 s</li>
<li><strong>Time to first token · Substantial workload · 3,571 input tokens</strong> (Recorded TTFT): 1.1650185699691065, 1.1756885150098242, 1.1787197419907898 s</li>
<li><strong>Prompt processing · Short workload · 31 input tokens</strong> (Native prefill): 1,922.0038440076878, 1,960.1644008852356, 1,977.2930220691414 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,571 input tokens</strong> (Native prefill): 3,097.081492878274, 3,091.2342603284965, 3,085.225132446097 tok/s</li>
</ul></details>


<a id="qwen3-8b-rtx5070-cuda-batch14-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15` |
| Model | qwen3-8b |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen3-8b |
| Precision | Q5_K_M |
| Artifact SHA-256 | `068bae163faa96ad48032daf4e071a6a28fe67d8dcc95367609c2ff165e52738` |
| Campaign | `qwen3-8b-rtx5070-cuda-batch14` |
| Record date | 2026-12-15 |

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

#### 2026-12-15: Qwen3-8B: Core and Advanced Tool Use

HUMAN_ACCEPTED

Configuration: Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA · `qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Qwen3-8B: Core and Advanced Tool Use (2026-12-15)](#qwen3-8b-rtx5070-cuda-batch14).
- Performance is deployment-attributed, never model-quality credit. [Qwen3-8B: Core and Advanced Tool Use (2026-12-15)](#qwen3-8b-rtx5070-cuda-batch14).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Qwen3-8B: Core and Advanced Tool Use (2026-12-15)](#qwen3-8b-rtx5070-cuda-batch14).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q5_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q5_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; thinking OFF; FA OFF; full GPU residency (37/37 layers).
- Artifact (as recorded): Qwen/Qwen3-8B-GGUF; Qwen3-8B-Q5_K_M.gguf; GGUF revision 7c41481f57cb95916b40956ab2f0b139b296d974; 5851112224 bytes; SHA-256 068bae163faa96ad48032daf4e071a6a28fe67d8dcc95367609c2ff165e52738
- Artifact revision: 7c41481f57cb95916b40956ab2f0b139b296d974.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.7, top_k 20, top_p 0.8.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c5ee46d2dffec9c2c53a0c685c6d52cf89148eda/models/qwen3-8b/profiles/qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15/profile.json)

Events on this configuration:

- [Qwen3-8B: Core and Advanced Tool Use (2026-12-15)](/evaluations/qwen3-8b#qwen3-8b-rtx5070-cuda-batch14); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c5ee46d2dffec9c2c53a0c685c6d52cf89148eda/models/qwen3-8b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-15 Advanced Tool Use + Model/Core</summary>

- Campaign: `qwen3-8b-rtx5070-cuda-batch14`
- Export disposition: WEBSITE_READY; publication date 2026-12-15
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-16
- Historical acceptance basis (including publication scope at the time, not current site status): Accept the verified original Qwen3-8B Q5_K_M deployment: 41 PASS and 18 FAIL in Core with complete performance, and 2 PASS and 1 FAIL in Advanced Tool Use. Practical context was 0/8. Permission failed because required calls were skipped and the answer was ungrounded; no unauthorized call was observed. The unsent historical intent was unscored.
- Review source SHA-256: `3b8e20c89cfcb7001e6f33ecbe258788379b2167267a13957afc992f89b2fd98`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `a2bbd46125761ec746e490103124bf912a9539cbf1a97d1ee1638e622fe599fd` |
| baseline | `f9715264125bb9338d8213f2275bb4606d4d973530df7a12c67642c4eba467a0` |

- Artifact revision: 7c41481f57cb95916b40956ab2f0b139b296d974
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-15`, event_id `qwen3-8b-rtx5070-cuda-batch14`, event_type `welp-recharacterization`, model_id `qwen3-8b`, profile_id `qwen3-8b-rtx5070-cuda-batch14-off-2026-12-15`
- Export source pin: repository-cache WumboLabs/evaluations @ `3d54556a8c79836a86bc0587959c5e64873b22a4` path models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/website-publication.json sha256 `0fe25054b735c399dcde3c02a50209cc6f21f4be6495fa6c79eebbe07f37b39c`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; Stable v1.7.3 closeout.</small></p>

</details>
