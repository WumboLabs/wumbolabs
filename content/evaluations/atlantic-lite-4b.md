+++
title = "Atlantic Lite 4B 1.0"
description = "Tested configurations, results, and original evidence for Atlantic Lite 4B 1.0."
template = "lab_model.html"
weight = 1

[extra]
kind = "model"
model_id = "atlantic-lite-4b"
vendor = "Krummholz AI"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30"
profile_count = 7
event_count = 2
latest_evidence_date = 2026-12-30
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-capabilities">Capabilities</a>
<a href="#evaluation-performance">Performance</a>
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

### Advanced Long Context {#advanced-long-context-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-fail" style="flex-grow:2"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>48</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:48"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>57 scored capability checks · 48 PASS · 9 FAIL</span><span class="lab-chart-source">2026-12-30 · Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>0</b> FAIL · 14 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>7</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-30 · Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>99.55–99.77 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>93.79–93.88 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.07651–0.07736 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.893–1.902 s</dd>
</dl></div>
</div>

[View the full measurements](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-30">2026-12-30</time>
<h3><a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30">Advanced Long Context + Advanced Reasoning + Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 2060 SUPER · llama.cpp b13735 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 1 PASS, 2 FAIL · 3 recorded</li>
<li><strong>Advanced Reasoning:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li><strong>Text Core:</strong> 48 PASS · 9 FAIL · 57 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Reasoning 1 FAIL · Reliability 7 FAIL</li>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/atlantic-lite-4b/events/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30/REPORT.md">Original report</a>
<a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Advanced Reasoning + Text Core + Advanced Coding (2026-12-30). Event: atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30. Configuration: atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30. Original evidence: https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/atlantic-lite-4b/events/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30/REPORT.md.</p>
<p><a href="#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30" data-citation-permalink>Permanent event link</a></p>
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
- **Methodology snapshot:** model-baseline-text/2

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### advanced-long-context (long-context-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-fail" style="flex-grow:2"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

**Negative or limited outcomes:** 2 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-lc-retention-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `advanced-lc-retrieval-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### advanced-reasoning (reasoning-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-constraints-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline-text/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>48</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:48"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 50 PASS, 9 FAIL, 1 NOT_EVALUABLE.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 9 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q12` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-metric` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| context | 7 | 1 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 0 | 15 | 14 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 13 | 7 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.40 GiB** (3,653,238,784 bytes).


<a id="atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-30 · RTX 2060 SUPER</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">99.55–99.77 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:99.553490254865%;--plot-width:0.213993790583%"></b><i style="--plot-x:99.767484045448%;--plot-y:25.000000000000%"></i><i style="--plot-x:99.573643761711%;--plot-y:50.000000000000%"></i><i style="--plot-x:99.553490254865%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">93.79–93.88 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:93.787846454344%;--plot-width:0.096218970604%"></b><i style="--plot-x:93.787846454344%;--plot-y:25.000000000000%"></i><i style="--plot-x:93.884065424948%;--plot-y:50.000000000000%"></i><i style="--plot-x:93.849587673877%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-30 · RTX 2060 SUPER</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.07651–0.07736 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.825256100026%;--plot-width:0.042587149801%"></b><i style="--plot-x:3.829350849992%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.867843249827%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.825256100026%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1.893–1.902 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:94.650032099889%;--plot-width:0.440695300131%"></b><i style="--plot-x:94.650032099889%;--plot-y:25.000000000000%"></i><i style="--plot-x:95.090727400020%;--plot-y:50.000000000000%"></i><i style="--plot-x:95.020646249759%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-30 · RTX 2060 SUPER</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">391.7–400 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:19.585860359569%;--plot-width:0.414691379789%"></b><i style="--plot-x:20.000551739358%;--plot-y:25.000000000000%"></i><i style="--plot-x:19.585860359569%;--plot-y:50.000000000000%"></i><i style="--plot-x:19.860565135805%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1,921–1,931 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:96.053978683375%;--plot-width:0.508256728384%"></b><i style="--plot-x:96.562235411759%;--plot-y:25.000000000000%"></i><i style="--plot-x:96.053978683375%;--plot-y:50.000000000000%"></i><i style="--plot-x:96.106940621324%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 99.7674840454478, 99.57364376171121, 99.55349025486517 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 93.78784645434366, 93.88406542494786, 93.84958767387675 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.07658701699983794, 0.07735686499654548, 0.07650512200052617 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 1.8930006419977872, 1.9018145480004023, 1.9004129249951802 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 400.0110347871665, 391.7172071913876, 397.21130271610355 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 1,931.24470823517, 1,921.0795736674993, 1,922.1388124264765 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-repair-supplied-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- advanced-long-context (long-context-advanced/1) advanced from model-baseline-text/2 via capability-witness/2.
- advanced-reasoning (reasoning-advanced/1) advanced from model-baseline-text/2 via capability-witness/2.
- Text Core coverage COMPLETE_WITH_DOCUMENTED_LIMITATIONS: 58 planned capabilities, 58 applicable, 58 measured, 57 definitively scored; 48 PASS, 9 FAIL, 1 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
- Textual tool proxies test text responses only; they do not establish native tool use.
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads.
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE.
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2.

<details>
<summary>LocalMaxxing record (as recorded)</summary>

- Status as recorded: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

</details>

**Context profile:** envelope complete: NO.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/atlantic-lite-4b/events/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30` |
| Model | atlantic-lite-4b |
| Producer (model catalog) | Krummholz AI |
| Tested artifact | atlantic-lite-4b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `532c329d6c9a350a9d67aa46069397276f2c609e3e676bd1d8ba4d519d7f9773` |
| Campaign | `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30` |
| Record date | 2026-12-30 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b13735-fd36a77cf |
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

#### 2026-12-30: Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2)

HUMAN_ACCEPTED

Configuration: Q4_K_M ON: llama.cpp b13735 / RTX 2060 SUPER 8 GB / SM75 CUDA · `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="seven-model-text-core-recovery-2026-12-30">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-30">2026-12-30</time>
<h3><a href="#seven-model-text-core-recovery-2026-12-30">Seven previously blocked local models evaluated through WELP Text Core</a></h3>
<p class="evaluation-condition">Comparison across deployments</p>
<p class="evaluation-condition">Recorded hardware scope: RTX 5070 / CUDA · RTX 2060 SUPER / CUDA · R9700 / Vulkan</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Two batches, seven deployments, 20 accepted sections and 459 replayed identities. Text Core separated measured language capability from native-tool compatibility.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md">Original report</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/affine-i-9b/profiles/affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29/profile.json">Related profile: affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/smolswarm-9b/profiles/smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json">Related profile: smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-27b-1.0/profiles/atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29/profile.json">Related profile: atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/hermes-4-14b/profiles/hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29/profile.json">Related profile: hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/loyal-6gb-ptq1-0/profiles/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30/profile.json">Related profile: loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/mistral-small-3.2-24b-instruct-2506/profiles/mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30/profile.json">Related profile: mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30</a>
</div>
</div>

<details class="publication-citation" id="seven-model-text-core-recovery-2026-12-30-citation">
<summary>Cite this event</summary>
<p data-citation-text>Seven previously blocked local models evaluated through WELP Text Core (2026-12-30). Event: seven-model-text-core-recovery-2026-12-30. Configuration: atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30. Original evidence: https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md.</p>
<p><a href="#seven-model-text-core-recovery-2026-12-30" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Seven previously blocked local models evaluated through WELP Text Core

A tool-history incompatibility can block ordinary Core without telling us whether a model can repair code or follow a long document. These seven new text-only profiles used the same 58 capability definitions under `model-baseline-text/2`. Ordinary native-tool admission was not relaxed. The two text proxies do not establish tool use; native Advanced Tool Use and Agentic are not applicable.

**Seven deployments, 20 finalized sections, 406 baseline capability identities, 14 performance workloads and 459 independently replayed identities.** This is a comparison of accepted runs, not another evaluation or a composite rating.

| Deployment | Text Core | Advanced Coding | Advanced Reasoning | Advanced Long Context |
| --- | --- | --- | --- | --- |
| [Atlantic 27B 1.0](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2) | 55/58 | 3/3 | 3/3 | 2/3 |
| [Loyal 6GB 27B](https://wumbolabs.dev/evaluations/loyal-6gb-ptq1-0/#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30) | 50/58 | 3/3 | Not eligible | 3/3 |
| [Affine-I-9B](https://wumbolabs.dev/evaluations/affine-i-9b/#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29) | 49/58 | 2/3 | 3/3 | Not eligible |
| [Atlantic Lite 4B 1.0](https://wumbolabs.dev/evaluations/atlantic-lite-4b/#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30) | 48/58 | 2/3 | 2/3 | 1/3 |
| [SmolSwarm-9B](https://wumbolabs.dev/evaluations/smolswarm-9b/#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29) | 46/58 | 2/3 | Not eligible | Not eligible |
| [Hermes 4 14B](https://wumbolabs.dev/evaluations/hermes-4-14b/#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29) | 39/58 | 3/3 | Not eligible | Not eligible |
| [Mistral Small 3.2 24B Instruct 2506](https://wumbolabs.dev/evaluations/mistral-small-3-2-24b-instruct-2506/#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30) | 39/58 | 2/3 | Not eligible | Not eligible |

Not eligible means no run, not a failed section. Atlantic Lite recorded 48 passes, nine failures and one valid budget-limited non-answer. Advanced results use Coding /2, Reasoning /1 and Long Context /1. Each workload completed; replay counts identities, not generations.

###### What changes a deployment choice?

- **Atlantic 27B** passed every baseline reasoning and Practical Context check. It missed advanced retention and its three Advanced Coding responses took 72.82 seconds in total. **Loyal** passed all three advanced context checks and completed the coding set in 8.51 seconds, but struggled with factual reliability and reasoning. This is not a controlled compression comparison.
- **Affine** passed all advanced reasoning checks but failed the coding module. **SmolSwarm** responded quickly but failed multi-file repair and passed only 2/6 baseline reasoning checks. **Atlantic Lite** offers more baseline reasoning coverage on a small GPU, at the risk of spending the entire allowance without an answer.
- **Hermes** passed all advanced coding tasks but only one of eight Practical Context checks. **Mistral Small** passed six context checks but neither structured-output task. Their identical baseline totals hide ten wins unique to each.

###### Conditions that limit comparison

Recovery A used WELP v1.10.0 `4a776a1fa9d60844a40da78dc31735af617b9dda`: Q4_K_M throughout. Affine ON and SmolSwarm OFF ran on RTX 5070 CUDA b13810. Atlantic 27B ON and Hermes OFF used R9700 Vulkan b13735. Recovery B used v1.11.1 `ce7023942c2455751e07a302fead63dca6471490`: Loyal PTQ1_0 OFF on RTX 5070 Prism explicit-post CUDA, Atlantic Lite Q4_K_M ON on RTX 2060 SUPER SM75 CUDA b13735, and Mistral Small Q4_K_M with no configurable reasoning on R9700 Vulkan b13735. Both batches used independent blinded GPT-6.3 Astra review with separate 15-case calibration and preserved original judgments.

The 16,384-position slots do not demonstrate 16K useful context. Baseline context inputs spanned 3,052–8,170 rendered tokens across profiles. Different templates, models, quantizations, reasoning controls and hardware rule out a causal ranking. Client totals exclude validation. See the exact deployments above, [Recovery A](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#text-core-recovery-a-comparison-2026-12-29) and [Recovery B](https://wumbolabs.dev/evaluations/loyal-6gb-ptq1-0/#text-core-recovery-b-comparison-2026-12-30) for measured conditions.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-30: Seven previously blocked local models evaluated through WELP Text Core

HUMAN_ACCEPTED

Configuration: Q4_K_M ON: llama.cpp b13735 / RTX 2060 SUPER 8 GB / SM75 CUDA · `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- Performance is deployment-attributed, never model-quality credit. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- advanced-long-context (long-context-advanced/1) advanced from model-baseline-text/2 via capability-witness/2. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- advanced-reasoning (reasoning-advanced/1) advanced from model-baseline-text/2 via capability-witness/2. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- Text Core coverage COMPLETE_WITH_DOCUMENTED_LIMITATIONS: 58 planned capabilities, 58 applicable, 58 measured, 57 definitively scored; 48 PASS, 9 FAIL, 1 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- Textual tool proxies test text responses only; they do not establish native tool use. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M ON: llama.cpp b13735 / RTX 2060 SUPER 8 GB / SM75 CUDA<small>GGUF · Q4_K_M · llama.cpp b13735 (CUDA) · RTX 2060 SUPER · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_K_M ON: llama.cpp b13735 / RTX 2060 SUPER 8 GB / SM75 CUDA.
- Profile identity: `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 33/33 layers on GPU; FP16 K/V; FlashAttention off; reasoning ON; batch/ubatch 512/128; text only, no speculation.
- Artifact (as recorded): krummholz-ai/Atlantic-Lite-4B-1.0; revision d40559f4fb93e3c3eb94a7b696b84535bc97d14f; 2,741,241,664 bytes; SHA-256 532c329d6c9a350a9d67aa46069397276f2c609e3e676bd1d8ba4d519d7f9773
- Artifact revision: d40559f4fb93e3c3eb94a7b696b84535bc97d14f.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13735-fd36a77cf.
- Hardware (as recorded): NVIDIA GeForce RTX 2060 SUPER.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.6, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-lite-4b/profiles/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED
- [Atlantic Lite 4B 1.0: Q4_K_M on RTX 2060 SUPER 8 GB / SM75 CUDA (Text Core /2) (2026-12-30)](/evaluations/atlantic-lite-4b#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M ON: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>Q4_K_M · llama.cpp (CUDA) b13810 · RTX 5070 · 1 event</small></summary>

- Full profile name: Q4_K_M ON: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 34/34 GPU layers; FP16 K/V; FlashAttention; reasoning ON; text only; no speculative decoding.
- Artifact (as recorded): ggufvault/Affine-I-9B-GGUF; revision 2a758b82360ac2be6282dec0d53aeac972b7dd44; 6435907520 bytes; SHA-256 a0144a66cc2de0ffba4d6c6c6bb7c496b44ca64ae8850c54452edd7a3b686705
- Runtime (as recorded): llama.cpp (CUDA) b13810-2bbde6cd123cb9e344cb7fe4f58746c7f28a204d.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/affine-i-9b/profiles/affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>Q4_K_M · llama.cpp (CUDA) b13810 · RTX 5070 · 1 event</small></summary>

- Full profile name: Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 33/33 GPU layers; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding.
- Artifact (as recorded): HuggingFaceSwarms/SmolSwarm-9B-GGUF; revision 610fb7db8056e97f54ee9ade9e97d038504cda4b; 5680522464 bytes; SHA-256 325e01002d8832098c6ef927afe2831ef1dc217112c166993389a0975ed84a10
- Runtime (as recorded): llama.cpp (CUDA) b13810-2bbde6cd123cb9e344cb7fe4f58746c7f28a204d.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/smolswarm-9b/profiles/smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M ON: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan<small>Q4_K_M · llama.cpp (Vulkan) b13735 · AI PRO R9700 · 1 event</small></summary>

- Full profile name: Q4_K_M ON: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 65/65 GPU layers; FP16 K/V; FlashAttention; reasoning ON; text only; no speculative decoding.
- Artifact (as recorded): krummholz-ai/Atlantic-27B-1.0; revision fd6e8a2256c65a495e4ebd3d65afbe81ca03cae6; 16742036608 bytes; SHA-256 8f5463ae133189ba8f045c0460bff233ed5dc02a872126504877f9eec401b79b
- Runtime (as recorded): llama.cpp (Vulkan) b13735-fd36a77cf9f29abaabf0ab43dbd0667110077e15.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-27b-1.0/profiles/atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M OFF: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan<small>Q4_K_M · llama.cpp (Vulkan) b13735 · AI PRO R9700 · 1 event</small></summary>

- Full profile name: Q4_K_M OFF: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 41/41 GPU layers; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding.
- Artifact (as recorded): bartowski/NousResearch_Hermes-4-14B-GGUF; revision 0693c8f45031215d6734406947e6b43d1b3ee0de; 9001753536 bytes; SHA-256 7ad9be1e446e3da0c149fdf55284c90be666d3e13c6e2581587853f4f9538073
- Runtime (as recorded): llama.cpp (Vulkan) b13735-fd36a77cf9f29abaabf0ab43dbd0667110077e15.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/hermes-4-14b/profiles/hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>PTQ1_0 OFF: PrismML-Eng/llama.cpp 751851b explicit-post / RTX 5070 12 GB / CUDA<small>PTQ1_0 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · RTX 5070 · 1 event</small></summary>

- Full profile name: PTQ1_0 OFF: PrismML-Eng/llama.cpp 751851b explicit-post / RTX 5070 12 GB / CUDA.
- Profile identity: `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 66/66 layers on GPU; FP16 K/V; FlashAttention on; reasoning OFF; batch/ubatch 512/128; text only, no speculation.
- Artifact (as recorded): DogukanUrker/loyal-6gb-PTQ1_0-GGUF; revision 465a0e4947a13f3f5fbd6846e4fe088518c71371; 6,353,893,920 bytes; SHA-256 350af85d2483e14f279d8bbfea94410ee0c0885eccc8be9ffc96e1843daee687
- Runtime (as recorded): PrismML-Eng/llama.cpp (CUDA, explicit-post) Prism explicit-post 751851bfd6e0cb217eadcb5d086b5affc391db66.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/loyal-6gb-ptq1-0/profiles/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M NOT_CONFIGURABLE: llama.cpp b13735 / Radeon AI PRO R9700 32 GB / Vulkan<small>Q4_K_M · llama.cpp (Vulkan) b13735 · Radeon AI PRO R9700 · 1 event</small></summary>

- Full profile name: Q4_K_M NOT_CONFIGURABLE: llama.cpp b13735 / Radeon AI PRO R9700 32 GB / Vulkan.
- Profile identity: `mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 41/41 layers on GPU; FP16 K/V; FlashAttention on; reasoning NOT_CONFIGURABLE; batch/ubatch 512/128; text only, no speculation.
- Artifact (as recorded): bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF; revision b3592d09be469bedab6be51f577824b3b6b76ba1; 14,333,915,264 bytes; SHA-256 80f5bda68f156f12650ca03a0a2dbfae06a215ac41caa773b8631a479f82415e
- Runtime (as recorded): llama.cpp (Vulkan) b13735-fd36a77cf9f29abaabf0ab43dbd0667110077e15.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/mistral-small-3.2-24b-instruct-2506/profiles/mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30/profile.json)

Events on this configuration:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-lite-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-30 Advanced Long Context + Advanced Reasoning + Text Core + Advanced Coding</summary>

- Campaign: `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30`
- Export disposition: WEBSITE_READY; publication date 2026-12-30
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/atlantic-lite-4b/events/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact Atlantic Lite 4B 1.0 Q4_K_M Text Core deployment, both performance workloads and all earned sections, including original negatives, applicable budget limits and measurement limitations. Blinded review and independent replay verified. No native tool or deployment approval.
- Review source SHA-256: `940964fbc952318fd99caa11b458decf2c6076b6203c8ad722e15d5323f01f1d`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `2702566a6ab928c50d9358700228e2b383c0696ec5d18bb6df5fb05d8362f905` |
| advanced-reasoning | `829aa0f000649c5aaa4086af36831a2b2ad699771a6cd27cd37277f933c17811` |
| baseline | `4c0f6130707f0edcbf14d7dc06898c6a7b8e82a891e004f82c41f3cbb9b8d263` |
| coding | `07838f09871842e4174a0ca4d163e0b9b86a9f62f73895406d1d7ae026fd2b62` |

- Artifact revision: d40559f4fb93e3c3eb94a7b696b84535bc97d14f
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-30`, event_id `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30`, event_type `welp-recharacterization`, model_id `atlantic-lite-4b`, profile_id `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30`
- Export source pin: repository-cache WumboLabs/evaluations @ `b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571` path models/atlantic-lite-4b/events/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30/website-publication.json sha256 `5d907992c8b6351c03e6395a1f71367f837b0af2b3b3c65a355f7a449eefbe97`

<p><small>Historical publication provenance note (as recorded): WELP v1.11.1, Text Core /2 and earned Advanced sections.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Recovery B: coding, context and response costs on three GPUs (2026-12-30)](/evaluations/loyal-6gb-ptq1-0#text-core-recovery-b-comparison-2026-12-30): Atlantic Lite 4B 1.0: 48/58 Text Core; 2/3 Advanced Coding. One baseline result was budget-limited. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/text-core-recovery-b-comparison-2026-12-30/REPORT.md)
