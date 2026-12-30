+++
title = "IBM Granite 4.0 H Small"
description = "Tested configurations, results, and original evidence for IBM Granite 4.0 H Small."
template = "lab_model.html"
weight = 11

[extra]
kind = "model"
model_id = "granite-4.0-h-small"
vendor = "IBM"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-15
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable"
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

### Advanced Long Context {#advanced-long-context-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#granite-4-0-h-small-r9700-vulkan-batch13">2026-12-15 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-4}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>45</strong> PASS</li><li class="is-fail"><strong>14</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:45"></span><span class="is-fail" style="flex-grow:14"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#granite-4-0-h-small-r9700-vulkan-batch13">2026-12-15 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 45 PASS · 14 FAIL</span><span class="lab-chart-source">2026-12-15 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>5</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>7</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-15 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 47 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>61.47–63.26 tok/s</dd>
<dt>Substantial workload · 3,587 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>62.24–62.52 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 47 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.2397–0.2671 s</dd>
<dt>Substantial workload · 3,587 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>2.814–2.997 s</dd>
</dl></div>
</div>

[View the full measurements](#granite-4-0-h-small-r9700-vulkan-batch13-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Retention passed at 10,375 native prompt tokens; the configured 16,384 is not a demonstrated useful-context limit.

<p class="evaluation-card-source"><a href="#granite-4-0-h-small-r9700-vulkan-batch13">2026-12-15 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="granite-4-0-h-small-r9700-vulkan-batch13">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-15">2026-12-15</time>
<h3><a href="#granite-4-0-h-small-r9700-vulkan-batch13">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 45 PASS · 14 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 5 FAIL · Reliability 7 FAIL</li>
<li class="evaluation-brief-note">Retention passed at 10,375 native prompt tokens; the configured 16,384 is not a demonstrated useful-context limit.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/granite-4.0-h-small/events/granite-4-0-h-small-r9700-vulkan-batch13/REPORT.md">Original report</a>
<a href="#granite-4-0-h-small-r9700-vulkan-batch13-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="granite-4-0-h-small-r9700-vulkan-batch13-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-15). Event: granite-4-0-h-small-r9700-vulkan-batch13. Configuration: granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15. Original evidence: https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/granite-4.0-h-small/events/granite-4-0-h-small-r9700-vulkan-batch13/REPORT.md.</p>
<p><a href="#granite-4-0-h-small-r9700-vulkan-batch13" data-citation-permalink>Permanent event link</a></p>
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

##### advanced-long-context (long-context-advanced/1)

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>45</strong> PASS</li><li class="is-fail"><strong>14</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:45"></span><span class="is-fail" style="flex-grow:14"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 47 PASS, 14 FAIL.

**Negative or limited outcomes:** 14 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-journal-current-boot` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| reasoning | 1 | 5 | 6 | 6 | COMPLETE |
| reliability | 13 | 7 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **18.68 GiB** (20,062,404,608 bytes).


<a id="granite-4-0-h-small-r9700-vulkan-batch13-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-15 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 47 input tokens</span><span class="lab-repeat-value">61.47–63.26 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:76.837964101303%;--plot-width:2.230920711145%"></b><i style="--plot-x:79.068884812449%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.959336410128%;--plot-y:50.000000000000%"></i><i style="--plot-x:76.837964101303%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,587 input tokens</span><span class="lab-repeat-value">62.24–62.52 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:77.794373910879%;--plot-width:0.350162223155%"></b><i style="--plot-x:77.847667683876%;--plot-y:25.000000000000%"></i><i style="--plot-x:78.144536134034%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.794373910879%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-15 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 47 input tokens</span><span class="lab-repeat-value">0.2397–0.2671 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.992967500060%;--plot-width:0.683656999900%"></b><i style="--plot-x:6.676624499960%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.992967500060%;--plot-y:50.000000000000%"></i><i style="--plot-x:6.208300574508%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,587 input tokens</span><span class="lab-repeat-value">2.814–2.997 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:70.345893675403%;--plot-width:4.572173950146%"></b><i style="--plot-x:74.918067625549%;--plot-y:25.000000000000%"></i><i style="--plot-x:70.345893675403%;--plot-y:50.000000000000%"></i><i style="--plot-x:70.402285424643%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-15 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 47 input tokens</span><span class="lab-repeat-value">177.4–198 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:8.868359579904%;--plot-width:1.030044881539%"></b><i style="--plot-x:8.868359579904%;--plot-y:25.000000000000%"></i><i style="--plot-x:9.898404461443%;--plot-y:50.000000000000%"></i><i style="--plot-x:9.554127179662%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,587 input tokens</span><span class="lab-repeat-value">1,199–1,278 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:59.956287236582%;--plot-width:3.947407205774%"></b><i style="--plot-x:59.956287236582%;--plot-y:25.000000000000%"></i><i style="--plot-x:63.903694442356%;--plot-y:50.000000000000%"></i><i style="--plot-x:63.835936482264%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 47 input tokens</strong> (Native timing): 63.25510784995889, 62.36746912810278, 61.47037128104253 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,587 input tokens</strong> (Native timing): 62.27813414710096, 62.515628907226805, 62.235499128703005 tok/s</li>
<li><strong>Time to first token · Short workload · 47 input tokens</strong> (Recorded TTFT): 0.26706497999839485, 0.23971870000241324, 0.2483320229803212 s</li>
<li><strong>Time to first token · Substantial workload · 3,587 input tokens</strong> (Recorded TTFT): 2.9967227050219662, 2.813835747016128, 2.816091416985728 s</li>
<li><strong>Prompt processing · Short workload · 47 input tokens</strong> (Native prefill): 177.36719159807836, 197.96808922885108, 191.0825435932462 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,587 input tokens</strong> (Native prefill): 1,199.125744731636, 1,278.0738888471217, 1,276.718729645288 tok/s</li>
</ul></details>


<a id="granite-4-0-h-small-r9700-vulkan-batch13-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/granite-4.0-h-small/events/granite-4-0-h-small-r9700-vulkan-batch13/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15` |
| Model | granite-4.0-h-small |
| Producer (model catalog) | IBM |
| Tested artifact | granite-4.0-h-small |
| Precision | Q4_K_M |
| Artifact SHA-256 | `23c6019f2e6fa56eb8872ecf8d9d1e4b2ebf3c087fb5275257ea07602d2a38b6` |
| Campaign | `granite-4-0-h-small-r9700-vulkan-batch13` |
| Record date | 2026-12-15 |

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

#### 2026-12-15: IBM Granite 4.0 H Small: Model/Core and Advanced Long Context

HUMAN_ACCEPTED: exact tested deployment

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [IBM Granite 4.0 H Small: Model/Core and Advanced Long Context (2026-12-15)](#granite-4-0-h-small-r9700-vulkan-batch13).
- Performance is deployment-attributed, never model-quality credit. [IBM Granite 4.0 H Small: Model/Core and Advanced Long Context (2026-12-15)](#granite-4-0-h-small-r9700-vulkan-batch13).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [IBM Granite 4.0 H Small: Model/Core and Advanced Long Context (2026-12-15)](#granite-4-0-h-small-r9700-vulkan-batch13).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_K_M · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15`.
- Status: current.
- Deployment topology (as recorded): One slot, 16,384 configured tokens; Standard reasoning, FlashAttention ON, FP16 KV, full 41/41 GPU layers.
- Artifact (as recorded): ibm-granite/granite-4.0-h-small-GGUF; revision 6522095069a86fc3186b8632850e4373dd850cac; granite-4.0-h-small-Q4_K_M.gguf; 19476621984 bytes; SHA-256 23c6019f2e6fa56eb8872ecf8d9d1e4b2ebf3c087fb5275257ea07602d2a38b6
- Artifact revision: 6522095069a86fc3186b8632850e4373dd850cac.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c64af0410f2a8a5439a2e284227e60bf50b8c4a8/models/granite-4.0-h-small/profiles/granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15/profile.json)

Events on this configuration:

- [IBM Granite 4.0 H Small: Model/Core and Advanced Long Context (2026-12-15)](/evaluations/granite-4-0-h-small#granite-4-0-h-small-r9700-vulkan-batch13); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c64af0410f2a8a5439a2e284227e60bf50b8c4a8/models/granite-4.0-h-small)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-15 Advanced Long Context + Model/Core</summary>

- Campaign: `granite-4-0-h-small-r9700-vulkan-batch13`
- Export disposition: WEBSITE_READY; publication date 2026-12-15
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/granite-4.0-h-small/events/granite-4-0-h-small-r9700-vulkan-batch13/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-15
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted 45 passed and 14 failed Core capabilities, both performance workloads, and three passed Advanced Long Context cases. Retention at 10,375 prompt tokens is not validation of configured capacity. Exact conversion input revision is unattested.
- Review source SHA-256: `f53f33cf8a13a15f92b136f292c91e4ba484e35b9c39244de07cf7180700ddae`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `7ac19290de669278f0b5b210aa5e8cbb67564ce65851d7bc4edc89dc8d9be4b2` |
| baseline | `d0e24b6889ccb6ef3db40c82a4494ca1b2dbcaef26b7126ef93f5b1ca93208a4` |

- Artifact revision: 6522095069a86fc3186b8632850e4373dd850cac
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-15`, event_id `granite-4-0-h-small-r9700-vulkan-batch13`, event_type `welp-recharacterization`, model_id `granite-4.0-h-small`, profile_id `granite-4.0-h-small-r9700-vulkan-batch13-not-configurable-2026-12-15`
- Export source pin: repository-cache WumboLabs/evaluations @ `375a72fabe2997254d27fa2538aabb5be475e2f6` path models/granite-4.0-h-small/events/granite-4-0-h-small-r9700-vulkan-batch13/website-publication.json sha256 `5898c51ddf9a45b3096079207e0f2d1b4490c4b3e08b9449768a42d83b39bd8d`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; original implementation WELP Stable v1.7.2.</small></p>

</details>
