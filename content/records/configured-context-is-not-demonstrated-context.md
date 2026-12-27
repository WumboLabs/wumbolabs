+++
title = "Configured context is not demonstrated context: practical context in 14 local LLM deployments"
description = "A retrospective analysis of 112 practical-context tasks across 14 local deployments configured for 16,384 tokens, distinguishing task success, failure and budget limits."
date = 2026-12-27
[extra]
record_type = "RESEARCH PAPER"
back_label = "Back to Research"
back_url = "/records/"
+++

## Abstract

A configured context window sets the token limit for a deployment's prompt and generated continuation. It does not establish how reliably the model uses that context. This retrospective study examines published evaluation records for fourteen local language-model deployments configured for 16,384 tokens. All were evaluated using the same WumboLabs Evaluation Lifecycle Protocol (WELP) Model/Core /4 fixture, which includes eight Practical Context tasks at nominal prompt checkpoints from 3,072 to 8,192 tokens. Of the 112 applicable, attempted task instances, 90 passed, 19 produced valid scored failures, and three were valid but budget-limited, yielding no correctness verdict. Six deployments passed all eight. The controlled retrieval family produced 74 passes, seven failures and three budget-limited outcomes across 84 instances; the structured multi-document family produced 16 passes and 12 failures across 28. These observations support reporting configured capacity, task-specific demonstrated behavior, and incomplete generation separately. They do not determine any model's maximum useful context or isolate the effect of input length, hardware, quantization, or reasoning mode.

## 1. Introduction

A successful model load with a 16K context configuration does not establish that every request up to that capacity fits or succeeds. The deployment has not necessarily demonstrated that it can retrieve a fact from the middle of a crowded prompt, distinguish a current configuration from a superseded one, resolve conflicting information, or finish the required answer within its generation budget.

The difference matters when choosing a local model. Reported context capacity can change with the model, runtime, cache, template and hardware, while successful use of that context also depends on task structure and the model's behavior. A configuration that accepts a request can still return an incorrect result or reach its output budget without an answer that can be scored.

Long-context research already distinguishes supported input length from demonstrated behavior. [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) showed sensitivity to the position of relevant evidence; [RULER](https://arxiv.org/abs/2404.06654) evaluates configurable context lengths and multiple levels of task complexity; [LongBench v2](https://aclanthology.org/2025.acl-long.183/) evaluates more demanding long-context reasoning across varied task categories. This paper does not propose a replacement for those benchmarks. It examines an operationally relevant, much smaller task set under local deployment conditions, using retained evidence instead of new model inference.

The question is narrow: **What did the fourteen 16K-configured deployments actually demonstrate on the same eight Practical Context tasks, and what information is lost if configured context is reported alone?**

### 1.1 Capacity, measurement and demonstrated capability

For this analysis, three terms are kept separate. **Configured capacity** is the token capacity selected for the serving configuration. It is not necessarily the publisher's advertised maximum, and the entire window is not available for prompt text when output tokens or template tokens must fit as well. **Tested context checkpoint** refers to a nominal prompt-token target with geometry verified by the evaluated runtime; it is not a statement that every prompt contained exactly that number of tokens. **Demonstrated behavior** is the observed outcome under that particular task, source placement, prompt size, response format and generation allowance.

These distinctions also explain why the study is not an attempt to estimate a single useful-context maximum. Estimating such a maximum would generally require testing across several conditions under an agreed acceptance rule. The eight fixed baseline units instead provide diagnostic observations within a bounded range. The distinction holds even when all units pass: the upper tested checkpoint remains 8,192 nominal prompt tokens.

## 2. Methods

### 2.1 Cohort and source of record

The cohort was selected from the [frozen WumboLabs public evaluation registry](https://github.com/WumboLabs/evaluations/blob/e593dd48de04f7df7e7926c0365e0f6abd2a851a/registry.json), commit e593dd48de04f7df7e7926c0365e0f6abd2a851a, as available on December 22, 2026. A record was included only if it was published, its original export reported owner-accepted real-model evidence, its Baseline methodology was model-baseline/4 with the same fixture identity, and it used a configured 16,384-token capacity. The eight expected Practical Context units had to be present, applicable, attempted and technically valid. The inclusion rule yielded fourteen distinct deployments, with evidence dates December 13–20, 2026. No eligible deployment was excluded on the basis of its result.

Nine deployments ran on AMD Radeon AI PRO R9700 with Vulkan, four on NVIDIA GeForce RTX 5070 with CUDA, and one on NVIDIA GeForce RTX 2060 SUPER with CUDA. These are observed configurations, not matched hardware comparisons. Precision, model, runtime builds, chat templates, sampling and reasoning controls differ as recorded in the original profiles. The cohort contains four distinct source implementation pins, but the fixture inventory and baseline contract match. Current WELP software defaults to a later Core revision, but historical evidence is retained under /4 and has not been rescored.

### 2.2 Practical Context tasks

The [WELP specification](https://github.com/WumboLabs/welp/blob/53849b5ec2f040476ea7f5bc3236074964538f38/SPEC.md) describes practical-context/3, the retained task design used here.

- **Family A: controlled fact retrieval.** Six tasks place facts and a decoy at defined depths in a constructed content span, then require a concise answer to a fixed question block. Two construction seeds (42 and 314159) are used at each of three nominal prompt checkpoints: 3,072, 4,096 and 8,192 tokens. The geometry of the rendered, tokenized prompt is checked against fixed occupancy and placement rules before generation.
- **Multi-Document: structured evidence resolution.** Two tasks require an exact JSON object resolving current and superseded configuration values, source attribution, a contradictory claim, a logged event and an unstated field. The task enforces document-precedence and absent-information behavior, using the same fixture seed at nominal 6,144- and 8,192-token checkpoints. It is one task per checkpoint, not seven independent scores for the individual response fields.

The prompt-token checkpoint is not the configured capacity. Native tokenization, actual measured occupancy and the generation reserve matter, and no run in this cohort establishes behavior over the entire configured window. This paper counts each frozen unit once, not every internal field, underlying request or retry.

### 2.3 Outcome accounting

The original WELP outcomes, scoring and technical applicability were retained. A PASS is a scored success under the task oracle. A valid scored FAIL is an observed failure of that contract. An applicable budget-limited attempt with an incomplete response is a valid measurement but not a correctness verdict. Its absence from the scored denominator must be disclosed rather than treated as either success or failure.

This is a descriptive retrospective aggregation. The published registry SHA-256 and all fourteen exact public JSON export hashes were checked against the original bytes. The eight task identities, exact baseline-manifest bindings in the scientific acceptance receipts, coverage accounting and per-unit scoring were checked before tabulation. No new model calls, performance measurements, scoring, or changes to historical outcomes were made.

### 2.4 Analysis design and estimands

Each aggregated observation represents one of the eight frozen Practical Context tasks within one baseline event/profile. There are fourteen distinct profile IDs and fourteen distinct model IDs; the same evidence is not counted twice through multiple registry views. Counts were calculated from the recorded unit outcome and scoring fields and reconciled against each section's context category totals. Budget-limited outcomes were identified by the recorded reason and unscored status, not by searching answer text. All accepted baseline manifest hashes match the corresponding scientific acceptance receipts.

The retrospective cohort was selected for methodological consistency and complete applicable measurement coverage. It was not designed prospectively as a random experiment. No statistical significance tests were used. The data lack sufficient independent repeated samples of hardware, model families or task geometry to support population-level claims; a model's two seeds and repeated task constructs cannot be treated as independent draws from the universe of possible tasks. Instead, the analysis presents counts by deployment, checkpoint and task family. It also reports whether a deployment passed every unit of each family, which gives a within-deployment descriptive contrast without constructing a cross-model ranking.

A valid failure is a task-specific correctness finding. A budget-limited outcome is an observation about completion under that configuration's declared budget. The analysis does not assign accuracy to an unscoreable response, infer what the model would have answered with more computation, or reinterpret a legacy verdict under the current WELP version.

The complete cohort extraction is deterministic: read the pinned registry projection and exact cached source exports, select the published accepted real-model baseline matching the fixture, verify the source hashes, select the eight exact context unit identities, check scoring and coverage, then tabulate. The reproducibility section links to the original public exports and the exact source snapshot. The source verification and aggregation are independent of the original model execution, but are not a new inference reproduction.

## 3. Results

### 3.1 Identical configured capacity, different observed outcomes

All fourteen deployments had the same configured capacity of 16,384 tokens. Six passed all eight tasks; eight did not demonstrate all eight passes within the tested conditions. Seven deployments recorded at least one scored failure, and one recorded no scored failures but had three budget-limited attempts. The cohort recorded 90 passes, 19 scored failures and three budget-limited observations: 109 of 112 applicable, attempted units received a score.

**Table 1.** Deployments are listed alphabetically, not in ranked order. The model names link to the original immutable structured exports, which record the exact tested profiles and evidence.

| Model deployment | GPU / backend | Precision | PASS | FAIL | Budget-limited |
|---|---|---|---:|---:|---:|
| [GPT-OSS-20B](https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/gpt-oss-20b/events/gpt-oss-20b-r9700-vulkan-batch13/website-publication.json) | R9700 / Vulkan | MXFP4 | 7 | 1 | 0 |
| [IBM Granite 4.0 H Small](https://github.com/WumboLabs/evaluations/blob/375a72fabe2997254d27fa2538aabb5be475e2f6/models/granite-4.0-h-small/events/granite-4-0-h-small-r9700-vulkan-batch13/website-publication.json) | R9700 / Vulkan | Q4_K_M | 7 | 1 | 0 |
| [Ministral 3 8B Instruct 2512](https://github.com/WumboLabs/evaluations/blob/ac532f8df894649766645f98877f90a0bad23ede/models/ministral-3-8b-instruct-2512/events/ministral-3-8b-instruct-2512-rtx5070-cuda-batch13/website-publication.json) | RTX 5070 / CUDA | Q5_K_M | 6 | 2 | 0 |
| [Mistral 5 Nano Preview](https://github.com/WumboLabs/evaluations/blob/e6bf68a4e863add99dcce782c21d0a95fa66101b/models/nemochonk-nano-95b-a7b-preview/events/nemochonk-nano-r9700-vulkan-ordinary/website-publication.json) | R9700 / Vulkan | UD-IQ2_XXS | 8 | 0 | 0 |
| [Muse Glimmer 1.5-30B](https://github.com/WumboLabs/evaluations/blob/bc110302c25369ba2882ffed40390ed921e6d535/models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/website-publication.json) | R9700 / Vulkan | Q4_K | 5 | 0 | 3 |
| [Nanbeige4.3-3B](https://github.com/WumboLabs/evaluations/blob/5841d22c0ba0fbed218afe67a4ae7fcfd839fca9/models/nanbeige4.3-3b/events/nanbeige4-3-3b-rtx2060-cuda-core-completion-2026-12-16/website-publication.json) | RTX 2060 SUPER / CUDA | Q4_K_M | 5 | 3 | 0 |
| [NVIDIA Nemotron Cascade-3-30B-A3B](https://github.com/WumboLabs/evaluations/blob/dc30d5c379bf606b7fd4cb479fee4a32f7951d4d/models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/website-publication.json) | R9700 / Vulkan | Q4_K_M | 6 | 2 | 0 |
| [Qwen3-4B](https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/website-publication.json) | RTX 5070 / CUDA | Q5_K_M | 6 | 2 | 0 |
| [Qwen3-8B](https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/website-publication.json) | RTX 5070 / CUDA | Q5_K_M | 0 | 8 | 0 |
| [Qwen3.5-4B](https://github.com/WumboLabs/evaluations/blob/3c896886bb11b1ecb570ec0a74c7cb33e7822027/models/qwen35-4b/events/qwen3-5-4b-rtx5070-cuda-batch15/website-publication-registry.json) | RTX 5070 / CUDA | Q4_K_M | 8 | 0 | 0 |
| [Qwen3.5-9B](https://github.com/WumboLabs/evaluations/blob/3c444ba0679c6ccd82b9fedd24fe5f72b0b0dafd/models/qwen35-9b/events/qwen3-5-9b-r9700-vulkan-batch14/website-publication-registry.json) | R9700 / Vulkan | BF16 | 8 | 0 | 0 |
| [Recursive Flint](https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/flint/events/flint-r9700-vulkan-batch12-retry/website-publication.json) | R9700 / Vulkan | Q4_1 | 8 | 0 | 0 |
| [Sage-Evolve-35B](https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/sage-evolve-35b/events/sage-evolve-35b-r9700-vulkan-batch12/website-publication.json) | R9700 / Vulkan | Q4_K_M | 8 | 0 | 0 |
| [Thinking Machines Lab Inkling 2 Mini](https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/inkling-2-mini/events/inkling-2-mini-r9700-vulkan-batch14/website-publication.json) | R9700 / Vulkan | IQ4_NL | 8 | 0 | 0 |

These counts are diagnostic observations for the deployments, not an overall model-quality score. A deployment with unscored attempts cannot be treated as having passed those tasks. Conversely, one that completed all eight cannot be treated as having demonstrated reliable 16K context.

### 3.2 Task family matters alongside prompt length

**Table 2.** Observed outcomes by task family and nominal prompt checkpoint.

| Context task family | Nominal prompt tokens | Planned and attempted | PASS | FAIL | Budget-limited |
|---|---:|---:|---:|---:|---:|
| Family A (two seeds) | 3,072 | 28 | 26 | 2 | 0 |
| Family A (two seeds) | 4,096 | 28 | 24 | 3 | 1 |
| Family A (two seeds) | 8,192 | 28 | 24 | 2 | 2 |
| Multi-Document (one seed) | 6,144 | 14 | 7 | 7 | 0 |
| Multi-Document (one seed) | 8,192 | 14 | 9 | 5 | 0 |
| **Total** | | **112** | **90** | **19** | **3** |

![Figure 1. Family A: 74 PASS, 7 FAIL, 3 budget-limited of 84. Multi-Document: 16 PASS, 12 FAIL, 0 budget-limited of 28.](/research-data/2026-12-context/context-outcomes.svg)

*Figure 1. Outcome composition across the two practical-context task families. Bar lengths show proportions within each family's own denominator; labels and Table 2 retain the raw counts. The contrast is descriptive, not a controlled comparison of task difficulty or length.*

Within Family A, 74 of 84 applicable task instances passed. Multi-Document produced 16 passes in 28 instances, all 28 of which were scored. Twelve of the cohort's nineteen scored failures occurred in Multi-Document, even though it accounted for only one-quarter of the planned units. Family A and Multi-Document require different behavior: successful fact retrieval does not establish exact structured source attribution and conflict resolution.

The 8,192-token Multi-Document checkpoint had more passes in this cohort than the 6,144-token checkpoint (nine versus seven). This is a descriptive result on two constructed inputs, not evidence that more context improves reasoning or that longer context is easier. The checkpoints differ in rendered input geometry, and the dataset contains only one Multi-Document seed at each length. The Family A counts likewise do not support a causal context-length curve.

### 3.3 Within-deployment agreement between task families

Reporting only pooled results can obscure which deployments succeed in one family and not the other. For this small panel, a deployment demonstrates a task family in full only if every unit received a PASS. The resulting cross-tabulation is shown below.

**Table 3.** Complete-pass status by task family, counted once per deployment.

| | Both Multi-Document units PASS | Not both Multi-Document units PASS | Total |
|---|---:|---:|---:|
| All six Family A units PASS | 6 | 5 | 11 |
| Not all six Family A units PASS | 1 | 2 | 3 |
| **Total** | **7** | **7** | **14** |

Five of the eleven deployments that passed every controlled-retrieval unit did not pass both multi-document units. Two illustrative records, [Qwen3-4B on RTX 5070](https://github.com/WumboLabs/evaluations/blob/644a214e9fdbded1efdc7e59a0c539e77ab6fc45/models/qwen3-4b/events/qwen3-4b-rtx5070-cuda-batch12-cont/REPORT.md) and [Nemotron Cascade-3-30B-A3B on R9700](https://github.com/WumboLabs/evaluations/blob/dc30d5c379bf606b7fd4cb479fee4a32f7951d4d/models/nemotron-labs-cascade-3-30b-a3b/events/cascade-3-30b-a3b-r9700-vulkan-ordinary/REPORT.md), each passed the six controlled-retrieval tasks and failed both structured multi-document checks. They are separate configurations on different accelerators, not evidence of a hardware comparison. The shared observed pattern is that passing the specific retrieval family did not establish successful structured evidence resolution.

Conversely, Muse Glimmer's tested R9700 deployment passed the two Multi-Document units but had incomplete Family A coverage. The [Qwen3-8B RTX 5070 deployment](https://github.com/WumboLabs/evaluations/blob/3d54556a8c79836a86bc0587959c5e64873b22a4/models/qwen3-8b/events/qwen3-8b-rtx5070-cuda-batch14/REPORT.md) did not pass any of these eight units under its recorded conditions even though all three observations were retained for each of its two separate performance workloads. The original evidence does not establish why those tasks failed or what another quantization, template or reasoning profile would achieve. These contrasting examples show why one kind of success should not substitute for another.

### 3.4 A missing answer is not a wrong answer

The three budget-limited attempts all occurred in the Family A tasks of the recorded Muse Glimmer 1.5-30B R9700 Q4_K deployment: one at 4,096 and two at 8,192 tokens. Five units passed; the remaining three did not provide a scored correctness verdict. [Original evidence](https://github.com/WumboLabs/evaluations/blob/bc110302c25369ba2882ffed40390ed921e6d535/models/muse-glimmer-1.5-30b/events/muse-glimmer-1-5-30b-r9700-vulkan-ordinary/website-publication.json).

Reporting only a scored pass proportion (five of five) would omit the fact that three of eight applicable tasks could not be scored; labeling all three failures would manufacture correctness verdicts. Both the scored outcomes and the coverage of the defined workload are needed.

## 4. Discussion

A shared 16K configuration can coexist with widely differing observed task outcomes. That is a practical reason to separate three questions in local model evaluations: the configured window, whether the model solves a specific task at a measured context geometry, and whether the response completes inside the declared budget.

The observed concentration of scored failures in the Multi-Document family suggests that an evaluation restricted to controlled retrieval would miss meaningful limitations in this particular cohort. It does not establish that every multi-document task is harder than every retrieval task. It supports retaining complementary task families and reporting task-specific outcomes.

For someone deploying a local assistant, a practical next step is to test a representative task under the context conditions expected in real use. Verify the rendered token count and answer reserve, check the actual output contract, and preserve failure or budget-limit information. Include other task families suited to the use case: citation attribution, document conflict resolution, codebase comprehension or retention across turns. Avoid selecting context capacity using generation speed or configured size alone, just as [request completion and task correctness must remain distinct from decode throughput](https://wumbolabs.dev/records/fast-decoding-is-not-finishing/).

### 4.1 Implications for reporting and deployment decisions

A useful practical-context record can be small without being vague. It should make four fields easy to find:

| Field | Why it matters |
|---|---|
| Configured capacity and profile | Identifies the serving configuration; not itself a capability measurement. |
| Native geometry and reserve | Records the prompt checkpoint, actual rendered occupancy and space available for the generation conditions. |
| Task-specific correctness | Shows what the response actually satisfied, including source attribution, decoy handling, or structured format where required. |
| Completion and coverage | Separates scoreable work from budget-limited, invalid, excluded and unattempted work. |

For example, an engineer who needs extraction from a collection of configuration files should not settle for a single long fact-retrieval test. A more useful deployment check includes an authoritative-source conflict, an absent value that must remain unknown, and an exact output contract. For a coding assistant, the model might also need to locate the correct symbol in a larger source context, identify conflicting evidence, or return a complete patch within its output allowance. Those use cases are motivations for further testing, not claims that the present synthetic tasks certify those applications.

A follow-up controlled study could keep one model artifact, runtime version, prompt-template configuration, reasoning setting, generation allowance and sampling policy fixed while varying only native prompt length within a particular family. Multiple frozen constructions would help establish whether a length-associated trend persists across inputs. A separate paired comparison could vary reasoning mode or quantization while keeping those other conditions fixed. Such a design would answer a different question from this retrospective cohort; none of its measurements have been performed for this paper.

## 5. Limitations

- This is an availability-selected cohort of fourteen published local deployments, not a random sample of models or end users. It has eight small synthetic tasks per deployment, and many outcomes share task design and model family. The 112 units are not independent draws from a general population.
- All records share a fixture methodology but have different implementation source pins, model architectures, quantizations, hardware, runtimes, templates, sampling, reasoning and exact rendered input conditions. No controlled causal comparisons between those factors or general inference about hardware superiority are justified.
- The largest nominal prompt checkpoint was 8,192 tokens, not 16,384. Both passing and failing observations describe only the particular tested conditions, not a maximum useful context, a context envelope, or a prediction for arbitrary longer inputs.
- Per-checkpoint samples are limited to two construction seeds for Family A and one fixture seed for Multi-Document. The task families exercise different skills and response contracts, so the aggregate contrast is descriptive rather than a measured causal difference in difficulty.
- Budget-limited observations have no correctness verdict. Reporting them separately avoids masking coverage gaps or inventing errors.
- No new performance, memory, energy, wall-time or context measurements were made for this analysis. Source-integrity and aggregation checks do not amount to independent inference replication or a broad evaluation of model reliability.

## 6. Conclusion

Configured context, demonstrated task behavior and response completion are different measurements. In this frozen local cohort, all fourteen deployments shared a 16K configuration, but only six passed every one of the eight Practical Context tasks at nominal checkpoints up to 8K. Twelve of the nineteen valid scored failures were in the structured Multi-Document tasks, and three additional attempts were budget-limited.

For practical local AI selection, report the configured window alongside the exact context checkpoint, task contract, deployment settings, scored outcomes and incomplete results. A long configured window is useful operational information. Only recorded task success demonstrates what the model can do within the tested conditions.

## Data and reproducibility

The pinned public [registry.json](https://github.com/WumboLabs/evaluations/blob/e593dd48de04f7df7e7926c0365e0f6abd2a851a/registry.json) has SHA-256 f78e5e8d55ed993a711ca3e67bc2c3318112a047d4ca178aa423f0eb0a5e29bb. The fourteen direct source citations in Table 1 are immutable. The website's [source snapshot](https://github.com/WumboLabs/wumbolabs/tree/d8b9fcf87637fb0d79d25d644f8a70a8defef725) contains the deterministic registry projection and cached source exports. Filter published, HUMAN_ACCEPTED, REAL_MODEL section baseline rows for model-baseline/4, configured capacity 16,384 and fixture SHA-256 e1cfa829be0c8affbb299b0f19777fa34235a9c8e701d6f9b35475d8890d7c9b. Verify each cache against its recorded source hash, select the eight context-family-a-v3-* and context-multidocument-v3-* identities, and group the original scored PASS, scored FAIL and budget-limited unscored outcomes by deployment and checkpoint. The original source data is authoritative; no scoring rule or historical evidence is changed.

Download the accompanying [standard-library Python reproduction script](/research-data/2026-12-context/reproduce-context-cohort.py) and [machine-readable derived cohort](/research-data/2026-12-context/context-cohort.json). Run the script with the local checkout path of the pinned website source snapshot above as its single argument. The script reconstructs the eight original task outcomes from pinned exports and checks the accepted baseline-manifest bindings, but does not examine the model's raw responses. All derived tabulations are traceable to the original public records.

## References

1. Liu, N. F. et al. (2024). [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/). TACL. DOI 10.1162/tacl_a_00638.
2. Hsieh, C.-P. et al. (2024). [RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/abs/2404.06654). COLM.
3. [LongBench v2: Towards Deeper Understanding and Reasoning on Realistic Long-context Multitasks](https://aclanthology.org/2025.acl-long.183/). ACL, 2025.
4. WumboLabs. [WELP specification and method](https://github.com/WumboLabs/welp/blob/53849b5ec2f040476ea7f5bc3236074964538f38/SPEC.md); historical Model/Core /4 and Practical Context /3.
5. WumboLabs. [Frozen evaluation registry and original evidence](https://github.com/WumboLabs/evaluations/tree/e593dd48de04f7df7e7926c0365e0f6abd2a851a), December 22, 2026.
