# FlashOcc · `flashocc_m0_img_enc-a1000`

3D occupancy prediction · NX-3 (A1000) · BSTNNX `8.3.1-de1720ad` · model `flashocc_m0` · part 1 of 2 (`img_enc`)

Parts in execution order: **`flashocc_m0_img_enc-a1000`** → [`flashocc_m0_bev_occ-a1000`](../../../benchmarks/a1000/flashocc_m0_bev_occ-a1000/occupancy.md)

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
| Latency (median) | **14.712 ms** (rounds: 14.704, 14.724, 14.712 ms, 50 inferences per round) |
| Equivalent rate | **67.97 FPS** |
| Probe latency | 14.685 ms |
| NPU memory | 78.1 MiB (weights 24.1 MiB, internal 51.2 MiB, I/O 2.8 MiB) |
| Stability | 321 inferences in 5.00 s, 0 failures |
| `flashocc_m0` (each package once) | **51.890 ms / 19.27 FPS** |
| Model UID | `0x2a261372` |

Equivalent FPS uses the unrounded package latency. A split-model estimate sums the displayed per-package latencies once each, excluding inter-stage work and repeated calls. Stability counts use a separate wall-clock interval. This timing test does not validate output accuracy.

## Inputs and outputs

| Tensor | Shape | Type | Format | Layout |
|-|-|-|-|-|
| input `input.1` | 1x3x256x704 | INT8 | DEFAULT | DWH |
| outputs | 1 tensor | | | |

## Package

Directory `model/a1000/flashocc_m0_img_enc-a1000/`, compiled from [`conversion/configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml`](../../../conversion/configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml).

| File | Size (bytes) | SHA256 |
|-|-:|-|
| `flashocc_m0_img_enc.ModelGraph.bin` | 312 | `f81480c0c82b3e2c0a177410c52e44127f47397d70e1e2d7ee69710637569ac9` |
| `flashocc_m0_img_enc.ModelGraph.bin.txt` | 5,329 | `a8ba916aeba17102c7713b7947d48224db25dcb4fe895b4b5c11ec0a92006866` |
| `flashocc_m0_img_enc.meta` | 3,304 | `585ab446841eab53af9062ec14e7204416783c2202affd198122cbc2a4888093` |
| `flashocc_m0_img_enc.sdag.bin` | 30,208 | `0a4e661bd9c116620c393300b0bd60f629b617370a623491b4877547a04d8783` |
| `weights.bin` | 25,308,032 | `e9b9baa34f81b89fe8ba16b3fada848d0e33527ab13ec4d67472f22666cb4203` |

## Reproduce

On the board, from the repository root:

```bash
sh tools/verify.sh --chip a1000 flashocc_m0
sh tools/benchmark.sh flashocc_m0 --chip a1000
```
