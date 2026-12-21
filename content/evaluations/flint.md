+++
title = "Recursive Flint"
description = "Tested configurations, results, and original evidence for Recursive Flint."
template = "lab_model.html"
weight = 13

[extra]
kind = "model"
model_id = "flint"
vendor = "RecursiveSI"
findings_first = true
catalog_artifact = "GGUF · Q4_1"
catalog_profile_id = "flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-13
opening_condition = "Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable"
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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>56</strong> PASS</li><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:56"></span><span class="is-fail" style="flex-grow:2"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#flint-r9700-vulkan-batch12-retry">2026-12-13 event</a> · Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#flint-r9700-vulkan-batch12-retry">2026-12-13 event</a> · Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 56 PASS · 2 FAIL</span><span class="lab-chart-source">2026-12-13 · Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="18" height="10"/><rect class="lab-bar-fail" x="18" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>18</b> PASS · <b>1</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-13 · Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 19 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>113.7–116.9 tok/s</dd>
<dt>Substantial workload · 3,559 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>109.3–110.3 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 19 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05594–0.07324 s</dd>
<dt>Substantial workload · 3,559 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.565–1.61 s</dd>
</dl></div>
</div>

[View the full measurements](#flint-r9700-vulkan-batch12-retry-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

8/8 bounded Practical Context probes passed; largest measured prompt 8,148 tokens. Configured capacity is 16,384 and is not a validated useful maximum.

<p class="evaluation-card-source"><a href="#flint-r9700-vulkan-batch12-retry">2026-12-13 event</a> · Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="flint-r9700-vulkan-batch12-retry">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-13">2026-12-13</time>
<h3><a href="#flint-r9700-vulkan-batch12-retry">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_1 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 56 PASS · 2 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">8/8 bounded Practical Context probes passed; largest measured prompt 8,148 tokens. Configured capacity is 16,384 and is not a validated useful maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/flint/events/flint-r9700-vulkan-batch12-retry/REPORT.md">Original report</a>
<a href="#flint-r9700-vulkan-batch12-retry-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="flint-r9700-vulkan-batch12-retry-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-13). Event: flint-r9700-vulkan-batch12-retry. Configuration: flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13. Original evidence: https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/flint/events/flint-r9700-vulkan-batch12-retry/REPORT.md.</p>
<p><a href="#flint-r9700-vulkan-batch12-retry" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>56</strong> PASS</li><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:56"></span><span class="is-fail" style="flex-grow:2"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 58 PASS, 2 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 2 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 18 | 1 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **23.69 GiB** (25,438,453,760 bytes).


<a id="flint-r9700-vulkan-batch12-retry-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-13 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 19 input tokens</span><span class="lab-repeat-value">113.7–116.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:56.860180815375%;--plot-width:1.591820612750%"></b><i style="--plot-x:56.860180815375%;--plot-y:25.000000000000%"></i><i style="--plot-x:58.096446381691%;--plot-y:50.000000000000%"></i><i style="--plot-x:58.452001428125%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,559 input tokens</span><span class="lab-repeat-value">109.3–110.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:54.665829807050%;--plot-width:0.467040410174%"></b><i style="--plot-x:55.132870217224%;--plot-y:25.000000000000%"></i><i style="--plot-x:54.665829807050%;--plot-y:50.000000000000%"></i><i style="--plot-x:54.774585674214%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-13 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 19 input tokens</span><span class="lab-repeat-value">0.05594–0.07324 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.796888349985%;--plot-width:0.865063699894%"></b><i style="--plot-x:3.661952049879%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.138006450899%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.796888349985%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,559 input tokens</span><span class="lab-repeat-value">1.565–1.61 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.242269100156%;--plot-width:2.237025799695%"></b><i style="--plot-x:80.479294899851%;--plot-y:25.000000000000%"></i><i style="--plot-x:78.242269100156%;--plot-y:50.000000000000%"></i><i style="--plot-x:78.388175248983%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-13 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 19 input tokens</span><span class="lab-repeat-value">325.8–450.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:8.145836191521%;--plot-width:3.112489043718%"></b><i style="--plot-x:8.145836191521%;--plot-y:25.000000000000%"></i><i style="--plot-x:9.629419396692%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.258325235240%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,559 input tokens</span><span class="lab-repeat-value">2,238–2,303 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:55.948633526547%;--plot-width:1.621322300361%"></b><i style="--plot-x:55.948633526547%;--plot-y:25.000000000000%"></i><i style="--plot-x:57.569955826908%;--plot-y:50.000000000000%"></i><i style="--plot-x:57.551820894982%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 19 input tokens</strong> (Native timing): 113.72036163074998, 116.19289276338102, 116.90400285624914 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,559 input tokens</strong> (Native timing): 110.26574043444701, 109.33165961409973, 109.54917134842859 tok/s</li>
<li><strong>Time to first token · Short workload · 19 input tokens</strong> (Recorded TTFT): 0.07323904099757783, 0.06276012901798822, 0.05593776699970476 s</li>
<li><strong>Time to first token · Substantial workload · 3,559 input tokens</strong> (Recorded TTFT): 1.6095858979970217, 1.5648453820031136, 1.5677635049796663 s</li>
<li><strong>Prompt processing · Short workload · 19 input tokens</strong> (Native prefill): 325.83344766085884, 385.1767758676613, 450.33300940958975 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,559 input tokens</strong> (Native prefill): 2,237.945341061864, 2,302.7982330763098, 2,302.07283579927 tok/s</li>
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


<a id="flint-r9700-vulkan-batch12-retry-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/flint/events/flint-r9700-vulkan-batch12-retry/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13` |
| Model | flint |
| Producer (model catalog) | RecursiveSI |
| Tested artifact | flint |
| Precision | Q4_1 |
| Artifact SHA-256 | `43c07baccdba42eb7528a9630ee15699b1942c297291dc1b39a061f508ee1a4b` |
| Campaign | `flint-r9700-vulkan-batch12-retry` |
| Record date | 2026-12-13 |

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

#### 2026-12-13: Recursive Flint: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact tested deployment

Configuration: Q4_1: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Recursive Flint: Model/Core and Advanced Coding (2026-12-13)](#flint-r9700-vulkan-batch12-retry).
- Performance is deployment-attributed, never model-quality credit. [Recursive Flint: Model/Core and Advanced Coding (2026-12-13)](#flint-r9700-vulkan-batch12-retry).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Recursive Flint: Model/Core and Advanced Coding (2026-12-13)](#flint-r9700-vulkan-batch12-retry).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_1: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_1 · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q4_1: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13`.
- Status: current.
- Deployment topology (as recorded): One slot, 16,384 configured tokens. Reasoning is not configurable; FlashAttention on, 50/50 layers resident, compact sliding-window attention.
- Artifact (as recorded): RecursiveSI/flint-int4-gguf; revision 9c47151036bc2c34331142dda04488bceab2bc9f; flint-int4-q4_1.gguf; 25992966976 bytes; SHA-256 43c07baccdba42eb7528a9630ee15699b1942c297291dc1b39a061f508ee1a4b
- Artifact revision: 9c47151036bc2c34331142dda04488bceab2bc9f.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/949f228ff225d3673e81da98a5328e891629f42a/models/flint/profiles/flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13/profile.json)

Events on this configuration:

- [Recursive Flint: Model/Core and Advanced Coding (2026-12-13)](/evaluations/flint#flint-r9700-vulkan-batch12-retry); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/949f228ff225d3673e81da98a5328e891629f42a/models/flint)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-13 Model/Core + Advanced Coding</summary>

- Campaign: `flint-r9700-vulkan-batch12-retry`
- Export disposition: WEBSITE_READY; publication date 2026-12-13
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/flint/events/flint-r9700-vulkan-batch12-retry/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-15
- Historical acceptance basis (including publication scope at the time, not current site status): Owner reaffirmed prior scientific acceptance of the original Flint Q4_1 retry: 56 passes, two failures and one budget-limited capability; two separate performance workloads and all three Advanced Coding results. Preserve the interrupted attempt, paging annotations and measured context bounds.
- Review source SHA-256: `66f118a164d1a0b990364d5c9aa8cc5ae633d8b26dd4472ac07763a978cd24b0`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `62522a531e9a4de55fb18e716307bc8824aaa236cddb4e0b8863a93356bafc3a` |
| coding | `c0b1bb2c13716ae6d53f8755e3f8ce49325bebb5eed049e82811890c7d1fe589` |

- Artifact revision: 9c47151036bc2c34331142dda04488bceab2bc9f
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-13`, event_id `flint-r9700-vulkan-batch12-retry`, event_type `welp-recharacterization`, model_id `flint`, profile_id `flint-r9700-vulkan-batch12-retry-not-configurable-2026-12-13`
- Export source pin: repository-cache WumboLabs/evaluations @ `644a214e9fdbded1efdc7e59a0c539e77ab6fc45` path models/flint/events/flint-r9700-vulkan-batch12-retry/website-publication.json sha256 `15bfb4f7a521af45a7e4a2fd4102fa6ac2ae816c130086cea382534d6ccd05e5`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; original implementation: v1.7.0 Core and Coding.</small></p>

</details>
