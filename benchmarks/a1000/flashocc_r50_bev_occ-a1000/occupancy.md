# FlashOcc · `flashocc_r50_bev_occ-a1000`

3D occupancy prediction · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `flashocc_r50` · part 2 of 2 (`bev_occ`)

Parts in execution order: [`flashocc_r50_img_enc-a1000`](../../../benchmarks/a1000/flashocc_r50_img_enc-a1000/occupancy.md) → **`flashocc_r50_bev_occ-a1000`**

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
| Latency (median) | **74.258 ms** (rounds: 74.258, 74.260, 74.257 ms, 20 inferences per round) |
| Equivalent rate | **13.47 FPS** |
| Probe latency | 74.278 ms |
| NPU memory | 137.6 MiB (weights 19.0 MiB, internal 105.2 MiB, I/O 13.4 MiB) |
| Stability | 67 inferences in 5.06 s, 0 failures |
| `flashocc_r50` (each package once) | **88.803 ms / 11.26 FPS** |
| Model UID | `0x306c187b` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x64x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/flashocc_r50_bev_occ-a1000/`, compiled from [`conversion/configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml`](../../../conversion/configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_r50_bev_occ.ModelGraph.bin` | 184 | `97d864294942a4668d54b8e8e65c4e5ae8643f54e721a8ce2f9a30b1af0ca58e` |
| `flashocc_r50_bev_occ.ModelGraph.bin.txt` | 3,032 | `cd35bb7d13ba39dd41c68f9ec02bbd499f993248ad19484edb425bb27b6094d8` |
| `flashocc_r50_bev_occ.meta` | 5,909 | `8f4d02821e91e36f38e0865d1f1a12effb39cd4635c559c68c49257be5cb817b` |
| `flashocc_r50_bev_occ.sdag.bin` | 69,888 | `f54a2ec268d1cdc62d1dae3bb7e6abed58b498bcfc9721a58271c6b49ba2e8f3` |
| `weights.bin` | 19,887,360 | `18393ee794cd806c1fb0bddf67150fb42f28bdae3790b79bc2f2f3fac9b58081` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 flashocc_r50
sh tools/benchmark.sh flashocc_r50 --chip a1000
```
