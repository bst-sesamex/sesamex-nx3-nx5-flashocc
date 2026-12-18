# FlashOcc · `flashocc_m0_bev_occ-c1200`

3D occupancy prediction · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `flashocc_m0` · part 2 of 2 (`bev_occ`)

Parts in execution order: [`flashocc_m0_img_enc-c1200`](../../../benchmarks/c1200/flashocc_m0_img_enc-c1200/occupancy.md) → **`flashocc_m0_bev_occ-c1200`**

## Test environment

| Item | Value |
|---|---|
| Board | Aura · NX-5 (C1200) |
| System | BST OS `V2.1.1_20261210-224245_391612`, kernel `6.1.64-rt17` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.2.3`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **21.947 ms** (rounds: 21.952, 21.947, 21.930 ms, 20 inferences per round) |
| Equivalent rate | **45.57 FPS** |
| Probe latency | 21.909 ms |
| NPU memory | 83.8 MiB (weights 14.4 MiB, internal 55.9 MiB, I/O 13.4 MiB) |
| Stability | 221 inferences in 5.00 s, 0 failures |
| `flashocc_m0` (each package once) | **30.560 ms / 32.72 FPS** |
| Model UID | `0x9bb42b4e` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x64x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/flashocc_m0_bev_occ-c1200/`, compiled from [`conversion/configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml`](../../../conversion/configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_m0_bev_occ.ModelGraph.bin` | 176 | `bebd0bac2c9eec6c48bc1a0b15938e9d93ba0c142221eb3aceb9582fa01ebbb3` |
| `flashocc_m0_bev_occ.ModelGraph.bin.txt` | 2,890 | `fb386fedcfa348ce7696b261ecfe2e4d60b0d6d4d6264768e21813cd5b95e917` |
| `flashocc_m0_bev_occ.meta` | 5,830 | `a526efda4f99b511db1828dcdefca599d796b4a8b822188e078b653196d74d91` |
| `flashocc_m0_bev_occ.sdag.bin` | 40,704 | `50b6489a98628125bc510f03ed46a7bfcaa8a69df584426fd6dfde70fdac56a9` |
| `weights.bin` | 15,085,824 | `0b365ae8b43049ef52c7dcf101b0d30d32b811c1cd797ef7703ad41f04fa9733` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 flashocc_m0
sh tools/benchmark.sh flashocc_m0 --chip c1200
```
