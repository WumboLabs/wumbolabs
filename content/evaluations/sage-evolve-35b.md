+++
title = "Sage-Evolve-35B"
description = "Tested configurations, results, and original evidence for Sage-Evolve-35B."
template = "lab_model.html"
weight = 11

[extra]
kind = "model"
model_id = "sage-evolve-35b"
vendor = "Shanghai AI Lab / InternLM"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-13
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#sage-evolve-35b-r9700-vulkan-batch12">2026-12-13 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#sage-evolve-35b-r9700-vulkan-batch12">2026-12-13 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 54 PASS · 5 FAIL</span><span class="lab-chart-source">2026-12-13 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-13 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>120.2–121.3 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>116.5–117.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.07225–0.08408 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.636–1.675 s</dd>
</dl></div>
</div>

[View the full measurements](#sage-evolve-35b-r9700-vulkan-batch12-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

8/8 bounded Practical Context probes passed. The configured 16,384 tokens are not a validated useful maximum.

<p class="evaluation-card-source"><a href="#sage-evolve-35b-r9700-vulkan-batch12">2026-12-13 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="sage-evolve-35b-r9700-vulkan-batch12">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-13">2026-12-13</time>
<h3><a href="#sage-evolve-35b-r9700-vulkan-batch12">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 54 PASS · 5 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 4 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">8/8 bounded Practical Context probes passed. The configured 16,384 tokens are not a validated useful maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/sage-evolve-35b/events/sage-evolve-35b-r9700-vulkan-batch12/REPORT.md">Original report</a>
<a href="#sage-evolve-35b-r9700-vulkan-batch12-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="sage-evolve-35b-r9700-vulkan-batch12-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-13). Event: sage-evolve-35b-r9700-vulkan-batch12. Configuration: sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13. Original evidence: https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/sage-evolve-35b/events/sage-evolve-35b-r9700-vulkan-batch12/REPORT.md.</p>
<p><a href="#sage-evolve-35b-r9700-vulkan-batch12" data-citation-permalink>Permanent event link</a></p>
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 56 PASS, 5 FAIL.

**Negative or limited outcomes:** 5 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **19.69 GiB** (21,141,389,312 bytes).


<a id="sage-evolve-35b-r9700-vulkan-batch12-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-13 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">120.2–121.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.079584874759%;--plot-width:0.574162820607%"></b><i style="--plot-x:60.079584874759%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.608023007802%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.653747695365%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">116.5–117.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:58.227904016320%;--plot-width:0.342099255522%"></b><i style="--plot-x:58.570003271842%;--plot-y:25.000000000000%"></i><i style="--plot-x:58.227904016320%;--plot-y:50.000000000000%"></i><i style="--plot-x:58.353544676010%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-13 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.07225–0.08408 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.612301699468%;--plot-width:0.591879700369%"></b><i style="--plot-x:4.204181399837%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.612301699468%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.634834899276%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1.636–1.675 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:81.810532951204%;--plot-width:1.942917198176%"></b><i style="--plot-x:83.753450149379%;--plot-y:25.000000000000%"></i><i style="--plot-x:81.810532951204%;--plot-y:50.000000000000%"></i><i style="--plot-x:81.881801348936%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-13 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">353.8–413 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:8.844375587084%;--plot-width:1.481053452295%"></b><i style="--plot-x:8.844375587084%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.325429039379%;--plot-y:50.000000000000%"></i><i style="--plot-x:10.283250358141%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">2,173–2,227 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:54.336368623674%;--plot-width:1.335743652049%"></b><i style="--plot-x:54.336368623674%;--plot-y:25.000000000000%"></i><i style="--plot-x:55.672112275724%;--plot-y:50.000000000000%"></i><i style="--plot-x:55.610585533954%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 120.1591697495175, 121.21604601560367, 121.30749539073061 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 117.14000654368313, 116.45580803263977, 116.70708935202079 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.08408362799673341, 0.0722460339893587, 0.07269669798552059 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 1.675069002987584, 1.6362106590240728, 1.6376360269787256 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 353.77502348334207, 413.017161575162, 411.33001432563157 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 2,173.4547449469724, 2,226.8844910289504, 2,224.4234213581426 tok/s</li>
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


<a id="sage-evolve-35b-r9700-vulkan-batch12-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/sage-evolve-35b/events/sage-evolve-35b-r9700-vulkan-batch12/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13` |
| Model | sage-evolve-35b |
| Producer (model catalog) | Shanghai AI Lab / InternLM |
| Tested artifact | sage-evolve-35b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `b416482542d4f8c6477869e5b9ed2c0647874826a33494481f81ff7cbaf0c974` |
| Campaign | `sage-evolve-35b-r9700-vulkan-batch12` |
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

#### 2026-12-13: Sage-Evolve-35B: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact tested deployment

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Sage-Evolve-35B: Model/Core and Advanced Coding (2026-12-13)](#sage-evolve-35b-r9700-vulkan-batch12).
- Performance is deployment-attributed, never model-quality credit. [Sage-Evolve-35B: Model/Core and Advanced Coding (2026-12-13)](#sage-evolve-35b-r9700-vulkan-batch12).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Sage-Evolve-35B: Model/Core and Advanced Coding (2026-12-13)](#sage-evolve-35b-r9700-vulkan-batch12).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_K_M · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13`.
- Status: current.
- Deployment topology (as recorded): One slot, 16,384 configured tokens. Reasoning ON, embedded MTP disabled, FlashAttention on, 42/42 layers reported offloaded.
- Artifact (as recorded): bartowski/Sage-Evolve-35B-GGUF; revision 440032e9cbe4f65a32bf8d000e265329254ab32b; Sage-Evolve-35B-Q4_K_M.gguf; 21621065440 bytes; SHA-256 b416482542d4f8c6477869e5b9ed2c0647874826a33494481f81ff7cbaf0c974
- Artifact revision: 440032e9cbe4f65a32bf8d000e265329254ab32b.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/89b0cd6e31f44f1d5d73d2eadf266524b1a5e495/models/sage-evolve-35b/profiles/sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13/profile.json)

Events on this configuration:

- [Sage-Evolve-35B: Model/Core and Advanced Coding (2026-12-13)](/evaluations/sage-evolve-35b#sage-evolve-35b-r9700-vulkan-batch12); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/89b0cd6e31f44f1d5d73d2eadf266524b1a5e495/models/sage-evolve-35b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-13 Model/Core + Advanced Coding</summary>

- Campaign: `sage-evolve-35b-r9700-vulkan-batch12`
- Export disposition: WEBSITE_READY; publication date 2026-12-13
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/sage-evolve-35b/events/sage-evolve-35b-r9700-vulkan-batch12/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-15
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact Sage-Evolve deployment: 54 passes, five failures, both performance workloads, and three Advanced Coding passes. Preserve Core v1.7.0 and Coding v1.7.1 attribution.
- Review source SHA-256: `66f118a164d1a0b990364d5c9aa8cc5ae633d8b26dd4472ac07763a978cd24b0`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `5b2d26267eb932f04f29fedda631a30bee0c963eb12bbd0b87e5e29c021a9de6` |
| coding | `26a41d8aa290132753552f268693ea587e88c400589ff722d7d39d81cfb0186c` |

- Artifact revision: 440032e9cbe4f65a32bf8d000e265329254ab32b
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-13`, event_id `sage-evolve-35b-r9700-vulkan-batch12`, event_type `welp-recharacterization`, model_id `sage-evolve-35b`, profile_id `sage-evolve-35b-r9700-vulkan-batch12-on-2026-12-13`
- Export source pin: repository-cache WumboLabs/evaluations @ `644a214e9fdbded1efdc7e59a0c539e77ab6fc45` path models/sage-evolve-35b/events/sage-evolve-35b-r9700-vulkan-batch12/website-publication.json sha256 `2bb20374413177d301d077b9e443776f56fffb303f8154ef18e20b41e9cf4561`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; original implementation: v1.7.0 Core and v1.7.1 Coding.</small></p>

</details>
