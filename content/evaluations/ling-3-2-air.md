+++
title = "Ling-3.2-Air SQ-96"
description = "Tested configurations, results, and original evidence for Ling-3.2-Air SQ-96."
template = "lab_model.html"
weight = 1

[extra]
kind = "model"
model_id = "ling-3.2-air"
vendor = "inclusionAI (Ant Group) / Strata"
findings_first = true
catalog_artifact = "strata · SQ-96"
catalog_profile_id = "ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-22
opening_condition = "SQ-96 · AI PRO R9700 · Strata (HIP) · Reasoning off"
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

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Configured 16,384-token tier-C NVMe-backed slot; eight Practical Context checkpoints passed up to 8,165 rendered tokens plus 4,096 reserve. Full-window usefulness and attempt-bound performance memory are not established.

<p class="evaluation-card-source"><a href="#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22">2026-12-22 event</a> · SQ-96 · AI PRO R9700 · Strata (HIP) · Reasoning off</p>

</article>

</div>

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
<li class="evaluation-brief-note">Configured 16,384-token tier-C NVMe-backed slot; eight Practical Context checkpoints passed up to 8,165 rendered tokens plus 4,096 reserve. Full-window usefulness and attempt-bound performance memory are not established.</li>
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
| Producer (model catalog) | inclusionAI (Ant Group) / Strata |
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

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Performance is deployment-attributed, never model-quality credit. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Model/Core performance: 0/2 required workloads fully measured. Unavailable measurements are not zero. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-short: unavailable measurements include sampled device memory. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-substantial: unavailable measurements include sampled device memory. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-short: The frozen Core run did not configure attempt-bound memory collection. Campaign-wide observations are not a substitute. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- perf-substantial: The frozen Core run did not configure attempt-bound memory collection. Campaign-wide observations are not a substitute. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Supported conclusions: These replayed Core capability outcomes, the eight passed Practical Context checkpoints, and the three fixed Advanced Coding sandbox passes apply to the exact R9700 tier-C SQ-96 profile. Core timings are retained for the six original three-token responses with their cache and prompt accounting. The largest reported Practical Context prompt was 8,165 rendered tokens with a 4,096-token reserve. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).
- Not established: The record does not establish attempt-bound memory consumption, sustained decode, useful fully occupied 16K context, general coding readiness, or causal speed differences against Nano, Cascade or Muse. Sampled memory and storage telemetry do not fill the formal performance gaps. [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22).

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
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/ling-3.2-air/profiles/ling-3.2-air-sq-96-r9700-hip-tier-c-16k-off-2026-12-22/profile.json)

Events on this configuration:

- [Ling-3.2-Air SQ-96: R9700 Strata Core and Advanced Coding (2026-12-22)](/evaluations/ling-3-2-air#ling-3-2-air-strata-r9700-ordinary-core-2026-12-22); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/ling-3.2-air)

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
