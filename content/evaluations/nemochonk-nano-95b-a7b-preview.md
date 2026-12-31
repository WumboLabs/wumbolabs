+++
title = "Mistral 5 Nano Preview"
description = "Tested configurations, results, and original evidence for Mistral 5 Nano Preview."
template = "lab_model.html"
weight = 7

[extra]
kind = "model"
model_id = "nemochonk-nano-95b-a7b-preview"
vendor = "Mistral AI / NVIDIA"
findings_first = true
catalog_artifact = "GGUF · UD-IQ2_XXS"
catalog_profile_id = "nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29"
profile_count = 2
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

### Model/Core {#model-core-4}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>58</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:58"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#nemochonk-nano-r9700-vulkan-ordinary">2026-12-20 event</a> · UD-IQ2_XXS · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#nemochonk-nano-r9700-vulkan-ordinary">2026-12-20 event</a> · UD-IQ2_XXS · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 58 PASS · 1 FAIL</span><span class="lab-chart-source">2026-12-20 · UD-IQ2_XXS · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>0</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="19" height="10"/><rect class="lab-bar-fail" x="19" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>19</b> PASS · <b>1</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-20 · UD-IQ2_XXS · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>102–105.4 tok/s</dd>
<dt>Substantial workload · 3,692 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>101.3–106.2 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.127–0.1511 s</dd>
<dt>Substantial workload · 3,692 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.805–4.021 s</dd>
</dl></div>
</div>

[View the full measurements](#nemochonk-nano-r9700-vulkan-ordinary-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nemochonk-nano-r9700-vulkan-ordinary">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-20">2026-12-20</time>
<h3><a href="#nemochonk-nano-r9700-vulkan-ordinary">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">UD-IQ2_XXS · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 58 PASS · 1 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e6bf68a4e863add99dcce782c21d0a95fa66101b/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-r9700-vulkan-ordinary/REPORT.md">Original report</a>
<a href="#nemochonk-nano-r9700-vulkan-ordinary-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nemochonk-nano-r9700-vulkan-ordinary-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-20). Event: nemochonk-nano-r9700-vulkan-ordinary. Configuration: nemochonk-nano-95b-a7b-preview-r9700-vulkan-on-2026-12-20. Original evidence: https://github.com/WumboLabs/evaluations/blob/e6bf68a4e863add99dcce782c21d0a95fa66101b/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-r9700-vulkan-ordinary/REPORT.md.</p>
<p><a href="#nemochonk-nano-r9700-vulkan-ordinary" data-citation-permalink>Permanent event link</a></p>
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>58</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:58"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 60 PASS, 1 FAIL.

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| reliability | 19 | 1 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **24.86 GiB** (26,693,599,232 bytes).


<a id="nemochonk-nano-r9700-vulkan-ordinary-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-20 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">102–105.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.015574326048%;--plot-width:1.699635518141%"></b><i style="--plot-x:51.015574326048%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.120562306409%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.715209844189%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">101.3–106.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.670968068845%;--plot-width:2.423322967511%"></b><i style="--plot-x:50.670968068845%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.013134003949%;--plot-y:50.000000000000%"></i><i style="--plot-x:53.094291036356%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-20 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">0.127–0.1511 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.587467074569%;--plot-width:0.300885687466%"></b><i style="--plot-x:1.888352762035%;--plot-y:25.000000000000%"></i><i style="--plot-x:1.604898812366%;--plot-y:50.000000000000%"></i><i style="--plot-x:1.587467074569%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">3.805–4.021 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:47.566315262520%;--plot-width:2.691720399889%"></b><i style="--plot-x:50.258035662409%;--plot-y:25.000000000000%"></i><i style="--plot-x:47.566315262520%;--plot-y:50.000000000000%"></i><i style="--plot-x:47.661517937377%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-20 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">240.1–293.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:24.009783986975%;--plot-width:5.315191728280%"></b><i style="--plot-x:24.009783986975%;--plot-y:25.000000000000%"></i><i style="--plot-x:28.892339918379%;--plot-y:50.000000000000%"></i><i style="--plot-x:29.324975715254%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">923.6–976.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:92.363060879816%;--plot-width:5.252367645834%"></b><i style="--plot-x:92.363060879816%;--plot-y:25.000000000000%"></i><i style="--plot-x:97.615428525650%;--plot-y:50.000000000000%"></i><i style="--plot-x:97.440883576619%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>250</span><span>500</span><span>750</span><span>1,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 32 input tokens</strong> (Native timing): 102.03114865209565, 104.24112461281868, 105.43041968837781 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,692 input tokens</strong> (Native timing): 101.3419361376899, 106.02626800789896, 106.18858207271263 tok/s</li>
<li><strong>Time to first token · Short workload · 32 input tokens</strong> (Recorded TTFT): 0.15106822096277028, 0.12839190498925745, 0.12699736596550792 s</li>
<li><strong>Time to first token · Substantial workload · 3,692 input tokens</strong> (Recorded TTFT): 4.020642852992751, 3.8053052210016176, 3.8129214349901304 s</li>
<li><strong>Prompt processing · Short workload · 32 input tokens</strong> (Native prefill): 240.09783986974693, 288.9233991837914, 293.2497571525449 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,692 input tokens</strong> (Native prefill): 923.6306087981569, 976.154285256501, 974.4088357661883 tok/s</li>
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


<a id="nemochonk-nano-r9700-vulkan-ordinary-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/e6bf68a4e863add99dcce782c21d0a95fa66101b/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-r9700-vulkan-ordinary/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemochonk-nano-95b-a7b-preview-r9700-vulkan-on-2026-12-20` |
| Model | nemochonk-nano-95b-a7b-preview |
| Producer (model catalog) | Mistral AI / NVIDIA |
| Tested artifact | nemochonk-nano-95b-a7b-preview |
| Precision | UD-IQ2_XXS |
| Artifact SHA-256 | `72a642e0b534291b6af359d08813d31d674d33cd0c5312ee035c0dc081b55839` |
| Campaign | `nemochonk-nano-r9700-vulkan-ordinary` |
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

#### 2026-12-20: Mistral 5 Nano Preview: R9700 Vulkan Core and Advanced Coding

HUMAN_ACCEPTED

Configuration: UD-IQ2_XXS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `nemochonk-nano-95b-a7b-preview-r9700-vulkan-on-2026-12-20`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="nemochonk-nano-ud-b13735-v5-match">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#nemochonk-nano-ud-b13735-v5-match">Advanced Tool Use + Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">UD-IQ2_XXS · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 54 PASS · 5 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 3 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-ud-b13735-v5-match/REPORT.md">Original report</a>
<a href="#nemochonk-nano-ud-b13735-v5-match-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nemochonk-nano-ud-b13735-v5-match-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core + Advanced Coding (2026-12-29). Event: nemochonk-nano-ud-b13735-v5-match. Configuration: nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-ud-b13735-v5-match/REPORT.md.</p>
<p><a href="#nemochonk-nano-ud-b13735-v5-match" data-citation-permalink>Permanent event link</a></p>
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

- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

<figure class="lab-chart lab-capability">
<figcaption><strong>Scored outcomes by category</strong><span>59 scored capability checks · 54 PASS · 5 FAIL</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="17" height="10"/><rect class="lab-bar-fail" x="17" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>17</b> PASS · <b>3</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 17 | 3 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **24.88 GiB** (26,716,667,904 bytes).


<a id="nemochonk-nano-ud-b13735-v5-match-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">92.1–95.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:46.048087359800%;--plot-width:1.700889447840%"></b><i style="--plot-x:46.048087359800%;--plot-y:25.000000000000%"></i><i style="--plot-x:47.041113933578%;--plot-y:50.000000000000%"></i><i style="--plot-x:47.748976807640%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">109.1–109.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:54.525874799504%;--plot-width:0.052078436287%"></b><i style="--plot-x:54.525874799504%;--plot-y:25.000000000000%"></i><i style="--plot-x:54.550909636418%;--plot-y:50.000000000000%"></i><i style="--plot-x:54.577953235790%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">0.1142–0.1418 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.855907499907%;--plot-width:0.688906325013%"></b><i style="--plot-x:3.544813824919%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.931950674974%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.855907499907%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">3.269–3.492 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:81.726278974929%;--plot-width:5.575645674980%"></b><i style="--plot-x:87.301924649910%;--plot-y:25.000000000000%"></i><i style="--plot-x:81.726278974929%;--plot-y:50.000000000000%"></i><i style="--plot-x:81.791423025061%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">259.3–331.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:12.965544066643%;--plot-width:3.592803410279%"></b><i style="--plot-x:12.965544066643%;--plot-y:25.000000000000%"></i><i style="--plot-x:16.232942728149%;--plot-y:50.000000000000%"></i><i style="--plot-x:16.558347476922%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,692 input tokens</span><span class="lab-repeat-value">1,063–1,136 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:53.147705997025%;--plot-width:3.650563840294%"></b><i style="--plot-x:53.147705997025%;--plot-y:25.000000000000%"></i><i style="--plot-x:56.798269837319%;--plot-y:50.000000000000%"></i><i style="--plot-x:56.752659550756%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 32 input tokens</strong> (Native timing): 92.09617471960006, 94.0822278671559, 95.49795361527967 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,692 input tokens</strong> (Native timing): 109.05174959900762, 109.10181927283638, 109.1559064715808 tok/s</li>
<li><strong>Time to first token · Short workload · 32 input tokens</strong> (Recorded TTFT): 0.14179255299677607, 0.11727802699897438, 0.11423629999626428 s</li>
<li><strong>Time to first token · Substantial workload · 3,692 input tokens</strong> (Recorded TTFT): 3.492076985996391, 3.269051158997172, 3.2716569210024318 s</li>
<li><strong>Prompt processing · Short workload · 32 input tokens</strong> (Native prefill): 259.31088133285795, 324.6588545629788, 331.1669495384361 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,692 input tokens</strong> (Native prefill): 1,062.9541199404953, 1,135.965396746376, 1,135.0531910151255 tok/s</li>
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


<a id="nemochonk-nano-ud-b13735-v5-match-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-ud-b13735-v5-match/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29` |
| Model | nemochonk-nano-95b-a7b-preview |
| Producer (model catalog) | Mistral AI / NVIDIA |
| Tested artifact | nemochonk-nano-95b-a7b-preview |
| Precision | UD-IQ2_XXS |
| Artifact SHA-256 | `72a642e0b534291b6af359d08813d31d674d33cd0c5312ee035c0dc081b55839` |
| Campaign | `nemochonk-nano-ud-b13735-v5-match` |
| Record date | 2026-12-29 |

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

#### 2026-12-29: Mistral 5 Nano Preview: Unsloth UD-IQ2_XXS on b13735 and matched comparison

HUMAN_ACCEPTED

Configuration: UD-IQ2_XXS LOW: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan · `nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. (2 events)
- Performance is deployment-attributed, never model-quality credit. (2 events)
- Missing metrics remain unknown; boundary memory samples are not true peaks. (2 events)

<details>
<summary>Sources for recurring guardrails</summary>

**Model and Agentic findings are independent.**

- [Mistral 5 Nano Preview: Unsloth UD-IQ2_XXS on b13735 and matched comparison (2026-12-29)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-ud-b13735-v5-match)
- [Mistral 5 Nano Preview: R9700 Vulkan Core and Advanced Coding (2026-12-20)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-r9700-vulkan-ordinary)

**Performance is deployment-attributed, never model-quality credit.**

- [Mistral 5 Nano Preview: Unsloth UD-IQ2_XXS on b13735 and matched comparison (2026-12-29)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-ud-b13735-v5-match)
- [Mistral 5 Nano Preview: R9700 Vulkan Core and Advanced Coding (2026-12-20)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-r9700-vulkan-ordinary)

**Missing metrics remain unknown; boundary memory samples are not true peaks.**

- [Mistral 5 Nano Preview: Unsloth UD-IQ2_XXS on b13735 and matched comparison (2026-12-29)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-ud-b13735-v5-match)
- [Mistral 5 Nano Preview: R9700 Vulkan Core and Advanced Coding (2026-12-20)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-r9700-vulkan-ordinary)


</details>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>UD-IQ2_XXS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · UD-IQ2_XXS · llama.cpp b0 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: UD-IQ2_XXS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `nemochonk-nano-95b-a7b-preview-r9700-vulkan-on-2026-12-20`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; native LOW reasoning; text only; all transformer layers on GPU; no draft or speculation.
- Artifact (as recorded): unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF; NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS.gguf; revision 230bd63684ec5070de38c6feecec8ce2767de429; 26760020512 bytes; SHA-256 72a642e0b534291b6af359d08813d31d674d33cd0c5312ee035c0dc081b55839
- Artifact revision: 230bd63684ec5070de38c6feecec8ce2767de429.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-b4db4ebf88c515e9d525c4065748741e0912e829.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.005, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 40, top_p 1.0.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemochonk-nano-95b-a7b-preview/profiles/nemochonk-nano-95b-a7b-preview-r9700-vulkan-on-2026-12-20/profile.json)

Events on this configuration:

- [Mistral 5 Nano Preview: R9700 Vulkan Core and Advanced Coding (2026-12-20)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-r9700-vulkan-ordinary); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>UD-IQ2_XXS LOW: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · UD-IQ2_XXS · llama.cpp b13735 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: UD-IQ2_XXS LOW: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; native LOW reasoning; text only; all transformer layers on GPU; no draft or speculation.
- Artifact (as recorded): unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF; NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS.gguf; revision 230bd63684ec5070de38c6feecec8ce2767de429; 26760020512 bytes; SHA-256 72a642e0b534291b6af359d08813d31d674d33cd0c5312ee035c0dc081b55839
- Artifact revision: 230bd63684ec5070de38c6feecec8ce2767de429.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13735-fd36a77cf.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.005, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 40, top_p 1.0.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemochonk-nano-95b-a7b-preview/profiles/nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29/profile.json)

Events on this configuration:

- [Mistral 5 Nano Preview: Unsloth UD-IQ2_XXS on b13735 and matched comparison (2026-12-29)](/evaluations/nemochonk-nano-95b-a7b-preview#nemochonk-nano-ud-b13735-v5-match); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemochonk-nano-95b-a7b-preview)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Advanced Tool Use + Model/Core + Advanced Coding</summary>

- Campaign: `nemochonk-nano-ud-b13735-v5-match`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/cc24124d764dd09c99bd4e2e5892f34cf104d426/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-ud-b13735-v5-match/REPORT.md`
- Methodology snapshot: model-baseline/5
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-29
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Mistral 5 Nano Preview Unsloth UD-IQ2_XXS at revision 230bd63684ec5070de38c6feecec8ce2767de429, profile 9957dd1ed8957a032360b43aacea1cb0c39fc29ce312780f85a4e3b9cd0ea785, R9700 Vulkan b13735, LOW, 16,384 tokens. Core model-baseline/5: 54 PASS and 5 FAIL, both performance workloads complete. coding-advanced/2 and tool-use-advanced/1 each passed 3/3. Independent replay verified 67/67. Original negatives and limitations stand. This deployment-stack comparison does not isolate quantization; short decode samples are not sustained rates.
- Review source SHA-256: `2fb27c6d6447fb92e026b209f22ae060558bb0c503583cc5111ea060fbbcc014`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `475e09882fe3b795546acfed7a9d44462bf187a23fd489f57eeba475463b295a` |
| baseline | `ef94afbd806e54d5bb6be0a88d3d8e9d22168f2f5e140f65cecef3109e8d317b` |
| coding | `4a2899ebafde23cbf6fd556ae51a2d3da081ba2784ebe5ec1e0bfafaf8b39c21` |

- Artifact revision: 230bd63684ec5070de38c6feecec8ce2767de429
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-29`, event_id `nemochonk-nano-ud-b13735-v5-match`, event_type `welp-recharacterization`, model_id `nemochonk-nano-95b-a7b-preview`, profile_id `nemochonk-nano-95b-a7b-preview-r9700-vulkan-b13735-on-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `cc24124d764dd09c99bd4e2e5892f34cf104d426` path models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-ud-b13735-v5-match/website-publication.json sha256 `10c6eec85a5f58aa9e466577e468c4aca28ca11211c6295d62cb3226e32e54ad`

<p><small>Historical publication provenance note (as recorded): Manifest-bound acceptance of Core /5, Advanced Coding /2 and Advanced Tool Use /1.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-20 Model/Core + Advanced Coding</summary>

- Campaign: `nemochonk-nano-r9700-vulkan-ordinary`
- Export disposition: WEBSITE_READY; publication date 2026-12-20
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/e6bf68a4e863add99dcce782c21d0a95fa66101b/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-r9700-vulkan-ordinary/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-20
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted the exact resident R9700 Vulkan Unsloth UD-IQ2_XXS deployment, using one configured 16,384-token slot and native LOW reasoning. Core recorded 58 PASS and 1 FAIL with both performance workloads complete; Advanced Coding recorded 3 PASS and 0 FAIL. Independent replay verified all 64 identities. Acceptance preserves the Core failure and does not establish general coding readiness, useful context at full slot occupancy, or sustained throughput from short decode windows.
- Review source SHA-256: `bad84dd41bda3260ac3c846997a53f95afa8d42a0b938862013a3b623bebac58`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `9641e3967c1818147ccababe5c219d11a01e7bc1892ed848b27488ed4e4f9db5` |
| coding | `b6298d4588acdecc0ec4f730a78d4624eaa1b0561f73a6bf22c361f676bd75c8` |

- Artifact revision: 230bd63684ec5070de38c6feecec8ce2767de429
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-20`, event_id `nemochonk-nano-r9700-vulkan-ordinary`, event_type `welp-recharacterization`, model_id `nemochonk-nano-95b-a7b-preview`, profile_id `nemochonk-nano-95b-a7b-preview-r9700-vulkan-on-2026-12-20`
- Export source pin: repository-cache WumboLabs/evaluations @ `e6bf68a4e863add99dcce782c21d0a95fa66101b` path models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-r9700-vulkan-ordinary/website-publication.json sha256 `3587997447ed3350d4e9673abee65f907a308fb98235b44760cd5e720cd20b0b`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core and Advanced Coding.</small></p>

</details>
