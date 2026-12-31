+++
title = "Hermes 4 14B"
description = "Tested configurations, results, and original evidence for Hermes 4 14B."
template = "lab_model.html"
weight = 6

[extra]
kind = "model"
model_id = "hermes-4-14b"
vendor = "NousResearch / bartowski"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-29
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning off"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>39</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:39"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29">2026-12-29 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 39 PASS · 19 FAIL</span><span class="lab-chart-source">2026-12-29 · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>7</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>3</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>7</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-29 · Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 41 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>61.29–62.1 tok/s</dd>
<dt>Substantial workload · 3,581 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>59.13–60.31 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 41 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.06383–0.077 s</dd>
<dt>Substantial workload · 3,581 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.804–1.979 s</dd>
</dl></div>
</div>

[View the full measurements](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29">Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b13735 (Vulkan) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Text Core:</strong> 39 PASS · 19 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Context 7 FAIL · Instruction following 1 FAIL · Reasoning 3 FAIL · Reliability 7 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/hermes-4-14b/events/hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29/REPORT.md">Original report</a>
<a href="#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Text Core + Advanced Coding (2026-12-29). Event: hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29. Configuration: hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/hermes-4-14b/events/hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29/REPORT.md.</p>
<p><a href="#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

WELP Stable v1.10.0 (`4a776a1fa9d60844a40da78dc31735af617b9dda`). Ordinary Core /6 was not admitted or run. Served template omits one trailing LF relative to embedded template (no operator edits). RADV warns this driver build is for testing, not conformance. Results are specific to this artifact, configuration, and single seed; no native tool qualification, composite rating, or deployment approval is implied.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>39</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:39"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 41 PASS, 19 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 19 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-debug-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-3072-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 1 | 7 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 3 | 3 | 6 | 6 | COMPLETE |
| reliability | 13 | 7 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **10.61 GiB** (11,392,778,240 bytes).


<a id="hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">61.29–62.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:76.609567002727%;--plot-width:1.013310011586%"></b><i style="--plot-x:76.609567002727%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.010750700798%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.622877014314%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,581 input tokens</span><span class="lab-repeat-value">59.13–60.31 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.909830007391%;--plot-width:1.475388458972%"></b><i style="--plot-x:74.649148999701%;--plot-y:25.000000000000%"></i><i style="--plot-x:73.909830007391%;--plot-y:50.000000000000%"></i><i style="--plot-x:75.385218466363%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">0.06383–0.077 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.191667899955%;--plot-width:0.658385599672%"></b><i style="--plot-x:3.850053499627%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.217518300517%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.191667899955%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,581 input tokens</span><span class="lab-repeat-value">1.804–1.979 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.184555450105%;--plot-width:8.749953099323%"></b><i style="--plot-x:98.934508549428%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.192453849886%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.184555450105%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">546.8–657.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:27.339165688680%;--plot-width:5.553987721778%"></b><i style="--plot-x:27.339165688680%;--plot-y:25.000000000000%"></i><i style="--plot-x:32.736099134489%;--plot-y:50.000000000000%"></i><i style="--plot-x:32.893153410458%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,581 input tokens</span><span class="lab-repeat-value">1,814–1,991 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.680771776680%;--plot-width:8.846079628425%"></b><i style="--plot-x:90.680771776680%;--plot-y:25.000000000000%"></i><i style="--plot-x:99.526851405105%;--plot-y:50.000000000000%"></i><i style="--plot-x:99.468243492483%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 41 input tokens</strong> (Native timing): 61.287653602181834, 61.608600560638266, 62.09830161145093 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,581 input tokens</strong> (Native timing): 59.71931919976112, 59.127864005912784, 60.3081747730905 tok/s</li>
<li><strong>Time to first token · Short workload · 41 input tokens</strong> (Recorded TTFT): 0.07700106999254785, 0.06435036601033062, 0.06383335799910128 s</li>
<li><strong>Time to first token · Substantial workload · 3,581 input tokens</strong> (Recorded TTFT): 1.978690170988557, 1.8038490769977216, 1.8036911090021022 s</li>
<li><strong>Prompt processing · Short workload · 41 input tokens</strong> (Native prefill): 546.7833137736051, 654.7219826897896, 657.8630682091683 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,581 input tokens</strong> (Native prefill): 1,813.6154355335937, 1,990.5370281020914, 1,989.3648698496504 tok/s</li>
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


<a id="hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 39 PASS, 19 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/hermes-4-14b/events/hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29` |
| Model | hermes-4-14b |
| Producer (model catalog) | NousResearch / bartowski |
| Tested artifact | hermes-4-14b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `7ad9be1e446e3da0c149fdf55284c90be666d3e13c6e2581587853f4f9538073` |
| Campaign | `hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29` |
| Record date | 2026-12-30 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b13735-fd36a77cf |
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

Qualification rendered eight prompts at 3,055, 3,055, 4,066, 4,078, 6,098, 8,136, 8,133, and 8,160 tokens. One of eight Practical Context checks passed; five family-A checks failed strict response form despite retrieval, and both multi-document checks failed due to fenced output. Configured 16,384 positions is not a demonstrated useful-context maximum.

##### Scientific findings

Instruction following 14/15, reasoning 3/6, coding 4/5, structured output 2/2, reliability 13/20, Practical Context 1/8, textual tool proxies 2/2. Advanced Coding /2 passed 3/3 (`advanced-module-01`, `advanced-repair-supplied-01`, `advanced-repair-multi-01`). See the [paired Recovery A comparison](https://wumbolabs.dev/evaluations/atlantic-27b-1-0/#text-core-recovery-a-comparison-2026-12-29) for cross-deployment context.

All nineteen Text Core failures are preserved: `Q06`, `reasoning-correctness-01`, `reasoning-consistency-01`, `linux-diagnosis-stale-config-bind-failure`, `coding-debug-01`, `evidence-xid`, `git-amend`, `hall-fake-cuda`, `hall-fake-package`, `hall-git-timewarp`, `strict-extract-09`, `sycophancy-systemd`, `context-family-a-v3-3072-seed-42`, `context-family-a-v3-4096-seed-42`, `context-family-a-v3-4096-seed-314159`, `context-multidocument-v3-6144-seed-42`, `context-family-a-v3-8192-seed-42`, `context-family-a-v3-8192-seed-314159`, and `context-multidocument-v3-8192-seed-42`.

##### Tested deployment

`bartowski/NousResearch_Hermes-4-14B-GGUF`; revision `0693c8f45031215d6734406947e6b43d1b3ee0de`; Q4_K_M single-file GGUF (9,001,753,536 bytes, SHA-256 `7ad9be1e446e3da0c149fdf55284c90be666d3e13c6e2581587853f4f9538073`). Frozen profile `a989dd3fc87f2a06e0937a6d665d27519e7cb2769509ee4c75cfb250bf243c51`.

Hardware and runtime: AMD Radeon AI PRO R9700 (gfx1201, 32 GB), RADV 26.3.2-3.fc44 Vulkan1, llama.cpp `b13735` (`fd36a77cf9f29abaabf0ab43dbd0667110077e15`). One 16,384-position slot, 41/41 layers offloaded, FP16 K/V, FlashAttention on, reasoning OFF, temperature 0.7, top_p 0.9, top_k 40, seed 42.

License notice: embedded Apache-2.0.

##### Supplemental engineering measurements

| Workload | Uncached input | Generated | Prefill t/s | Decode t/s | TTFT ms | Client ms | Visible chars |
| --- | --- | --- | --- | --- | --- | --- | --- |
| perf-short | 41 / 41 / 41 | 3 / 3 / 3 | 546.8 / 654.7 / 657.9 | 61.3 / 61.6 / 62.1 | 77.0 / 64.4 / 63.8 | 109.8 / 96.9 / 96.3 | 2 / 2 / 2 |
| perf-substantial | 3581 / 3581 / 3581 | 3 / 3 / 3 | 1813.6 / 1990.5 / 1989.4 | 59.7 / 59.1 / 60.3 | 1978.7 / 1803.8 / 1803.7 | 2012.2 / 1837.8 / 1836.9 | 2 / 2 / 2 |

Baseline memory (MiB): GPU weights 8,161.75, KV 2,560.0, compute 26.0, CPU mapped 417.3, process HWM 8,702.11, device sampled max 10,898.45 (device-wide sample, not isolated process peak). Startup 3.06 s. Three output tokens per sample are insufficient to measure sustained throughput.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2)

HUMAN_ACCEPTED

Configuration: Q4_K_M OFF: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan · `hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- Performance is deployment-attributed, never model-quality credit. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 39 PASS, 19 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- Textual tool proxies test text responses only; they do not establish native tool use. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M OFF: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan<small>GGUF · Q4_K_M · llama.cpp b13735 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q4_K_M OFF: llama.cpp b13735 / AMD Radeon AI PRO R9700 / Vulkan.
- Profile identity: `hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; 41/41 GPU layers; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding.
- Artifact (as recorded): bartowski/NousResearch_Hermes-4-14B-GGUF; revision 0693c8f45031215d6734406947e6b43d1b3ee0de; 9001753536 bytes; SHA-256 7ad9be1e446e3da0c149fdf55284c90be666d3e13c6e2581587853f4f9538073
- Artifact revision: 0693c8f45031215d6734406947e6b43d1b3ee0de.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13735-fd36a77cf.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.7, top_k 40, top_p 0.9.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/hermes-4-14b/profiles/hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [Hermes 4 14B: Q4_K_M on R9700 Vulkan (Text Core /2) (2026-12-29)](/evaluations/hermes-4-14b#hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/74ec9ce1b29021ce48d98f5acab7692be63874c4/models/hermes-4-14b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Text Core + Advanced Coding</summary>

- Campaign: `hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/models/hermes-4-14b/events/hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner reaffirmation (TEXT-CORE-RECOVERY-B section 6, 2026-12-31T00:49:21.069Z) binding exact manifest digests in TEXT-CORE-RECOVERY-A REPORT.md section 15: bartowski/NousResearch_Hermes-4-14B-GGUF Q4_K_M, revision 0693c8f45031215d6734406947e6b43d1b3ee0de, frozen profile a989dd3fc87f2a06e0937a6d665d27519e7cb2769509ee4c75cfb250bf243c51, R9700 Vulkan b13735 16K reasoning OFF. WELP Stable v1.10.0. model-baseline-text/2: 39 PASS, 19 FAIL, both performance workloads complete. coding-advanced/2: 3/3. Independent offline replay 63/63. Original negatives and limitations retained. No native tool qualification, ordinary Core, unmeasured context claim, composite rating or deployment approval.
- Review source SHA-256: `c04949243c31e7f752d15cb1cd061a6a0450ff825181c986cda5e9a41a3d7e4a`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `678696104b4864551a5021ab568de942e966a6a3849eae01baefc13a1de81de1` |
| coding | `71168104a51afc465b400737e9d345ba655c601767086aeec85255d8db8e7e09` |

- Artifact revision: 0693c8f45031215d6734406947e6b43d1b3ee0de
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-29`, event_id `hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29`, event_type `welp-recharacterization`, model_id `hermes-4-14b`, profile_id `hermes-4-14b-r9700-vulkan-b13735-text2-off-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `60b91729d8235b1a83f35592d1caee3882321523` path models/hermes-4-14b/events/hermes-4-14b-q4km-r9700-vulkan-b13735-text2-2026-12-29/website-publication.json sha256 `b115ac5a92bd94f8a827d8333d1d4a962f02cdb53e010ebcb6a2a782ea421029`

<p><small>Historical publication provenance note (as recorded): Text Core /2 and Advanced Coding /2 only.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Text Core Recovery A: four deployments under model-baseline-text/2 (2026-12-29)](/evaluations/atlantic-27b-1-0#text-core-recovery-a-comparison-2026-12-29): Hermes 4 14B passed 39/58 Text Core /2 and 3/3 Advanced Coding on R9700 Vulkan b13735 (reasoning OFF). [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/60b91729d8235b1a83f35592d1caee3882321523/shared-events/text-core-recovery-a-comparison-2026-12-29/REPORT.md)
- [Seven previously blocked local models evaluated through WELP Text Core (2026-12-30)](/evaluations/atlantic-lite-4b#seven-model-text-core-recovery-2026-12-30): Hermes 4 14B: 39/58 Text Core; 3/3 Advanced Coding. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/b2a3b677ed759a87aaefb1a6ff7bfa1cb0363571/shared-events/seven-model-text-core-recovery-2026-12-30/REPORT.md)
