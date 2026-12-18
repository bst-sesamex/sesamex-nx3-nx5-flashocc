# FlashOcc · `flashocc_r50_img_enc-c1200`

3D occupancy prediction · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `flashocc_r50` · part 1 of 2 (`img_enc`)

Parts in execution order: **`flashocc_r50_img_enc-c1200`** → [`flashocc_r50_bev_occ-c1200`](../../../benchmarks/c1200/flashocc_r50_bev_occ-c1200/occupancy.md)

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
| Latency (median) | **8.461 ms** (rounds: 8.461, 8.459, 8.462 ms, 50 inferences per round) |
| Equivalent rate | **118.19 FPS** |
| Probe latency | 8.441 ms |
| NPU memory | 78.0 MiB (weights 24.1 MiB, internal 51.0 MiB, I/O 2.9 MiB) |
| Stability | 563 inferences in 5.00 s, 0 failures |
| `flashocc_r50` (each package once) | **45.160 ms / 22.14 FPS** |
| Model UID | `0x86961044` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/flashocc_r50_img_enc-c1200/`, compiled from [`conversion/configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml`](../../../conversion/configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_r50_img_enc.ModelGraph.bin` | 280 | `b89222df787c7df9d6ed140ee11541ea638bd6168ac1a14dc1b5a46239fe69dd` |
| `flashocc_r50_img_enc.ModelGraph.bin.txt` | 4,745 | `5f0f6b61a2ee11ea6f5e62c1273454e601076dd687699ab80e388ade44b5e36a` |
| `flashocc_r50_img_enc.meta` | 3,913 | `6003d344e679183ae4c54b4d8d38cdb6419818f7fe931a4fe435b4a49ba42772` |
| `flashocc_r50_img_enc.sdag.bin` | 28,160 | `c68adee1431784185708ef6b9f0a3cf77bb2e7ba789dd9fc584b920cb40b90e1` |
| `weights.bin` | 25,320,640 | `45fc63a981efb5f545c7e8ceebbbd7e6f519f0dc294bdf925a6bf7f58c4cafe2` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 flashocc_r50
sh tools/benchmark.sh flashocc_r50 --chip c1200
```
