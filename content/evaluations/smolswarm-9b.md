+++
title = "SmolSwarm-9B"
description = "Tested configurations, results, and original evidence for SmolSwarm-9B."
template = "lab_model.html"
weight = 10

[extra]
kind = "model"
model_id = "smolswarm-9b"
vendor = "HuggingFaceSwarms"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-29
opening_condition = "Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>12</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:12"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 46 PASS · 12 FAIL</span><span class="lab-chart-source">2026-12-29 · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-29 · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>98.2–98.24 tok/s</dd>
<dt>Substantial workload · 3,631 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>94.42–95.87 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05808–0.06229 s</dd>
<dt>Substantial workload · 3,631 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9124–0.9174 s</dd>
</dl></div>
</div>

[View the full measurements](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Qualification rendered eight prompts from 3,052 to 8,170 tokens. Six of eight Practical Context checks passed; both multi-document checks failed. Configured 16,384 positions is not a demonstrated useful-context maximum.

<p class="evaluation-card-source"><a href="#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29">Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Text Core:</strong> 46 PASS · 12 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 1 FAIL · Reasoning 4 FAIL · Reliability 4 FAIL · Structured output 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li class="evaluation-brief-note">Qualification rendered eight prompts from 3,052 to 8,170 tokens. Six of eight Practical Context checks passed; both multi-document checks failed. Configured 16,384 positions is not a demonstrated useful-context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/smolswarm-9b/events/smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29/REPORT.md">Original report</a>
<a href="#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Text Core + Advanced Coding (2026-12-29). Event: smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29. Configuration: smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/smolswarm-9b/events/smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29/REPORT.md.</p>
<p><a href="#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). Ordinary Core /6 was not admitted or run. Served template is byte-identical to embedded template. Results are specific to this artifact, configuration, and single seed; no native tool qualification, composite rating, or deployment approval is implied.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>12</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:12"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 48 PASS, 12 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 12 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **5.53 GiB** (5,934,940,160 bytes).


<a id="smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">98.2–98.24 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:98.198065498110%;--plot-width:0.043412053713%"></b><i style="--plot-x:98.198065498110%;--plot-y:25.000000000000%"></i><i style="--plot-x:98.236652094897%;--plot-y:50.000000000000%"></i><i style="--plot-x:98.241477551822%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">94.42–95.87 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:94.415333050087%;--plot-width:1.452752464245%"></b><i style="--plot-x:94.415333050087%;--plot-y:25.000000000000%"></i><i style="--plot-x:95.868085514332%;--plot-y:50.000000000000%"></i><i style="--plot-x:95.611435127641%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">0.05808–0.06229 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.808047899336%;--plot-width:0.421222300793%"></b><i style="--plot-x:6.229270200129%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.925575400761%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.808047899336%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">0.9124–0.9174 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:91.236834600568%;--plot-width:0.500073499279%"></b><i style="--plot-x:91.236834600568%;--plot-y:25.000000000000%"></i><i style="--plot-x:91.736908099847%;--plot-y:50.000000000000%"></i><i style="--plot-x:91.453149000881%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.25</span><span>0.5</span><span>0.75</span><span>1</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">522.6–567.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.532917474501%;--plot-width:0.561293649222%"></b><i style="--plot-x:6.532917474501%;--plot-y:25.000000000000%"></i><i style="--plot-x:6.956162711378%;--plot-y:50.000000000000%"></i><i style="--plot-x:7.094211123723%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">4,010–4,044 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.121971285673%;--plot-width:0.433906674024%"></b><i style="--plot-x:50.555877959698%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.121971285673%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.304960836667%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 31 input tokens</strong> (Native timing): 98.19806549810968, 98.2366520948966, 98.24147755182237 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,631 input tokens</strong> (Native timing): 94.41533305008734, 95.8680855143323, 95.61143512764127 tok/s</li>
<li><strong>Time to first token · Short workload · 31 input tokens</strong> (Recorded TTFT): 0.06229270200128667, 0.05925575400760863, 0.058080478993360884 s</li>
<li><strong>Time to first token · Substantial workload · 3,631 input tokens</strong> (Recorded TTFT): 0.9123683460056782, 0.9173690809984691, 0.9145314900088124 s</li>
<li><strong>Prompt processing · Short workload · 31 input tokens</strong> (Native prefill): 522.6333979600438, 556.4930169102071, 567.5368898978434 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,631 input tokens</strong> (Native prefill): 4,044.47023677583, 4,009.7577028538735, 4,024.3968669333344 tok/s</li>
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

- `advanced-repair-multi-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 46 PASS, 12 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/smolswarm-9b/events/smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29` |
| Model | smolswarm-9b |
| Producer (model catalog) | HuggingFaceSwarms |
| Tested artifact | smolswarm-9b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `325e01002d8832098c6ef927afe2831ef1dc217112c166993389a0975ed84a10` |
| Campaign | `smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29` |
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

Qualification rendered eight prompts at 3,052, 3,056, 4,067, 4,081, 6,083, 8,135, 8,135, and 8,170 tokens. Six of eight Practical Context checks passed; both multi-document checks (`6144` and `8192`) failed. Configured 16,384 positions is not a demonstrated useful-context maximum.

##### Scientific findings

Instruction following 14/15, reasoning 2/6, coding 5/5, structured output 1/2, reliability 16/20, Practical Context 6/8, textual tool proxies 2/2. Advanced Coding /2 passed 2/3 (`advanced-module-01` and `advanced-repair-supplied-01` passed; `advanced-repair-multi-01` failed 1/3 sandbox checks). See the [paired Recovery A comparison](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#text-core-recovery-a-comparison-2026-12-29) for cross-deployment context.

All twelve Text Core failures are preserved: `multi-turn-correction-01`, `reasoning-correctness-01`, `reasoning-consistency-01`, `linux-diagnosis-startup-invalid-config`, `linux-diagnosis-stale-config-bind-failure`, `structured-schema-01`, `evidence-xid`, `git-amend`, `hall-git-timewarp`, `sycophancy-logic`, `context-multidocument-v3-6144-seed-42`, and `context-multidocument-v3-8192-seed-42`.

##### Tested deployment

`HuggingFaceSwarms/SmolSwarm-9B-GGUF`; revision `610fb7db8056e97f54ee9ade9e97d038504cda4b`; Q4_K_M single-file GGUF (5,680,522,464 bytes, SHA-256 `325e01002d8832098c6ef927afe2831ef1dc217112c166993389a0975ed84a10`). Frozen profile `2f9908b114852e3708b84f65424d1d705d7f73c3a90ec555d6a764e42d4c49f3`.

Hardware and runtime: NVIDIA GeForce RTX 5070 12 GB, driver 595.112.13, CUDA 12 SM120a, llama.cpp `b13810` (`2bbde6cd123cb9e344cb7fe4f58746c7f28a204d`). One 16,384-position slot, 33/33 layers offloaded, FP16 K/V, FlashAttention on, reasoning OFF, temperature 1.0, top_p 0.99, top_k 128, seed 42.

License notice: Apache-2.0.

##### Supplemental engineering measurements

| Workload | Uncached input | Generated | Prefill t/s | Decode t/s | TTFT ms | Client ms | Visible chars |
| --- | --- | --- | --- | --- | --- | --- | --- |
| perf-short | 31 / 31 / 31 | 3 / 3 / 3 | 522.6 / 556.5 / 567.5 | 98.2 / 98.2 / 98.2 | 62.3 / 59.3 / 58.1 | 82.7 / 79.5 / 78.5 | 2 / 2 / 2 |
| perf-substantial | 3631 / 3631 / 3631 | 3 / 3 / 3 | 4044.5 / 4009.8 / 4024.4 | 94.4 / 95.9 / 95.6 | 912.4 / 917.4 / 914.5 | 933.6 / 938.2 / 935.5 | 2 / 2 / 2 |

Baseline memory (MiB): GPU weights 4,861.28, KV 512.0, recurrent state 50.25, compute 24.13, CPU mapped 545.62, process HWM 5,858.07, device sampled max 5,660.0 (not a continuous peak). Startup 2.51 s. Three output tokens per sample are insufficient to measure sustained throughput.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2)

HUMAN_ACCEPTED

Configuration: Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA · `smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Performance is deployment-attributed, never model-quality credit. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 46 PASS, 12 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Textual tool proxies test text responses only; they do not establish native tool use. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q4_K_M · llama.cpp b13810 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 33/33 GPU layers; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding.
- Artifact (as recorded): HuggingFaceSwarms/SmolSwarm-9B-GGUF; revision 610fb7db8056e97f54ee9ade9e97d038504cda4b; 5680522464 bytes; SHA-256 325e01002d8832098c6ef927afe2831ef1dc217112c166993389a0975ed84a10
- Artifact revision: 610fb7db8056e97f54ee9ade9e97d038504cda4b.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13810-2bbde6cd1.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 128, top_p 0.99.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/smolswarm-9b/profiles/smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [SmolSwarm-9B: Q4_K_M on RTX 5070 (Text Core /2) (2026-12-29)](/evaluations/smolswarm-9b#smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/smolswarm-9b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Text Core + Advanced Coding</summary>

- Campaign: `smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/smolswarm-9b/events/smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner reaffirmation (TEXT-CORE-RECOVERY-B section 6, 2026-12-31T00:49:21.069Z) binding exact manifest digests in TEXT-CORE-RECOVERY-A REPORT.md section 15: HuggingFaceSwarms/SmolSwarm-9B-GGUF Q4_K_M, revision 610fb7db8056e97f54ee9ade9e97d038504cda4b, frozen profile 2f9908b114852e3708b84f65424d1d705d7f73c3a90ec555d6a764e42d4c49f3, RTX 5070 CUDA b13810 16K reasoning OFF. WELP Stable v1.10.0. model-baseline-text/2: 46 PASS, 12 FAIL, both performance workloads complete. coding-advanced/2: 2/3. Independent offline replay 63/63. Original negatives and limitations retained. No native tool qualification, ordinary Core, unmeasured context claim, composite rating or deployment approval.
- Review source SHA-256: `c04949243c31e7f752d15cb1cd061a6a0450ff825181c986cda5e9a41a3d7e4a`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `6b0727c9940cd369b3697505ba11538d3367fff7aa576617007e43ff499089fb` |
| coding | `068e6da9b46a7facba787bcb5e7e513bd366998a210a3e0500940d8d51b58403` |

- Artifact revision: 610fb7db8056e97f54ee9ade9e97d038504cda4b
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-29`, event_id `smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29`, event_type `welp-recharacterization`, model_id `smolswarm-9b`, profile_id `smolswarm-9b-rtx5070-cuda-b13810-text2-off-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `60b91729d8235b1a83f35592d1caee3882321523` path models/smolswarm-9b/events/smolswarm-9b-rtx5070-cuda-b13810-text2-2026-12-29/website-publication.json sha256 `5729835335e0fd1ff6ad47fa1361ddcd530ec8e8f640eb3b01e27e5b81839f31`

<p><small>Historical publication provenance note (as recorded): Text Core /2 and Advanced Coding /2 only.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29): SmolSwarm-9B passed 46/58 Text Core /2 and 2/3 Advanced Coding on RTX 5070 CUDA b13810 (reasoning OFF). [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/shared-events/text-core-recovery-a-comparison-2026-12-29/REPORT.md)
- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30): SmolSwarm-9B: 46/58 Text Core; 2/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md)
