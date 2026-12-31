+++
title = "Mistral 5 Nano Preview (GSQ-RCO)"
description = "Tested configurations, results, and original evidence for Mistral 5 Nano Preview (GSQ-RCO)."
template = "lab_model.html"
weight = 11

[extra]
kind = "model"
model_id = "nemochonk-nano-gsq-rco"
vendor = "Mistral AI / NVIDIA"
findings_first = true
catalog_artifact = "GGUF · IQ2_XXS"
catalog_profile_id = "nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-27
opening_condition = "IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19">2026-12-27 event</a> · IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-5}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19">2026-12-27 event</a> · IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19">2026-12-27 event</a> · IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 54 PASS · 5 FAIL</span><span class="lab-chart-source">2026-12-27 · IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="18" height="10"/><rect class="lab-bar-fail" x="18" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>18</b> PASS · <b>2</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-27 · IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>109.6–123.6 tok/s</dd>
<dt>Substantial workload · 3,692 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>116.9–117.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.09884–0.1317 s</dd>
<dt>Substantial workload · 3,692 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.212–3.296 s</dd>
</dl></div>
</div>

[View the full measurements](#nemochonk-nano-gsq-rco-r9700-vulkan-batch19-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Practical Context 7/8 on tested geometries. The configured 16,384-token slot is not a verified useful context maximum.

<p class="evaluation-card-source"><a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19">2026-12-27 event</a> · IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nemochonk-nano-gsq-rco-r9700-vulkan-batch19">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-27">2026-12-27</time>
<h3><a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19">Advanced Tool Use + Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 54 PASS · 5 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 2 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">Practical Context 7/8 on tested geometries. The configured 16,384-token slot is not a verified useful context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-gsq-rco/events/nemochonk-nano-gsq-rco-r9700-vulkan-batch19/REPORT.md">Original report</a>
<a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nemochonk-nano-gsq-rco-r9700-vulkan-batch19-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core + Advanced Coding (2026-12-27). Event: nemochonk-nano-gsq-rco-r9700-vulkan-batch19. Configuration: nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27. Original evidence: https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-gsq-rco/events/nemochonk-nano-gsq-rco-r9700-vulkan-batch19/REPORT.md.</p>
<p><a href="#nemochonk-nano-gsq-rco-r9700-vulkan-batch19" data-citation-permalink>Permanent event link</a></p>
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
- **Methodology snapshot:** model-baseline/5

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### advanced-tool-use (tool-use-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/5)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 56 PASS, 5 FAIL.

**Negative or limited outcomes:** 5 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| context | 7 | 1 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 18 | 2 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **25.09 GiB** (26,944,208,896 bytes).


<a id="nemochonk-nano-gsq-rco-r9700-vulkan-batch19-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">109.6–123.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:54.807154412543%;--plot-width:6.980424153559%"></b><i style="--plot-x:54.807154412543%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.156739421749%;--plot-y:50.000000000000%"></i><i style="--plot-x:61.787578566102%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">116.9–117.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:58.474972711679%;--plot-width:0.066181719886%"></b><i style="--plot-x:58.541154431565%;--plot-y:25.000000000000%"></i><i style="--plot-x:58.513294220447%;--plot-y:50.000000000000%"></i><i style="--plot-x:58.474972711679%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">0.09884–0.1317 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.470876725056%;--plot-width:0.821148424802%"></b><i style="--plot-x:3.292025149858%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.733053599877%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.470876725056%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">3.212–3.296 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.303752874897%;--plot-width:2.097048000360%"></b><i style="--plot-x:82.400800875257%;--plot-y:25.000000000000%"></i><i style="--plot-x:80.303752874897%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.565942775138%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">277.8–384.7 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:13.889732883074%;--plot-width:5.343116824226%"></b><i style="--plot-x:13.889732883074%;--plot-y:25.000000000000%"></i><i style="--plot-x:17.175859329712%;--plot-y:50.000000000000%"></i><i style="--plot-x:19.232849707300%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">1,127–1,156 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:56.326287258573%;--plot-width:1.480366706914%"></b><i style="--plot-x:56.326287258573%;--plot-y:25.000000000000%"></i><i style="--plot-x:57.806653965486%;--plot-y:50.000000000000%"></i><i style="--plot-x:57.621649258956%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 32 input tokens</strong> (Native timing): 109.6143088250858, 120.31347884349705, 123.57515713220411 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,692 input tokens</strong> (Native timing): 117.08230886313076, 117.02658844089378, 116.94994542335881 tok/s</li>
<li><strong>Time to first token · Short workload · 32 input tokens</strong> (Recorded TTFT): 0.13168100599432364, 0.10932214399508666, 0.09883506900223438 s</li>
<li><strong>Time to first token · Substantial workload · 3,692 input tokens</strong> (Recorded TTFT): 3.2960320350102847, 3.212150114995893, 3.222637711005518 s</li>
<li><strong>Prompt processing · Short workload · 32 input tokens</strong> (Native prefill): 277.79465766148985, 343.5171865942418, 384.65699414600135 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,692 input tokens</strong> (Native prefill): 1,126.525745171455, 1,156.133079309727, 1,152.432985179125 tok/s</li>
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


<a id="nemochonk-nano-gsq-rco-r9700-vulkan-batch19-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-gsq-rco/events/nemochonk-nano-gsq-rco-r9700-vulkan-batch19/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27` |
| Model | nemochonk-nano-gsq-rco |
| Producer (model catalog) | Mistral AI / NVIDIA |
| Tested artifact | nemochonk-nano-gsq-rco |
| Precision | IQ2_XXS |
| Artifact SHA-256 | `b989bc6f1353aae89e4678e8c46031fb3d699c4a245674e8d875a4c1f46b7906` |
| Campaign | `nemochonk-nano-gsq-rco-r9700-vulkan-batch19` |
| Record date | 2026-12-27 |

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

#### 2026-12-27: Mistral 5 Nano Preview: GSQ-RCO IQ2_XXS on Vulkan b13735

HUMAN_ACCEPTED

Configuration: GSQ-RCO IQ2_XXS LOW: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan · `nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Mistral 5 Nano Preview: GSQ-RCO IQ2_XXS on Vulkan b13735 (2026-12-27)](#nemochonk-nano-gsq-rco-r9700-vulkan-batch19).
- Performance is deployment-attributed, never model-quality credit. [Mistral 5 Nano Preview: GSQ-RCO IQ2_XXS on Vulkan b13735 (2026-12-27)](#nemochonk-nano-gsq-rco-r9700-vulkan-batch19).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Mistral 5 Nano Preview: GSQ-RCO IQ2_XXS on Vulkan b13735 (2026-12-27)](#nemochonk-nano-gsq-rco-r9700-vulkan-batch19).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>GSQ-RCO IQ2_XXS LOW: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · IQ2_XXS · llama.cpp b13735 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: GSQ-RCO IQ2_XXS LOW: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; native LOW reasoning; text only; all transformer layers on GPU; no draft or speculation.
- Artifact (as recorded): ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF; NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ2_XXS.gguf; revision e91443894077fb5c48c426c242fe05e277bf9137; 28141301344 bytes; SHA-256 b989bc6f1353aae89e4678e8c46031fb3d699c4a245674e8d875a4c1f46b7906
- Artifact revision: e91443894077fb5c48c426c242fe05e277bf9137.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13735-fd36a77cf.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.005, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 40, top_p 1.0.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemochonk-nano-gsq-rco/profiles/nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27/profile.json)

Events on this configuration:

- [Mistral 5 Nano Preview: GSQ-RCO IQ2_XXS on Vulkan b13735 (2026-12-27)](/evaluations/nemochonk-nano-gsq-rco#nemochonk-nano-gsq-rco-r9700-vulkan-batch19); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemochonk-nano-gsq-rco)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-27 Advanced Tool Use + Model/Core + Advanced Coding</summary>

- Campaign: `nemochonk-nano-gsq-rco-r9700-vulkan-batch19`
- Export disposition: WEBSITE_READY; publication date 2026-12-27
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-gsq-rco/events/nemochonk-nano-gsq-rco-r9700-vulkan-batch19/REPORT.md`
- Methodology snapshot: model-baseline/5
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-29
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Mistral 5 Nano Preview ISTA-DASLab GSQ-RCO IQ2_XXS at revision e91443894077fb5c48c426c242fe05e277bf9137, profile f18f72c20b01652e669fb5d81dff2320aadae4180b4ff30b1b76eae98bfddde1, R9700 Vulkan b13735, LOW, 16,384 tokens. Core model-baseline/5: 54 PASS and 5 FAIL, both performance workloads complete. coding-advanced/2 and tool-use-advanced/1 each passed 3/3. Independent replay verified 67/67. Original negatives and limitations stand. This deployment-stack comparison does not isolate quantization; short decode samples are not sustained rates.
- Review source SHA-256: `2fb27c6d6447fb92e026b209f22ae060558bb0c503583cc5111ea060fbbcc014`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `d09e998c2e7883868f30350a6e19f2418e8bdc710a7e95253af5bd736ec110b3` |
| baseline | `4f0b19c8bf6eb3ddf502ec5631630205f64603f0cee455788b16ed508fc33b7f` |
| coding | `ed549df9ee0d530a1a80ab493ae0ebc352f8da9a0e467f99ee446af11e20dead` |

- Artifact revision: e91443894077fb5c48c426c242fe05e277bf9137
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-27`, event_id `nemochonk-nano-gsq-rco-r9700-vulkan-batch19`, event_type `welp-recharacterization`, model_id `nemochonk-nano-gsq-rco`, profile_id `nemochonk-nano-gsq-rco-r9700-vulkan-on-2026-12-27`
- Export source pin: repository-cache WumboLabs/evaluations @ `cc24124d764dd09c99bd4e2e5892f34cf104d426` path models/nemochonk-nano-gsq-rco/events/nemochonk-nano-gsq-rco-r9700-vulkan-batch19/website-publication.json sha256 `6cf7d49d82a096cce0c1b28ce27560d61e5042001d459d440ae12131e806f505`

<p><small>Historical publication provenance note (as recorded): Manifest-bound acceptance of Core /5, Advanced Coding /2 and Advanced Tool Use /1.</small></p>

</details>
