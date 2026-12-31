+++
title = "Ling-3.2-Air"
description = "Tested configurations, results, and original evidence for Ling-3.2-Air."
template = "lab_model.html"
weight = 12

[extra]
kind = "model"
model_id = "ling-3.2-air"
vendor = "inclusionAI (Ant Group)"
findings_first = true
catalog_artifact = "gguf · Maya-S-IQ2_XXS"
catalog_profile_id = "ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25"
profile_count = 2
event_count = 2
latest_evidence_date = 2026-12-25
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

<p class="evaluation-card-source"><a href="#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22">2026-12-22 event</a> · SQ-96 · AI PRO R9700 · Strata (HIP) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22">2026-12-22 event</a> · SQ-96 · AI PRO R9700 · Strata (HIP) · Reasoning off</p>

</article>

</div>

## Performance {#evaluation-performance}

**2026-12-22 · SQ-96 · AI PRO R9700 · Strata (HIP) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 40 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>26.9–90.4 tok/s</dd>
<dt>Substantial workload · 3,701 input tokens · No prompt reuse recorded · Streaming · 1 recorded repeat · Native timing</dt><dd>17.4 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 40 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1601–2.11 s</dd>
<dt>Substantial workload · 3,701 input tokens · No prompt reuse recorded · Streaming · 1 recorded repeat · Recorded TTFT</dt><dd>13.33 s</dd>
</dl></div>
</div>

[View the full measurements](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="ling-3-2-air-strata-r9700-ordinary-core-2026-12-22">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-22">2026-12-22</time>
<h3><a href="#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">SQ-96 · AI PRO R9700 · Strata (HIP) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 58 PASS · 1 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/294c99229b02d120de368bc31780c815c6e12434/models/ling-3.2-air/events/ling-3-2-air-strata-r9700-ordinary-core-2026-12-22/REPORT.md">Original report</a>
<a href="#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="ling-3-2-air-strata-r9700-ordinary-core-2026-12-22-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-22). Event: ling-3-2-air-strata-r9700-ordinary-core-2026-12-22. Configuration: ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22. Original evidence: https://github.com/WumboLabs/evaluations/blob/294c99229b02d120de368bc31780c815c6e12434/models/ling-3.2-air/events/ling-3-2-air-strata-r9700-ordinary-core-2026-12-22/REPORT.md.</p>
<p><a href="#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22" data-citation-permalink>Permanent event link</a></p>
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

- Coverage status: PARTIALLY_COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 0 | 0 | PARTIALLY_COMPLETE |
| reasoning | 6 | 0 | 6 | 6 | COMPLETE |
| reliability | 19 | 1 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |


<a id="ling-3-2-air-strata-r9700-ordinary-core-2026-12-22-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">Streaming. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 40 input tokens</span><span class="lab-repeat-value">26.9–90.4 tok/s · n=3</span><small>No prompt reuse recorded · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:26.900000000000%;--plot-width:63.500000000000%"></b><i style="--plot-x:26.900000000000%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.200000000000%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.400000000000%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,701 input tokens</span><span class="lab-repeat-value">17.4 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:17.400000000000%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,701 input tokens</span><span class="lab-repeat-value">17.4–17.6 tok/s · n=2</span><small>2,048 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:17.400000000000%;--plot-width:0.200000000000%"></b><i style="--plot-x:17.600000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:17.400000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 40 input tokens</span><span class="lab-repeat-value">0.1601–2.11 s · n=3</span><small>No prompt reuse recorded · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:0.800303385004%;--plot-width:9.749208605008%"></b><i style="--plot-x:10.549511990012%;--plot-y:25.000000000000%"></i><i style="--plot-x:0.898703524999%;--plot-y:50.000000000000%"></i><i style="--plot-x:0.800303385004%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,701 input tokens</span><span class="lab-repeat-value">13.33 s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:66.629675955010%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,701 input tokens</span><span class="lab-repeat-value">6.159–6.19 s · n=2</span><small>2,048 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:30.793958124996%;--plot-width:0.154705759996%"></b><i style="--plot-x:30.948663884992%;--plot-y:33.333333333333%"></i><i style="--plot-x:30.793958124996%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 40 input tokens</span><span class="lab-repeat-value">19–254 tok/s · n=3</span><small>No prompt reuse recorded · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.750000000000%;--plot-width:58.750000000000%"></b><i style="--plot-x:4.750000000000%;--plot-y:25.000000000000%"></i><i style="--plot-x:56.275000000000%;--plot-y:50.000000000000%"></i><i style="--plot-x:63.500000000000%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,701 input tokens</span><span class="lab-repeat-value">277.9 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:69.475000000000%;--plot-y:50.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>100</span><span>200</span><span>300</span><span>400</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native uncached interval · tok/s</span><span class="lab-chart-source">2026-12-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Substantial workload · 3,701 input tokens</span><span class="lab-repeat-value">267.2–268.6 tok/s · n=2</span><small>2,048 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:66.800000000000%;--plot-width:0.350000000000%"></b><i style="--plot-x:66.800000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:67.150000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>100</span><span>200</span><span>300</span><span>400</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 40 input tokens</strong> (Native timing): 26.9, 85.2, 90.4 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,701 input tokens</strong> (Native timing): 17.4 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,701 input tokens</strong> (Native timing): 17.6, 17.4 tok/s</li>
<li><strong>Time to first token · Short workload · 40 input tokens</strong> (Recorded TTFT): 2.109902398002305, 0.17974070499985828, 0.1600606770007289 s</li>
<li><strong>Time to first token · Substantial workload · 3,701 input tokens</strong> (Recorded TTFT): 13.325935191001918 s</li>
<li><strong>Time to first token · Substantial workload · 3,701 input tokens</strong> (Recorded TTFT): 6.189732776998426, 6.1587916249991395 s</li>
<li><strong>Prompt processing · Short workload · 40 input tokens</strong> (Native prefill): 19.0, 225.1, 254.0 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,701 input tokens</strong> (Native prefill): 277.9 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,701 input tokens</strong> (Native uncached interval): 267.2, 268.6 tok/s</li>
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


<a id="ling-3-2-air-strata-r9700-ordinary-core-2026-12-22-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Model/Core performance: 0/2 required workloads fully measured. Unavailable measurements are not zero.
- perf-short: unavailable measurements include sampled device memory.
- perf-substantial: unavailable measurements include sampled device memory.
- perf-short: The frozen Core run did not configure attempt-bound memory collection. Campaign-wide observations are not a substitute.
- perf-substantial: The frozen Core run did not configure attempt-bound memory collection. Campaign-wide observations are not a substitute.
- Supported conclusions: These replayed Core capability outcomes, the eight passed Practical Context checkpoints, and the three fixed Advanced Coding sandbox passes apply to the exact R9700 tier-C SQ-96 profile. Core timings are retained for the six original three-token responses with their cache and prompt accounting. The largest reported Practical Context prompt was 8,165 rendered tokens with a 4,096-token reserve.
- Not established: The record does not establish attempt-bound memory consumption, sustained decode, useful fully occupied 16K context, general coding readiness, or causal speed differences against Nano, Cascade or Muse. Sampled memory and storage telemetry do not fill the formal performance gaps.

<details>
<summary>LocalMaxxing record (as recorded)</summary>

- Status as recorded: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

</details>

**Context profile:** envelope complete: NO.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/294c99229b02d120de368bc31780c815c6e12434/models/ling-3.2-air/events/ling-3-2-air-strata-r9700-ordinary-core-2026-12-22/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22` |
| Model | ling-3.2-air |
| Producer (model catalog) | inclusionAI (Ant Group) |
| Tested artifact | ling-3.2-air |
| Precision | SQ-96 |
| Artifact SHA-256 | `856c29768eda280d7a2b29e593e8c74188d6e4b34aab73bc698a47e14fb06be1` |
| Campaign | `ling-3-2-air-strata-r9700-ordinary-core-2026-12-22` |
| Record date | 2026-12-22 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | Strata 0.2.33 |
| Runtime backend | `HIP` |
| Hardware (event registry) | AMD Radeon AI PRO R9700 / HIP |
| GPU (frozen export) | UNKNOWN |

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

#### 2026-12-22: Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding

HUMAN_ACCEPTED

Configuration: SQ-96: Strata 0.2.33 / AMD Radeon AI PRO R9700 / HIP (tier C 16K) · `ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-25">2026-12-25</time>
<h3><a href="#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25">Advanced Reasoning + Advanced Tool Use + Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Maya-S-IQ2_XXS · AI PRO R9700 · project-maya (HIP) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Advanced Tool Use:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li><strong>Model/Core:</strong> 55 PASS · 4 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 3 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/58c7388df42f81d2ef98abf275d30d9a7c29f7c3/models/ling-3.2-air/events/ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25/REPORT.md">Original report</a>
<a href="#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Advanced Tool Use + Model/Core + Advanced Coding (2026-12-25). Event: ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25. Configuration: ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25. Original evidence: https://github.com/WumboLabs/evaluations/blob/58c7388df42f81d2ef98abf275d30d9a7c29f7c3/models/ling-3.2-air/events/ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25/REPORT.md.</p>
<p><a href="#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

Experimental Maya HIP 16K HIGH: Core 55/59, both performance workloads complete. Advanced Reasoning 3/3, Coding 3/3, Tool Use 2/3 (recovery sequence failed). Advanced Long Context deferred.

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

##### advanced-reasoning (reasoning-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### advanced-tool-use (tool-use-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/5)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 57 PASS, 4 FAIL.

**Negative or limited outcomes:** 4 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

<figure class="lab-chart lab-capability">
<figcaption><strong>Scored outcomes by category</strong><span>59 scored capability checks · 55 PASS · 4 FAIL</span><span class="lab-chart-source">2026-12-25 · AI PRO R9700</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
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
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 17 | 3 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **30.97 GiB** (33,252,442,112 bytes).


<a id="ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">Streaming. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-25 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 39 input tokens</span><span class="lab-repeat-value">59.6–62.1 tok/s · n=3</span><small>No prompt reuse recorded · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:74.500000000000%;--plot-width:3.125000000000%"></b><i style="--plot-x:74.500000000000%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.375000000000%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.625000000000%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,700 input tokens</span><span class="lab-repeat-value">56 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:70.000000000000%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,700 input tokens</span><span class="lab-repeat-value">55.8–56.1 tok/s · n=2</span><small>3,188 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:69.750000000000%;--plot-width:0.375000000000%"></b><i style="--plot-x:69.750000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:70.125000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-25 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 39 input tokens</span><span class="lab-repeat-value">0.0753–0.1215 s · n=3</span><small>No prompt reuse recorded · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.765206850221%;--plot-width:2.307561649650%"></b><i style="--plot-x:6.072768499871%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.803120099474%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.765206850221%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,700 input tokens</span><span class="lab-repeat-value">1.344 s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:67.183890399610%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,700 input tokens</span><span class="lab-repeat-value">0.2619–0.2622 s · n=2</span><small>3,188 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:13.095367749338%;--plot-width:0.012621851056%"></b><i style="--plot-x:13.107989600394%;--plot-y:33.333333333333%"></i><i style="--plot-x:13.095367749338%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-25 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 39 input tokens</span><span class="lab-repeat-value">337.4–529.2 tok/s · n=3</span><small>No prompt reuse recorded · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:8.435000000000%;--plot-width:4.795000000000%"></b><i style="--plot-x:8.435000000000%;--plot-y:25.000000000000%"></i><i style="--plot-x:13.157500000000%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.230000000000%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,700 input tokens</span><span class="lab-repeat-value">2,771 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:69.282500000000%;--plot-y:50.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native uncached interval · tok/s</span><span class="lab-chart-source">2026-12-25 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Substantial workload · 3,700 input tokens</span><span class="lab-repeat-value">1,968–1,976 tok/s · n=2</span><small>3,188 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:98.425000000000%;--plot-width:0.380000000000%"></b><i style="--plot-x:98.425000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:98.805000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 39 input tokens</strong> (Native timing): 59.6, 61.9, 62.1 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,700 input tokens</strong> (Native timing): 56.0 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,700 input tokens</strong> (Native timing): 55.8, 56.1 tok/s</li>
<li><strong>Time to first token · Short workload · 39 input tokens</strong> (Recorded TTFT): 0.12145536999742035, 0.07606240198947489, 0.07530413700442296 s</li>
<li><strong>Time to first token · Substantial workload · 3,700 input tokens</strong> (Recorded TTFT): 1.3436778079922078 s</li>
<li><strong>Time to first token · Substantial workload · 3,700 input tokens</strong> (Recorded TTFT): 0.2621597920078784, 0.26190735498676077 s</li>
<li><strong>Prompt processing · Short workload · 39 input tokens</strong> (Native prefill): 337.4, 526.3, 529.2 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,700 input tokens</strong> (Native prefill): 2,771.3 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,700 input tokens</strong> (Native uncached interval): 1,968.5, 1,976.1 tok/s</li>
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


<a id="ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/58c7388df42f81d2ef98abf275d30d9a7c29f7c3/models/ling-3.2-air/events/ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25` |
| Model | ling-3.2-air |
| Producer (model catalog) | inclusionAI (Ant Group) |
| Tested artifact | ling-3.2-air |
| Precision | Maya-S-IQ2_XXS |
| Artifact SHA-256 | `9fed99fc3beff053b96f8ef1cc40bb1b1cf926e201a121803d38f7927f60dd74` |
| Campaign | `ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25` |
| Record date | 2026-12-26 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | project-maya 1.2.39-ling |
| Runtime backend | `HIP` |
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

| WELP section | Result | Scope |
|---|---|---|
| Core `model-baseline/5` | 55 PASS / 4 FAIL | Instruction following 15/15, reasoning and evidence 5/6, coding 5/5, structured output 2/2, reliability 17/20, Practical Context 8/8, native tools 3/3 |
| Formal performance | Both workloads COMPLETE | Three original samples each; not quality scores |
| Advanced Reasoning `reasoning-advanced/1` | 3 PASS / 0 FAIL | Constraint satisfaction, evidence integration and revision after changed conditions |
| Advanced Coding `coding-advanced/2` | 3 PASS / 0 FAIL | Module generation and two repairs; all 17 isolated checks passed |
| Advanced Tool Use `tool-use-advanced/1` | 2 PASS / 1 FAIL | Selection and permission passed; recovery failed |
| Advanced Long Context | DEFERRED / NOT_RUN | 12,288 input plus 4,096 reserved output requires 16,384 usable positions; eight short |

Core `document-synthesis-01` met mechanical requirements but failed factual attribution under blinded review. `evidence-xid` lacked a required evidence match. `strict-extract-09` and `strict-limit-05` missed exact response requirements; a mismatch alone does not establish a formatting-only cause. Success on bounded reasoning checks does not resolve these reliability limitations.

In `advanced-tool-recovery-01`, the simulated action sequence failed the frozen oracle despite the correct final value. Native call/result association remained intact across all eight calls, including batched calls. The failure was not an identifier error, permission violation, infrastructure failure, exceeded call limit or truncation. Three controlled scenarios do not establish unrestricted agent reliability.

##### Tested deployment

- [peasantsmith conversion](https://huggingface.co/peasantsmith/Ling-3.2-air-Maya-GGUF/tree/55c2cdbbe76c02aaf2cb88d7a8e247a9c94a6e3f) of [inclusionAI Ling-3.2-air](https://huggingface.co/inclusionAI/Ling-3.2-air), `Ling-3.2-air-Maya-S-IQ2_XXS.gguf`, 36,912,008,640 bytes, SHA-256 `9fed99fc3beff053b96f8ef1cc40bb1b1cf926e201a121803d38f7927f60dd74`. Both model cards declare MIT. The exact conversion-input commit is not attested. No weights or software distributed here; no upstream endorsement implied.
- [Project Maya v1.2.39 source](https://github.com/mw00/project-maya/tree/cc01646f2ce1cc27e4587415f3d645723b469714) with local concentrated expert placement, direct staged upload and corrected Ling tool-result association. Experimental engine SHA-256 `d5aca5f3f603db8a621bab19fcc7135c587512b28d5b49ada3264249a857dad9`; memory patch `62b60cbd72d90f20d6f36b328d2d69ff8235ac7a5137e1f4e1e53ffa15b063b0`; frontend patch `2fc9f7204a122dc3be11c7432bd11eff1395672a04b7304849f8c8f00155a0d2`. Original tokenizer and template (template SHA-256 `1097c60e6a7cfe181d9d7e4e9d075c6b96ecdbcc7932a913b3ce92017eedee20`). Not a test of later revisions.
- AMD Radeon AI PRO R9700 32 GB, gfx1201, HIP with ROCm Core 10.1.0, Ryzen 7 9800X3D, approximately 30.45 GiB usable host RAM, Samsung 9100 PRO NVMe. One 16,384-position slot, 16,376 usable, FP16 KV, 2,048 prefill chunk. CPU execution for uncovered experts, 6 GiB expert cap, zero additional desktop reserve with native headroom retained.
- HIGH, greedy temperature 0, top-p 1, seed 42. Native thinking and answer budgets, no generation clamping, speculation, MTP, vision, reply substitution or reply reuse. Prompt cache reuse is separate. Configured capacity is not a demonstrated full-window practical default.

##### Supplemental engineering measurements

The 34.38 GiB file exceeds physical VRAM. At 16K, 17,840 GPU and 2,640 unique host expert slots provided full coverage with zero SSD expert slots. Concentration changed placement, not the underlying indexing to fully compact storage. Approximately 5.80 GiB of host expert buffers included an estimated 2.06 GiB of duplicate payload, versus about 14.51 GiB **planned** duplication in a different unsuccessful automatic configuration. Neither number is whole-application RAM.

| Serving lifecycle | Startup s | Sampled device max GiB | Sampled serving engine RSS max GiB | Engine reads after readiness MB | Sampled engine swap max MiB |
|---|---:|---:|---:|---:|---:|
| Core | 15.42 | 30.97 | 8.10 | 7.21 | 0 |
| Advanced | 16.22 | 30.97 | 7.88 | 6.25 | 3.96 |

NVMe loading precedes readiness. Zero SSD expert slots does not mean zero disk activity. Process reads include other work; sampled device-wide readings are not continuous peaks. These runs do not establish long-duration production reliability.

Earlier, separate technical coding probes at occupied 8K and 14K measured about 53.6 and 51.8 decode tokens/s and 18.93 and 19.09 seconds to completion. Reasoning added substantial output. Executable code did not always satisfy strict raw-format requirements. These probes are not scored WELP results.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-25: Ling-3.2-Air Maya-S IQ2_XXS: experimental R9700 HIP Core, Advanced Reasoning, Coding and Tool Use

HUMAN_ACCEPTED

Configuration: Maya-S IQ2_XXS: experimental Project Maya v1.2.39 / R9700 HIP 16K HIGH · `ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25`.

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
- Model/Core performance: 0/2 required workloads fully measured. Unavailable measurements are not zero. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-short: unavailable measurements include sampled device memory. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-substantial: unavailable measurements include sampled device memory. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-short: The frozen Core run did not configure attempt-bound memory collection. Campaign-wide observations are not a substitute. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-substantial: The frozen Core run did not configure attempt-bound memory collection. Campaign-wide observations are not a substitute. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Supported conclusions: These replayed Core capability outcomes, the eight passed Practical Context checkpoints, and the three fixed Advanced Coding sandbox passes apply to the exact R9700 tier-C SQ-96 profile. Core timings are retained for the six original three-token responses with their cache and prompt accounting. The largest reported Practical Context prompt was 8,165 rendered tokens with a 4,096-token reserve. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Not established: The record does not establish attempt-bound memory consumption, sustained decode, useful fully occupied 16K context, general coding readiness, or causal speed differences against Nano, Cascade or Muse. Sampled memory and storage telemetry do not fill the formal performance gaps. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).

<details>
<summary>Sources for recurring guardrails</summary>

**Model and Agentic findings are independent.**

- [Ling-3.2-Air Maya-S IQ2_XXS: experimental R9700 HIP Core, Advanced Reasoning, Coding and Tool Use (2026-12-25)](/evaluations/ling-3-2-air#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25)
- [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](/evaluations/ling-3-2-air#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22)

**Performance is deployment-attributed, never model-quality credit.**

- [Ling-3.2-Air Maya-S IQ2_XXS: experimental R9700 HIP Core, Advanced Reasoning, Coding and Tool Use (2026-12-25)](/evaluations/ling-3-2-air#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25)
- [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](/evaluations/ling-3-2-air#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22)

**Missing metrics remain unknown; boundary memory samples are not true peaks.**

- [Ling-3.2-Air Maya-S IQ2_XXS: experimental R9700 HIP Core, Advanced Reasoning, Coding and Tool Use (2026-12-25)](/evaluations/ling-3-2-air#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25)
- [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](/evaluations/ling-3-2-air#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22)


</details>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>SQ-96: Strata 0.2.33 / AMD Radeon AI PRO R9700 / HIP (tier C 16K)<small>strata · SQ-96 · Strata (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: SQ-96: Strata 0.2.33 / AMD Radeon AI PRO R9700 / HIP (tier C 16K).
- Profile identity: `ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token tier-C NVMe-backed slot; 8-token margin; thinking OFF; no speculation or vision; isolated authorization/metering overlay.
- Artifact (as recorded): strata-engine/Ling-3.2-Air-Strata; Ling-3.2-Air-SQ-96.strata; revision d19a803a0d8edcc790151d26cad558a73b6dc556; 86845456384 bytes; SHA-256 856c29768eda280d7a2b29e593e8c74188d6e4b34aab73bc698a47e14fb06be1
- Artifact revision: d19a803a0d8edcc790151d26cad558a73b6dc556.
- Artifact format: strata.
- Runtime (as recorded): Strata 0.2.33.
- Hardware (profile registry): AMD Radeon AI PRO R9700 / HIP.
- GPU (frozen export): UNKNOWN.
- Sampling (as recorded): seed 42, temperature 0.0, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/ling-3.2-air/profiles/ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22/profile.json)

Events on this configuration:

- [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](/evaluations/ling-3-2-air#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Maya-S IQ2_XXS: experimental Project Maya v1.2.39 / R9700 HIP 16K HIGH<small>gguf · Maya-S-IQ2_XXS · project-maya (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Maya-S IQ2_XXS: experimental Project Maya v1.2.39 / R9700 HIP 16K HIGH.
- Profile identity: `ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot (16,376 usable), FP16 KV, HIGH greedy, seed 42. Concentrated placement and direct staged loading: 17,840 GPU / 2,640 unique host / zero SSD expert slots; 6 GiB host expert cap. Local tool-result association correction. No speculation or vision.
- Artifact (as recorded): peasantsmith/Ling-3.2-air-Maya-GGUF; Ling-3.2-air-Maya-S-IQ2_XXS.gguf; revision 55c2cdbbe76c02aaf2cb88d7a8e247a9c94a6e3f; 36,912,008,640 bytes; SHA-256 9fed99fc3beff053b96f8ef1cc40bb1b1cf926e201a121803d38f7927f60dd74
- Artifact revision: 55c2cdbbe76c02aaf2cb88d7a8e247a9c94a6e3f.
- Artifact format: gguf.
- Runtime (as recorded): project-maya 1.2.39-ling.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): seed 42, temperature 0.0, top_p 1.0.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/ling-3.2-air/profiles/ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25/profile.json)

Events on this configuration:

- [Ling-3.2-Air Maya-S IQ2_XXS: experimental R9700 HIP Core, Advanced Reasoning, Coding and Tool Use (2026-12-25)](/evaluations/ling-3-2-air#ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/ling-3.2-air)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-25 Advanced Reasoning + Advanced Tool Use + Model/Core + Advanced Coding</summary>

- Campaign: `ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25`
- Export disposition: WEBSITE_READY; publication date 2026-12-25
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/58c7388df42f81d2ef98abf275d30d9a7c29f7c3/models/ling-3.2-air/events/ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25/REPORT.md`
- Methodology snapshot: model-baseline/5
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-26
- Historical acceptance basis (including publication scope at the time, not current site status): Owner reviewed the complete experimental Maya-S HIGH deployment and accepted Core including four failures and both performance workloads, Advanced Reasoning, Advanced Coding and Advanced Tool Use including the failed recovery sequence. Findings only. Advanced Long Context was deferred, not tested.
- Review source SHA-256: `2124de8652c80fd28b565e5c8cc2500473a2184635591d1050c8f86263f8086a`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `96b8dd680108343809ba5f8e92e263badd3b8dc679236832421e4cc0c3e9911c` |
| advanced-tool-use | `d59345ba8ad7b080f01ed7457921eaf43c3fc32c8128bbcac44ac221b238ec94` |
| baseline | `120c8dfffc4b5f446c8302542749f6b2005e71060b9a1d59c82dca30132bb844` |
| coding | `33ed5b8bb7bb5194ebad5b94055c60d93b50f9c19f55b866dc10323a47f4e1b3` |

- Artifact revision: 55c2cdbbe76c02aaf2cb88d7a8e247a9c94a6e3f
- Artifact format: gguf
- Runtime backend: HIP
- Export identity: event_date `2026-12-25`, event_id `ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25`, event_type `welp-recharacterization`, model_id `ling-3.2-air`, profile_id `ling-3.2-air-maya-s-e-r9700-hip-greedy-on-2026-12-25`
- Export source pin: repository-cache WumboLabs/evaluations @ `58c7388df42f81d2ef98abf275d30d9a7c29f7c3` path models/ling-3.2-air/events/ling-3-2-air-maya-s-e16-high-r9700-core-2026-12-25/website-publication.json sha256 `8508655db65be56d95105109a5d704c8bcbde215c13f853465337eeaea47f49a`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core and three Advanced sections, including the failed recovery sequence.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-22 Model/Core + Advanced Coding</summary>

- Campaign: `ling-3-2-air-strata-r9700-ordinary-core-2026-12-22`
- Export disposition: WEBSITE_READY; publication date 2026-12-22
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/294c99229b02d120de368bc31780c815c6e12434/models/ling-3.2-air/events/ling-3-2-air-strata-r9700-ordinary-core-2026-12-22/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-22
- Historical acceptance basis (including publication scope at the time, not current site status): The owner explicitly accepted the exact Ling-3.2-Air SQ-96 Core and Advanced Coding results and public-safe publication: Core 58 PASS and 1 FAIL, Practical Context 8/8, Advanced Coding 3 PASS and 0 FAIL, combined independent replay 64/64, and formal performance coverage PARTIALLY_COMPLETE with both original memory measurement gaps preserved.
- Review source SHA-256: `d9d75d3322d133e24eb1dc32b2f6833fc907913a29fbb0fef2df02bd6d7a0810`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `e231b1bf6330667f53ef90ec1ae56bb47b1c3b0c7b4f1f653ee1c61f18ebbb6e` |
| coding | `2e132fb7f241573cea746abb6717db53c96b1c92f7edf2f340aa238f605a3fa8` |

- Artifact revision: d19a803a0d8edcc790151d26cad558a73b6dc556
- Artifact format: strata
- Runtime backend: HIP
- Export identity: event_date `2026-12-22`, event_id `ling-3-2-air-strata-r9700-ordinary-core-2026-12-22`, event_type `welp-recharacterization`, model_id `ling-3.2-air`, profile_id `ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22`
- Export source pin: repository-cache WumboLabs/evaluations @ `294c99229b02d120de368bc31780c815c6e12434` path models/ling-3.2-air/events/ling-3-2-air-strata-r9700-ordinary-core-2026-12-22/website-publication.json sha256 `db9846e8e7278b97c7d6f2ebd59fd67222d3f975c9dda824173f380c4e2d6109`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core and Advanced Coding; partial performance memory gaps retained.</small></p>

</details>
