# FlashOcc · `flashocc_r50_img_enc-a1000`

3D occupancy prediction · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `flashocc_r50` · part 1 of 2 (`img_enc`)

Parts in execution order: **`flashocc_r50_img_enc-a1000`** → [`flashocc_r50_bev_occ-a1000`](../../../benchmarks/a1000/flashocc_r50_bev_occ-a1000/occupancy.md)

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
| Latency (median) | **14.545 ms** (rounds: 14.545, 14.598, 14.543 ms, 50 inferences per round) |
| Equivalent rate | **68.75 FPS** |
| Probe latency | 14.529 ms |
| NPU memory | 78.0 MiB (weights 24.1 MiB, internal 51.0 MiB, I/O 2.9 MiB) |
| Stability | 326 inferences in 5.01 s, 0 failures |
| `flashocc_r50` (each package once) | **88.803 ms / 11.26 FPS** |
| Model UID | `0xcc78e871` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/flashocc_r50_img_enc-a1000/`, compiled from [`conversion/configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml`](../../../conversion/configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_r50_img_enc.ModelGraph.bin` | 280 | `b89222df787c7df9d6ed140ee11541ea638bd6168ac1a14dc1b5a46239fe69dd` |
| `flashocc_r50_img_enc.ModelGraph.bin.txt` | 4,745 | `5f0f6b61a2ee11ea6f5e62c1273454e601076dd687699ab80e388ade44b5e36a` |
| `flashocc_r50_img_enc.meta` | 3,915 | `85f0396e8e2eb3d0b0d93dacb8d4b4e379449b40099024279f5b3ac968c17937` |
| `flashocc_r50_img_enc.sdag.bin` | 28,160 | `bc4d98e2b9f32213060ab0b921f74039ed3b52d3e6d1930381acd8f0e5ac8cdc` |
| `weights.bin` | 25,320,640 | `e5ceec2d52352e89fe57413bc515bfe20c16d97016b0ca1751ceae3ee829ee22` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 flashocc_r50
sh tools/benchmark.sh flashocc_r50 --chip a1000
```
