+++
title = "Qwen4-35B-A3B"
description = "Tested configurations, results, and original evidence for Qwen4-35B-A3B."
template = "lab_model.html"
weight = 27

[extra]
kind = "model"
model_id = "qwen4-35b-a3b"
vendor = "Qwen"
findings_first = true
catalog_artifact = "GGUF · UD-IQ4_XS"
catalog_profile_id = "qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05"
profile_count = 3
event_count = 4
latest_evidence_date = 2026-12-05
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-capabilities">Capabilities</a>
<a href="#evaluation-performance">Performance</a>
<a href="#evaluation-benchmarks">External benchmarks</a>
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

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">2026-12-03 event</a> · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">2026-12-03 event</a> · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 50 PASS · 9 FAIL</span><span class="lab-chart-source">2026-12-03 · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 41 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>86.47–90.59 tok/s</dd>
<dt>Substantial workload · 3,641 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>83.87–90.04 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 41 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1171–0.1371 s</dd>
<dt>Substantial workload · 3,641 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.749–1.976 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#qwen4-35b-a3b-localmaxxing-2026-12-04) · UD-IQ4_XS · AI PRO R9700 · llama.cpp (Vulkan) b12969.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 50 PASS · 9 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 5 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/REPORT.md">Original report</a>
<a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03. Configuration: qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/REPORT.md.</p>
<p><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

The verified two-shard UD-IQ4_XS pack totals 32,036,540,704 bytes. A separate initial stopped smoke observed 72 kB of process swap and transient memory/I/O pressure before generation; the scored Core window sampled 0 kB process swap. The b12969 Vulkan release is isolated and model-specific, not a global promotion, general backend-equivalence result, or reproducible-build attestation. The largest measured prompt was 8,164 tokens; neither useful 16K nor local feasibility at the advertised 1M was demonstrated.

This report is a public-safe derivative; original scientific evidence governs. No composite score, recommended deployment, useful-context limit or production suitability is asserted.
<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** Finalized independent section findings
- **Classification:** NOT_ASSIGNED
- **Methodology snapshot:** model-baseline/2

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 52 PASS, 9 FAIL.

**Negative or limited outcomes:** 9 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v3-3072-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **18.83 GiB** (20,216,545,280 bytes).


<a id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">86.47–90.59 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:86.468057773015%;--plot-width:4.121030124283%"></b><i style="--plot-x:86.468057773015%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.589087897298%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.050396060938%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">83.87–90.04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.874755634125%;--plot-width:6.161050913555%"></b><i style="--plot-x:83.874755634125%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.035806547681%;--plot-y:50.000000000000%"></i><i style="--plot-x:89.837325335508%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">0.1171–0.1371 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.853139049941%;--plot-width:1.002751000124%"></b><i style="--plot-x:6.855890050065%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.853139049941%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.956884450279%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">1.749–1.976 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.465265900028%;--plot-width:11.319876299967%"></b><i style="--plot-x:98.785142199995%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.564511800156%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.465265900028%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">303.7–355.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.591411706327%;--plot-width:1.299134823758%"></b><i style="--plot-x:7.591411706327%;--plot-y:25.000000000000%"></i><i style="--plot-x:8.890546530085%;--plot-y:50.000000000000%"></i><i style="--plot-x:8.726077777021%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">1,845–2,085 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:46.135607515099%;--plot-width:5.991063301467%"></b><i style="--plot-x:46.135607515099%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.087416446977%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.126670816566%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 41 input tokens</strong> (Native timing): 86.46805777301516, 90.58908789729784, 90.05039606093838 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,641 input tokens</strong> (Native timing): 83.87475563412542, 90.03580654768089, 89.83732533550787 tok/s</li>
<li><strong>Time to first token · Short workload · 41 input tokens</strong> (Recorded TTFT): 0.13711780100129545, 0.11706278099882184, 0.11913768900558352 s</li>
<li><strong>Time to first token · Substantial workload · 3,641 input tokens</strong> (Recorded TTFT): 1.9757028439998976, 1.7512902360031148, 1.7493053180005518 s</li>
<li><strong>Prompt processing · Short workload · 41 input tokens</strong> (Native prefill): 303.6564682530866, 355.6218612033897, 349.0431110808418 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,641 input tokens</strong> (Native prefill): 1,845.4243006039571, 2,083.496657879091, 2,085.066832662649 tok/s</li>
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


<a id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03` |
| Model | qwen4-35b-a3b |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen4-35b-a3b |
| Precision | UD-IQ4_XS |
| Artifact SHA-256 | `513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c` |
| Campaign | `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03` |
| Record date | 2026-12-03 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12969-74e7f44650e264c311e777cd894e24f9847dc050 |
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
<summary>Supplementary report findings</summary>

##### Model/Core: capability outcomes

50 PASS / 9 FAIL / 0 BUDGET_LIMITED across 59 capability identities; two separate performance workloads measured. Coverage: `COMPLETE`.

- Recorded FAIL: `context-family-a-v3-3072-seed-42`, `git-amend`, `hall-fake-package`, `hall-git-timewarp`, `instruction-conflict-01`, `linux-diagnosis-stale-config-bind-failure`, `linux-diagnosis-startup-invalid-config`, `strict-extract-09`, `strict-limit-05`.
- Recorded BUDGET_LIMITED: none.
- SCI-02: the strict extraction oracle rejects `hosts`, a plausible inclusion under the wording; the original FAIL stands. SCI-03: frozen lexical outcomes do not establish general semantic resistance to sycophancy or other alignment behavior. Q02 followed its explicit key order; no historical SCI-01 erratum applies.

##### Practical Context: measured prompt geometry

7/8 Practical Context probes passed (practical-context/3). Measured 99.170–99.658% of task-specific prompt targets; largest rendered prompt 8,164 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy measures the full native render. Marker depth percentages below omit marker text. Family A depths use the measured controlled-content span while Multi-Document uses the full-render basis. These are eight bounded task probes, not a useful-context recommendation.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,053 | 99.382% | 2.025, 24.967, 49.934, 74.734, 94.721 | FAIL |
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,058 | 99.544% | 1.989, 24.992, 49.785, 74.677, 94.697 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,069 | 99.341% | 2.011, 24.975, 49.876, 74.826, 94.935 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,080 | 99.609% | 2.005, 24.882, 49.839, 74.622, 94.528 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,093 | 99.170% | 6.122, 29.772, 44.001, 54.850, 67.881, 81.815, 92.828 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,136 | 99.316% | 2.001, 24.966, 49.883, 74.910, 94.861 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,133 | 99.280% | 1.990, 25.000, 50.012, 74.951, 94.896 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,164 | 99.658% | 6.039, 29.728, 43.790, 54.618, 67.577, 81.651, 92.638 | PASS |

##### Advanced Coding: independent result

3 PASS / 0 FAIL / 0 BUDGET_LIMITED across three frozen tasks (`coding-advanced/2`), selected by the Core capability-witness route. This is not a general coding or Agentic readiness result.
- `advanced-module-01`: PASS
- `advanced-repair-multi-01`: PASS
- `advanced-repair-supplied-01`: PASS


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-03: Qwen4-35B-A3B: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact R9700 Vulkan deployment

Configuration: UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default · `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">UD-IQ4_XS · AI PRO R9700 · llama.cpp b13006 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 52 PASS · 7 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 5 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05/REPORT.md">Original report</a>
<a href="#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-05). Event: qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05. Configuration: qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05/REPORT.md.</p>
<p><a href="#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Core retains all seven failures. The blinded reviewer qualified at 11/11; the first import failed its frozen grading-digest binding and contributed nothing. The corrected package supplied six qualified judgments (four PASS, two FAIL). The observed Core and Coding startups completed without measured host swap-out; that does not establish repeatable startup or isolate a DIO effect. Three fixed sandbox-scored Coding successes are not general coding readiness. Offline replay reconstructs pinned outcomes, not a complete attestation of interpreter or runtime provenance.

Separate [LocalMaxxing `cmxwhyl4r0005s301hdro6916`](https://www.localmaxxing.com/en/models/unsloth/Qwen4-35B-A3B-GGUF?run=cmxwhyl4r0005s301hdro6916): **95.626 decode tok/s**, approved and verified. The short-prompt run filled a fixed 1,024-token cap with reasoning rather than final coding answers. Not coding success, occupied-32K throughput, or evidence of a causal or meaningful DIO improvement. WELP performance observations remain separate in the structured export.
<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** Finalized independent section findings
- **Classification:** NOT_ASSIGNED
- **Methodology snapshot:** model-baseline/2

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>52</strong> PASS</li><li class="is-fail"><strong>7</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:52"></span><span class="is-fail" style="flex-grow:7"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 54 PASS, 7 FAIL.

**Negative or limited outcomes:** 7 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

<figure class="lab-chart lab-capability">
<figcaption><strong>Scored outcomes by category</strong><span>59 scored capability checks · 52 PASS · 7 FAIL</span><span class="lab-chart-source">2026-12-05 · AI PRO R9700</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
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
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **19.38 GiB** (20,808,990,720 bytes).


<a id="qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">84.12–91.85 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.123998774193%;--plot-width:7.728066913156%"></b><i style="--plot-x:84.123998774193%;--plot-y:25.000000000000%"></i><i style="--plot-x:88.694043561446%;--plot-y:50.000000000000%"></i><i style="--plot-x:91.852065687349%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">84.05–89.95 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.049912717398%;--plot-width:5.903657401410%"></b><i style="--plot-x:84.049912717398%;--plot-y:25.000000000000%"></i><i style="--plot-x:89.878318584071%;--plot-y:50.000000000000%"></i><i style="--plot-x:89.953570118808%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">0.1178–0.1346 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.892477949965%;--plot-width:0.839860500128%"></b><i style="--plot-x:6.732338450092%;--plot-y:25.000000000000%"></i><i style="--plot-x:6.197957100812%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.892477949965%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">1.06–1.259 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:53.017987149360%;--plot-width:9.929378650850%"></b><i style="--plot-x:62.947365800210%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.017987149360%;--plot-y:50.000000000000%"></i><i style="--plot-x:53.064142500807%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">309.2–353.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.729082463654%;--plot-width:1.110401138025%"></b><i style="--plot-x:7.729082463654%;--plot-y:25.000000000000%"></i><i style="--plot-x:8.410187403591%;--plot-y:50.000000000000%"></i><i style="--plot-x:8.839483601680%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">2,898–3,445 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:72.454712322356%;--plot-width:13.681538619205%"></b><i style="--plot-x:72.454712322356%;--plot-y:25.000000000000%"></i><i style="--plot-x:86.136250941561%;--plot-y:50.000000000000%"></i><i style="--plot-x:86.085825747724%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 41 input tokens</strong> (Native timing): 84.12399877419315, 88.69404356144597, 91.85206568734868 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,641 input tokens</strong> (Native timing): 84.04991271739834, 89.87831858407081, 89.9535701188079 tok/s</li>
<li><strong>Time to first token · Short workload · 41 input tokens</strong> (Recorded TTFT): 0.13464676900184713, 0.12395914201624691, 0.11784955899929628 s</li>
<li><strong>Time to first token · Substantial workload · 3,641 input tokens</strong> (Recorded TTFT): 1.2589473160041962, 1.0603597429872025, 1.0612828500161413 s</li>
<li><strong>Prompt processing · Short workload · 41 input tokens</strong> (Native prefill): 309.1632985461784, 336.4074961436214, 353.5793440671973 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,641 input tokens</strong> (Native prefill): 2,898.1884928942245, 3,445.4500376624305, 3,443.4330299089725 tok/s</li>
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


<a id="qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>32,768 tokens</strong><small>Configuration only; not measured useful context.</small></div>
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05` |
| Model | qwen4-35b-a3b |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen4-35b-a3b |
| Precision | UD-IQ4_XS |
| Artifact SHA-256 | `513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c` |
| Campaign | `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05` |
| Record date | 2026-12-05 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b13006-0379ee269bce6accf30c7f09a2eb81d1ecf21ddf-dio-cpu-staging-experimental |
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
<summary>Supplementary report findings</summary>

##### Practical Context: measured prompt geometry

Practical Context `practical-context/3`: **8/8**, actual 3,053–8,164 rendered input tokens plus 4,096 reserved output. This does not establish useful operation at full 32K occupancy or a serving recommendation. Larger-context research used distinct conditions and does not enter this acceptance.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Qwen4-35B-A3B: experimental DIO Vulkan 32K Core and Advanced Coding

HUMAN_ACCEPTED

Configuration: UD-IQ4_XS: R9700 experimental CPU-staged aligned DIO Vulkan b13006 / configured 32K · `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen4-35b-a3b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#qwen4-35b-a3b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">UD-IQ4_XS · AI PRO R9700 · llama.cpp (Vulkan) b12969</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>95.62 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (UD-IQ4_XS); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/qwen4-35b-a3b/events/qwen4-35b-a3b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen4-35b-a3b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: qwen4-35b-a3b-localmaxxing-2026-12-04. Configuration: qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/qwen4-35b-a3b/events/qwen4-35b-a3b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#qwen4-35b-a3b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/unsloth/Qwen4-35B-A3B-GGUF?run=cmx992mqz01ebmf01vwpb92kh) (`cmx992mqz01ebmf01vwpb92kh`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 95.62 tok/s |
| Native prefill | 1061.13 tok/s |
| Client time to first token | 226.37 ms |
| Prompt / completion | 239 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12969-74e7f44650e264c311e777cd894e24f9847dc050`; native backend: Vulkan. Official b12969 Ubuntu x64 Vulkan release; isolated Qwen4; Mesa RADV 26.2.8.
- Model artifact: unsloth/Qwen4-35B-A3B-GGUF; revision 0813a7b787906bca5b033be7a99fc952497374c5; GGUF UD-IQ4_XS; 20,516,282,464 bytes, SHA-256 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c; 11,520,258,240 bytes, SHA-256 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4.
- Native reasoning: on (high native default, thinking preserved; CPU-mapped n-gram table).

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default · `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

<article class="evaluation-event" id="qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04">Model/Core</a></h3>
<p class="evaluation-condition">UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 52 PASS · 7 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 5 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04/REPORT.md">Original report</a>
<a href="#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-12-04). Event: qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04. Configuration: qwen4-35b-a3b-r9700-vulkan-batch-32768-on-2026-12-04. Original evidence: https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04/REPORT.md.</p>
<p><a href="#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Core retains all seven failures. An initial blinded reviewer scored 9/11 on calibration and no verdicts were imported; the replacement scored 11/11 and supplied six qualified judgments (four PASS, two FAIL). Offline reconstruction verifies the pinned rubric and original records, not interpreter provenance.

Advanced Coding was selected but **NOT_RUN**. The former startup guard stopped the server before readiness and before any Advanced request (92.60 MiB host swap-out through handback against the historical >64 MiB threshold). No specialist score or model failure is inferred and no restart was required for acceptance. This is not repeatable production startup qualification.

Separate [LocalMaxxing `cmxwhykp60001s301l6vnppqs`](https://www.localmaxxing.com/en/models/unsloth/Qwen4-35B-A3B-GGUF?run=cmxwhykp60001s301l6vnppqs): **95.097 decode tok/s**, approved and verified. A short-prompt run filled a fixed 1,024-token cap with reasoning rather than final coding answers. Not coding success, occupied-32K throughput, or a controlled comparison to DIO. WELP performance observations are separate and retain their original workload lengths, native timings and qualifications in the structured export.
<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** Finalized independent section findings
- **Classification:** NOT_ASSIGNED
- **Methodology snapshot:** model-baseline/2

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>52</strong> PASS</li><li class="is-fail"><strong>7</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:52"></span><span class="is-fail" style="flex-grow:7"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 54 PASS, 7 FAIL.

**Negative or limited outcomes:** 7 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

<figure class="lab-chart lab-capability">
<figcaption><strong>Scored outcomes by category</strong><span>59 scored capability checks · 52 PASS · 7 FAIL</span><span class="lab-chart-source">2026-12-04 · AI PRO R9700</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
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
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **19.38 GiB** (20,808,990,720 bytes).


<a id="qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-04 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">83.74–91.72 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.743577166716%;--plot-width:7.977904004175%"></b><i style="--plot-x:83.743577166716%;--plot-y:25.000000000000%"></i><i style="--plot-x:88.592736028451%;--plot-y:50.000000000000%"></i><i style="--plot-x:91.721481170890%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">83.84–90.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.843380565104%;--plot-width:7.053633118392%"></b><i style="--plot-x:83.843380565104%;--plot-y:25.000000000000%"></i><i style="--plot-x:89.276516842358%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.897013683497%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-04 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">0.1148–0.1384 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.740638550196%;--plot-width:1.178202500159%"></b><i style="--plot-x:6.918841050356%;--plot-y:25.000000000000%"></i><i style="--plot-x:6.078972899559%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.740638550196%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">1.059–1.168 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.930280199507%;--plot-width:5.452294800489%"></b><i style="--plot-x:58.382574999996%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.455383049732%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.930280199507%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-04 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">301.2–362.7 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.530175802056%;--plot-width:1.536127622796%"></b><i style="--plot-x:7.530175802056%;--plot-y:25.000000000000%"></i><i style="--plot-x:8.551643584182%;--plot-y:50.000000000000%"></i><i style="--plot-x:9.066303424851%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">3,125–3,450 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.133919090943%;--plot-width:8.105892484188%"></b><i style="--plot-x:78.133919090943%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.431620915425%;--plot-y:50.000000000000%"></i><i style="--plot-x:86.239811575131%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 41 input tokens</strong> (Native timing): 83.74357716671553, 88.59273602845093, 91.72148117089023 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,641 input tokens</strong> (Native timing): 83.8433805651044, 89.27651684235826, 90.8970136834966 tok/s</li>
<li><strong>Time to first token · Short workload · 41 input tokens</strong> (Recorded TTFT): 0.1383768210071139, 0.12157945799117442, 0.11481277100392617 s</li>
<li><strong>Time to first token · Substantial workload · 3,641 input tokens</strong> (Recorded TTFT): 1.16765149999992, 1.0691076609946322, 1.058605603990145 s</li>
<li><strong>Prompt processing · Short workload · 41 input tokens</strong> (Native prefill): 301.20703208222216, 342.0657433672618, 362.6521369940561 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,641 input tokens</strong> (Native prefill): 3,125.3567636377056, 3,417.264836617011, 3,449.5924630052286 tok/s</li>
</ul></details>


<a id="qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>32,768 tokens</strong><small>Configuration only; not measured useful context.</small></div>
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen4-35b-a3b-r9700-vulkan-batch-32768-on-2026-12-04` |
| Model | qwen4-35b-a3b |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen4-35b-a3b |
| Precision | UD-IQ4_XS |
| Artifact SHA-256 | `513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c` |
| Campaign | `qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04` |
| Record date | 2026-12-04 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12969-74e7f44650e264c311e777cd894e24f9847dc050 |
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
<summary>Supplementary report findings</summary>

##### Practical Context: measured prompt geometry

Practical Context `practical-context/3`: **8/8**, actual 3,053–8,164 rendered input tokens with a 4,096-token output reserve. These checks do not validate useful operation at full 32K occupancy or a recommended serving default. Separate research probes are not part of the accepted Core scope.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Qwen4-35B-A3B: stock Vulkan 32K Core

HUMAN_ACCEPTED

Configuration: UD-IQ4_XS: R9700 stock Vulkan b12969 / configured 32K · `qwen4-35b-a3b-r9700-vulkan-batch-32768-on-2026-12-04`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. (3 events)
- Performance is deployment-attributed, never model-quality credit. (3 events)
- Missing metrics remain unknown; boundary memory samples are not true peaks. (3 events)

<details>
<summary>Sources for recurring guardrails</summary>

**Model and Agentic findings are independent.**

- [Qwen4-35B-A3B: experimental DIO Vulkan 32K Core and Advanced Coding (2026-12-05)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05)
- [Qwen4-35B-A3B: stock Vulkan 32K Core (2026-12-04)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04)
- [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03)

**Performance is deployment-attributed, never model-quality credit.**

- [Qwen4-35B-A3B: experimental DIO Vulkan 32K Core and Advanced Coding (2026-12-05)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05)
- [Qwen4-35B-A3B: stock Vulkan 32K Core (2026-12-04)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04)
- [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03)

**Missing metrics remain unknown; boundary memory samples are not true peaks.**

- [Qwen4-35B-A3B: experimental DIO Vulkan 32K Core and Advanced Coding (2026-12-05)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05)
- [Qwen4-35B-A3B: stock Vulkan 32K Core (2026-12-04)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04)
- [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03)


</details>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default<small>GGUF · UD-IQ4_XS · llama.cpp b12969 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default.
- Profile identity: `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON, native high default; FlashAttention on; one slot; 16,384 configured tokens. 42/42 layers GPU-offloaded; n-gram table explicitly CPU-mapped, not proven resident in physical RAM. Kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): unsloth/Qwen4-35B-A3B-GGUF; revision 0813a7b787906bca5b033be7a99fc952497374c5; GGUF UD-IQ4_XS; 20,516,282,464 bytes, SHA-256 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c; 11,520,258,240 bytes, SHA-256 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4
- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12969-74e7f44650e264c311e777cd894e24f9847dc050.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/qwen4-35b-a3b/profiles/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>UD-IQ4_XS: R9700 stock Vulkan b12969 / configured 32K<small>GGUF · UD-IQ4_XS · llama.cpp b12969 (Vulkan) · AI PRO R9700 · 32,768-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: UD-IQ4_XS: R9700 stock Vulkan b12969 / configured 32K.
- Profile identity: `qwen4-35b-a3b-r9700-vulkan-batch-32768-on-2026-12-04`.
- Status: current-alternate.
- Deployment topology (as recorded): One 32,768-token slot; batch/ubatch 2,048/512; F16 primary and indexer cache; FA on; HIGH reasoning; CPU PLE; no MTP. Stock isolated Vulkan. Not an occupied-32K result or a serving recommendation.
- Artifact (as recorded): unsloth/Qwen4-35B-A3B-GGUF; revision 0813a7b787906bca5b033be7a99fc952497374c5; GGUF UD-IQ4_XS; 20,516,282,464 bytes, SHA-256 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c; 11,520,258,240 bytes, SHA-256 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4
- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12969-74e7f44650e264c311e777cd894e24f9847dc050.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 32,768 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/qwen4-35b-a3b/profiles/qwen4-35b-a3b-r9700-vulkan-batch-32768-on-2026-12-04/profile.json)

Events on this configuration:

- [Qwen4-35B-A3B: stock Vulkan 32K Core (2026-12-04)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>UD-IQ4_XS: R9700 experimental CPU-staged aligned DIO Vulkan b13006 / configured 32K<small>GGUF · UD-IQ4_XS · llama.cpp b13006 (Vulkan) · AI PRO R9700 · 32,768-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: UD-IQ4_XS: R9700 experimental CPU-staged aligned DIO Vulkan b13006 / configured 32K.
- Profile identity: `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05`.
- Status: current-alternate.
- Deployment topology (as recorded): One 32,768-token slot; batch/ubatch 2,048/512; F16 primary and indexer cache; FA on; HIGH reasoning; CPU PLE; no MTP. Experimental CPU-staged aligned DIO, not stock b13006. Not an occupied-32K result or a serving recommendation.
- Artifact (as recorded): unsloth/Qwen4-35B-A3B-GGUF; revision 0813a7b787906bca5b033be7a99fc952497374c5; GGUF UD-IQ4_XS; 20,516,282,464 bytes, SHA-256 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c; 11,520,258,240 bytes, SHA-256 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4
- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13006-0379ee269bce6accf30c7f09a2eb81d1ecf21ddf-dio-cpu-staging-experimental.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 32,768 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/qwen4-35b-a3b/profiles/qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05/profile.json)

Events on this configuration:

- [Qwen4-35B-A3B: experimental DIO Vulkan 32K Core and Advanced Coding (2026-12-05)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c0ee1a64e028a7834a58d57ca1c2c8937689ca0a/models/qwen4-35b-a3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Model/Core + Advanced Coding</summary>

- Campaign: `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-20
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Core and Advanced Coding on the exact experimental CPU-staged aligned DIO b13006 32K R9700 Vulkan deployment: Core 52 PASS and 7 FAIL, both performance workloads complete, Practical Context 8/8, Coding 3 PASS and 0 FAIL and 64/64 independent replay. The result does not establish general coding readiness, useful full-slot context or a causal DIO performance advantage.
- Review source SHA-256: `02d7ea7f79996e52eec0af418500d67a1dd3bb64218d96d54db3609564fdaad3`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `c4c3338b77148b3b1c984a5b628d1a18dafac6a3a6b485c41286f009a952fb7e` |
| coding | `38109a07d46973fceff0ed65189534e1d16ea8439a44490b244ce05fcb68be02` |

- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-05`, event_id `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05`, event_type `welp-recharacterization`, model_id `qwen4-35b-a3b`, profile_id `qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-on-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d` path models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b13006-dio-cpu-32k-2026-12-05/website-publication.json sha256 `9d710af0228ddc3ac211be17e7ab6185d0d26e63a8593acdfd2a19fcd7cca87d`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core and Advanced Coding.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-04 Model/Core</summary>

- Campaign: `qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04`
- Export disposition: WEBSITE_READY; publication date 2026-12-04
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-20
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Core only on the stock isolated b12969 32K R9700 Vulkan profile: 52 PASS and 7 FAIL, two completed performance workloads, Practical Context 8/8 and 61/61 independent replay. Advanced Coding did not dispatch after a historical startup interruption and carries no score. Configured capacity is not demonstrated full-slot utility.
- Review source SHA-256: `02d7ea7f79996e52eec0af418500d67a1dd3bb64218d96d54db3609564fdaad3`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `7e41c1712e9d5a0467490bcce68fc64d17ec418efb0919a4500a190c9e78a5b3` |

- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-04`, event_id `qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04`, event_type `welp-recharacterization`, model_id `qwen4-35b-a3b`, profile_id `qwen4-35b-a3b-r9700-vulkan-batch-32768-on-2026-12-04`
- Export source pin: repository-cache WumboLabs/evaluations @ `6c4160a6cc8e8a55b7ee8b92d67ea23fab78282d` path models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-batch-32768-2026-12-04/website-publication.json sha256 `b0eaa9137b8897be99eaa73d15e0eb47d709c6d3601de94e31283b1333b78246`

<p><small>Historical publication provenance note (as recorded): Manifest-bound owner acceptance of Core only.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Model/Core and Advanced Coding for this exact deployment, including original failures and budget limits, deployment-specific performance and context, scientific caveats and artifact provenance limits. Central registry and website publication authorized.
- Review source SHA-256: `43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `3caaf294975ee6272a6ffba034ebb5425173c1dee93082ee7ed52bcba6804409` |
| coding | `655048cbe873fdd14c1131854a83f1a38365f452c6f6d361617bd0fafec5c4f1` |

- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03`, event_type `welp-recharacterization`, model_id `qwen4-35b-a3b`, profile_id `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `934bbf07d56800d4793951a160a797f89df58376` path models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/website-publication.json sha256 `9f8a3e24f9c0a60ab2bee92d9cf543b3d54d00d32226da4fff97477f5e2a4371`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d.</small></p>

</details>
