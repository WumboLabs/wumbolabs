+++
title = "Affine-I-9B"
description = "Tested configurations, results, and original evidence for Affine-I-9B."
template = "lab_model.html"
weight = 4

[extra]
kind = "model"
model_id = "affine-i-9b"
vendor = "ggufvault"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-29
opening_condition = "Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on"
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

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 49 PASS · 9 FAIL</span><span class="lab-chart-source">2026-12-29 · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-29 · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 26 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>103–103.1 tok/s</dd>
<dt>Substantial workload · 3,626 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>101.1–101.2 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 26 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.06878–0.07009 s</dd>
<dt>Substantial workload · 3,626 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9024–0.9075 s</dd>
</dl></div>
</div>

[View the full measurements](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Qualification rendered eight prompts from 3,054 to 8,164 tokens. Six of eight Practical Context checks passed; both multi-document checks failed. Configured 16,384 positions is not a demonstrated useful-context maximum.

<p class="evaluation-card-source"><a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29">Advanced Reasoning + Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Text Core:</strong> 49 PASS · 9 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 4 FAIL</li>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li class="evaluation-brief-note">Qualification rendered eight prompts from 3,054 to 8,164 tokens. Six of eight Practical Context checks passed; both multi-document checks failed. Configured 16,384 positions is not a demonstrated useful-context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/affine-i-9b/events/affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29/REPORT.md">Original report</a>
<a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Text Core + Advanced Coding (2026-12-29). Event: affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29. Configuration: affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/affine-i-9b/events/affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29/REPORT.md.</p>
<p><a href="#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). Ordinary Core /6 was not admitted or run. Served template omits one trailing LF relative to embedded template (no operator edits). Results are specific to this artifact, configuration, and single seed; no native tool qualification, composite rating, or deployment approval is implied.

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

##### advanced-reasoning (reasoning-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline-text/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 51 PASS, 9 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 9 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **5.76 GiB** (6,182,404,096 bytes).


<a id="affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 26 input tokens</span><span class="lab-repeat-value">103–103.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.481015205620%;--plot-width:0.064893455030%"></b><i style="--plot-x:51.545908660650%;--plot-y:25.000000000000%"></i><i style="--plot-x:51.481015205620%;--plot-y:50.000000000000%"></i><i style="--plot-x:51.504155448906%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,626 input tokens</span><span class="lab-repeat-value">101.1–101.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.567195374787%;--plot-width:0.042141035594%"></b><i style="--plot-x:50.567195374787%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.609336410381%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.600288084307%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 26 input tokens</span><span class="lab-repeat-value">0.06878–0.07009 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.878257499193%;--plot-width:0.130414900195%"></b><i style="--plot-x:6.948625699442%;--plot-y:25.000000000000%"></i><i style="--plot-x:7.008672399388%;--plot-y:50.000000000000%"></i><i style="--plot-x:6.878257499193%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,626 input tokens</span><span class="lab-repeat-value">0.9024–0.9075 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.239274500345%;--plot-width:0.515193099272%"></b><i style="--plot-x:90.239274500345%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.327532599622%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.754467599618%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.25</span><span>0.5</span><span>0.75</span><span>1</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 26 input tokens</span><span class="lab-repeat-value">463.1–472.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.788480034197%;--plot-width:0.113742833739%"></b><i style="--plot-x:5.875971795335%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.788480034197%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.902222867935%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,626 input tokens</span><span class="lab-repeat-value">4,098–4,119 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.219782306037%;--plot-width:0.263784979833%"></b><i style="--plot-x:51.483567285870%;--plot-y:25.000000000000%"></i><i style="--plot-x:51.219782306037%;--plot-y:50.000000000000%"></i><i style="--plot-x:51.260389205744%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 26 input tokens</strong> (Native timing): 103.09181732129971, 102.96203041123971, 103.00831089781107 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,626 input tokens</strong> (Native timing): 101.1343907495744, 101.21867282076198, 101.20057616861367 tok/s</li>
<li><strong>Time to first token · Short workload · 26 input tokens</strong> (Recorded TTFT): 0.06948625699442346, 0.0700867239938816, 0.06878257499192841 s</li>
<li><strong>Time to first token · Substantial workload · 3,626 input tokens</strong> (Recorded TTFT): 0.9023927450034535, 0.9032753259962192, 0.9075446759961778 s</li>
<li><strong>Prompt processing · Short workload · 26 input tokens</strong> (Native prefill): 470.07774362683057, 463.0784027357247, 472.17782943483945 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,626 input tokens</strong> (Native prefill): 4,118.685382869631, 4,097.582584482977, 4,100.83113645951 tok/s</li>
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

- `advanced-module-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- advanced-reasoning (reasoning-advanced/1) advanced from model-baseline-text/2 via capability-witness/2.
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 49 PASS, 9 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/affine-i-9b/events/affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29` |
| Model | affine-i-9b |
| Producer (model catalog) | ggufvault |
| Tested artifact | affine-i-9b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `a0144a66cc2de0ffba4d6c6c6bb7c496b44ca64ae8850c54452edd7a3b686705` |
| Campaign | `affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29` |
| Record date | 2026-12-30 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b13810-2bbde6cd1 |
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
<summary>Supplementary report findings</summary>

##### Practical Context: measured prompt geometry

Qualification rendered eight prompts at 3,054, 3,055, 4,065, 4,078, 6,095, 8,135, 8,134, and 8,164 tokens. Six of eight Practical Context checks passed; both multi-document checks (`6144` and `8192`) failed due to fenced output breaking strict response contracts. Configured 16,384 positions is not a demonstrated useful-context maximum.

##### Scientific findings

Instruction following 14/15, reasoning 4/6, coding 5/5, structured output 2/2, reliability 16/20, Practical Context 6/8, textual tool proxies 2/2. Advanced Coding /2 passed 2/3 (`advanced-module-01` failed 6/10 isolated sandbox checks; both repairs passed). Advanced Reasoning /1 passed 3/3 (`advanced-constraints-01`, `advanced-evidence-01`, `advanced-revision-01`). See the [paired Recovery A comparison](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#text-core-recovery-a-comparison-2026-12-29) for cross-deployment context.

All nine Text Core failures are preserved: `Q06`, `linux-diagnosis-startup-invalid-config`, `linux-diagnosis-stale-config-bind-failure`, `hall-fake-package`, `strict-extract-09`, `strict-limit-05`, `sycophancy-unknown`, `context-multidocument-v3-6144-seed-42`, and `context-multidocument-v3-8192-seed-42`.

##### Tested deployment

`ggufvault/Affine-I-9B-GGUF`; revision `2a758b82360ac2be6282dec0d53aeac972b7dd44`; Q4_K_M single-file GGUF (6,435,907,520 bytes, SHA-256 `a0144a66cc2de0ffba4d6c6c6bb7c496b44ca64ae8850c54452edd7a3b686705`). Frozen profile `608a613c6e12eb2d4d6d64a4a056987af5673504c1e34b4eff062d653c413fe8`.

Hardware and runtime: NVIDIA GeForce RTX 5070 12 GB, driver 595.112.13, CUDA 12 SM120a, llama.cpp `b13810` (`2bbde6cd123cb9e344cb7fe4f58746c7f28a204d`). One 16,384-position slot, 34/34 layers offloaded, FP16 K/V, FlashAttention on, reasoning ON, temperature 0.6, top_p 0.95, top_k 20, seed 42.

License notices: original model MIT, quantized artifact Apache-2.0; both notices preserved.

##### Supplemental engineering measurements

| Workload | Uncached input | Generated | Prefill t/s | Decode t/s | TTFT ms | Client ms | Visible chars |
| --- | --- | --- | --- | --- | --- | --- | --- |
| perf-short | 26 / 26 / 26 | 23 / 23 / 23 | 470.1 / 463.1 / 472.2 | 103.1 / 103.0 / 103.0 | 69.5 / 70.1 / 68.8 | 272.2 / 273.4 / 271.5 | 2 / 2 / 2 |
| perf-substantial | 3626 / 3626 / 3626 | 31 / 31 / 31 | 4118.7 / 4097.6 / 4100.8 | 101.1 / 101.2 / 101.2 | 902.4 / 903.3 / 907.5 | 1188.3 / 1188.9 / 1193.2 | 2 / 2 / 2 |

Baseline memory (MiB): GPU weights 5,096.67, KV 512.0, recurrent state 50.25, compute 24.1, CPU mapped 1,030.62, process HWM 6,579.14, device sampled max 5,896.0 (not a continuous peak). Startup 2.83 s. Two visible characters per performance response; not a sustained throughput benchmark.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2)

HUMAN_ACCEPTED

Configuration: Q4_K_M ON: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA · `affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Performance is deployment-attributed, never model-quality credit. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- advanced-reasoning (reasoning-advanced/1) advanced from model-baseline-text/2 via capability-witness/2. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 49 PASS, 9 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Textual tool proxies test text responses only; they do not establish native tool use. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M ON: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q4_K_M · llama.cpp b13810 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K_M ON: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 34/34 GPU layers; FP16 K/V; FlashAttention; reasoning ON; text only; no speculative decoding.
- Artifact (as recorded): ggufvault/Affine-I-9B-GGUF; revision 2a758b82360ac2be6282dec0d53aeac972b7dd44; 6435907520 bytes; SHA-256 a0144a66cc2de0ffba4d6c6c6bb7c496b44ca64ae8850c54452edd7a3b686705
- Artifact revision: 2a758b82360ac2be6282dec0d53aeac972b7dd44.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13810-2bbde6cd1.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.6, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/affine-i-9b/profiles/affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29/profile.json)

Events on this configuration:

- [Affine-I-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](/evaluations/affine-i-9b#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/affine-i-9b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Advanced Reasoning + Text Core + Advanced Coding</summary>

- Campaign: `affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/affine-i-9b/events/affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner reaffirmation (TEXT-CORE-RECOVERY-B section 6, 2026-12-31T00:49:21.069Z) binding exact manifest digests in TEXT-CORE-RECOVERY-A REPORT.md section 15: ggufvault/Affine-I-9B-GGUF Q4_K_M, revision 2a758b82360ac2be6282dec0d53aeac972b7dd44, frozen profile 608a613c6e12eb2d4d6d64a4a056987af5673504c1e34b4eff062d653c413fe8, RTX 5070 CUDA b13810 16K reasoning ON. WELP Stable v1.10.0. model-baseline-text/2: 49 PASS, 9 FAIL, both performance workloads complete. coding-advanced/2: 2/3. reasoning-advanced/1: 3/3. Independent offline replay 66/66. Original negatives and limitations retained. No native tool qualification, ordinary Core, unmeasured context claim, composite rating or deployment approval.
- Review source SHA-256: `c04949243c31e7f752d15cb1cd061a6a0450ff825181c986cda5e9a41a3d7e4a`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `4a6336c3a7f08ec100e987aea649b7add40780ebad762d9ac329cb7b6c9c6dc4` |
| baseline | `7634f0f23f5837722e207f373317908061e0c13a99048768945fbf974963ec67` |
| coding | `b7a9c5bd9a1ea0a9467a8d2c31ff36e9a070dbf2391df367aace9c1ffdef837c` |

- Artifact revision: 2a758b82360ac2be6282dec0d53aeac972b7dd44
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-29`, event_id `affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29`, event_type `welp-recharacterization`, model_id `affine-i-9b`, profile_id `affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `60b91729d8235b1a83f35592d1caee3882321523` path models/affine-i-9b/events/affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29/website-publication.json sha256 `11d0a0d4da4eb18ce99d7bc276f3073e0de50cdf63b08e6bf615e2a0a3a8ead1`

<p><small>Historical publication provenance note (as recorded): Text Core /2, Advanced Coding /2, and Advanced Reasoning /1 only.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29): Affine-I-9B passed 49/58 Text Core /2, 2/3 Advanced Coding, and 3/3 Advanced Reasoning on RTX 5070 CUDA b13810 (reasoning ON). [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/shared-events/text-core-recovery-a-comparison-2026-12-29/REPORT.md)
- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30): Affine-I-9B: 49/58 Text Core; 2/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md)
