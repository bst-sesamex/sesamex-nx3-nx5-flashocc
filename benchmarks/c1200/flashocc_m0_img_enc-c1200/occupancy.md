# FlashOcc · `flashocc_m0_img_enc-c1200`

3D occupancy prediction · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `flashocc_m0` · part 1 of 2 (`img_enc`)

Parts in execution order: **`flashocc_m0_img_enc-c1200`** → [`flashocc_m0_bev_occ-c1200`](../../../benchmarks/c1200/flashocc_m0_bev_occ-c1200/occupancy.md)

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
| Latency (median) | **8.613 ms** (rounds: 8.617, 8.607, 8.613 ms, 50 inferences per round) |
| Equivalent rate | **116.10 FPS** |
| Probe latency | 8.621 ms |
| NPU memory | 78.1 MiB (weights 24.1 MiB, internal 51.2 MiB, I/O 2.8 MiB) |
| Stability | 553 inferences in 5.00 s, 0 failures |
| `flashocc_m0` (each package once) | **30.560 ms / 32.72 FPS** |
| Model UID | `0xc95cba56` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/flashocc_m0_img_enc-c1200/`, compiled from [`conversion/configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml`](../../../conversion/configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_m0_img_enc.ModelGraph.bin` | 312 | `f81480c0c82b3e2c0a177410c52e44127f47397d70e1e2d7ee69710637569ac9` |
| `flashocc_m0_img_enc.ModelGraph.bin.txt` | 5,329 | `a8ba916aeba17102c7713b7947d48224db25dcb4fe895b4b5c11ec0a92006866` |
| `flashocc_m0_img_enc.meta` | 3,303 | `b1b083f478b0b8e9528caf98b3ceb9a8d993a1fc7a7d11b724ce6539c25fbb2b` |
| `flashocc_m0_img_enc.sdag.bin` | 30,208 | `6c29fa2aae06174c00b963120e440a163fd6ec7f8e2f61ddc29bc59eb44a90e0` |
| `weights.bin` | 25,308,032 | `82ff9091db57c78cbb46c9a6c1ef6fde1234113a523119aa82432ce0b250f70c` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 flashocc_m0
sh tools/benchmark.sh flashocc_m0 --chip c1200
```
