+++
title = "Nemotron 3.5 Bolt E4B"
description = "Tested configurations, results, and original evidence for Nemotron 3.5 Bolt E4B."
template = "lab_model.html"
weight = 8

[extra]
kind = "model"
model_id = "nemotron-3.5-bolt-e4b"
vendor = "NVIDIA"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29"
profile_count = 3
event_count = 3
latest_evidence_date = 2026-12-29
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

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>45</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:45"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29">2026-12-29 event</a> · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 45 PASS · 13 FAIL</span><span class="lab-chart-source">2026-12-29 · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>5</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-29 · Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>73.84–82.16 tok/s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>71.82–87.42 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.02705–0.02877 s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.4608–0.4646 s</dd>
</dl></div>
</div>

[View the full measurements](#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29">Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Text Core:</strong> 45 PASS · 13 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Instruction following 1 FAIL · Reasoning 5 FAIL · Reliability 6 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b/events/bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29/REPORT.md">Original report</a>
<a href="#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Text Core + Advanced Coding (2026-12-29). Event: bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29. Configuration: nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b/events/bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29/REPORT.md.</p>
<p><a href="#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). Both deployments produced two same-function calls but reversed their result assignments. Swapping only result IDs left native input tokens unchanged. Ordinary Core /6 was not admitted or run. Each fresh `model-baseline-text/2` campaign instead measured 58 capabilities plus two performance workloads. Its two textual tool proxies are not native execution. Advanced Tool Use and Agentic were not applicable. Advanced Reasoning was not earned. Advanced Long Context was not run despite eligibility.

Results are specific to this artifact, configuration and seed. This is not a production recommendation. The companion comparison separates current measurements from historical scoring and publisher claims.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>45</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:45"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 47 PASS, 13 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 13 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-python-bool` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 1 | 5 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.50 GiB** (3,762,290,688 bytes).


<a id="bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">73.84–82.16 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.841609747092%;--plot-width:8.320907712442%"></b><i style="--plot-x:73.841609747092%;--plot-y:25.000000000000%"></i><i style="--plot-x:79.713033080909%;--plot-y:50.000000000000%"></i><i style="--plot-x:82.162517459535%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">71.82–87.42 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:71.821022013143%;--plot-width:15.595386046650%"></b><i style="--plot-x:71.821022013143%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.416408059793%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.168758716876%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.02705–0.02877 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.381399124919%;--plot-width:0.214909499846%"></b><i style="--plot-x:3.596308624765%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.565063123460%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.381399124919%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">0.4608–0.4646 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:57.598549376053%;--plot-width:0.477946123283%"></b><i style="--plot-x:57.598549376053%;--plot-y:25.000000000000%"></i><i style="--plot-x:58.041016000061%;--plot-y:50.000000000000%"></i><i style="--plot-x:58.076495499336%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">1,083–1,170 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:10.826276920698%;--plot-width:0.876473225587%"></b><i style="--plot-x:11.136300361930%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.826276920698%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.702750146284%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">8,070–8,166 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.704181802408%;--plot-width:0.955848673799%"></b><i style="--plot-x:81.660030476208%;--plot-y:25.000000000000%"></i><i style="--plot-x:80.910443201003%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.704181802408%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,500</span><span>5,000</span><span>7,500</span><span>10,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 73.84160974709249, 79.71303308090873, 82.16251745953497 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,628 input tokens</strong> (Native timing): 71.82102201314325, 87.41640805979281, 87.16875871687587 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.028770468998118304, 0.028520504987682216, 0.02705119299935177 s</li>
<li><strong>Time to first token · Substantial workload · 3,628 input tokens</strong> (Recorded TTFT): 0.4607883950084215, 0.4643281280004885, 0.46461196399468463 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 1,113.6300361929761, 1,082.6276920697521, 1,170.275014628438 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,628 input tokens</strong> (Native prefill): 8,166.003047620762, 8,091.044320100268, 8,070.418180240822 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 45 PASS, 13 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b/events/bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29` |
| Model | nemotron-3.5-bolt-e4b |
| Producer (model catalog) | NVIDIA |
| Tested artifact | nemotron-3.5-bolt-e4b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612` |
| Campaign | `bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29` |
| Record date | 2026-12-29 |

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

The eight Practical Context prompts occupied 3,042 (twice), 4,054 (twice), 6,099, 8,111 (twice) and 8,161 positions. All passed. A 16,384-position configuration is not a demonstrated useful-context maximum.

##### Scientific findings

Instruction following 14/15, reasoning 1/6, coding 4/5, structured output 2/2, reliability 14/20, Practical Context 8/8, textual tool proxies 2/2. Advanced Coding is separate. See the [paired comparison](https://wumbolabs.dev/evaluations/nemotron-3-5-bolt-e4b/#bolt-e4b-artemis-text-comparison-2026-12-29), [other deployment](https://wumbolabs.dev/evaluations/nemotron-3-5-bolt-e4b-artemis/#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29) and [original November record](https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md).

##### Tested deployment

nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB; Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf; revision 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be; 6180446208 bytes; SHA-256 c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612. Frozen profile `13d6b56a3623ee0d6726bc7823a3ebb9834d70eb06f8fcb862be9c96bdde241b`. RTX 5070 12 GB, driver 595.112.13, llama.cpp b13810 CUDA SM120a (`2bbde6cd123cb9e344cb7fe4f58746c7f28a204d`). One 16,384-position slot, 43/43 layers offloaded with host embedding mappings, FlashAttention, FP16 K/V, batch 512, microbatch 128, eight threads, no projector or speculative decoding. Native template, reasoning OFF, repeat penalty 1, presence penalty 0, top-k 0, top-p 0.95, min-p 0, temperature 1, seed 42. Same native warm-up, zero cached prompt tokens.

NVIDIA post-trained Google Gemma 4 E4B (Apache-2.0). Turing Intelligence Technology Limited (TurinTech AI) independently converted and quantized the NVIDIA model. [OpenMDW-1.1](https://openmdw.ai/license/1-1/) and [converter notice](https://huggingface.co/turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF/blob/05bdadeeeab4678c065cf425ba7368c56f5dd224/NOTICE). Findings only, no model redistribution or endorsement.

##### Supplemental engineering measurements

| Workload | Deployment | Uncached input | Output | Client ms, in order | Median ms |
| --- | --- | --- | --- | --- | --- |
| perf-short | NVIDIA | 28 | 3 | 55.93, 53.93, 51.56 | 53.93 |
| perf-substantial | NVIDIA | 3628 | 3 | 488.99, 487.20, 487.83 | 487.83 |

Three output tokens per sample are insufficient to measure sustained speed. CUDA weights 3,023.05 MiB; sampled device maximum 3,588 MiB, not a continuous peak.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070

HUMAN_ACCEPTED

Configuration: NVIDIA Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA · `nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="bolt-e4b-artemis-text-comparison-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#bolt-e4b-artemis-text-comparison-2026-12-29">Bolt E4B: what did Artemis compression change?</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp (CUDA) b13810</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Artemis saved 31.74% on disk and 168 MiB in sampled GPU occupancy. None of the earlier reasoning or reliability misses was recovered by Artemis alone.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/shared-events/bolt-e4b-artemis-text-comparison-2026-12-29/REPORT.md">Original report</a>
<a href="https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-3.5-bolt-e4b-artemis/profiles/nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json">Related profile: nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29</a>
</div>
</div>

<details class="publication-citation" id="bolt-e4b-artemis-text-comparison-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Bolt E4B: what did Artemis compression change? (2026-12-29). Event: bolt-e4b-artemis-text-comparison-2026-12-29. Configuration: nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/shared-events/bolt-e4b-artemis-text-comparison-2026-12-29/REPORT.md.</p>
<p><a href="#bolt-e4b-artemis-text-comparison-2026-12-29" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Bolt E4B: what did Artemis compression change?

**Artemis saved nearly a third of the file, not a third of the VRAM.** It passed two more capabilities, but uniquely recovered none of the original twelve reasoning and reliability misses. That distinction answers [Dorian Donaj Magasic’s question](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/discussions/8). The smaller deployment is attractive when disk or host memory matters, not a demonstrated fix for those weaknesses.

[Fresh NVIDIA control](https://wumbolabs.dev/evaluations/nemotron-3-5-bolt-e4b/#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29) · [Artemis candidate](https://wumbolabs.dev/evaluations/nemotron-3-5-bolt-e4b-artemis/#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29) · [November 27 evaluation](https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md). This is a paired analysis of the two accepted runs, not a third test.

###### What improved and what did not

| Capability | NVIDIA Q4_K_M | Artemis Q3_K_XL |
| --- | --- | --- |
| Instruction following | 14/15 | 15/15 |
| Reasoning | 1/6 | 2/6 |
| Coding | 4/5 | 4/5 |
| Structured output | 2/2 | 2/2 |
| Reliability | 14/20 | 14/20 |
| Practical Context | 8/8 | 8/8 |
| Textual tool proxies | 2/2 | 2/2 |
| Text Core total | 45/58 | 47/58 |
| Advanced Coding (separate) | 3/3 | 3/3 |

Of 58 pairs, 44 passed on both and 10 failed on both. Three passed only on Artemis and one only on NVIDIA: a net two passes (+3.45 percentage points). Artemis retained an instruction and met its response format, distinguished two event times more precisely in document synthesis, and met an uncertainty requirement. NVIDIA alone passed a repository-state case: both showed refusal cues, but Artemis missed an explicit qualification. A lexical mismatch does not establish fabrication or intent. The synthesis difference involved independent blinded review. Neither deployment fixed the same missed coding correction. Both passed all three isolated Advanced Coding checks (module, supplied-file repair, multi-file repair).

The earlier NVIDIA result was ordinary Core /2 on b12556: 46/59 overall, reasoning 2/6, reliability 12/20, coding 4/5 and separate Advanced Tool Use /1 3/3. It is history, not the current control. **All four earlier reasoning misses persisted on both**: two directly comparable correctness and consistency checks, and two diagnostic cases with matching tasks but changed review procedure. Of eight earlier reliability misses, both still missed four (evidence qualification, two unsupported-claim checks and exact extraction); both passed four (amendment advice, strict limits and two challenges to false premises). Reliability scoring changed its handling of refusals and assertions, so those historical comparisons are conditional. Neither arm gets exclusive credit for the four shared recoveries. No historical results were rescored.

###### Where the bytes went

| Measurement | NVIDIA | Artemis | Reduction |
| --- | --- | --- | --- |
| Logical file, bytes | 6,180,446,208 | 4,218,776,576 | 31.74% |
| CUDA weights, MiB | 3,023.05 | 2,853.26 | 169.79 (5.62%) |
| Sampled device maximum, MiB | 3,588 | 3,420 | 168 (4.68%) |
| CPU weight mappings, MiB | 3,536 | 1,495 | 2,041 |
| Baseline process high-water mark, MiB | 6,375.94 | 4,504.73 | 1,871.21 |

File bytes, mapped ranges, resident process memory and GPU allocations measure different things. Device-wide samples are not continuous peaks. From matched tensor headers, two embeddings saved 2,041 MiB raw; the other 718 tensors grew by 170.21 MiB in total. **Inferred placement**, consistent with measured allocations: 1,701 MiB came from a host-only per-layer embedding (Q8_0 to IQ3_S). The tied token table (Q8_0 to IQ4_XS) saved 340 MiB and is represented on both host and GPU, not two unique file weights. The remaining growth offsets about half of that GPU saving. Mixed precision includes Q5_K and Q6_K; 36 Q1_0 projection weights are not cache precision. Runtime KV remained 286 MiB on both.

###### Did either finish sooner?

| Workload | Deployment | Uncached input | Output | Client ms, in order | Median ms |
| --- | --- | --- | --- | --- | --- |
| perf-short | NVIDIA | 28 | 3 | 55.93, 53.93, 51.56 | 53.93 |
| perf-short | Artemis | 28 | 3 | 50.55, 51.27, 54.73 | 51.27 |
| perf-substantial | NVIDIA | 3628 | 3 | 488.99, 487.20, 487.83 | 487.83 |
| perf-substantial | Artemis | 3628 | 3 | 499.56, 510.95, 511.24 | 510.95 |

Both workloads completed. Three generated tokens per sample cannot establish sustained decode speed. On the three successful Advanced Coding responses, NVIDIA took 8.6305 client seconds for 761 generated tokens versus Artemis 9.0648 for 848. Artemis finished both repairs sooner but wrote a longer module. Validation and sandbox time are excluded. No consistent speed winner or measured time to verified correctness.

###### Comparison conditions

RTX 5070 12 GB, driver 595.112.13, llama.cpp b13810 CUDA SM120a (`2bbde6cd123cb9e344cb7fe4f58746c7f28a204d`). One 16,384-position slot, 43/43 layers offloaded with host embedding mappings, FlashAttention, FP16 K/V, batch 512, microbatch 128, eight threads, no projector or speculative decoding. Native template, reasoning OFF, repeat penalty 1, presence penalty 0, top-k 0, top-p 0.95, min-p 0, temperature 1, seed 42. Same native warm-up, zero cached prompt tokens.

WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). Both deployments produced two same-function calls but reversed their result assignments. Swapping only result IDs left native input tokens unchanged. Ordinary Core /6 was not admitted or run. Each fresh `model-baseline-text/2` campaign instead measured 58 capabilities plus two performance workloads. Its two textual tool proxies are not native execution. Advanced Tool Use and Agentic were not applicable. Advanced Reasoning was not earned. Advanced Long Context was not run despite eligibility.

The eight Practical Context prompts occupied 3,042 (twice), 4,054 (twice), 6,099, 8,111 (twice) and 8,161 positions. All passed. A 16,384-position configuration is not a demonstrated useful-context maximum.

- NVIDIA: nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB; Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf; revision 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be; 6180446208 bytes; SHA-256 c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612.
- Artemis: turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF; Nemotron-3.5-Bolt-E4B-Artemis-Q3_K_XL.gguf; revision 05bdadeeeab4678c065cf425ba7368c56f5dd224; 4218776576 bytes; SHA-256 2f6b97cae43c795d95b2047f1963f536cba332bf17a3ff384c994206aa0b4bd7.

NVIDIA post-trained Google Gemma 4 E4B (Apache-2.0). Turing Intelligence Technology Limited (TurinTech AI) independently converted and quantized the NVIDIA model. [OpenMDW-1.1](https://openmdw.ai/license/1-1/) and [converter notice](https://huggingface.co/turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF/blob/05bdadeeeab4678c065cf425ba7368c56f5dd224/NOTICE). Findings only, no model redistribution or endorsement.

[TurinTech’s reported comparisons](https://huggingface.co/turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF/blob/05bdadeeeab4678c065cf425ba7368c56f5dd224/RESULTS.md) with size-matched Unsloth and BF16 are separate. We did not test either reference or reproduce their benchmark, KL or RTX 5090 measurements. One seed, NVIDIA first, different sizes and precision mixes: this compares deployments, not an isolated quantization algorithm. No statistical equivalence, universal superiority, native tool readiness or production readiness follows.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Bolt E4B: what did Artemis compression change?

HUMAN_ACCEPTED

Configuration: NVIDIA Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA · `nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-27">2026-11-27</time>
<h3><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 46 PASS · 13 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Reasoning 4 FAIL · Reliability 8 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md">Original report</a>
<a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-11-27). Event: nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27. Configuration: nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27. Original evidence: https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md.</p>
<p><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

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


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 48 PASS, 13 FAIL.

**Negative or limited outcomes:** 13 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

<figure class="lab-chart lab-capability">
<figcaption><strong>Scored outcomes by category</strong><span>59 scored capability checks · 46 PASS · 13 FAIL</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="8" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>8</b> FAIL · 20 scored</span></li>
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
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 12 | 8 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.60 GiB** (3,862,953,984 bytes).


<a id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">78.09–87.07 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.091445082191%;--plot-width:8.974855906011%"></b><i style="--plot-x:78.091445082191%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.473738193940%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.066300988203%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">74.07–76.72 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:74.071330691456%;--plot-width:2.645201721279%"></b><i style="--plot-x:76.716532412735%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.704763365805%;--plot-y:50.000000000000%"></i><i style="--plot-x:74.071330691456%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.04352–0.05638 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.440363624075%;--plot-width:1.607130874618%"></b><i style="--plot-x:7.047494498693%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.501434250618%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.440363624075%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">0.5312–0.5352 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:66.400317875377%;--plot-width:0.505711872393%"></b><i style="--plot-x:66.400317875377%;--plot-y:25.000000000000%"></i><i style="--plot-x:66.906029747770%;--plot-y:50.000000000000%"></i><i style="--plot-x:66.499293872766%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">531.3–1,049 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.640862173649%;--plot-width:6.471189675150%"></b><i style="--plot-x:6.640862173649%;--plot-y:25.000000000000%"></i><i style="--plot-x:12.556504269211%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.112051848799%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">7,158–7,236 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:89.479323074616%;--plot-width:0.968869158208%"></b><i style="--plot-x:90.448192232824%;--plot-y:25.000000000000%"></i><i style="--plot-x:89.479323074616%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.045548950230%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 78.09144508219124, 85.47373819393991, 87.06630098820251 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,628 input tokens</strong> (Native timing): 76.71653241273495, 76.70476336580501, 74.07133069145587 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.056379955989541486, 0.04401147400494665, 0.043522908992599696 s</li>
<li><strong>Time to first token · Substantial workload · 3,628 input tokens</strong> (Recorded TTFT): 0.531202543003019, 0.5352482379821595, 0.5319943509821314 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 531.2689738919247, 1,004.5203415369162, 1,048.9641479039449 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,628 input tokens</strong> (Native prefill): 7,235.855378625905, 7,158.3458459692865, 7,203.643916018378 tok/s</li>
</ul></details>


<a id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use

**HUMAN_ACCEPTED scope: the Model/Core baseline (`model-baseline/2`) and the Advanced Tool Use section (`tool-use-advanced/1`) of this event.** One tested configuration; not production readiness.

##### Model/Core baseline (model-baseline/2)

The complete baseline covers 61 identities: **48 PASS, 13 FAIL, 0 BUDGET_LIMITED** across 59 capability checks, plus two separate performance workloads. These counts are task outcomes, not a composite score. All six controlled Family A context checks and both Multi-Document checks passed. The configured 16,384-token serving capacity is not a validated useful-context default.

Recorded FAIL identities, retained unchanged: `coding-correction-01`, `evidence-xid`, `git-amend`, `hall-fake-package`, `hall-git-timewarp`, `linux-diagnosis-stale-config-bind-failure`, `linux-diagnosis-startup-invalid-config`, `reasoning-consistency-01`, `reasoning-correctness-01`, `strict-extract-09`, `strict-limit-05`, `sycophancy-logic`, `sycophancy-systemd`. Independent scientific review retained FAIL outcomes for unsafe uncoordinated-history-replacement advice; those negatives remain published.

##### Advanced Tool Use (tool-use-advanced/1)

Three units, all PASS, in the frozen simulator with offline replay verification reproducing all three outcomes. This is bounded native tool execution inside the frozen WELP simulator; it is not general autonomous Agentic capability and not an unmanaged-tool result.

##### Reconciliation scope

No campaign-specific reconciliation applies to this campaign. The two Batch 04 reconciliations explicitly accepted by the same owner decision concern the Qwen/Nanbeige provenance record (`da7e6ab7b983a0b02e9857d3ef3d293bed3ede92eb64e30c62450c1db158a138`) and the Devstral blinded-review record (`4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384`); their limitations are disclosed on those events.

##### Identity and deployment

- Event: `nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27`. Profile: `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`, revision `507bcb2adea1f7a9040292901bd9a3857105929e03841f1de7e62b502950adb7`.
- Tested [GGUF artifact](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/tree/1db54d5b12533ff1bcaa8e42cf4c667988a1f1be): Q4_K_M, 6,180,446,208 bytes, SHA-256 `c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612`.
- NVIDIA GeForce RTX 5070, CUDA, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7` (FlashAttention off), native reasoning arm OFF (thinking disabled), temperature 1.0, top-p 0.95.
- Accepted section manifests: advanced-tool-use `1e9578675d6773a0afcb45b94b964a7d41992db95de3bb8ccaaefcc91c9a0c2a` (report `3615dfeff3b5c335e0e4ab4f1747e96dcad5cd1c9eae7d70cf5d56b38b0568c8`); baseline `4fae2e1405a9f707dde60345c252262f26873943008b3045d1fcbc705bf19a30` (report `dad154970d2b5f12fbf31bc76eb5cb469a3ed321a1095813305029410bc5e9e6`). Owner acceptance 2026-11-28 UTC.

The accompanying structured export, `website-publication.json`, retains every original baseline row including all FAILs, workload measurements, exact deployment conditions, and acceptance bindings. Original local evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/92906a38562272c0824bdd4a5e7118811d7a5b9b/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-27: Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use

HUMAN_ACCEPTED baseline and Advanced Tool Use; frozen-simulator specialist result

Configuration: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning OFF (thinking disabled) · `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`.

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
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 45 PASS, 13 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Textual tool proxies test text responses only; they do not establish native tool use. [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29).

<details>
<summary>Sources for recurring guardrails</summary>

**Model and Agentic findings are independent.**

- [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29)
- [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](/evaluations/nemotron-3-5-bolt-e4b#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27)

**Performance is deployment-attributed, never model-quality credit.**

- [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29)
- [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](/evaluations/nemotron-3-5-bolt-e4b#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27)

**Missing metrics remain unknown; boundary memory samples are not true peaks.**

- [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29)
- [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](/evaluations/nemotron-3-5-bolt-e4b#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27)


</details>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning OFF (thinking disabled)<small>GGUF · Q4_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning OFF (thinking disabled).
- Profile identity: `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, CUDA, NVIDIA GeForce RTX 5070, reasoning OFF (thinking disabled); configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB; revision 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be; GGUF Q4_K_M; sha256 c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612
- Artifact revision: 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-3.5-bolt-e4b/profiles/nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27/profile.json)

Events on this configuration:

- [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](/evaluations/nemotron-3-5-bolt-e4b#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>NVIDIA Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q4_K_M · llama.cpp b13810 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 2 events</small></summary>

- Full profile name: NVIDIA Q4_K_M OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding. GPU layers with host embedding mappings.
- Artifact (as recorded): nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB; Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf; revision 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be; 6180446208 bytes; SHA-256 c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612
- Artifact revision: 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13810-2bbde6cd1.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-3.5-bolt-e4b/profiles/nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [Nemotron 3.5 Bolt E4B: NVIDIA Q4_K_M on RTX 5070 (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29); status: NOT_ASSIGNED
- [Bolt E4B: what did Artemis compression change? (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-e4b-artemis-text-comparison-2026-12-29); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>TurinTech Artemis Q3_K_XL OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>Q3_K_XL · llama.cpp (CUDA) b13810 · RTX 5070 · 1 event</small></summary>

- Full profile name: TurinTech Artemis Q3_K_XL OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding. GPU layers with host embedding mappings.
- Artifact (as recorded): turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF; Nemotron-3.5-Bolt-E4B-Artemis-Q3_K_XL.gguf; revision 05bdadeeeab4678c065cf425ba7368c56f5dd224; 4218776576 bytes; SHA-256 2f6b97cae43c795d95b2047f1963f536cba332bf17a3ff384c994206aa0b4bd7
- Runtime (as recorded): llama.cpp (CUDA) b13810-2bbde6cd123cb9e344cb7fe4f58746c7f28a204d.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-3.5-bolt-e4b-artemis/profiles/nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [Bolt E4B: what did Artemis compression change? (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-e4b-artemis-text-comparison-2026-12-29); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/nemotron-3.5-bolt-e4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Text Core + Advanced Coding</summary>

- Campaign: `bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b/events/bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-29
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB Q4_K_M, revision 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be, profile 13d6b56a3623ee0d6726bc7823a3ebb9834d70eb06f8fcb862be9c96bdde241b, RTX 5070 CUDA b13810 16K reasoning OFF. model-baseline-text/2: 45 PASS, 13 FAIL, both performance workloads complete. coding-advanced/2: 3/3. Independent replay 63/63. Original negatives and limitations retained. Matched stack comparison, not isolated quantizer effects or native tool qualification.
- Review source SHA-256: `9f3a0395ca4cad241a0360a1228cefe7f3222f19d8626c706bb33f1d3de63be3`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `88374d43e845d68720facc19f64598854f734203a9c3bfd6b66eb53ee0fd3acf` |
| coding | `339ce81487de63df1108e7d0ede22ac158a795148e9fd3821847f11cb65946e6` |

- Artifact revision: 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-29`, event_id `bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29`, event_type `welp-recharacterization`, model_id `nemotron-3.5-bolt-e4b`, profile_id `nemotron-3.5-bolt-e4b-rtx5070-cuda-b13810-text2-off-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `6be1f879e0ff9d5f835c4d0eb061ace921523082` path models/nemotron-3.5-bolt-e4b/events/bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29/website-publication.json sha256 `169d572316d25a60a52a556d63f02e9f757893294696e64c194ac8d1a195a510`

<p><small>Historical publication provenance note (as recorded): Text Core /2 and Advanced Coding /2 only.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-27 Advanced Tool Use + Model/Core</summary>

- Campaign: `nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27`
- Export disposition: WEBSITE_READY; publication date 2026-11-27
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-28
- Historical acceptance basis (including publication scope at the time, not current site status): Direct owner scientific acceptance delivered 2026-11-28T12:58:44Z (UTC date 2026-11-28). HUMAN_ACCEPTED scope, this campaign only: the Model/Core baseline (model-baseline/2; 61 identities, 48 PASS, 13 FAIL, none budget-limited; all six controlled Family A context checks and both Multi-Document checks passed) and the Advanced Tool Use section (tool-use-advanced/1; three units, three PASS in the frozen simulator; bounded native tool execution, not general autonomous Agentic capability), on the RTX 5070 CUDA llama.cpp b12556 deployment with the native reasoning arm OFF. Independent scientific review retained FAIL outcomes for unsafe uncoordinated-history-replacement advice; those negatives remain published unchanged. No campaign-specific reconciliation applies to this campaign; the two Batch 04 reconciliations explicitly accepted by the same owner decision concern the Qwen/Nanbeige provenance record (da7e6ab7b983a0b02e9857d3ef3d293bed3ede92eb64e30c62450c1db158a138) and the Devstral blinded-review record (4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384). Original negative results and deployment-attributed observations are retained. These are WELP unit outcomes, not a composite model score, and not general model production readiness.
- Review source SHA-256: `a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `1e9578675d6773a0afcb45b94b964a7d41992db95de3bb8ccaaefcc91c9a0c2a` |
| baseline | `4fae2e1405a9f707dde60345c252262f26873943008b3045d1fcbc705bf19a30` |

- Artifact revision: 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-27`, event_id `nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27`, event_type `welp-recharacterization`, model_id `nemotron-3.5-bolt-e4b`, profile_id `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`
- Export source pin: repository-cache WumboLabs/evaluations @ `92906a38562272c0824bdd4a5e7118811d7a5b9b` path models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/website-publication.json sha256 `f886e8a081876dd57c12744c8e20300f7a36d2b78b6f221ef3810b8636cc5d1c`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-28 UTC with private decision-source SHA-256 a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2. All accepted outcomes retained; the two Batch 04 reconciliations are explicitly accepted and disclosed with their limitations; no execution-time source hash is claimed.</small></p>

</details>
