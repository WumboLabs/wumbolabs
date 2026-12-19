+++
title = "Fast decoding is not the same as finishing the task"
description = "Two RTX 5070 case studies show why WumboLabs reports decode speed, request completion, and task correctness separately."
date = 2026-12-06
[extra]
record_type = "RESEARCH NOTE"
back_label = "Back to Research"
back_url = "/records/"
+++

A model can generate hundreds of tokens per second and still get the task wrong. It can also pass difficult reasoning checks and leave a different request unanswered. Both happened on the same RTX 5070.

<figure class="decoding-checks" aria-labelledby="request-questions" aria-describedby="request-sequence">
  <figcaption><strong id="request-questions">Three questions about a request</strong> <span id="request-sequence">Conceptual sequence, not a measured timeline.</span></figcaption>
  <ol role="list">
    <li><strong>First token</strong>How quickly does output begin?<span>Time to first token (TTFT)</span></li>
    <li><strong>Request completion</strong>Does the request finish?<span>Completion outcome and, if completed, total request latency</span></li>
    <li><strong>Correctness check</strong>Did the result satisfy the task?<span>Independent assessment of the answer or tool outcome</span></li>
  </ol>
  <p>If a request times out, there may be no result to assess.</p>
  <p><strong>Separate measurement: generation throughput.</strong> How many tokens per second does the runtime generate while decoding?</p>
</figure>

Our [August Qwen3.8-27B investigation](/records/qwen38-27b-rtx5070-evaluation/) asked how far a 12 GB card could stretch on one configuration. The two cases below use [WELP](/methodology/) to examine what happens once a deployment is running. The August results retain their original methodology and were not rescored under WELP.

## Two cases on the same card

Both evaluations used an NVIDIA RTX 5070 (12 GB) and llama.cpp b12556 with CUDA. The weights, reasoning configurations and measured prompts differed. These are not controlled head-to-head results.

**Spark-X2.6-4B (Nov. 28).** With Q4_K_M weights and native reasoning on (high), Spark generated **104.8–107.1 tokens/s** across three repeats of the longer workload (3,867 input tokens). On the short workload, all three attempts reached the 180-second client deadline without usable response bytes. Spark passed **3/3** separately scored Advanced Reasoning tasks.

**Liquid AI LFM2.5-230M (Dec. 6).** With BF16 weights and no configurable reasoning mode, Liquid completed **68/68 generation exchanges** in the accepted replacement run but passed **16/59 scored Core capability checks**. The exchange count includes repeats and multiple calls within a task. It does not count distinct scored tasks.

Liquid’s WELP decode rates were **624.2–633.3 tokens/s** on the short workload and **677.9–707.7 tokens/s** on the longer one, with three repeats each. The separate, verified LocalMaxxing speed run measured **789.19 tokens/s**.

## A timeout tells us where to look, not what failed

For Spark’s short requests, 180 seconds marked the client deadline, not a completed request’s latency. Neither TTFT nor decode throughput was available. Missing measurements are not zeros. The cause remains unknown, even though Spark answered a different prompt.

Liquid’s replacement run followed a correction to the evaluation watchdog’s log capture. The earlier strict UTF-8 log reader failure was confirmed. Backpressure from the output pipe might explain the historical stall, but that cause was not demonstrated. Completion in the replacement run neither establishes indefinite reliability nor explains Spark’s timeouts.

## What to check before choosing a local model

Try a short prompt you actually use and a representative longer request. Check whether both finish correctly before optimizing speed. Record client deadlines separately from technical interruptions. A dedicated speed run cannot fill a gap in another workload’s measurements.

Save the model artifact, runtime build, reasoning mode, input lengths and deadline so another run can answer the same question.

## Public evidence

- [Spark WELP event](/evaluations/spark-x2-6-4b/#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28) and [pinned report](https://github.com/WumboLabs/evaluations/blob/67e3384e27a3ae8de36222172c9e34ac697e0568/models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/REPORT.md)
- [Liquid WELP replacement event](/evaluations/lfm2-5-230m/#lfm25-230m-rtx5070-cuda-logdrain-replacement) and [pinned report](https://github.com/WumboLabs/evaluations/blob/514b4665dc8ae57b9b7d95c1fd8f08072bd34a64/models/lfm2.5-230m/events/lfm25-230m-rtx5070-cuda-logdrain-replacement/REPORT.md)
- [Separate Liquid LocalMaxxing speed event](/evaluations/lfm2-5-230m/#lfm2-5-230m-localmaxxing-2026-12-06) and [pinned report](https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/lfm2.5-230m/events/lfm2-5-230m-localmaxxing-2026-12-06/REPORT.md)
