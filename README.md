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
