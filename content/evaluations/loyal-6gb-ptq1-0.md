+++
title = "Loyal 6GB 27B"
description = "Tested configurations, results, and original evidence for Loyal 6GB 27B."
template = "lab_model.html"
weight = 2

[extra]
kind = "model"
model_id = "loyal-6gb-ptq1-0"
vendor = "LoyalAI / DogukanUrker"
findings_first = true
catalog_artifact = "GGUF · PTQ1_0"
catalog_profile_id = "loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30"
profile_count = 3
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30">2026-12-30 event</a> · PTQ1_0 · RTX 5070 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>8</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:8"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30">2026-12-30 event</a> · PTQ1_0 · RTX 5070 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30">2026-12-30 event</a> · PTQ1_0 · RTX 5070 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 50 PASS · 8 FAIL</span><span class="lab-chart-source">2026-12-30 · PTQ1_0 · RTX 5070 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>3</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-30 · PTQ1_0 · RTX 5070 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>73.21–73.27 tok/s</dd>
<dt>Substantial workload · 3,631 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>67.34–70.74 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.115–0.1501 s</dd>
<dt>Substantial workload · 3,631 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>2.437–2.448 s</dd>
</dl></div>
</div>

[View the full measurements](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-30">2026-12-30</time>
<h3><a href="#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30">Advanced Long Context + Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">PTQ1_0 · RTX 5070 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 3 PASS · 3 recorded</li>
<li><strong>Text Core:</strong> 50 PASS · 8 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 3 FAIL · Reliability 5 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/loyal-6gb-ptq1-0/events/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30/REPORT.md">Original report</a>
<a href="#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Text Core + Advanced Coding (2026-12-30). Event: loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30. Configuration: loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30. Original evidence: https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/loyal-6gb-ptq1-0/events/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30/REPORT.md.</p>
<p><a href="#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30" data-citation-permalink>Permanent event link</a></p>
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>8</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:8"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 52 PASS, 8 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 8 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| reasoning | 3 | 3 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **7.93 GiB** (8,514,437,120 bytes).


<a id="loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-30 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">73.21–73.27 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:91.518102280631%;--plot-width:0.073764361611%"></b><i style="--plot-x:91.518102280631%;--plot-y:25.000000000000%"></i><i style="--plot-x:91.528154060189%;--plot-y:50.000000000000%"></i><i style="--plot-x:91.591866642242%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">67.34–70.74 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.169416200929%;--plot-width:4.251040755992%"></b><i style="--plot-x:84.169416200929%;--plot-y:25.000000000000%"></i><i style="--plot-x:88.049871447188%;--plot-y:50.000000000000%"></i><i style="--plot-x:88.420456956922%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-30 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">0.115–0.1501 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.873852599987%;--plot-width:0.877703900005%"></b><i style="--plot-x:3.751556499992%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.167871400001%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.873852599987%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">2.437–2.448 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.919470174849%;--plot-width:0.271911700111%"></b><i style="--plot-x:61.100897825054%;--plot-y:25.000000000000%"></i><i style="--plot-x:61.191381874960%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.919470174849%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-30 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">211.8–279.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:10.590614665610%;--plot-width:3.370330715569%"></b><i style="--plot-x:10.590614665610%;--plot-y:25.000000000000%"></i><i style="--plot-x:12.535990424121%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.960945381179%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">1,497–1,504 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:74.853447216672%;--plot-width:0.339567515857%"></b><i style="--plot-x:74.977502619360%;--plot-y:25.000000000000%"></i><i style="--plot-x:74.853447216672%;--plot-y:50.000000000000%"></i><i style="--plot-x:75.193014732529%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 31 input tokens</strong> (Native timing): 73.21448182450489, 73.22252324815113, 73.27349331379374 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,631 input tokens</strong> (Native timing): 67.33553296074338, 70.43989715775015, 70.73636556553724 tok/s</li>
<li><strong>Time to first token · Short workload · 31 input tokens</strong> (Recorded TTFT): 0.15006225999968592, 0.12671485600003507, 0.11495410399948014 s</li>
<li><strong>Time to first token · Substantial workload · 3,631 input tokens</strong> (Recorded TTFT): 2.4440359130021534, 2.4476552749983966, 2.4367788069939706 s</li>
<li><strong>Prompt processing · Short workload · 31 input tokens</strong> (Native prefill): 211.81229331219765, 250.71980848241725, 279.2189076235769 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,631 input tokens</strong> (Native prefill): 1,499.5500523872004, 1,497.0689443334436, 1,503.8602946505896 tok/s</li>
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


<a id="loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30-context"></a>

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
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 50 PASS, 8 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/loyal-6gb-ptq1-0/events/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30` |
| Model | loyal-6gb-ptq1-0 |
| Producer (model catalog) | LoyalAI / DogukanUrker |
| Tested artifact | loyal-6gb-ptq1-0 |
| Precision | PTQ1_0 |
| Artifact SHA-256 | `350af85d2483e14f279d8bbfea94410ee0c0885eccc8be9ffc96e1843daee687` |
| Campaign | `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30` |
| Record date | 2026-12-30 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine build string (unidentified) | llama.cpp b0-unknown |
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

#### 2026-12-30: Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2)

HUMAN_ACCEPTED

Configuration: PTQ1_0 OFF: PrismML-Eng/llama.cpp 751851b explicit-post / RTX 5070 12 GB / CUDA · `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="text-core-recovery-b-comparison-2026-12-30">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-30">2026-12-30</time>
<h3><a href="#text-core-recovery-b-comparison-2026-12-30">Recovery B: coding, context and response costs on three GPUs</a></h3>
<p class="evaluation-condition">Comparison across deployments</p>
<p class="evaluation-condition">Recorded hardware scope: RTX 5070 / CUDA · RTX 2060 SUPER / CUDA · R9700 / Vulkan</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Loyal passed all three Advanced Coding and Long Context tasks. Atlantic Lite fit in 3.40 GiB sampled baseline occupancy but exhausted one answer budget. Mistral Small missed both structured-output tasks.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/text-core-recovery-b-comparison-2026-12-30/REPORT.md">Original report</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-lite-4b/profiles/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30/profile.json">Related profile: atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/mistral-small-3.2-24b-instruct-2506/profiles/mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30/profile.json">Related profile: mistral-small-3.2-24b-instruct-2506-r9700-vulkan-b13735-text2-not-configurable-2026-12-30</a>
</div>
</div>

<details class="publication-citation" id="text-core-recovery-b-comparison-2026-12-30-citation">
<summary>Cite this event</summary>
<p data-citation-text>Recovery B: coding, context and response costs on three GPUs (2026-12-30). Event: text-core-recovery-b-comparison-2026-12-30. Configuration: loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30. Original evidence: https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/text-core-recovery-b-comparison-2026-12-30/REPORT.md.</p>
<p><a href="#text-core-recovery-b-comparison-2026-12-30" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Recovery B: coding, context and response costs on three GPUs

[Loyal](https://wumbolabs.dev/evaluations/loyal-6gb-ptq1-0/#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30) passed 50/58 on the RTX 5070, [Atlantic Lite](https://wumbolabs.dev/evaluations/atlantic-lite-4b/#atlantic-lite-4b-rtx2060super-cuda-b13735-text2-2026-12-30) 48/58 on the RTX 2060 SUPER and [Mistral Small](https://wumbolabs.dev/evaluations/mistral-small-3-2-24b-instruct-2506/#mistral-small-3-2-24b-instruct-2506-q4km-r9700-vulkan-b13735-text2-2026-12-30) 39/58 on the R9700. All three passed technical admission at 16,384 positions with FP16 K/V. Nine sections, six completed performance workloads, 198/198 replayed identities. WELP v1.11.1 Text Core /2 only, not ordinary Core, native tools or Agentic. [Seven-model comparison](https://wumbolabs.dev/evaluations/atlantic-lite-4b/#seven-model-text-core-recovery-2026-12-30).

Loyal passed five common tasks that Atlantic Lite failed, while Lite passed four that Loyal failed; 44 joint passes, four joint failures and one unscored comparison. Lite’s Q12 exhausted 4,096 tokens after 42.42 seconds and 11,294 reasoning characters with no visible answer. This was a valid budget limit, not a semantic failure. Against Mistral, Loyal had 13 unique passes versus two. Different hardware and reasoning modes prevent attributing these differences to quantization.

###### Advanced results and response cost

| Deployment | Advanced Coding | Client total | Advanced Reasoning | Advanced Long Context |
| --- | --- | --- | --- | --- |
| Loyal | 3/3 | 8.51 s | Not eligible | 3/3 |
| Atlantic Lite | 2/3 | 29.91 s | 2/3 | 1/3 |
| Mistral Small | 2/3 | 14.90 s | Not eligible | Not eligible |

Only Loyal passed the supplied repair. The other two passed two of four executable checks. Client totals exclude sandbox and validation; time to verified correctness was not measured separately. Advanced retention, retrieval and synthesis used 10,360 / 6,941 / 6,970 rendered tokens for Loyal and 10,358 / 6,939 / 6,968 for Lite. Lite passed synthesis only.

###### All performance samples in dispatch order

Each cell lists the three original samples. First byte and first observed token (TTFT) are different observations, even when they round alike. First visible answer latency is unknown. All responses had two visible characters. No input tokens were cached. Native decode is not delivered visible throughput; three generated tokens do not measure sustained speed.

**Loyal 6GB 27B**

| Measurement | Short | Substantial |
| --- | --- | --- |
| Rendered tokens | 31 / 31 / 31 | 3631 / 3631 / 3631 |
| Generated tokens | 3 / 3 / 3 | 3 / 3 / 3 |
| Reasoning characters | 0 / 0 / 0 | 0 / 0 / 0 |
| Native prefill, tok/s | 211.81 / 250.72 / 279.22 | 1499.55 / 1497.07 / 1503.86 |
| Native decode, tok/s | 73.21 / 73.22 / 73.27 | 67.34 / 70.44 / 70.74 |
| First byte, ms | 149.96 / 126.67 / 114.82 | 2443.93 / 2447.57 / 2436.71 |
| TTFT, ms | 150.06 / 126.71 / 114.95 | 2444.04 / 2447.66 / 2436.78 |
| Complete, ms | 177.42 / 154.28 / 142.21 | 2473.91 / 2476.32 / 2465.12 |

**Atlantic Lite 4B 1.0**

| Measurement | Short | Substantial |
| --- | --- | --- |
| Rendered tokens | 29 / 29 / 29 | 3629 / 3629 / 3629 |
| Generated tokens | 122 / 122 / 122 | 70 / 70 / 70 |
| Reasoning characters | 397 / 397 / 397 | 180 / 180 / 180 |
| Native prefill, tok/s | 400.01 / 391.72 / 397.21 | 1931.24 / 1921.08 / 1922.14 |
| Native decode, tok/s | 99.77 / 99.57 / 99.55 | 93.79 / 93.88 / 93.85 |
| First byte, ms | 76.48 / 77.30 / 76.42 | 1892.90 / 1901.72 / 1900.30 |
| TTFT, ms | 76.59 / 77.36 / 76.51 | 1893.00 / 1901.81 / 1900.41 |
| Complete, ms | 1290.36 / 1294.04 / 1293.96 | 2629.20 / 2637.82 / 2636.20 |

**Mistral Small 3.2 24B Instruct 2506**

| Measurement | Short | Substantial |
| --- | --- | --- |
| Rendered tokens | 526 / 526 / 526 | 4366 / 4366 / 4366 |
| Generated tokens | 3 / 3 / 3 | 3 / 3 / 3 |
| Reasoning characters | 0 / 0 / 0 | 0 / 0 / 0 |
| Native prefill, tok/s | 1217.28 / 1216.58 / 1217.20 | 1288.86 / 1299.69 / 1304.27 |
| Native decode, tok/s | 41.02 / 40.72 / 40.79 | 39.02 / 39.03 / 39.13 |
| First byte, ms | 434.69 / 435.69 / 434.85 | 3392.14 / 3363.86 / 3351.67 |
| TTFT, ms | 434.82 / 435.77 / 434.97 | 3392.25 / 3363.97 / 3351.77 |
| Complete, ms | 483.59 / 485.00 / 483.98 | 3443.46 / 3415.25 / 3403.02 |

###### Attempt-bound memory

Before → after, MiB. These are workload boundaries, not continuous peaks. NVIDIA observations also identify the serving process. AMD process attribution was unavailable. Per-deployment reports separate buffers, CPU mappings, RSS and sampled device occupancy.

| Deployment | Workload | Device | Process |
| --- | --- | --- | --- |
| Loyal 6GB 27B | short | 8120.0 → 8120.0 | 8110.0 → 8110.0 |
| Loyal 6GB 27B | substantial | 8120.0 → 8120.0 | 8110.0 → 8110.0 |
| Atlantic Lite 4B 1.0 | short | 3484.0 → 3484.0 | 3480.0 → 3480.0 |
| Atlantic Lite 4B 1.0 | substantial | 3484.0 → 3484.0 | 3480.0 → 3480.0 |
| Mistral Small 3.2 24B Instruct 2506 | short | 16014.0 → 16016.0 | Unknown |
| Mistral Small 3.2 24B Instruct 2506 | substantial | 16016.0 → 16016.0 | Unknown |

Baseline device maxima were 8,120 / 3,484 / 16,037.39 MiB respectively. Lite reached 3,494 MiB in Advanced Long Context. It is a low-memory option, not a guarantee of concurrent Plex operation. All comparisons are deployment-specific.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-30: Recovery B: coding, context and response costs on three GPUs

HUMAN_ACCEPTED

Configuration: PTQ1_0 OFF: PrismML-Eng/llama.cpp 751851b explicit-post / RTX 5070 12 GB / CUDA · `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- Performance is deployment-attributed, never model-quality credit. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- advanced-long-context (long-context-advanced/1) advanced from model-baseline-text/2 via capability-witness/2. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 50 PASS, 8 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- Textual tool proxies test text responses only; they do not establish native tool use. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>PTQ1_0 OFF: PrismML-Eng/llama.cpp 751851b explicit-post / RTX 5070 12 GB / CUDA<small>GGUF · PTQ1_0 · PrismML-Eng/llama.cpp (CUDA, explicit-post) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 2 events</small></summary>

- Full profile name: PTQ1_0 OFF: PrismML-Eng/llama.cpp 751851b explicit-post / RTX 5070 12 GB / CUDA.
- Profile identity: `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 66/66 layers on GPU; FP16 K/V; FlashAttention on; reasoning OFF; batch/ubatch 512/128; text only, no speculation.
- Artifact (as recorded): DogukanUrker/loyal-6gb-PTQ1_0-GGUF; revision 465a0e4947a13f3f5fbd6846e4fe088518c71371; 6,353,893,920 bytes; SHA-256 350af85d2483e14f279d8bbfea94410ee0c0885eccc8be9ffc96e1843daee687
- Artifact revision: 465a0e4947a13f3f5fbd6846e4fe088518c71371.
- Artifact format: GGUF.
- Runtime (as recorded): PrismML-Eng/llama.cpp (CUDA, explicit-post) Prism explicit-post 751851bfd6e0cb217eadcb5d086b5affc391db66.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.6, top_k 20, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/loyal-6gb-ptq1-0/profiles/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30/profile.json)

Events on this configuration:

- [Recovery B: coding, context and response costs on three GPUs (2026-12-30)](/evaluations/loyal-6gb-ptq1-0#text-core-recovery-b-comparison-2026-12-30); status: NOT_ASSIGNED
- [Loyal 6GB 27B: PTQ1_0 on RTX 5070 12 GB / CUDA (Text Core /2) (2026-12-30)](/evaluations/loyal-6gb-ptq1-0#loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M ON: llama.cpp b13735 / RTX 2060 SUPER 8 GB / SM75 CUDA<small>Q4_K_M · llama.cpp (CUDA) b13735 · RTX 2060 SUPER · 1 event</small></summary>

- Full profile name: Q4_K_M ON: llama.cpp b13735 / RTX 2060 SUPER 8 GB / SM75 CUDA.
- Profile identity: `atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 33/33 layers on GPU; FP16 K/V; FlashAttention off; reasoning ON; batch/ubatch 512/128; text only, no speculation.
- Artifact (as recorded): krummholz-ai/Atlantic-Lite-4B-1.0; revision d40559f4fb93e3c3eb94a7b696b84535bc97d14f; 2,741,241,664 bytes; SHA-256 532c329d6c9a350a9d67aa46069397276f2c609e3e676bd1d8ba4d519d7f9773
- Runtime (as recorded): llama.cpp (CUDA) b13735-fd36a77cf9f29abaabf0ab43dbd0667110077e15.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/atlantic-lite-4b/profiles/atlantic-lite-4b-rtx2060super-cuda-b13735-text2-on-2026-12-30/profile.json)

Events on this configuration:

- [Recovery B: coding, context and response costs on three GPUs (2026-12-30)](/evaluations/loyal-6gb-ptq1-0#text-core-recovery-b-comparison-2026-12-30); status: NOT_ASSIGNED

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

- [Recovery B: coding, context and response costs on three GPUs (2026-12-30)](/evaluations/loyal-6gb-ptq1-0#text-core-recovery-b-comparison-2026-12-30); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/loyal-6gb-ptq1-0)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-30 Advanced Long Context + Text Core + Advanced Coding</summary>

- Campaign: `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30`
- Export disposition: WEBSITE_READY; publication date 2026-12-30
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/models/loyal-6gb-ptq1-0/events/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact Loyal 6GB 27B PTQ1_0 Text Core deployment, both performance workloads and all earned sections, including original negatives, applicable budget limits and measurement limitations. Blinded review and independent replay verified. No native tool or deployment approval.
- Review source SHA-256: `940964fbc952318fd99caa11b458decf2c6076b6203c8ad722e15d5323f01f1d`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `5dfd35b8c0c678d341b326e6397a9d008e3a6a33fda357e213c58bf847995e16` |
| baseline | `350cbd4feb82089f72bea0ddd88d5b763a3b10f443a0de2574774f46fa4aba8f` |
| coding | `1fcbea32e46b508ba858a189a1b70d69b36626f12295e2838343805d9fea825f` |

- Artifact revision: 465a0e4947a13f3f5fbd6846e4fe088518c71371
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-30`, event_id `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30`, event_type `welp-recharacterization`, model_id `loyal-6gb-ptq1-0`, profile_id `loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-off-2026-12-30`
- Export source pin: repository-cache WumboLabs/evaluations @ `b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571` path models/loyal-6gb-ptq1-0/events/loyal-6gb-ptq1-0-rtx5070-cuda-prism751851b-text2-2026-12-30/website-publication.json sha256 `1fed9508ef5ebeb960bd8aa062dbf117a52c3902eac2e5151675534224be0160`

<p><small>Historical publication provenance note (as recorded): WELP v1.11.1, Text Core /2 and earned Advanced sections.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30): Loyal 6GB 27B: 50/58 Text Core; 3/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md)
