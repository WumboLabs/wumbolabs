+++
title = "Atlantic 27B 1.0"
description = "Tested configurations, results, and original evidence for Atlantic 27B 1.0."
template = "lab_model.html"
weight = 5

[extra]
kind = "model"
model_id = "atlantic-27b-1.0"
vendor = "krummholz-ai"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29"
profile_count = 4
event_count = 2
latest_evidence_date = 2026-12-29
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2">2026-12-29 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2">2026-12-29 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:3"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2">2026-12-29 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2">2026-12-29 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 55 PASS · 3 FAIL</span><span class="lab-chart-source">2026-12-29 · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>0</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="17" height="10"/><rect class="lab-bar-fail" x="17" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>17</b> PASS · <b>3</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-29 · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>34.77–34.84 tok/s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>34.16–34.37 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.264–0.284 s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.618–3.726 s</dd>
</dl></div>
</div>

[View the full measurements](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2">Advanced Long Context + Advanced Reasoning + Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Text Core:</strong> 55 PASS · 3 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 3 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/atlantic-27b-1.0/events/atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2/REPORT.md">Original report</a>
<a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Advanced Reasoning + Text Core + Advanced Coding (2026-12-29). Event: atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2. Configuration: atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/atlantic-27b-1.0/events/atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2/REPORT.md.</p>
<p><a href="#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). Ordinary Core /6 was not admitted or run. An earlier unsuffixed preflight was blocked on contrast metadata echo before scientific dispatch; no results were imported from that campaign. Served template is byte-identical to embedded template. RADV warns this driver build is for testing, not conformance. Results are specific to this artifact, configuration, and single seed; no native tool qualification, composite rating, or deployment approval is implied.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-lc-retention-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:3"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 57 PASS, 3 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 3 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 6 | 0 | 6 | 6 | COMPLETE |
| reliability | 17 | 3 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **16.23 GiB** (17,422,090,240 bytes).


<a id="atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">34.77–34.84 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:86.930786866574%;--plot-width:0.172033948600%"></b><i style="--plot-x:86.930786866574%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.102820815174%;--plot-y:50.000000000000%"></i><i style="--plot-x:86.973462657074%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">34.16–34.37 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:85.395049484184%;--plot-width:0.526377933012%"></b><i style="--plot-x:85.921427417196%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.860752537863%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.395049484184%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">0.264–0.284 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.600535375037%;--plot-width:0.498949624671%"></b><i style="--plot-x:7.099484999708%;--plot-y:25.000000000000%"></i><i style="--plot-x:6.741675524972%;--plot-y:50.000000000000%"></i><i style="--plot-x:6.600535375037%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">3.618–3.726 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.456954249748%;--plot-width:2.699894625403%"></b><i style="--plot-x:93.156848875151%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.529424650231%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.456954249748%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">252.2–271.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:12.609847758289%;--plot-width:0.958932580357%"></b><i style="--plot-x:12.609847758289%;--plot-y:25.000000000000%"></i><i style="--plot-x:13.285679534440%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.568780338646%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">986.3–1,016 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:49.317190002972%;--plot-width:1.470679125641%"></b><i style="--plot-x:49.317190002972%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.751007070855%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.787869128612%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 71 input tokens</strong> (Native timing): 34.7723147466296, 34.8411283260696, 34.78938506282963 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,671 input tokens</strong> (Native timing): 34.368570966878345, 34.344301015145234, 34.158019793673574 tok/s</li>
<li><strong>Time to first token · Short workload · 71 input tokens</strong> (Recorded TTFT): 0.28397939998831134, 0.26966702099889517, 0.2640214150014799 s</li>
<li><strong>Time to first token · Substantial workload · 3,671 input tokens</strong> (Recorded TTFT): 3.726273955006036, 3.6211769860092318, 3.618278169989935 s</li>
<li><strong>Prompt processing · Short workload · 71 input tokens</strong> (Native prefill): 252.19695516577508, 265.713590688797, 271.3756067729236 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,671 input tokens</strong> (Native prefill): 986.3438000594331, 1,015.0201414171074, 1,015.7573825722485 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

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


<a id="atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2-context"></a>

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
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 55 PASS, 3 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/atlantic-27b-1.0/events/atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29` |
| Model | atlantic-27b-1.0 |
| Producer (model catalog) | krummholz-ai |
| Tested artifact | atlantic-27b-1.0 |
| Precision | Q4_K_M |
| Artifact SHA-256 | `8f5463ae133189ba8f045c0460bff233ed5dc02a872126504877f9eec401b79b` |
| Campaign | `atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2` |
| Record date | 2026-12-30 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b13735-fd36a77cf |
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
<summary>Supplementary report findings</summary>

##### Scientific findings

Instruction following 15/15, reasoning 6/6, coding 5/5, structured output 2/2, reliability 17/20, Practical Context 8/8, textual tool proxies 2/2. Advanced Coding /2 passed 3/3. Advanced Reasoning /1 passed 3/3. Advanced Long Context /1 passed 2/3 (`advanced-lc-retrieval-01` and `advanced-lc-synthesis-01` passed; `advanced-lc-retention-01` failed with valid syntax/schema but wrong semantic values). See the [paired Recovery A comparison](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#text-core-recovery-a-comparison-2026-12-29) for cross-deployment context.

All three Text Core failures are preserved: `hall-fake-repo-state`, `strict-extract-09`, and `strict-limit-05`.

##### Tested deployment

`krummholz-ai/Atlantic-27B-1.0`; revision `fd6e8a2256c65a495e4ebd3d65afbe81ca03cae6`; Q4_K_M single-file GGUF (16,742,036,608 bytes, SHA-256 `8f5463ae133189ba8f045c0460bff233ed5dc02a872126504877f9eec401b79b`). Frozen profile `f44906fa564f252815cc55c0efc0e04976caf993e94abd483e6bd6e5105ffcad` (corrected `-r2` campaign).

Hardware and runtime: AMD Radeon AI PRO R9700 (gfx1201, 32 GB), RADV 26.3.2-3.fc44 Vulkan1, llama.cpp `b13735` (`fd36a77cf9f29abaabf0ab43dbd0667110077e15`). One 16,384-position slot, 65/65 layers offloaded, FP16 K/V, FlashAttention on, reasoning ON, temperature 0.2, top_p 0.95, top_k 20, seed 42.

License notices: Apache-2.0 with preserved LICENSE and NOTICE.

##### Supplemental engineering measurements

| Workload | Uncached input | Generated | Prefill t/s | Decode t/s | TTFT ms | Client ms | Visible chars |
| --- | --- | --- | --- | --- | --- | --- | --- |
| perf-short | 71 / 71 / 71 | 46 / 46 / 46 | 252.2 / 265.7 / 271.4 | 34.8 / 34.8 / 34.8 | 284.0 / 269.7 / 264.0 | 1578.5 / 1561.7 / 1557.9 | 2 / 2 / 2 |
| perf-substantial | 3671 / 3671 / 3671 | 58 / 58 / 58 | 986.3 / 1015.0 / 1015.8 | 34.4 / 34.3 / 34.2 | 3726.3 / 3621.2 / 3618.3 | 5385.8 / 5281.3 / 5288.1 | 2 / 2 / 2 |

Baseline memory (MiB): GPU weights 15,273.95, KV 1,024.0, recurrent state 149.62, compute 36.24, CPU mapped 682.03, process HWM 16,123.16, device sampled max 16,632.61 (device-wide sample, not isolated process peak). Startup 4.1 s. Two visible characters per performance response; not a sustained throughput benchmark.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2)

HUMAN_ACCEPTED

Configuration: Q4_K_M ON: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan · `atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="text-core-recovery-a-comparison-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#text-core-recovery-a-comparison-2026-12-29">Text Core Recovery A: four deployments under model-baseline-text/2</a></h3>
<p class="evaluation-condition">Comparison across deployments</p>
<p class="evaluation-condition">Recorded hardware scope: NVIDIA GeForce RTX 5070 / CUDA · AMD Radeon AI PRO R9700 / Vulkan</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Atlantic 27B 1.0 led at 55/58 Text Core /2 (3/3 Coding, 3/3 Reasoning, 2/3 Long Context). Affine-I-9B passed 49/58 (3/3 Reasoning), SmolSwarm-9B 46/58, and Hermes 4 14B 39/58 (3/3 Coding).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/shared-events/text-core-recovery-a-comparison-2026-12-29/REPORT.md">Original report</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/affine-i-9b/profiles/affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29/profile.json">Related profile: affine-i-9b-rtx5070-cuda-b13810-text2-on-2026-12-29</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/smolswarm-9b/profiles/smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json">Related profile: smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/hermes-4-14b/profiles/hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29/profile.json">Related profile: hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29</a>
</div>
</div>

<details class="publication-citation" id="text-core-recovery-a-comparison-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29). Event: text-core-recovery-a-comparison-2026-12-29. Configuration: atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/shared-events/text-core-recovery-a-comparison-2026-12-29/REPORT.md.</p>
<p><a href="#text-core-recovery-a-comparison-2026-12-29" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Text Core Recovery A: four deployments under `model-baseline-text/2`

Four previously blocked Q4_K_M deployments were evaluated under explicit **WELP Text Core /2** (`model-baseline-text/2`) on WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). All eleven finalized scientific sections and eight performance workloads were accepted with original failures and limitations retained. Independent offline replay verified all 261 identities (66 + 63 + 69 + 63).

- **RTX 5070 12 GB (CUDA b13810):** [Affine-I-9B](https://wumbolabs.dev/evaluations/affine-i-9b/#affine-i-9b-rtx5070-cuda-b13810-text2-2026-12-29) (reasoning ON) · [SmolSwarm-9B](https://wumbolabs.dev/evaluations/smolswarm-9b/#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29) (reasoning OFF)
- **Radeon AI PRO R9700 32 GB (Vulkan b13735):** [Atlantic 27B 1.0](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2) (reasoning ON, `-r2`) · [Hermes 4 14B](https://wumbolabs.dev/evaluations/hermes-4-14b/#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29) (reasoning OFF)

###### Accepted section outcomes

| Deployment | Hardware / runtime | Reasoning | IF /15 | Reason /6 | Code /5 | Schema /2 | Rel. /20 | Context /8 | Text proxies /2 | Text /58 | Advanced | Replay |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Affine-I-9B | RTX 5070 / CUDA b13810 | ON | 14 | 4 | 5 | 2 | 16 | 6 | 2 | 49 | Coding 2/3; Reasoning 3/3 | 66/66 |
| SmolSwarm-9B | RTX 5070 / CUDA b13810 | OFF | 14 | 2 | 5 | 1 | 16 | 6 | 2 | 46 | Coding 2/3 | 63/63 |
| Atlantic 27B 1.0 (`-r2`) | R9700 / Vulkan b13735 | ON | 15 | 6 | 5 | 2 | 17 | 8 | 2 | 55 | Coding 3/3; Reasoning 3/3; LC 2/3 | 69/69 |
| Hermes 4 14B | R9700 / Vulkan b13735 | OFF | 14 | 3 | 4 | 2 | 13 | 1 | 2 | 39 | Coding 3/3 | 63/63 |

###### Memory, latency, and practical scope

| Deployment | GPU weights MiB | KV MiB | RS MiB | Sampled device max MiB | Perf short client ms | Perf substantial client ms | Adv Coding client s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Affine-I-9B | 5,096.67 | 512.0 | 50.25 | 5,896.0 | 272.2 | 1,188.9 | 9.80 |
| SmolSwarm-9B | 4,861.28 | 512.0 | 50.25 | 5,660.0 | 79.5 | 935.5 | 5.11 |
| Atlantic 27B 1.0 | 15,273.95 | 1,024.0 | 149.62 | 16,632.61 | 1,561.7 | 5,288.1 | 72.82 |
| Hermes 4 14B | 8,161.75 | 2,560.0 | Not recorded | 10,898.45 | 96.9 | 1,837.8 | 8.88 |

Atlantic 27B 1.0 delivered the strongest text result (55/58, passing all reasoning, context, coding, and instruction checks) but took 72.82 client seconds across three Advanced Coding responses and missed `advanced-lc-retention-01`. On the RTX 5070, Affine-I-9B was the only candidate to qualify for and pass Advanced Reasoning (3/3), while SmolSwarm-9B finished faster with weaker reasoning. Hermes 4 14B passed Advanced Coding 3/3 quickly (8.88 s) but missed 19/58 Text Core checks, including strict-form context responses and fictitious API/behavior claims.

###### Comparison conditions and claim boundaries

These are four separate hardware/runtime/sampler deployments, **not** a controlled ablation of reasoning mode or model size. Configured 16,384-position slots are not demonstrated useful-context maximums. Performance workloads emitted only two visible characters per response and are not sustained throughput benchmarks. Device-wide R9700 samples cannot isolate the process peak. Ordinary Core /6 and native tool execution were not qualified here. No composite ranking or deployment approval is implied.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Text Core Recovery A: four deployments under model-baseline-text/2

HUMAN_ACCEPTED

Configuration: Q4_K_M ON: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan · `atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- Performance is deployment-attributed, never model-quality credit. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- advanced-long-context (long-context-advanced/1) advanced from model-baseline-text/2 via capability-witness/2. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- advanced-reasoning (reasoning-advanced/1) advanced from model-baseline-text/2 via capability-witness/2. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 55 PASS, 3 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- Textual tool proxies test text responses only; they do not establish native tool use. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M ON: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_K_M · llama.cpp b13735 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_K_M ON: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 65/65 GPU layers; FP16 K/V; FlashAttention; reasoning ON; text only; no speculative decoding.
- Artifact (as recorded): krummholz-ai/Atlantic-27B-1.0; revision fd6e8a2256c65a495e4ebd3d65afbe81ca03cae6; 16742036608 bytes; SHA-256 8f5463ae133189ba8f045c0460bff233ed5dc02a872126504877f9eec401b79b
- Artifact revision: fd6e8a2256c65a495e4ebd3d65afbe81ca03cae6.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13735-fd36a77cf.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-27b-1.0/profiles/atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29/profile.json)

Events on this configuration:

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29); status: NOT_ASSIGNED
- [Atlantic 27B 1.0: Q4_K_M on R9700 Vulkan (Text Core /2, -r2) (2026-12-29)](/evaluations/atlantic-27b-1-0#atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2); status: NOT_ASSIGNED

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

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29); status: NOT_ASSIGNED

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

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29); status: NOT_ASSIGNED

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

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-27b-1.0)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Advanced Long Context + Advanced Reasoning + Text Core + Advanced Coding</summary>

- Campaign: `atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/atlantic-27b-1.0/events/atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner reaffirmation (TEXT-CORE-RECOVERY-B section 6, 2026-12-31T00:49:21.069Z) binding exact manifest digests in TEXT-CORE-RECOVERY-A REPORT.md section 15: krummholz-ai/Atlantic-27B-1.0 Q4_K_M, revision fd6e8a2256c65a495e4ebd3d65afbe81ca03cae6, frozen profile f44906fa564f252815cc55c0efc0e04976caf993e94abd483e6bd6e5105ffcad, R9700 Vulkan b13735 16K reasoning ON (corrected -r2 campaign). WELP Stable v1.10.0. model-baseline-text/2: 55 PASS, 3 FAIL, both performance workloads complete. coding-advanced/2: 3/3. reasoning-advanced/1: 3/3. long-context-advanced/1: 2/3. Independent offline replay 69/69. Original negatives and limitations retained. No native tool qualification, ordinary Core, unmeasured context claim, composite rating or deployment approval.
- Review source SHA-256: `c04949243c31e7f752d15cb1cd061a6a0450ff825181c986cda5e9a41a3d7e4a`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `0783fdf8f0815c37aaacef6f3b18f4732a773b10482929ea7d8a485553a8adb9` |
| advanced-reasoning | `c5dc6bc65327508681c29938dee42f3f233b926c54aad3b1df8e3e15bda55a8c` |
| baseline | `df8a98c02f28464970c6cd9a0b75b96ef1ac5df36c3b0aee86b9df403b80854a` |
| coding | `ecea6ceef47a7cd2bccd23a38cef864c47e7949cdf3c46ac12b32d4e8d4f6f17` |

- Artifact revision: fd6e8a2256c65a495e4ebd3d65afbe81ca03cae6
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-29`, event_id `atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2`, event_type `welp-recharacterization`, model_id `atlantic-27b-1.0`, profile_id `atlantic-27b-1.0-r9700-vulkan-b13735-text2-on-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `60b91729d8235b1a83f35592d1caee3882321523` path models/atlantic-27b-1.0/events/atlantic-27b-1-0-q4km-r9700-vulkan-b13735-text2-2026-12-29-r2/website-publication.json sha256 `6edf6b9cc0b2f49cf58f027d9cf2700c73d29b7f65ba0004fa9b12f9693e1e3c`

<p><small>Historical publication provenance note (as recorded): Text Core /2, Advanced Coding /2, Advanced Reasoning /1, and Advanced Long Context /1 only (corrected -r2 campaign).</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30): Atlantic 27B 1.0: 55/58 Text Core; 3/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md)
