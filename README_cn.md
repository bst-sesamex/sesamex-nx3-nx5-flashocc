[English](./README.md) | 简体中文

# FlashOcc

适用平台为 **NX-3000-D008-M** 和 **NX-5000-D016-M**。

FlashOcc 3D 语义占用预测（M0 / R50），在 NPU 上按图像编码器与 BEV 占用头两段部署。模型由 BSTNNX 8.3.1 为这两个平台编译。本仓库提供编译后的模型包、Python 与 C++ 示例、转换配置和测试报告。

## 概述

- **任务**：3D 占用预测
- **论文**：https://arxiv.org/abs/2311.12058
- **上游实现**：[Yzichen/FlashOCC](https://github.com/Yzichen/FlashOCC)
- **工具链**：BSTNNX 8.3.1 (`8.3.1-de1720ad`)
- **板端运行时**：libbsnnrt 0.13.0
训练代码不包含在本仓库中。

### 部署说明

- 分段：`img_enc`（`[1,3,256,704]`）与 `bev_occ`（`[1,64,200,200]` → `[1,16x18,200,200]`），两段之间为主机侧 BEV pooling。
- 运行时示例在 NPU 上执行各编译段并输出原始张量。相机几何、视角变换（BEV pooling）与 3D 解码属于上游流程的主机侧步骤，不包含在本仓库中。

### 上游预训练权重下载

- [上游权重](https://github.com/Yzichen/FlashOCC) 按导出脚本映射。`flashocc_m0` 使用 `flashocc-r50-M0-256x704.pth`，`flashocc_r50` 使用 `flashocc-r50-256x704.pth`。两者均为 ResNet-50。

## 支持的模型

| 模型 | 任务 | 输入 | 段数 | NX-3000-D008-M (FPS) | NX-5000-D016-M (FPS) |
|-|-|-|-:|-:|-:|
| `flashocc_m0` | 3D 占用预测 | 1x3x256x704 | 2 | 19.27 ([1](benchmarks/a1000/flashocc_m0_img_enc-a1000/occupancy.md) + [2](benchmarks/a1000/flashocc_m0_bev_occ-a1000/occupancy.md)) | 32.72 ([1](benchmarks/c1200/flashocc_m0_img_enc-c1200/occupancy.md) + [2](benchmarks/c1200/flashocc_m0_bev_occ-c1200/occupancy.md)) |
| `flashocc_r50` | 3D 占用预测 | 1x3x256x704 | 2 | 11.26 ([1](benchmarks/a1000/flashocc_r50_img_enc-a1000/occupancy.md) + [2](benchmarks/a1000/flashocc_r50_bev_occ-a1000/occupancy.md)) | 22.14 ([1](benchmarks/c1200/flashocc_r50_img_enc-c1200/occupancy.md) + [2](benchmarks/c1200/flashocc_r50_bev_occ-c1200/occupancy.md)) |

基准测试按每包一次计时，仅输出原始张量。图像段按单路输入计时，多路相机重复调用、主机侧几何变换和解码均不计入。

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。单包速率采用工具未舍入的时延换算，分段合计采用报告中各段的毫秒值。稳定性测试独立计数。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。 [测试方法](./evaluator/README_cn.md)

## 模型包

| 平台 | 模型 | 包目录（按执行顺序） | 大小 | 编译配置 | 测试报告 |
|-|-|-|-:|-|-|
| NX-3000-D008-M | `flashocc_m0` | `flashocc_m0_img_enc-a1000` → `flashocc_m0_bev_occ-a1000` | 38.6 MiB | [1](conversion/configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml) [2](conversion/configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml) | [1](benchmarks/a1000/flashocc_m0_img_enc-a1000/occupancy.md) [2](benchmarks/a1000/flashocc_m0_bev_occ-a1000/occupancy.md) |
| NX-5000-D016-M | `flashocc_m0` | `flashocc_m0_img_enc-c1200` → `flashocc_m0_bev_occ-c1200` | 38.6 MiB | [1](conversion/configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml) [2](conversion/configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml) | [1](benchmarks/c1200/flashocc_m0_img_enc-c1200/occupancy.md) [2](benchmarks/c1200/flashocc_m0_bev_occ-c1200/occupancy.md) |
| NX-3000-D008-M | `flashocc_r50` | `flashocc_r50_img_enc-a1000` → `flashocc_r50_bev_occ-a1000` | 43.2 MiB | [1](conversion/configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml) [2](conversion/configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml) | [1](benchmarks/a1000/flashocc_r50_img_enc-a1000/occupancy.md) [2](benchmarks/a1000/flashocc_r50_bev_occ-a1000/occupancy.md) |
| NX-5000-D016-M | `flashocc_r50` | `flashocc_r50_img_enc-c1200` → `flashocc_r50_bev_occ-c1200` | 43.2 MiB | [1](conversion/configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml) [2](conversion/configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml) | [1](benchmarks/c1200/flashocc_r50_img_enc-c1200/occupancy.md) [2](benchmarks/c1200/flashocc_r50_bev_occ-c1200/occupancy.md) |

模型包在本仓库 `model/<芯片>/<包目录>/` 下，克隆后可直接在板端使用。执行 `sh tools/verify.sh --chip <芯片> <模型>` 按 `manifest.yaml` 校验每个文件的 SHA256。

## 目录结构

```text
.
├── README.md / README_cn.md
├── LICENSE                                # MIT 许可
├── manifest.yaml                          # 模型索引与逐文件 SHA256
├── model/<chip>/<package>/                # 编译后的模型包
├── conversion/                            # 导出脚本与编译配置
├── benchmarks/<chip>/<package>/<task>.md  # 逐包测试报告
├── runtime/{common,cpp,python}/           # Python 与 C++ 示例、公共头文件
├── evaluator/                             # 性能与精度评测说明
├── test_data/                             # 示例输入与参考输出
├── tools/                                 # zoo.py、校验 / 运行 / 测速脚本、bsnn_bench
```

## 快速开始

板端需要：libbsnnrt 0.13.0 与 PyBSNN，Python 3 及 numpy、opencv-python、PyYAML，C++ 示例需要 g++ / CMake。

在板端执行 `python3 -c "import pybsnn"` 检查依赖。若未安装，请从目标板系统镜像配套的 SDK 发布包获取匹配 Python ABI 和 libbsnnrt 的 wheel，复制到板端后执行以下命令。仓库不含 wheel。

```bash
read -r -p "PyBSNN wheel path: " PYBSNN_WHEEL
sh tools/install_pybsnn.sh "$PYBSNN_WHEEL"
```

```bash
# 板端，在仓库根目录执行（在 NX-3000-D008-M 平台上使用 --chip a1000）
python3 tools/zoo.py list
sh tools/verify.sh --chip c1200 flashocc_m0
sh tools/run.sh flashocc_m0 --chip c1200
sh tools/benchmark.sh flashocc_m0 --chip c1200

# Python 示例（PyBSNN）
(cd runtime/python && python3 pybsnn_demo.py)

# C++ 示例（板端原生编译）
sh tools/build.sh
(cd runtime/cpp && bash run_demo.sh)
```

自行转换与编译模型见 [conversion/README_cn.md](./conversion/README_cn.md)。

## 许可

本仓库的代码与文档采用 MIT 许可，见 [LICENSE](./LICENSE)。

模型源自下列第三方项目与数据集，使用、再分发编译后的模型时须同时遵守其许可：

| 组件 | 来源 | 许可 |
|-|-|-|
| 模型代码与权重 | [Yzichen/FlashOCC](https://github.com/Yzichen/FlashOCC) | Apache-2.0 |
| 训练数据 | [nuScenes / Occ3D-nuScenes](https://www.nuscenes.org/terms-of-use) | CC BY-NC-SA 4.0 |
