+++
title = "Mistral Small 3.2 24B Instruct 2506"
description = "Tested configurations, results, and original evidence for Mistral Small 3.2 24B Instruct 2506."
template = "lab_model.html"
weight = 3

[extra]
kind = "model"
model_id = "mistral-small-3.2-24b-instruct-2506"
vendor = "Mistral AI / bartowski"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-30
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable"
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

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>39</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:39"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 39 PASS · 19 FAIL</span><span class="lab-chart-source">2026-12-30 · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>3</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>2</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-30 · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 526 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>40.72–41.02 tok/s</dd>
<dt>Substantial workload · 4,366 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>39.02–39.13 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 526 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.4348–0.4358 s</dd>
<dt>Substantial workload · 4,366 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.352–3.392 s</dd>
</dl></div>
</div>

[View the full measurements](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Practical Context 6/8, with 3,054–8,160 rendered tokens. Configured capacity is not a demonstrated useful maximum. Report erratum: the list marked sorted places 8,135 before 8,134. Both measurements are correct.

<p class="evaluation-card-source"><a href="#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30">2026-12-30 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-30">2026-12-30</time>
<h3><a href="#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30">Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Text Core:</strong> 39 PASS · 19 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Context 2 FAIL · Instruction following 3 FAIL · Reasoning 4 FAIL · Reliability 6 FAIL · Structured output 2 FAIL · Textual tool proxies 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li class="evaluation-brief-note">Practical Context 6/8, with 3,054–8,160 rendered tokens. Configured capacity is not a demonstrated useful maximum. Report erratum: the list marked sorted places 8,135 before 8,134. Both measurements are correct.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/mistral-small-3.2-24b-instruct-2506/events/mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30/REPORT.md">Original report</a>
<a href="#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30-citation">
<summary>Cite this event</summary>
<p data-citation-text>Text Core + Advanced Coding (2026-12-30). Event: mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30. Configuration: mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30. Original evidence: https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/mistral-small-3.2-24b-instruct-2506/events/mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30/REPORT.md.</p>
<p><a href="#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30" data-citation-permalink>Permanent event link</a></p>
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

##### baseline (model-baseline-text/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>39</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:39"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 41 PASS, 19 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 19 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 12 | 3 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 0 | 2 | 2 | 2 | COMPLETE |
| textual tool proxies | 1 | 1 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **15.64 GiB** (16,793,993,216 bytes).


<a id="mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-30 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 526 input tokens</span><span class="lab-repeat-value">40.72–41.02 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.896801644985%;--plot-width:0.374732399314%"></b><i style="--plot-x:51.271534044299%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.896801644985%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.982951301085%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,366 input tokens</span><span class="lab-repeat-value">39.02–39.13 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:48.774777587014%;--plot-width:0.134544529781%"></b><i style="--plot-x:48.774777587014%;--plot-y:25.000000000000%"></i><i style="--plot-x:48.788103508840%;--plot-y:50.000000000000%"></i><i style="--plot-x:48.909322116795%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-30 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 526 input tokens</span><span class="lab-repeat-value">0.4348–0.4358 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:10.870478749894%;--plot-width:0.023781275195%"></b><i style="--plot-x:10.870478749894%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.894260025088%;--plot-y:50.000000000000%"></i><i style="--plot-x:10.874298999988%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,366 input tokens</span><span class="lab-repeat-value">3.352–3.392 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.794308975121%;--plot-width:1.011890874906%"></b><i style="--plot-x:84.806199850027%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.099163525025%;--plot-y:50.000000000000%"></i><i style="--plot-x:83.794308975121%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-30 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 526 input tokens</span><span class="lab-repeat-value">1,216.5759631419116–1,217.2826363657402 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.828798157096%;--plot-width:0.035333661191%"></b><i style="--plot-x:60.864131818287%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.828798157096%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.859906511779%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,366 input tokens</span><span class="lab-repeat-value">1,289–1,304 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:64.443127832671%;--plot-width:0.770438381504%"></b><i style="--plot-x:64.443127832671%;--plot-y:25.000000000000%"></i><i style="--plot-x:64.984395409952%;--plot-y:50.000000000000%"></i><i style="--plot-x:65.213566214175%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 526 input tokens</strong> (Native timing): 41.01722723543889, 40.717441315987706, 40.78636104086793 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 4,366 input tokens</strong> (Native timing): 39.019822069611365, 39.030482807072325, 39.12745769343637 tok/s</li>
<li><strong>Time to first token · Short workload · 526 input tokens</strong> (Recorded TTFT): 0.43481914999574656, 0.4357704010035377, 0.43497195999952964 s</li>
<li><strong>Time to first token · Substantial workload · 4,366 input tokens</strong> (Recorded TTFT): 3.3922479940010817, 3.363966541000991, 3.3517723590048263 s</li>
<li><strong>Prompt processing · Short workload · 526 input tokens</strong> (Native prefill): 1,217.2826363657402, 1,216.5759631419116, 1,217.1981302355719 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 4,366 input tokens</strong> (Native prefill): 1,288.8625566534208, 1,299.687908199048, 1,304.2713242834946 tok/s</li>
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


<a id="mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 39 PASS, 19 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/mistral-small-3.2-24b-instruct-2506/events/mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30` |
| Model | mistral-small-3.2-24b-instruct-2506 |
| Producer (model catalog) | Mistral AI / bartowski |
| Tested artifact | mistral-small-3.2-24b-instruct-2506 |
| Precision | Q4_K_M |
| Artifact SHA-256 | `80f5bda68f156f12650ca03a0a2dbfae06a215ac41caa773b8631a479f82415e` |
| Campaign | `mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30` |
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
<summary>Event identity and recorded status</summary>

#### 2026-12-30: Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2)

HUMAN_ACCEPTED

Configuration: Q4_K_M NOT_CONFIGURABLE: llama.cpp b13735 / Radeon AI PRO R9700 32 GB / Vulkan · `mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- Performance is deployment-attributed, never model-quality credit. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 39 PASS, 19 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- Textual tool proxies test text responses only; they do not establish native tool use. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M NOT_CONFIGURABLE: llama.cpp b13735 / Radeon AI PRO R9700 32 GB / Vulkan<small>GGUF · Q4_K_M · llama.cpp b13735 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q4_K_M NOT_CONFIGURABLE: llama.cpp b13735 / Radeon AI PRO R9700 32 GB / Vulkan.
- Profile identity: `mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 41/41 layers on GPU; FP16 K/V; FlashAttention on; reasoning NOT_CONFIGURABLE; batch/ubatch 512/128; text only, no speculation.
- Artifact (as recorded): bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF; revision b3592d09be469bedab6be51f577824b3b6b76ba1; 14,333,915,264 bytes; SHA-256 80f5bda68f156f12650ca03a0a2dbfae06a215ac41caa773b8631a479f82415e
- Artifact revision: b3592d09be469bedab6be51f577824b3b6b76ba1.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13735-fd36a77cf.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.7, top_k 40, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/mistral-small-3.2-24b-instruct-2506/profiles/mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30/profile.json)

Events on this configuration:

- [Mistral Small 3.2 24B Instruct 2506: Q4_K_M on Radeon AI PRO R9700 32 GB / Vulkan (Text Core /2) (2026-12-30)](/evaluations/mistral-small-3-2-24b-instruct-2506#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/mistral-small-3.2-24b-instruct-2506)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-30 Text Core + Advanced Coding</summary>

- Campaign: `mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30`
- Export disposition: WEBSITE_READY; publication date 2026-12-30
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/mistral-small-3.2-24b-instruct-2506/events/mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact Mistral Small 3.2 24B Instruct 2506 Q4_K_M Text Core deployment, both performance workloads and all earned sections, including original negatives, applicable budget limits and measurement limitations. Blinded review and independent replay verified. No native tool or deployment approval.
- Review source SHA-256: `940964fbc952318fd99caa11b458decf2c6076b6203c8ad722e15d5323f01f1d`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `b13ae9968f0eeb2bc64434d3235dca0a8ba3baa6308b4798fbba96e7c215ea49` |
| coding | `890a43a624943a2cc21cc831e8faba0ec3dc1783ca30a8fd788a03a4d362956a` |

- Artifact revision: b3592d09be469bedab6be51f577824b3b6b76ba1
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-30`, event_id `mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30`, event_type `welp-recharacterization`, model_id `mistral-small-3.2-24b-instruct-2506`, profile_id `mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30`
- Export source pin: repository-cache WumboLabs/evaluations @ `b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571` path models/mistral-small-3.2-24b-instruct-2506/events/mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30/website-publication.json sha256 `9478dee8655cddd7ed5c4b2a38b7d12e4ebd45d255db3ef28560148bcc63c069`

<p><small>Historical publication provenance note (as recorded): WELP v1.11.1, Text Core /2 and earned Advanced sections.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30): Mistral Small 3.2 24B Instruct 2506: 39/58 Text Core; 2/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md)
- [Recovery B: coding, context and response costs on three GPUs (2026-12-30)](/evaluations/loyal-6gb-ptq1-0#text-core-recovery-b-comparison-2026-12-30): Mistral Small 3.2 24B Instruct 2506: 39/58 Text Core; 2/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/text-core-recovery-b-comparison-2026-12-30/REPORT.md)
