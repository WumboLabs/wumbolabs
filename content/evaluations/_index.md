+++
title = "Evaluations"
description = "Browse evaluated models, local hardware and quantization, and Hosted API deployments. Compare results only when the methods and test conditions support it."
template = "labs_index.html"
sort_by = "weight"

[extra]
back_label = "Back to Home"
back_url = "/"
+++

## Historical evaluation notice

The catalog includes results from WELP and other testing methods. Historical scores and verdicts stay under their original methods; new WELP versions do not imply retesting. Results on different GPUs are distinct deployment findings. Hosted API, Model/Core and Text Core results retain independent methods and denominators; API latency and throughput are not local GPU measurements. See [Methodology](/methodology/) for comparison limits.

Each row represents one model. The artifact is from its recommended configuration, when available, or its newest published configuration with a recorded artifact. Hosted deployments have no verified local artifact or accelerator; open the model for each documented deployment and event.

Model pages link to original reports and available structured exports at exact commits in the [public scientific registry](https://github.com/WumboLabs/evaluations).
