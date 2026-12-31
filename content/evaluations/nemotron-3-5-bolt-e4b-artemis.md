+++
title = "Nemotron 3.5 Bolt E4B Artemis"
description = "Tested configurations, results, and original evidence for Nemotron 3.5 Bolt E4B Artemis."
template = "lab_model.html"
weight = 6

[extra]
kind = "model"
model_id = "nemotron-3.5-bolt-e4b-artemis"
vendor = "NVIDIA / TurinTech AI"
findings_first = true
catalog_artifact = "GGUF · Q3_K_XL"
catalog_profile_id = "nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-29
opening_condition = "Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off"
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

### Text Core {#text-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>11</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:11"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Text Core /2: textual tool proxies only; native tool execution not measured.

<p class="evaluation-card-source"><a href="#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29">2026-12-29 event</a> · Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

Advanced from Text Core (`model-baseline-text/2`); native tool support not established.

<p class="evaluation-card-source"><a href="#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29">2026-12-29 event</a> · Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Text Core: scored outcomes by category</strong><span>58 scored capability checks · 47 PASS · 11 FAIL</span><span class="lab-chart-source">2026-12-29 · Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Textual tool proxies</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-29 · Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>80.01–91.07 tok/s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>84.68–86.72 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.02856–0.02961 s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.4758–0.4877 s</dd>
</dl></div>
</div>

[View the full measurements](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

The eight Practical Context prompts occupied 3,042 (twice), 4,054 (twice), 6,099, 8,111 (twice) and 8,161 positions. All passed. A 16,384-position configuration is not a demonstrated useful-context maximum.

<p class="evaluation-card-source"><a href="#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29">2026-12-29 event</a> · Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-29">2026-12-29</time>
<h3><a href="#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29">Text Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q3_K_XL · RTX 5070 · llama.cpp b13810 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Text Core:</strong> 47 PASS · 11 FAIL · 58 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Reasoning 4 FAIL · Reliability 6 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">The eight Practical Context prompts occupied 3,042 (twice), 4,054 (twice), 6,099, 8,111 (twice) and 8,161 positions. All passed. A 16,384-position configuration is not a demonstrated useful-context maximum.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b-artemis/events/bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29/REPORT.md">Original report</a>
<a href="#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29-citation">
<summary>Cite this event</summary>
<p data-citation-text>Text Core + Advanced Coding (2026-12-29). Event: bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29. Configuration: nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29. Original evidence: https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b-artemis/events/bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29/REPORT.md.</p>
<p><a href="#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29" data-citation-permalink>Permanent event link</a></p>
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>11</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:11"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 60 recorded · 49 PASS, 11 FAIL.

Text Core /2: textual tool proxies only; native tool execution not measured.

**Negative or limited outcomes:** 11 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-python-bool` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| textual tool proxies | 2 | 0 | 2 | 2 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.34 GiB** (3,586,129,920 bytes).


<a id="bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">80.01–91.07 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.012802048328%;--plot-width:11.057732080355%"></b><i style="--plot-x:91.070534128683%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.090090090090%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.012802048328%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">84.68–86.72 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.681175374714%;--plot-width:2.034051819181%"></b><i style="--plot-x:84.681175374714%;--plot-y:25.000000000000%"></i><i style="--plot-x:86.715227193895%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.904058413992%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.02856–0.02961 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.569574999347%;--plot-width:0.131273749503%"></b><i style="--plot-x:3.569574999347%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.606682874306%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.700848748849%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">0.4758–0.4877 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:59.476348375028%;--plot-width:1.483682124672%"></b><i style="--plot-x:59.476348375028%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.960030499700%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.928404374863%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-29 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">1,068–1,122 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:13.345534965302%;--plot-width:0.682521146923%"></b><i style="--plot-x:14.028056112224%;--plot-y:25.000000000000%"></i><i style="--plot-x:13.468790887401%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.345534965302%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">7,685–7,819 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:96.063412443548%;--plot-width:1.670707647656%"></b><i style="--plot-x:97.734120091204%;--plot-y:25.000000000000%"></i><i style="--plot-x:96.162817326695%;--plot-y:50.000000000000%"></i><i style="--plot-x:96.063412443548%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 91.07053412868267, 90.09009009009009, 80.01280204832774 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,628 input tokens</strong> (Native timing): 84.6811753747142, 86.71522719389525, 84.90405841399219 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.028556599994772114, 0.02885346299444791, 0.029606789990793914 s</li>
<li><strong>Time to first token · Substantial workload · 3,628 input tokens</strong> (Recorded TTFT): 0.4758107870002277, 0.4876802439976018, 0.48742723499890417 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 1,122.2444889779558, 1,077.5032709920727, 1,067.6427972241288 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,628 input tokens</strong> (Native prefill): 7,818.729607296332, 7,693.02538613559, 7,685.072995483853 tok/s</li>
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


<a id="bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 47 PASS, 11 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate.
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b-artemis/events/bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29` |
| Model | nemotron-3.5-bolt-e4b-artemis |
| Producer (model catalog) | NVIDIA / TurinTech AI |
| Tested artifact | nemotron-3.5-bolt-e4b-artemis |
| Precision | Q3_K_XL |
| Artifact SHA-256 | `2f6b97cae43c795d95b2047f1963f536cba332bf17a3ff384c994206aa0b4bd7` |
| Campaign | `bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29` |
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

Instruction following 15/15, reasoning 2/6, coding 4/5, structured output 2/2, reliability 14/20, Practical Context 8/8, textual tool proxies 2/2. Advanced Coding is separate. See the [paired comparison](https://wumbolabs.dev/evaluations/nemotron-3-5-bolt-e4b/#bolt-e4b-artemis-text-comparison-2026-12-29), [other deployment](https://wumbolabs.dev/evaluations/nemotron-3-5-bolt-e4b/#bolt-nvidia-q4km-rtx5070-cuda-b13810-text2-match-2026-12-29) and [original November record](https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md).

##### Tested deployment

turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF; Nemotron-3.5-Bolt-E4B-Artemis-Q3_K_XL.gguf; revision 05bdadeeeab4678c065cf425ba7368c56f5dd224; 4218776576 bytes; SHA-256 2f6b97cae43c795d95b2047f1963f536cba332bf17a3ff384c994206aa0b4bd7. Frozen profile `3eef0ca7e8ea0c2a54984e3023f2dd248737adfb2d4ab255333f01803f12db5d`. RTX 5070 12 GB, driver 595.112.13, llama.cpp b13810 CUDA SM120a (`2bbde6cd123cb9e344cb7fe4f58746c7f28a204d`). One 16,384-position slot, 43/43 layers offloaded with host embedding mappings, FlashAttention, FP16 K/V, batch 512, microbatch 128, eight threads, no projector or speculative decoding. Native template, reasoning OFF, repeat penalty 1, presence penalty 0, top-k 0, top-p 0.95, min-p 0, temperature 1, seed 42. Same native warm-up, zero cached prompt tokens.

NVIDIA post-trained Google Gemma 4 E4B (Apache-2.0). Turing Intelligence Technology Limited (TurinTech AI) independently converted and quantized the NVIDIA model. [OpenMDW-1.1](https://openmdw.ai/license/1-1/) and [converter notice](https://huggingface.co/turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF/blob/05bdadeeeab4678c065cf425ba7368c56f5dd224/NOTICE). Findings only, no model redistribution or endorsement.

##### Supplemental engineering measurements

| Workload | Deployment | Uncached input | Output | Client ms, in order | Median ms |
| --- | --- | --- | --- | --- | --- |
| perf-short | Artemis | 28 | 3 | 50.55, 51.27, 54.73 | 51.27 |
| perf-substantial | Artemis | 3628 | 3 | 499.56, 510.95, 511.24 | 510.95 |

Three output tokens per sample are insufficient to measure sustained speed. CUDA weights 2,853.26 MiB; sampled device maximum 3,420 MiB, not a continuous peak.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-29: Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070

HUMAN_ACCEPTED

Configuration: TurinTech Artemis Q3_K_XL OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA · `nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Performance is deployment-attributed, never model-quality credit. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Text Core coverage COMPLETE: 58 planned capabilities, 58 applicable, 58 measured, 58 definitively scored; 47 PASS, 11 FAIL, 0 budget/ceiling-limited, 0 indeterminate. Performance workloads are separate. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Textual tool proxies test text responses only; they do not establish native tool use. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Text Core performance COMPLETE: 2 planned, 2 applicable, 2 fully measured workloads. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- Text Core /2 excludes native tool execution (tool-recovery-01); native Tool Use and Agentic are NOT_APPLICABLE. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).
- coding (coding-advanced/2) advanced from model-baseline-text/2 via capability-witness/2. [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>TurinTech Artemis Q3_K_XL OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA<small>GGUF · Q3_K_XL · llama.cpp b13810 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: TurinTech Artemis Q3_K_XL OFF: llama.cpp b13810 / NVIDIA GeForce RTX 5070 / CUDA.
- Profile identity: `nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29`.
- Status: current.
- Deployment topology (as recorded): One 16,384-position slot; FP16 K/V; FlashAttention; reasoning OFF; text only; no speculative decoding. GPU layers with host embedding mappings.
- Artifact (as recorded): turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF; Nemotron-3.5-Bolt-E4B-Artemis-Q3_K_XL.gguf; revision 05bdadeeeab4678c065cf425ba7368c56f5dd224; 4218776576 bytes; SHA-256 2f6b97cae43c795d95b2047f1963f536cba332bf17a3ff384c994206aa0b4bd7
- Artifact revision: 05bdadeeeab4678c065cf425ba7368c56f5dd224.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13810-2bbde6cd1.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/c5ee46d2dffec9c2c53a0c685c6d52cf89148eda/models/nemotron-3.5-bolt-e4b-artemis/profiles/nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29/profile.json)

Events on this configuration:

- [Nemotron 3.5 Bolt E4B: TurinTech Artemis Q3_K_XL on RTX 5070 (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b-artemis#bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/c5ee46d2dffec9c2c53a0c685c6d52cf89148eda/models/nemotron-3.5-bolt-e4b-artemis)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-29 Text Core + Advanced Coding</summary>

- Campaign: `bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29`
- Export disposition: WEBSITE_READY; publication date 2026-12-29
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/models/nemotron-3.5-bolt-e4b-artemis/events/bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29/REPORT.md`
- Methodology snapshot: model-baseline-text/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-29
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF Q3_K_XL, revision 05bdadeeeab4678c065cf425ba7368c56f5dd224, profile 3eef0ca7e8ea0c2a54984e3023f2dd248737adfb2d4ab255333f01803f12db5d, RTX 5070 CUDA b13810 16K reasoning OFF. model-baseline-text/2: 47 PASS, 11 FAIL, both performance workloads complete. coding-advanced/2: 3/3. Independent replay 63/63. Original negatives and limitations retained. Matched stack comparison, not isolated quantizer effects or native tool qualification.
- Review source SHA-256: `9f3a0395ca4cad241a0360a1228cefe7f3222f19d8626c706bb33f1d3de63be3`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `81db307bee8f5d1ee5a2cc31590e43cc394d4a7aca8867a5586b2a7f16edd309` |
| coding | `0bda6aa5916a7b2a09799b5577993ce50e0fa32b2ee638aab17f2c8ee6bc9916` |

- Artifact revision: 05bdadeeeab4678c065cf425ba7368c56f5dd224
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-29`, event_id `bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29`, event_type `welp-recharacterization`, model_id `nemotron-3.5-bolt-e4b-artemis`, profile_id `nemotron-3.5-bolt-e4b-artemis-rtx5070-cuda-b13810-text2-off-2026-12-29`
- Export source pin: repository-cache WumboLabs/evaluations @ `6be1f879e0ff9d5f835c4d0eb061ace921523082` path models/nemotron-3.5-bolt-e4b-artemis/events/bolt-artemis-q3kxl-rtx5070-cuda-b13810-text2-match-2026-12-29/website-publication.json sha256 `a41df1814cc93ae975e15b66b6eba75a4dfccff5b4a120f2f51064e7c2b07f0a`

<p><small>Historical publication provenance note (as recorded): Text Core /2 and Advanced Coding /2 only.</small></p>

</details>

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [Bolt E4B: what did Artemis compression change? (2026-12-29)](/evaluations/nemotron-3-5-bolt-e4b#bolt-e4b-artemis-text-comparison-2026-12-29): Artemis passed 47/58 vs 45/58 for NVIDIA. Both passed 14/20 reliability checks and 3/3 Advanced Coding tasks. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/6be1f879e0ff9d5f835c4d0eb061ace921523082/shared-events/bolt-e4b-artemis-text-comparison-2026-12-29/REPORT.md)
