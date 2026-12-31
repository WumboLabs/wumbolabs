+++
title = "NVIDIA Nemotron Cascade-3-30B-A3B"
description = "Tested configurations, results, and original evidence for NVIDIA Nemotron Cascade-3-30B-A3B."
template = "lab_model.html"
weight = 14

[extra]
kind = "model"
model_id = "nemotron-labs-cascade-3-30b-a3b"
vendor = "NVIDIA"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-20
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on"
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
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>48</strong> PASS</li><li class="is-fail"><strong>7</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:48"></span><span class="is-fail" style="flex-grow:7"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#cascade-3-30b-a3b-r9700-vulkan-ordinary">2026-12-20 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#cascade-3-30b-a3b-r9700-vulkan-ordinary">2026-12-20 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>55 scored capability checks · 48 PASS · 7 FAIL</span><span class="lab-chart-source">2026-12-20 · Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>1</b> FAIL · 14 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>0</b> FAIL · 4 scored<small>2 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>4</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-20 · Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>142.3–155.1 tok/s</dd>
<dt>Substantial workload · 3,875 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>153–153.9 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.0893–0.1183 s</dd>
<dt>Substantial workload · 3,875 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.617–1.688 s</dd>
</dl></div>
</div>

[View the full measurements](#cascade-3-30b-a3b-r9700-vulkan-ordinary-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Two multi-document checks failed at 6,144 and 8,192 tokens. The configured 16,384-token slot is not a verified useful context maximum.

<p class="evaluation-card-source"><a href="#cascade-3-30b-a3b-r9700-vulkan-ordinary">2026-12-20 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="cascade-3-30b-a3b-r9700-vulkan-ordinary">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-20">2026-12-20</time>
<h3><a href="#cascade-3-30b-a3b-r9700-vulkan-ordinary">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 48 PASS · 7 FAIL · 55 scored. 4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 1 FAIL · Reliability 4 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">Two multi-document checks failed at 6,144 and 8,192 tokens. The configured 16,384-token slot is not a verified useful context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/dc30d5c379bf606b7fd4cb479fee4a32f7951d4d/models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/REPORT.md">Original report</a>
<a href="#cascade-3-30b-a3b-r9700-vulkan-ordinary-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="cascade-3-30b-a3b-r9700-vulkan-ordinary-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-20). Event: cascade-3-30b-a3b-r9700-vulkan-ordinary. Configuration: nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19. Original evidence: https://github.com/WumboLabs/evaluations/blob/dc30d5c379bf606b7fd4cb479fee4a32f7951d4d/models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/REPORT.md.</p>
<p><a href="#cascade-3-30b-a3b-r9700-vulkan-ordinary" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>48</strong> PASS</li><li class="is-fail"><strong>7</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:48"></span><span class="is-fail" style="flex-grow:7"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 50 PASS, 7 FAIL, 4 NOT_EVALUABLE.

**Negative or limited outcomes:** 7 FAIL; 4 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q12` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-python-bool` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 13 | 1 | 15 | 14 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 0 | 6 | 4 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 15 | 4 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **22.88 GiB** (24,562,892,800 bytes).


<a id="cascade-3-30b-a3b-r9700-vulkan-ordinary-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-20 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">142.3–155.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:71.155088393182%;--plot-width:6.372182667101%"></b><i style="--plot-x:71.155088393182%;--plot-y:25.000000000000%"></i><i style="--plot-x:75.703266892197%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.527271060283%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,875 input tokens</span><span class="lab-repeat-value">153–153.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:76.498895194903%;--plot-width:0.472837003966%"></b><i style="--plot-x:76.711597232353%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.498895194903%;--plot-y:50.000000000000%"></i><i style="--plot-x:76.971732198869%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-20 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">0.0893–0.1183 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.465134048951%;--plot-width:1.451293000719%"></b><i style="--plot-x:5.916427049669%;--plot-y:25.000000000000%"></i><i style="--plot-x:4.724541000905%;--plot-y:50.000000000000%"></i><i style="--plot-x:4.465134048951%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,875 input tokens</span><span class="lab-repeat-value">1.617–1.688 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.850252648816%;--plot-width:3.543617101968%"></b><i style="--plot-x:84.393869750784%;--plot-y:25.000000000000%"></i><i style="--plot-x:81.201927200891%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.850252648816%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-20 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">308.9–415.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.722246246988%;--plot-width:2.673011139585%"></b><i style="--plot-x:7.722246246988%;--plot-y:25.000000000000%"></i><i style="--plot-x:9.778175113147%;--plot-y:50.000000000000%"></i><i style="--plot-x:10.395257386573%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,875 input tokens</span><span class="lab-repeat-value">2,308–2,410 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:57.689272921623%;--plot-width:2.554912698253%"></b><i style="--plot-x:57.689272921623%;--plot-y:25.000000000000%"></i><i style="--plot-x:59.970483688647%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.244185619876%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 35 input tokens</strong> (Native timing): 142.31017678636394, 151.40653378439313, 155.0545421205664 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,875 input tokens</strong> (Native timing): 153.42319446470648, 152.99779038980617, 153.94346439773807 tok/s</li>
<li><strong>Time to first token · Short workload · 35 input tokens</strong> (Recorded TTFT): 0.11832854099338874, 0.09449082001810893, 0.08930268097901717 s</li>
<li><strong>Time to first token · Substantial workload · 3,875 input tokens</strong> (Recorded TTFT): 1.6878773950156756, 1.6240385440178216, 1.6170050529763103 s</li>
<li><strong>Prompt processing · Short workload · 35 input tokens</strong> (Native prefill): 308.88984987953296, 391.1270045258982, 415.81029546291563 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,875 input tokens</strong> (Native prefill): 2,307.570916864919, 2,398.8193475458997, 2,409.7674247950454 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="cascade-3-30b-a3b-r9700-vulkan-ordinary-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/dc30d5c379bf606b7fd4cb479fee4a32f7951d4d/models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19` |
| Model | nemotron-labs-cascade-3-30b-a3b |
| Producer (model catalog) | NVIDIA |
| Tested artifact | nemotron-labs-cascade-3-30b-a3b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `bfd84c35ff27b8e539d92d7bc4af7541cf7aa506c1df13bf4ba03d75b930f7ec` |
| Campaign | `cascade-3-30b-a3b-r9700-vulkan-ordinary` |
| Record date | 2026-12-20 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b0-b4db4ebf88c515e9d525c4065748741e0912e829 |
| Runtime backend | `Vulkan` |
| Hardware | AMD Radeon AI PRO R9700 |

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

#### 2026-12-20: NVIDIA Nemotron Cascade-3-30B-A3B: R9700 Vulkan Core and Advanced Coding

HUMAN_ACCEPTED

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [NVIDIA Nemotron Cascade-3-30B-A3B: R9700 Vulkan Core and Advanced Coding (2026-12-20)](#cascade-3-30b-a3b-r9700-vulkan-ordinary).
- Performance is deployment-attributed, never model-quality credit. [NVIDIA Nemotron Cascade-3-30B-A3B: R9700 Vulkan Core and Advanced Coding (2026-12-20)](#cascade-3-30b-a3b-r9700-vulkan-ordinary).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [NVIDIA Nemotron Cascade-3-30B-A3B: R9700 Vulkan Core and Advanced Coding (2026-12-20)](#cascade-3-30b-a3b-r9700-vulkan-ordinary).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_K_M · llama.cpp b0 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; native thinking enabled; full transformer-layer residency; no CPU expert offload.
- Artifact (as recorded): Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF; cascade-3-Q4_K_M.gguf; revision 9f05e941b64ea074ffef4bc4db71739ec5228a4d; 24515129760 bytes; SHA-256 bfd84c35ff27b8e539d92d7bc4af7541cf7aa506c1df13bf4ba03d75b930f7ec
- Artifact revision: 9f05e941b64ea074ffef4bc4db71739ec5228a4d.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-b4db4ebf88c515e9d525c4065748741e0912e829.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-labs-cascade-3-30b-a3b/profiles/nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19/profile.json)

Events on this configuration:

- [NVIDIA Nemotron Cascade-3-30B-A3B: R9700 Vulkan Core and Advanced Coding (2026-12-20)](/evaluations/nemotron-labs-cascade-3-30b-a3b#cascade-3-30b-a3b-r9700-vulkan-ordinary); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-labs-cascade-3-30b-a3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-20 Model/Core + Advanced Coding</summary>

- Campaign: `cascade-3-30b-a3b-r9700-vulkan-ordinary`
- Export disposition: WEBSITE_READY; publication date 2026-12-19
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/dc30d5c379bf606b7fd4cb479fee4a32f7951d4d/models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-20
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact NVIDIA Nemotron Cascade-3-30B-A3B Q4_K_M R9700 Vulkan deployment, including Core 48 PASS, 7 FAIL, 4 BUDGET_LIMITED, both completed performance workloads and Advanced Coding 3 PASS, 0 FAIL. Independent combined replay verified 64/64. Acceptance does not turn AI-assisted review into human adjudication.
- Review source SHA-256: `ae80eda3e83ea15b9e494a3f5584b0939ee4c42450b9d2bfe64e44e3e9016f94`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `04b139dd1f894247bfecd1eea1f6e987857a4de28c5816b882f180e1da7ec379` |
| coding | `43a825637b6b14b4c8415140de5ed8059087f69425e6b4aaff128f5d943ddeb6` |

- Artifact revision: 9f05e941b64ea074ffef4bc4db71739ec5228a4d
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-19`, event_id `cascade-3-30b-a3b-r9700-vulkan-ordinary`, event_type `welp-recharacterization`, model_id `nemotron-labs-cascade-3-30b-a3b`, profile_id `nemotron-labs-cascade-3-30b-a3b-r9700-vulkan-on-2026-12-19`
- Export source pin: repository-cache WumboLabs/evaluations @ `dc30d5c379bf606b7fd4cb479fee4a32f7951d4d` path models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/website-publication.json sha256 `715c035bfa3303df8e7a219851ecf6c3a524dc0603b0e35f43a5e6ea9aee0d7e`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core and Advanced Coding.</small></p>

</details>
