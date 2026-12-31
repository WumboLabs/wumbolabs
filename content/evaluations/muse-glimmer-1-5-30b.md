+++
title = "Muse Glimmer 1.5-30B"
description = "Tested configurations, results, and original evidence for Muse Glimmer 1.5-30B."
template = "lab_model.html"
weight = 15

[extra]
kind = "model"
model_id = "muse-glimmer-1.5-30b"
vendor = "Meta Superintelligence Labs"
findings_first = true
catalog_artifact = "GGUF · Q4_K"
catalog_profile_id = "muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-19
opening_condition = "Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on"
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
<p class="evaluation-denominator">56 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>53</strong> PASS</li><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:53"></span><span class="is-fail" style="flex-grow:3"></span></div>
</div>

3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#muse-glimmer-1-5-30b-r9700-vulkan-ordinary">2026-12-19 event</a> · Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#muse-glimmer-1-5-30b-r9700-vulkan-ordinary">2026-12-19 event</a> · Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>56 scored capability checks · 53 PASS · 3 FAIL</span><span class="lab-chart-source">2026-12-19 · Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="18" height="10"/><rect class="lab-bar-fail" x="18" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>18</b> PASS · <b>2</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-19 · Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 169 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>38.01–38.07 tok/s</dd>
<dt>Substantial workload · 3,769 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>37.68–37.69 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 169 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.3724–0.4284 s</dd>
<dt>Substantial workload · 3,769 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.6–3.652 s</dd>
</dl></div>
</div>

[View the full measurements](#muse-glimmer-1-5-30b-r9700-vulkan-ordinary-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Practical context: 5 PASS and 3 BUDGET_LIMITED. The 16,384-token configured capacity is not a verified useful context default or maximum.

<p class="evaluation-card-source"><a href="#muse-glimmer-1-5-30b-r9700-vulkan-ordinary">2026-12-19 event</a> · Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="muse-glimmer-1-5-30b-r9700-vulkan-ordinary">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-19">2026-12-19</time>
<h3><a href="#muse-glimmer-1-5-30b-r9700-vulkan-ordinary">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K · AI PRO R9700 · llama.cpp b0 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 53 PASS · 3 FAIL · 56 scored. 3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 2 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">Practical context: 5 PASS and 3 BUDGET_LIMITED. The 16,384-token configured capacity is not a verified useful context default or maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/bc110302c25369ba2882ffed40390ed921e6d535/models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/REPORT.md">Original report</a>
<a href="#muse-glimmer-1-5-30b-r9700-vulkan-ordinary-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="muse-glimmer-1-5-30b-r9700-vulkan-ordinary-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-19). Event: muse-glimmer-1-5-30b-r9700-vulkan-ordinary. Configuration: muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19. Original evidence: https://github.com/WumboLabs/evaluations/blob/bc110302c25369ba2882ffed40390ed921e6d535/models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/REPORT.md.</p>
<p><a href="#muse-glimmer-1-5-30b-r9700-vulkan-ordinary" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">56 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>53</strong> PASS</li><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:53"></span><span class="is-fail" style="flex-grow:3"></span></div>
</div>

3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 55 PASS, 3 FAIL, 3 NOT_EVALUABLE.

**Negative or limited outcomes:** 3 FAIL; 3 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v3-4096-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-8192-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 5 | 0 | 8 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 18 | 2 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **14.33 GiB** (15,388,901,376 bytes).


<a id="muse-glimmer-1-5-30b-r9700-vulkan-ordinary-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-19 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 169 input tokens</span><span class="lab-repeat-value">38.01–38.07 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:95.024757116721%;--plot-width:0.157095215192%"></b><i style="--plot-x:95.024757116721%;--plot-y:25.000000000000%"></i><i style="--plot-x:95.176537672143%;--plot-y:50.000000000000%"></i><i style="--plot-x:95.181852331913%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,769 input tokens</span><span class="lab-repeat-value">37.68–37.69 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:94.209701901095%;--plot-width:0.011398546362%"></b><i style="--plot-x:94.221100447457%;--plot-y:25.000000000000%"></i><i style="--plot-x:94.209701901095%;--plot-y:50.000000000000%"></i><i style="--plot-x:94.218997299595%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-19 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 169 input tokens</span><span class="lab-repeat-value">0.3724–0.4284 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:9.309896973718%;--plot-width:1.398928400886%"></b><i style="--plot-x:10.708825374604%;--plot-y:25.000000000000%"></i><i style="--plot-x:9.309896973718%;--plot-y:50.000000000000%"></i><i style="--plot-x:9.521757425682%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,769 input tokens</span><span class="lab-repeat-value">3.6–3.652 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.005212524557%;--plot-width:1.299939076125%"></b><i style="--plot-x:91.305151600682%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.192658275191%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.005212524557%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-19 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 169 input tokens</span><span class="lab-repeat-value">496–592.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:24.801004954331%;--plot-width:4.815487751951%"></b><i style="--plot-x:24.801004954331%;--plot-y:25.000000000000%"></i><i style="--plot-x:29.616492706281%;--plot-y:50.000000000000%"></i><i style="--plot-x:28.778791563216%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,769 input tokens</span><span class="lab-repeat-value">1,059–1,075 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.939988330448%;--plot-width:0.816658509919%"></b><i style="--plot-x:52.939988330448%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.657187941953%;--plot-y:50.000000000000%"></i><i style="--plot-x:53.756646840367%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 169 input tokens</strong> (Native timing): 38.00990284668833, 38.07061506885705, 38.07274093276523 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,769 input tokens</strong> (Native timing): 37.68844017898289, 37.683880760438065, 37.68759891983783 tok/s</li>
<li><strong>Time to first token · Short workload · 169 input tokens</strong> (Recorded TTFT): 0.4283530149841681, 0.37239587894873694, 0.38087029702728614 s</li>
<li><strong>Time to first token · Substantial workload · 3,769 input tokens</strong> (Recorded TTFT): 3.6522060640272684, 3.6077063310076483, 3.600208500982262 s</li>
<li><strong>Prompt processing · Short workload · 169 input tokens</strong> (Native prefill): 496.02009908661864, 592.3298541256299, 575.5758312643254 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,769 input tokens</strong> (Native prefill): 1,058.7997666089557, 1,073.1437588390572, 1,075.132936807343 tok/s</li>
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


<a id="muse-glimmer-1-5-30b-r9700-vulkan-ordinary-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/bc110302c25369ba2882ffed40390ed921e6d535/models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19` |
| Model | muse-glimmer-1.5-30b |
| Producer (model catalog) | Meta Superintelligence Labs |
| Tested artifact | muse-glimmer-1.5-30b |
| Precision | Q4_K |
| Artifact SHA-256 | `ded20b3bb3e98b9872a53e6e4c59b4b2e4c77d793c9559ac5c534d415addeb91` |
| Campaign | `muse-glimmer-1-5-30b-r9700-vulkan-ordinary` |
| Record date | 2026-12-19 |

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

#### 2026-12-19: Muse Glimmer 1.5-30B: R9700 Vulkan Core and Advanced Coding

HUMAN_ACCEPTED

Configuration: Q4_K: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan · `muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Muse Glimmer 1.5-30B: R9700 Vulkan Core and Advanced Coding (2026-12-19)](#muse-glimmer-1-5-30b-r9700-vulkan-ordinary).
- Performance is deployment-attributed, never model-quality credit. [Muse Glimmer 1.5-30B: R9700 Vulkan Core and Advanced Coding (2026-12-19)](#muse-glimmer-1-5-30b-r9700-vulkan-ordinary).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Muse Glimmer 1.5-30B: R9700 Vulkan Core and Advanced Coding (2026-12-19)](#muse-glimmer-1-5-30b-r9700-vulkan-ordinary).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_K · llama.cpp b0 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; native HIGH reasoning; FA ON; full transformer-layer residency; no drafter or vision.
- Artifact (as recorded): meta-models/Muse-Glimmer-1.5-30B-GGUF; Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf; revision 916bf4e6737f6e99751310a7d4c569f21da516aa; 15686273440 bytes; SHA-256 ded20b3bb3e98b9872a53e6e4c59b4b2e4c77d793c9559ac5c534d415addeb91
- Artifact revision: 916bf4e6737f6e99751310a7d4c569f21da516aa.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-b4db4ebf88c515e9d525c4065748741e0912e829.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 64, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/muse-glimmer-1.5-30b/profiles/muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19/profile.json)

Events on this configuration:

- [Muse Glimmer 1.5-30B: R9700 Vulkan Core and Advanced Coding (2026-12-19)](/evaluations/muse-glimmer-1-5-30b#muse-glimmer-1-5-30b-r9700-vulkan-ordinary); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/muse-glimmer-1.5-30b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-19 Model/Core + Advanced Coding</summary>

- Campaign: `muse-glimmer-1-5-30b-r9700-vulkan-ordinary`
- Export disposition: WEBSITE_READY; publication date 2026-12-19
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/bc110302c25369ba2882ffed40390ed921e6d535/models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-19
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted the exact official Meta Muse Glimmer 1.5-30B Q4_K, R9700 Vulkan, HIGH reasoning deployment: Core 53 PASS, 3 FAIL and 3 BUDGET_LIMITED; both performance workloads complete; Advanced Coding 3 PASS and 0 FAIL; independent combined replay 64/64. Acceptance preserves all negative outcomes and budget limitations and does not establish general coding readiness or useful context throughout the configured 16K slot.
- Review source SHA-256: `9022563a046df699fadbc856e5ccd2cd5a4e6bf9eb20e9a3218868c7bc36812b`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `374e914841b09c33a33824ee984aa9fa17849c584886ff6db2f488bd063285c2` |
| coding | `71ae515143b159571b0b2b7daf95b9768f18e8997110ce8d3809572790e940c5` |

- Artifact revision: 916bf4e6737f6e99751310a7d4c569f21da516aa
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-19`, event_id `muse-glimmer-1-5-30b-r9700-vulkan-ordinary`, event_type `welp-recharacterization`, model_id `muse-glimmer-1.5-30b`, profile_id `muse-glimmer-1.5-30b-r9700-vulkan-on-2026-12-19`
- Export source pin: repository-cache WumboLabs/evaluations @ `bc110302c25369ba2882ffed40390ed921e6d535` path models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/website-publication.json sha256 `51354c217b6848832b8fda3169fa932dc50e444401c30087f200479171d247b8`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core and Advanced Coding.</small></p>

</details>
