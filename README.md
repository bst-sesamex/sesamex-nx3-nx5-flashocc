English | [简体中文](./README_cn.md)

# FlashOcc

Target platforms are NX-3 (Kalos board, A1000 chip) and NX-5 (Aura board, C1200 chip).

3D semantic occupancy prediction with FlashOcc (M0 and R50), compiled for the NPU as an image encoder and a BEV occupancy head. The models are compiled with BSTNNX 8.3.1 for Black Sesame NX-3 (A1000) and NX-5 (C1200); this repository provides the compiled packages, Python and C++ samples, conversion configs and test reports.

## Overview

- **Task**: 3D occupancy prediction
- **Paper**: https://arxiv.org/abs/2311.12058
- **Upstream**: [Yzichen/FlashOCC](https://github.com/Yzichen/FlashOCC)
- **Toolchain**: BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **Board runtime**: libbsnnrt 0.13.0
Training code is not part of this repository.

### Deployment notes

- Parts: `img_enc` (`[1,3,256,704]`) and `bev_occ` (`[1,64,200,200]` → `[1,16x18,200,200]`), connected by BEV pooling on the host.
- The runtime samples run every compiled part on the NPU and report the raw output tensors. Camera geometry, view transformation (BEV pooling) and 3D decoding are host-side steps of the upstream pipeline and are not part of this repository.

### Upstream pretrained weights

- [Upstream checkpoints](https://github.com/Yzichen/FlashOCC) follow the export script. `flashocc_m0` uses `flashocc-r50-M0-256x704.pth` and `flashocc_r50` uses `flashocc-r50-256x704.pth`. Both use ResNet-50.

## Supported models

| Model | Task | Input | Parts | NX-3 (A1000) one call per part, equivalent FPS | NX-5 (C1200) one call per part, equivalent FPS |
|-|-|-|-:|-:|-:|
| `flashocc_m0` | 3D occupancy prediction | 1x3x256x704 | 2 | 19.27 ([1](benchmarks/a1000/flashocc_m0_img_enc-a1000/occupancy.md) + [2](benchmarks/a1000/flashocc_m0_bev_occ-a1000/occupancy.md)) | 32.72 ([1](benchmarks/c1200/flashocc_m0_img_enc-c1200/occupancy.md) + [2](benchmarks/c1200/flashocc_m0_bev_occ-c1200/occupancy.md)) |
| `flashocc_r50` | 3D occupancy prediction | 1x3x256x704 | 2 | 11.26 ([1](benchmarks/a1000/flashocc_r50_img_enc-a1000/occupancy.md) + [2](benchmarks/a1000/flashocc_r50_bev_occ-a1000/occupancy.md)) | 22.14 ([1](benchmarks/c1200/flashocc_r50_img_enc-c1200/occupancy.md) + [2](benchmarks/c1200/flashocc_r50_bev_occ-c1200/occupancy.md)) |

The benchmark counts each package once and returns raw tensors. The image stage uses one camera input. Repeated calls for other views, host geometry and decoding are excluded.

Each package runs with random inputs and batch size 1. After one warm-up, a monotonic clock on the board measures only `bsnn_run` and `bsnn_wait`. Input copies, explicit memory synchronization and CPU pre- and post-processing are excluded. Each of three rounds averages N calls. The reported latency is the median of the three round means. Equivalent FPS is 1000 divided by latency in milliseconds. Single-package rates use the unrounded latency. Split-model sums use the displayed millisecond values. Stability is measured separately. For split models, each package contributes its independently measured latency once. This sum excludes inter-stage processing and repeated calls. It does not measure full task throughput. [Method](./evaluator/README.md)

## Model packages

| Chip | Model | Package directories (execution order) | Size | Config | Report |
|-|-|-|-:|-|-|
| A1000 | `flashocc_m0` | `flashocc_m0_img_enc-a1000` → `flashocc_m0_bev_occ-a1000` | 38.6 MiB | [1](conversion/configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml) [2](conversion/configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml) | [1](benchmarks/a1000/flashocc_m0_img_enc-a1000/occupancy.md) [2](benchmarks/a1000/flashocc_m0_bev_occ-a1000/occupancy.md) |
| C1200 | `flashocc_m0` | `flashocc_m0_img_enc-c1200` → `flashocc_m0_bev_occ-c1200` | 38.6 MiB | [1](conversion/configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml) [2](conversion/configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml) | [1](benchmarks/c1200/flashocc_m0_img_enc-c1200/occupancy.md) [2](benchmarks/c1200/flashocc_m0_bev_occ-c1200/occupancy.md) |
| A1000 | `flashocc_r50` | `flashocc_r50_img_enc-a1000` → `flashocc_r50_bev_occ-a1000` | 43.2 MiB | [1](conversion/configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml) [2](conversion/configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml) | [1](benchmarks/a1000/flashocc_r50_img_enc-a1000/occupancy.md) [2](benchmarks/a1000/flashocc_r50_bev_occ-a1000/occupancy.md) |
| C1200 | `flashocc_r50` | `flashocc_r50_img_enc-c1200` → `flashocc_r50_bev_occ-c1200` | 43.2 MiB | [1](conversion/configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml) [2](conversion/configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml) | [1](benchmarks/c1200/flashocc_r50_img_enc-c1200/occupancy.md) [2](benchmarks/c1200/flashocc_r50_bev_occ-c1200/occupancy.md) |

The model packages are stored in this repository under `model/<chip>/<package>/` and can be used on the board right after cloning. Run `sh tools/verify.sh --chip <chip> <model>` to check every file against the SHA256 in `manifest.yaml`.

## Layout

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT
├── manifest.yaml                          # model index and per-file SHA256
├── model/<chip>/<package>/                # compiled model packages
├── conversion/                            # export scripts and compile configs
├── benchmarks/<chip>/<package>/<task>.md  # per-package test report
├── runtime/{common,cpp,python}/           # Python and C++ samples, shared headers
├── evaluator/                             # benchmark and accuracy instructions
├── test_data/                             # sample inputs and reference outputs
├── tools/                                 # zoo.py, verify / run / benchmark scripts, bsnn_bench
```

## Quick start

Requirements on the board: libbsnnrt 0.13.0 with PyBSNN, Python 3 with numpy, opencv-python and PyYAML, and g++ / CMake for the C++ sample.

Check the board installation with `python3 -c "import pybsnn"`. To install PyBSNN, obtain a wheel matching the board image, Python ABI and libbsnnrt from the corresponding SDK release. Copy it to the board. The repository does not include a wheel.

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# On the board, from the repository root (use --chip a1000 on NX-3)
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 flashocc_m0
sh tools/run.sh flashocc_m0 --chip c1200
sh tools/benchmark.sh flashocc_m0 --chip c1200

# Python sample (PyBSNN)
(cd runtime/python && python3 pybsnn_demo.py)

# C++ sample (native build on the board)
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

To compile the models yourself, see [conversion/README.md](./conversion/README.md).

## License

The code and documentation in this repository are licensed under the MIT License, see [LICENSE](./LICENSE).

The models are derived from the third-party projects and datasets below. Use and redistribution of the compiled models must also follow their licenses:

| Component | Source | License |
|-|-|-|
| Model code and weights | [Yzichen/FlashOCC](https://github.com/Yzichen/FlashOCC) | Apache-2.0 |
| Training data | [nuScenes / Occ3D-nuScenes](https://www.nuscenes.org/terms-of-use) | CC BY-NC-SA 4.0 |
