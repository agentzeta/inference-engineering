# Inference Engineering

Twelve reproducible inference-systems projects in one monorepo. The repository separates runnable CPU reference models from GPU or cluster experiments. **No GPU benchmark result is claimed until `results/` contains the raw output and `hardware.json` identifies the device, drivers and software versions.**

Run the portable tests with `python3 -m unittest discover -s tests -v`. See each `projects/*/README.md` for its acceptance gate.

| # | Project | Current state | Required proof |
|---|---|---|---|
| 1 | Triton RMSNorm | reference/scaffold | hardware manifest + raw benchmark |
| 2 | Disaggregated prefill/decode | reference/scaffold | hardware manifest + raw benchmark |
| 3 | Hierarchical KV offload | reference/scaffold | hardware manifest + raw benchmark |
| 4 | Grammar-constrained decoding | reference/scaffold | hardware manifest + raw benchmark |
| 5 | MoE expert router | reference/scaffold | hardware manifest + raw benchmark |
| 6 | INT4 calibration | reference/scaffold | hardware manifest + raw benchmark |
| 7 | Speculative decoding | reference/scaffold | hardware manifest + raw benchmark |
| 8 | Queue GPU autoscaler | reference/scaffold | hardware manifest + raw benchmark |
| 9 | Semantic cache | reference/scaffold | hardware manifest + raw benchmark |
| 10 | Complexity router | reference/scaffold | hardware manifest + raw benchmark |
| 11 | Edge fallback | reference/scaffold | hardware manifest + raw benchmark |
| 12 | Serving benchmark teardown | reference/scaffold | hardware manifest + raw benchmark |

## Reproducibility contract
Publish warm-up count, prompt/output distributions, concurrency, quantiles, seeds, power mode, clocks, driver/CUDA/runtime versions and raw measurements. Compare equal quality constraints. A diagram or a synthetic simulator is not a performance result.


## Choose a project by constraint

| Constraint to study | Start with |
|---|---|
| Kernel launch or memory bandwidth | 01 Triton RMSNorm |
| Prefill/decode utilisation | 02 Disaggregated serving |
| Long-context memory pressure | 03 KV offload |
| Valid structured output | 04 Grammar decoding |
| Inter-GPU communication | 05 MoE router |
| Memory/quality compression trade-off | 06 INT4 calibration |
| Decode latency | 07 Speculative decoding |
| Queue economics and capacity | 08 GPU autoscaling |
| Repeated semantic workloads | 09 Semantic cache |
| Cost/quality model selection | 10 Complexity router |
| Cloud failure or data locality | 11 Edge fallback |
| Serving-stack procurement | 12 Benchmark teardown |

## Result publication contract

A result is publishable only when the repository contains:

1. raw, machine-readable measurements;
2. a hardware manifest with device, power mode and clocks;
3. driver, CUDA/runtime, framework and dependency versions;
4. workload inputs or a reproducible generator;
5. warm-up, sample count, concurrency, seeds and quantiles;
6. quality or correctness checks at the comparison boundary; and
7. the exact command and commit used.

Failed runs and out-of-memory configurations belong in the record. Claims should state the tested hardware and workload rather than generalising to “faster inference.”

## Portable reference versus systems proof

CPU references validate state transitions, accounting and correctness properties. They do not validate GPU speed, distributed scaling, PCIe/NVMe overlap, collective communication or cloud economics. Those claims require the corresponding hardware experiment.

## Recommended build order

Projects 04, 09 and 10 can produce useful correctness and economics evidence without specialised hardware. Projects 01, 06, 07 and 12 should follow when a defined GPU is available. Projects 02, 03, 05 and 08 require the most infrastructure and should be attempted only with a target deployment question.

## Contact

Arifa Khan · frontierstack@proton.me
