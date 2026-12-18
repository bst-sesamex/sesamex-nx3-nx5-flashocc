# FlashOcc · `flashocc_m0_bev_occ-a1000`

3D occupancy prediction · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `flashocc_m0` · part 2 of 2 (`bev_occ`)

Parts in execution order: [`flashocc_m0_img_enc-a1000`](../../../benchmarks/a1000/flashocc_m0_img_enc-a1000/occupancy.md) → **`flashocc_m0_bev_occ-a1000`**

## Test environment

| Item | Value |
|---|---|
| Board | Kalos · NX-3 (A1000) |
| System | BST OS `2.1.0_20261117-001338_371859`, kernel `5.10.59+2.0.0-rt52` |
| Runtime | libbsnnrt `0.13.0`, bstnpu `0.1.5`, firmware `master-v8.0.0`, auto engine |
| Tool | `tools/bench/bsnn_bench` (native C++17 build) |
| Method | Random input, batch 1. One untimed warm-up. Each of three rounds averages N synchronous `bsnn_run` + `bsnn_wait` calls. Report the median of the round means. Exclude input copies, explicit memory synchronization, CPU preprocessing and postprocessing. |
| Round length | A separate probe selects 50, 20, 8 or 3 calls per round at thresholds of 15, 80 and 300 ms. |
| Stability | Separate back-to-back run for at least 5 seconds after timing. |
| Date | 2026-12-18 |

## Results

| Item | Value |
|---|---|
| Timing status | Completed |
| Latency (median) | **37.178 ms** (rounds: 37.167, 37.179, 37.178 ms, 20 inferences per round) |
| Equivalent rate | **26.90 FPS** |
| Probe latency | 37.227 ms |
| NPU memory | 83.8 MiB (weights 14.4 MiB, internal 55.9 MiB, I/O 13.4 MiB) |
| Stability | 131 inferences in 5.03 s, 0 failures |
| `flashocc_m0` (each package once) | **51.890 ms / 19.27 FPS** |
| Model UID | `0x2054a6c7` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x64x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/flashocc_m0_bev_occ-a1000/`, compiled from [`conversion/configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml`](../../../conversion/configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_m0_bev_occ.ModelGraph.bin` | 176 | `bebd0bac2c9eec6c48bc1a0b15938e9d93ba0c142221eb3aceb9582fa01ebbb3` |
| `flashocc_m0_bev_occ.ModelGraph.bin.txt` | 2,890 | `fb386fedcfa348ce7696b261ecfe2e4d60b0d6d4d6264768e21813cd5b95e917` |
| `flashocc_m0_bev_occ.meta` | 5,831 | `e0763de28ddeda343a7adb15dea8d284f6f042a0c1a4b60a4064988b69269751` |
| `flashocc_m0_bev_occ.sdag.bin` | 42,240 | `26c72a10c65d5f95fea2ac2657ef2f3ec93be55d9e6e9273077835364e98784f` |
| `weights.bin` | 15,085,824 | `dfc245d16a588d41e7adb2067733e8b3f19a568c0f1b22a121086b0152622c30` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 flashocc_m0
sh tools/benchmark.sh flashocc_m0 --chip a1000
```
