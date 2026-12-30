+++
title = "Qwen3.5-4B"
description = "Tested configurations, results, and original evidence for Qwen3.5-4B."
template = "lab_model.html"
weight = 10

[extra]
kind = "model"
model_id = "qwen35-4b"
vendor = "Alibaba (Qwen team)"
findings_first = true
recommended_profile_id = "qwen35-4b-llamacpp-bf16"
recommended_profile_name = "llama.cpp BF16 GGUF"
catalog_artifact = "BF16 weights"
catalog_profile_id = "qwen35-4b-llamacpp-bf16"
catalog_profile_recommended = true
practical_context = "32,768 default / 65,536 guarded tokens"
profile_count = 2
event_count = 2
latest_evidence_date = 2026-12-16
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

- **Recommended configuration:** [llama.cpp BF16 GGUF](#context-envelope-completion-2026-09-11-qwen35-4b) · 2026-09-11 · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded).
- **Practical context:** 32,768 default / 65,536 guarded tokens · [2026-09-11 event](#context-envelope-completion-2026-09-11-qwen35-4b) · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded).


## Capabilities {#evaluation-capabilities}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Model/Core {#model-core-4}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>48</strong> PASS</li><li class="is-fail"><strong>11</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:48"></span><span class="is-fail" style="flex-grow:11"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen3-5-4b-rtx5070-cuda-batch15">2026-12-16 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#qwen3-5-4b-rtx5070-cuda-batch15">2026-12-16 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 48 PASS · 11 FAIL</span><span class="lab-chart-source">2026-12-16 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-16 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>100.4–103.8 tok/s</dd>
<dt>Substantial workload · 3,631 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>98.05–101.6 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 31 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05687–0.09783 s</dd>
<dt>Substantial workload · 3,631 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.6912–0.6952 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen3-5-4b-rtx5070-cuda-batch15-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context admission

**65,536 tokens** · highest measured/admitted rung · primary f16.

Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy

<p class="evaluation-card-source"><a href="#context-envelope-completion-2026-09-11-qwen35-4b-context">2026-09-11 event</a> · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen3-5-4b-rtx5070-cuda-batch15">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-16">2026-12-16</time>
<h3><a href="#qwen3-5-4b-rtx5070-cuda-batch15">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 48 PASS · 11 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 4 FAIL · Reliability 5 FAIL · Tool use 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/ed31b676318b95e69e05a225f136a056fc4e0bbe/models/qwen35-4b/events/qwen3-5-4b-rtx5070-cuda-batch15/REPORT.md">Original report</a>
<a href="#qwen3-5-4b-rtx5070-cuda-batch15-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen3-5-4b-rtx5070-cuda-batch15-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-16). Event: qwen3-5-4b-rtx5070-cuda-batch15. Configuration: qwen3.5-4b-rtx5070-cuda-batch15-off-2026-12-16. Original evidence: https://github.com/WumboLabs/evaluations/blob/ed31b676318b95e69e05a225f136a056fc4e0bbe/models/qwen35-4b/events/qwen3-5-4b-rtx5070-cuda-batch15/REPORT.md.</p>
<p><a href="#qwen3-5-4b-rtx5070-cuda-batch15" data-citation-permalink>Permanent event link</a></p>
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>48</strong> PASS</li><li class="is-fail"><strong>11</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:48"></span><span class="is-fail" style="flex-grow:11"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 50 PASS, 11 FAIL.

**Negative or limited outcomes:** 11 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.51 GiB** (3,770,679,296 bytes).


<a id="qwen3-5-4b-rtx5070-cuda-batch15-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-16 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">100.4–103.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.203323460013%;--plot-width:1.701586744492%"></b><i style="--plot-x:50.203323460013%;--plot-y:25.000000000000%"></i><i style="--plot-x:51.904910204505%;--plot-y:50.000000000000%"></i><i style="--plot-x:51.904910204505%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">98.05–101.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:49.026817669265%;--plot-width:1.793937527157%"></b><i style="--plot-x:49.026817669265%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.800101600203%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.820755196422%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-16 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">0.05687–0.09783 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.108490124665%;--plot-width:5.119733875290%"></b><i style="--plot-x:12.228223999955%;--plot-y:25.000000000000%"></i><i style="--plot-x:7.362807624304%;--plot-y:50.000000000000%"></i><i style="--plot-x:7.108490124665%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">0.6912–0.6952 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:86.398743374957%;--plot-width:0.502280625369%"></b><i style="--plot-x:86.398743374957%;--plot-y:25.000000000000%"></i><i style="--plot-x:86.901024000326%;--plot-y:50.000000000000%"></i><i style="--plot-x:86.612867499753%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-16 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 31 input tokens</span><span class="lab-repeat-value">336.9–603.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.210858037034%;--plot-width:3.332308340884%"></b><i style="--plot-x:4.210858037034%;--plot-y:25.000000000000%"></i><i style="--plot-x:7.229072999646%;--plot-y:50.000000000000%"></i><i style="--plot-x:7.543166377918%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,631 input tokens</span><span class="lab-repeat-value">5,422–5,443 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:67.777437635798%;--plot-width:0.257854524348%"></b><i style="--plot-x:68.035292160146%;--plot-y:25.000000000000%"></i><i style="--plot-x:67.907948914371%;--plot-y:50.000000000000%"></i><i style="--plot-x:67.777437635798%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 31 input tokens</strong> (Native timing): 100.4066469200261, 103.8098204090107, 103.8098204090107 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,631 input tokens</strong> (Native timing): 98.05363533853019, 101.60020320040641, 101.64151039284444 tok/s</li>
<li><strong>Time to first token · Short workload · 31 input tokens</strong> (Recorded TTFT): 0.09782579199963948, 0.05890246099443175, 0.05686792099731974 s</li>
<li><strong>Time to first token · Substantial workload · 3,631 input tokens</strong> (Recorded TTFT): 0.691189946999657, 0.6952081920026103, 0.6929029399980209 s</li>
<li><strong>Prompt processing · Short workload · 31 input tokens</strong> (Native prefill): 336.86864296270534, 578.3258399716433, 603.4533102334001 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,631 input tokens</strong> (Native prefill): 5,442.823372811666, 5,432.635913149642, 5,422.195010863803 tok/s</li>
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


<a id="qwen3-5-4b-rtx5070-cuda-batch15-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/3c896886bb11b1ecb570ec0a74c7cb33e7822027/models/qwen35-4b/events/qwen3-5-4b-rtx5070-cuda-batch15/website-publication-registry.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen3.5-4b-rtx5070-cuda-batch15-off-2026-12-16` |
| Model | qwen3.5-4b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen3.5-4b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4` |
| Campaign | `qwen3-5-4b-rtx5070-cuda-batch15` |
| Record date | 2026-12-16 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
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

#### 2026-12-16: Qwen3.5-4B: Q4_K_M Core and Advanced Coding

HUMAN_ACCEPTED

Configuration: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA · `qwen3.5-4b-rtx5070-cuda-batch15-off-2026-12-16`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="context-envelope-completion-2026-09-11-qwen35-4b">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-11">2026-09-11</time>
<h3><a href="#context-envelope-completion-2026-09-11-qwen35-4b">Context envelope completion</a></h3>
<p class="evaluation-condition">BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/REPORT.md">Original report</a>
<a href="#context-envelope-completion-2026-09-11-qwen35-4b-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="context-envelope-completion-2026-09-11-qwen35-4b-citation">
<summary>Cite this event</summary>
<p data-citation-text>Context envelope completion (2026-09-11). Event: context-envelope-completion-2026-09-11-qwen35-4b. Configuration: qwen35-4b-llamacpp-bf16. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/REPORT.md.</p>
<p><a href="#context-envelope-completion-2026-09-11-qwen35-4b" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: QWEN35_4B_CONTEXT_ENVELOPE_COMPLETED
- **Classification:** READY_WITH_GUARDRAILS (unchanged; new occupancy-dependent instruction-retention guardrail added)
- **Artifact classification:** Comfortable-fit high-precision BF16 text control

Website publication: published.


</details>

<a id="context-envelope-completion-2026-09-11-qwen35-4b-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>67.91 tok/s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>67.29 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.040569 s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>0.691319 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>5268.19 tok/s</dd>
</dl></div>
</div>

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "surface_note": "Near-full context fixture medians per seed pair; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (67.9 tok/s short decode, 0.69 s moderate TTFT)",
  "short_ttft_s": 0.040569,
  "short_decode_tps": 67.91,
  "moderate_input_tokens": 3642,
  "moderate_ttft_s": 0.691319,
  "moderate_prefill_tps": 5268.19,
  "moderate_decode_tps": 67.29,
  "occupied_32k_ttft_s": 6.665,
  "occupied_32k_decode_tps": 60.36,
  "occupied_64k_ttft_s": 15.224,
  "occupied_64k_decode_tps": 54.27
}
```

</details>

<a id="context-envelope-completion-2026-09-11-qwen35-4b-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Highest measured/admitted rung · primary f16</span><strong>65,536 tokens</strong><small>Admission is not itself a useful-context pass.</small></div>
</div>

**Useful-context finding:** At 99.4-99.5% near-full occupancy both rechecked rungs retrieve all five planted values exactly at 2/25/50/75/95% depths (max placement error 0.092 pp) and resist the decoy, while deterministically dropping the auxiliary synthesis/absent/checksum output instructions; strict useful-context gate FAILED at both rungs, both seeds

**Measured boundary and untested limits:** highest measured/admitted near-full primary rung; 98,304 projected below the frozen 1,024 MiB operational floor and therefore not launched; exact physical ceiling between the two values not bracketed

<p class="lab-chart-note">Near-full context fixture medians per seed pair; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (67.9 tok/s short decode, 0.69 s moderate TTFT)</p>

<p class="lab-chart-note">Occupied-context workloads. The horizontal labels are recorded workload rungs, not exact input sizes. Admission and generation do not establish useful context.</p>
<div class="lab-chart-grid lab-context-charts">
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Generation throughput</strong><span>tok/s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:75.450000000000%"><span>60.36 tok/s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:67.837500000000%"><span>54.27 tok/s</span></span></span><strong>64K</strong></li>
</ul></div>
</figure>
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Time to first token</strong><span>s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:33.325000000000%"><span>6.665 s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:76.120000000000%"><span>15.224 s</span></span></span><strong>64K</strong></li>
</ul></div>
</figure>
</div>

**Context limit outcome:** FIT_LIMIT - native maximum 262,144 on the BF16/f16 primary surface (arithmetic lower bound) and on the authorized q4_0-KV alternate surface (measured admission failure); official YaRN 1,010,000 maximum FIT_LIMIT at every representable KV precision

**Context boundaries:** 32K default and 64K guarded profile both reevaluated at the current WELP near-full standard and confirmed; occupied 32K performance 6.6-6.7 s TTFT / 60.3 tok/s decode; 64K 15.2 s TTFT / 54.1-54.4 tok/s decode

<details>
<summary>Per-surface fit and integration dispositions</summary>

- `native_262144_f16_primary`: FIT_LIMIT (arithmetic lower bound): weights + f16 KV = 16,215.7 MiB > 12,227 MiB total VRAM
- `native_262144_q4_0_alternate`: FIT_LIMIT (measured admission failure) (compute buffer 1,330.28 MiB cudaMalloc OOM with weights+KV resident)
- `yarn_1010000`: FIT_LIMIT: exceeds total VRAM at every representable KV precision; mechanism representation separately confirmed (freq_scale 0.25)

</details>

#### Quality and capabilities

- **Constrained result:** inherited: 7/7 constrained checks and 20/20 bounded reliability (baseline campaign, unchanged, not rerun)
- Perfect synthetic retrieval (20/20 values) at 99.4-99.5% occupancy through 64K on the primary surface
- Highest measured/admitted near-full primary context 65,536 (guarded profile confirmed); 98,304 projected below the frozen operational safety floor and intentionally not launched; exact ceiling not bracketed
- q4_0-KV alternate surface functionally correct at 32K
- Official YaRN mechanism representable in the pinned runtime
- **Reliability:** inherited bounded 20/20 reliability (profile unchanged); no new reliability run required; context-specific observations: zero CUDA/OOM/Xid events across all arms including the measured admission-failure attempt
- Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy
- Inherited free-form grounding cautions unchanged
- Exact native maximum and YaRN maximum are unreachable on 12GB at any representable KV precision; not a model-capability claim on other hardware

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 68.0
- TTFT: 76.92 ms
- Submission reference: cmtwcmm3207eqps01w7fubuuw
- verifiedRun: NO
<p><small>origin VERIFIED_EXISTING (duplicate audit): canonical practical profile unchanged; no new benchmark, no duplicate submission</small></p>

**Context profile:** context 32,768 default / 65,536 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Runtime conditions:** All 33/33 runtime layers GPU-resident; non-thinking text-only greedy surface; identical inherited baseline stack

**Hardware conditions:** Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-4b-llamacpp-bf16` |
| Model | Qwen3.5-4B |
| Producer (event record) | Alibaba (Qwen team); GGUF conversion by Unsloth |
| Official model | Qwen/Qwen3.5-4B @ `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |
| Tested artifact | Qwen3.5-4B-BF16.gguf (text-only conversion; Unsloth revision e87f176479d0855a907a41277aca2f8ee7a09523) |
| Precision | BF16 weights; f16 KV (primary surface); q4_0 KV (one alternate admission surface) |
| Artifact SHA-256 | `9e6e2841a75f503ccb330831832fd7861266e187e0dbf149a954219ccb8c197a` |
| Campaign | `qwen35-4b-rtx5070-context-completion-2026-09-11` |
| Record date | 2026-09-09 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA 13.3, SM120) |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | All 33/33 runtime layers GPU-resident; non-thinking text-only greedy surface; identical inherited baseline stack |
| Hardware notes | Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 65536 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT - native maximum 262,144 on the BF16/f16 primary surface (arithmetic lower bound) and on the authorized q4_0-KV alternate surface (measured admission failure); official YaRN 1,010,000 maximum FIT_LIMIT at every representable KV precision |

<p><small>32K default and 64K guarded profile both reevaluated at the current WELP near-full standard and confirmed; occupied 32K performance 6.6-6.7 s TTFT / 60.3 tok/s decode; 64K 15.2 s TTFT / 54.1-54.4 tok/s decode</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-11: Context envelope completion

Context Envelope — llama.cpp BF16

Configuration: llama.cpp BF16 GGUF · `qwen35-4b-llamacpp-bf16`.

- Evidence maturity: CONTEXT_COMPLETION
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Qwen3.5-4B: Q4_K_M Core and Advanced Coding (2026-12-16)](#qwen3-5-4b-rtx5070-cuda-batch15).
- Performance is deployment-attributed, never model-quality credit. [Qwen3.5-4B: Q4_K_M Core and Advanced Coding (2026-12-16)](#qwen3-5-4b-rtx5070-cuda-batch15).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Qwen3.5-4B: Q4_K_M Core and Advanced Coding (2026-12-16)](#qwen3-5-4b-rtx5070-cuda-batch15).
- Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-4b).
- Inherited free-form grounding cautions unchanged [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-4b).
- Exact native maximum and YaRN maximum are unreachable on 12GB at any representable KV precision; not a model-capability claim on other hardware [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-4b).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp BF16 GGUF · Recommended<small>BF16 weights · llama.cpp b10449 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp BF16 GGUF.
- Profile identity: `qwen35-4b-llamacpp-bf16`.
- Status: current.
- Artifact (as recorded): Qwen3.5-4B-BF16.gguf (text-only conversion; Unsloth rev e87f176479d0855a907a41277aca2f8ee7a09523)
- Runtime (as recorded): llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA 13.3, SM120).
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c64af0410f2a8a5439a2e284227e60bf50b8c4a8/models/qwen35-4b/profiles/qwen35-4b-llamacpp-bf16/profile.json)

Events on this configuration:

- [Context envelope completion (2026-09-11)](/evaluations/qwen35-4b#context-envelope-completion-2026-09-11-qwen35-4b); status: READY_WITH_GUARDRAILS

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q4_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `qwen3.5-4b-rtx5070-cuda-batch15-off-2026-12-16`.
- Status: current.
- Deployment topology (as recorded): One 16,384-token slot; FP16 K/V; thinking OFF; FA OFF; full transformer residency.
- Artifact (as recorded): Unsloth/Qwen3.5-4B-GGUF; Qwen3.5-4B-Q4_K_M.gguf; revision e87f176479d0855a907a41277aca2f8ee7a09523; 2740937888 bytes; SHA-256 00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4
- Artifact revision: e87f176479d0855a907a41277aca2f8ee7a09523.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42, temperature 0.7, top_k 20, top_p 0.8.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c64af0410f2a8a5439a2e284227e60bf50b8c4a8/models/qwen35-4b/profiles/qwen3.5-4b-rtx5070-cuda-batch15-off-2026-12-16/profile.json)

Events on this configuration:

- [Qwen3.5-4B: Q4_K_M Core and Advanced Coding (2026-12-16)](/evaluations/qwen35-4b#qwen3-5-4b-rtx5070-cuda-batch15); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c64af0410f2a8a5439a2e284227e60bf50b8c4a8/models/qwen35-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-16 Model/Core + Advanced Coding</summary>

- Campaign: `qwen3-5-4b-rtx5070-cuda-batch15`
- Export disposition: WEBSITE_READY; publication date 2026-12-16
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/ed31b676318b95e69e05a225f136a056fc4e0bbe/models/qwen35-4b/events/qwen3-5-4b-rtx5070-cuda-batch15/REPORT.md`
- Methodology snapshot: model-baseline/4
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-17
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the independently replayed exact Qwen3.5-4B Q4_K_M RTX 5070 deployment: Core model-baseline/4 48 PASS and 11 FAIL with complete performance coverage; Advanced Coding 3 PASS and 0 FAIL; 64 of 64 identities verified. Tool recovery failure and other negative outcomes remain in scope. AI-assisted adjudication is not independent human validation.
- Review source SHA-256: `07977d8d133148959ce88162bcfe3fadb00efdc3f6661e9654e89bf9fcf28cbb`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `49a274db7cfdeb3d04c35bb20a1efe7e005ac23874a5831d2b41424530358464` |
| coding | `ef86bc601f0ba1c1d05227092b20805243439a0d9077ad2dd20d77e85a7e7203` |

- Artifact revision: e87f176479d0855a907a41277aca2f8ee7a09523
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-16`, event_id `qwen3-5-4b-rtx5070-cuda-batch15`, event_type `welp-recharacterization`, model_id `qwen35-4b`, profile_id `qwen3.5-4b-rtx5070-cuda-batch15-off-2026-12-16`
- Export source pin: repository-cache WumboLabs/evaluations @ `3c896886bb11b1ecb570ec0a74c7cb33e7822027` path models/qwen35-4b/events/qwen3-5-4b-rtx5070-cuda-batch15/website-publication-registry.json sha256 `c55272daec19fb894731d20eea0d7a8fa2b1d5281b3c26cde588430c4a48bc7f`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance; scope clarification preserves original report at 3c896886bb11b1ecb570ec0a74c7cb33e7822027.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-11 Context envelope completion</summary>

- Campaign: `qwen35-4b-rtx5070-context-completion-2026-09-11`
- Export disposition: WEBSITE_READY; publication date 2026-09-11
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/REPORT.md`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/website-publication.json sha256 `3c8fab5a1dcea73dd57a5296a00fd8238caf1b3eb8dd28be7fb2d5d56ee4bb04`

</details>

### Legacy provenance

- [WumboLabs/eval-qwen3.5-4b @ `c85ec602269eeb01d3cf3c50b5f9a76506338e66`](https://github.com/WumboLabs/eval-qwen3.5-4b/blob/c85ec602269eeb01d3cf3c50b5f9a76506338e66/reports/qwen35-4b-context-envelope-completion-2026-09-11.md)
