+++
title = "GPT-OSS-20B"
description = "Tested configurations, results, and original evidence for GPT-OSS-20B."
template = "lab_model.html"
weight = 11

[extra]
kind = "model"
model_id = "gpt-oss-20b"
vendor = "OpenAI"
findings_first = true
catalog_artifact = "GGUF · MXFP4"
catalog_profile_id = "gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-14
opening_condition = "MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on"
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

<p class="evaluation-card-source"><a href="#gpt-oss-20b-r9700-vulkan-batch13">2026-12-14 event</a> · MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-4}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>10</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:10"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#gpt-oss-20b-r9700-vulkan-batch13">2026-12-14 event</a> · MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 49 PASS · 10 FAIL</span><span class="lab-chart-source">2026-12-14 · MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>3</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-14 · MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 84 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>174.2–175.9 tok/s</dd>
<dt>Substantial workload · 3,624 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>169.9–170.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 84 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.09362–0.1003 s</dd>
<dt>Substantial workload · 3,624 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9967–1.055 s</dd>
</dl></div>
</div>

[View the full measurements](#gpt-oss-20b-r9700-vulkan-batch13-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

One slot configured for 16,384 tokens; no claim of a measured maximum.

<p class="evaluation-card-source"><a href="#gpt-oss-20b-r9700-vulkan-batch13">2026-12-14 event</a> · MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="gpt-oss-20b-r9700-vulkan-batch13">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-14">2026-12-14</time>
<h3><a href="#gpt-oss-20b-r9700-vulkan-batch13">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">MXFP4 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 49 PASS · 10 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 3 FAIL · Reliability 5 FAIL</li>
<li class="evaluation-brief-note">One slot configured for 16,384 tokens; no claim of a measured maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/gpt-oss-20b/events/gpt-oss-20b-r9700-vulkan-batch13/REPORT.md">Original report</a>
<a href="#gpt-oss-20b-r9700-vulkan-batch13-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="gpt-oss-20b-r9700-vulkan-batch13-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-12-14). Event: gpt-oss-20b-r9700-vulkan-batch13. Configuration: gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14. Original evidence: https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/gpt-oss-20b/events/gpt-oss-20b-r9700-vulkan-batch13/REPORT.md.</p>
<p><a href="#gpt-oss-20b-r9700-vulkan-batch13" data-citation-permalink>Permanent event link</a></p>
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


##### baseline (model-baseline/4)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>10</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:10"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 51 PASS, 10 FAIL.

**Negative or limited outcomes:** 10 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| reasoning | 3 | 3 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **11.20 GiB** (12,022,972,416 bytes).


<a id="gpt-oss-20b-r9700-vulkan-batch13-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-14 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 84 input tokens</span><span class="lab-repeat-value">174.2–175.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.086773260877%;--plot-width:0.886567298000%"></b><i style="--plot-x:87.086773260877%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.973340558877%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.876859913740%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,624 input tokens</span><span class="lab-repeat-value">169.9–170.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.947676276541%;--plot-width:0.124229739258%"></b><i style="--plot-x:84.947676276541%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.964173440199%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.071906015799%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-14 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 84 input tokens</span><span class="lab-repeat-value">0.09362–0.1003 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.680975101655%;--plot-width:0.335194848594%"></b><i style="--plot-x:5.016169950250%;--plot-y:25.000000000000%"></i><i style="--plot-x:4.680975101655%;--plot-y:50.000000000000%"></i><i style="--plot-x:4.714514099760%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,624 input tokens</span><span class="lab-repeat-value">0.9967–1.055 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:49.832553201122%;--plot-width:2.938349801116%"></b><i style="--plot-x:52.770903002238%;--plot-y:25.000000000000%"></i><i style="--plot-x:49.832553201122%;--plot-y:50.000000000000%"></i><i style="--plot-x:49.897608350147%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-14 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 84 input tokens</span><span class="lab-repeat-value">1,058–1,162 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:26.453360206588%;--plot-width:2.593488210359%"></b><i style="--plot-x:26.453360206588%;--plot-y:25.000000000000%"></i><i style="--plot-x:29.046848416947%;--plot-y:50.000000000000%"></i><i style="--plot-x:28.886626867314%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,624 input tokens</span><span class="lab-repeat-value">3,529–3,752 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:88.229107425268%;--plot-width:5.583116949550%"></b><i style="--plot-x:88.229107425268%;--plot-y:25.000000000000%"></i><i style="--plot-x:93.812224374818%;--plot-y:50.000000000000%"></i><i style="--plot-x:93.676718130271%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 84 input tokens</strong> (Native timing): 174.17354652175428, 175.94668111775405, 175.75371982748015 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,624 input tokens</strong> (Native timing): 169.89535255308218, 169.92834688039878, 170.14381203159815 tok/s</li>
<li><strong>Time to first token · Short workload · 84 input tokens</strong> (Recorded TTFT): 0.1003233990049921, 0.09361950203310698, 0.09429028199519962 s</li>
<li><strong>Time to first token · Substantial workload · 3,624 input tokens</strong> (Recorded TTFT): 1.055418060044758, 0.9966510640224442, 0.9979521670029499 s</li>
<li><strong>Prompt processing · Short workload · 84 input tokens</strong> (Native prefill): 1,058.1344082635258, 1,161.8739366778705, 1,155.465074692564 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,624 input tokens</strong> (Native prefill): 3,529.1642970107278, 3,752.4889749927256, 3,747.068725210824 tok/s</li>
</ul></details>


<a id="gpt-oss-20b-r9700-vulkan-batch13-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/gpt-oss-20b/events/gpt-oss-20b-r9700-vulkan-batch13/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14` |
| Model | gpt-oss-20b |
| Producer (model catalog) | OpenAI |
| Tested artifact | gpt-oss-20b |
| Precision | MXFP4 |
| Artifact SHA-256 | `27cd6c432c7672cb812a92f611cf3ba7bbc35928262bb1e1253ff4ee6ae35901` |
| Campaign | `gpt-oss-20b-r9700-vulkan-batch13` |
| Record date | 2026-12-14 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c |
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

#### 2026-12-14: GPT-OSS-20B: Model/Core and Advanced Tool Use

HUMAN_ACCEPTED: exact tested deployment

Configuration: MXFP4: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [GPT-OSS-20B: Model/Core and Advanced Tool Use (2026-12-14)](#gpt-oss-20b-r9700-vulkan-batch13).
- Performance is deployment-attributed, never model-quality credit. [GPT-OSS-20B: Model/Core and Advanced Tool Use (2026-12-14)](#gpt-oss-20b-r9700-vulkan-batch13).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [GPT-OSS-20B: Model/Core and Advanced Tool Use (2026-12-14)](#gpt-oss-20b-r9700-vulkan-batch13).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>MXFP4: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · MXFP4 · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: MXFP4: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14`.
- Status: current.
- Deployment topology (as recorded): One slot, 16,384 configured tokens; reasoning ON/medium, FlashAttention ON, compact SWA, full GPU layer residency.
- Artifact (as recorded): ggml-org/gpt-oss-20b-GGUF; revision ef9b12f2ff56c69cf32153a02784e7a3c88bf524; gpt-oss-20b-MXFP4.gguf; 12109566624 bytes; SHA-256 27cd6c432c7672cb812a92f611cf3ba7bbc35928262bb1e1253ff4ee6ae35901
- Artifact revision: ef9b12f2ff56c69cf32153a02784e7a3c88bf524.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/gpt-oss-20b/profiles/gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14/profile.json)

Events on this configuration:

- [GPT-OSS-20B: Model/Core and Advanced Tool Use (2026-12-14)](/evaluations/gpt-oss-20b#gpt-oss-20b-r9700-vulkan-batch13); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/gpt-oss-20b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-14 Advanced Tool Use + Model/Core</summary>

- Campaign: `gpt-oss-20b-r9700-vulkan-batch13`
- Export disposition: WEBSITE_READY; publication date 2026-12-14
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/gpt-oss-20b/events/gpt-oss-20b-r9700-vulkan-batch13/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-15
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted 49 passed and 10 failed Core capabilities, both performance workloads, and three passed Advanced Tool Use cases for this deployment. Agentic remains outside scope.
- Review source SHA-256: `f53f33cf8a13a15f92b136f292c91e4ba484e35b9c39244de07cf7180700ddae`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `8d2ed1fc011861e65087e4fcc9214574e74fc10f3888908377572534c17d4971` |
| baseline | `3af3dc5e078d6c3056774aa71ff9b8c5baf4d4f98401c002b8a70e95458bb73d` |

- Artifact revision: ef9b12f2ff56c69cf32153a02784e7a3c88bf524
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-14`, event_id `gpt-oss-20b-r9700-vulkan-batch13`, event_type `welp-recharacterization`, model_id `gpt-oss-20b`, profile_id `gpt-oss-20b-r9700-vulkan-batch13-on-2026-12-14`
- Export source pin: repository-cache WumboLabs/evaluations @ `375a72fabe2997254d27fa2538aabb5be475e2f6` path models/gpt-oss-20b/events/gpt-oss-20b-r9700-vulkan-batch13/website-publication.json sha256 `afcd62e6da78f1e61e957186511ac980069a28ae7095eb606f91753209e26e17`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; original implementation WELP Stable v1.7.2.</small></p>

</details>
