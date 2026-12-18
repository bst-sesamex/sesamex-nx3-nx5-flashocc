# FlashOcc · `flashocc_r50_bev_occ-c1200`

3D occupancy prediction · NX-5 (C1200) · BSTNNX `8.3.1-de1720ad` · model `flashocc_r50` · part 2 of 2 (`bev_occ`)

Parts in execution order: [`flashocc_r50_img_enc-c1200`](../../../benchmarks/c1200/flashocc_r50_img_enc-c1200/occupancy.md) → **`flashocc_r50_bev_occ-c1200`**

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
| Latency (median) | **36.699 ms** (rounds: 36.699, 36.722, 36.686 ms, 20 inferences per round) |
| Equivalent rate | **27.25 FPS** |
| Probe latency | 36.646 ms |
| NPU memory | 137.6 MiB (weights 19.0 MiB, internal 105.2 MiB, I/O 13.4 MiB) |
| Stability | 134 inferences in 5.01 s, 0 failures |
| `flashocc_r50` (each package once) | **45.160 ms / 22.14 FPS** |
| Model UID | `0x115cb8a0` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x64x200x200 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/c1200/flashocc_r50_bev_occ-c1200/`, compiled from [`conversion/configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml`](../../../conversion/configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_r50_bev_occ.ModelGraph.bin` | 184 | `97d864294942a4668d54b8e8e65c4e5ae8643f54e721a8ce2f9a30b1af0ca58e` |
| `flashocc_r50_bev_occ.ModelGraph.bin.txt` | 3,032 | `cd35bb7d13ba39dd41c68f9ec02bbd499f993248ad19484edb425bb27b6094d8` |
| `flashocc_r50_bev_occ.meta` | 5,907 | `9b85807eb4f6dc90ecc93ef24dec24835b3d89bce0460da30f5033e3fc3e5e0c` |
| `flashocc_r50_bev_occ.sdag.bin` | 66,816 | `5a3ad262d6b22fad946b99ef30ca6e86f40fa9d69e531f88df09b2430a88f31a` |
| `weights.bin` | 19,887,360 | `9d3e4e091822ad9ed59e8bae1296394836e1e3a7755795052444e073f7196413` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip c1200 flashocc_r50
sh tools/benchmark.sh flashocc_r50 --chip c1200
```
