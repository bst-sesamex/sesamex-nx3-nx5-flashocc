[English](./README.md) | 简体中文

# FlashOcc 评测说明

本文说明本仓库性能与精度数据的测试方法。

## 准备

- 板卡：NX-3000-D008-M 或 NX-5000-D016-M，已安装 libbsnnrt 0.13.0 与 PyBSNN。
- `model/<芯片>/` 下的模型包已通过 `sh tools/verify.sh --chip <芯片>` 校验。

## NPU 推理基准

2026-12-18 · libbsnnrt 0.13.0 · 固件 master-v8.0.0 · 自动选核。

| 板卡 | 系统 | 内核 | bstnpu 驱动 |
|---|---|---|---|
| NX-3000-D008-M | 2.1.0_20261117-001338_371859 | 5.10.59+2.0.0-rt52 | 0.1.5 |
| NX-5000-D016-M | V2.1.1_20261210-224245_391612 | 6.1.64-rt17 | 0.2.3 |

每个模型包使用随机输入，batch 为 1。首次预热后，在板端用单调时钟仅测量 `bsnn_run` 和 `bsnn_wait`，不计输入复制、显式内存同步及 CPU 前后处理。每轮执行 N 次并计算平均时延，取 3 轮平均时延的中位数。折算 FPS 为 1000 除以时延（毫秒）。多段模型按每个包独立测得的时延各计一次后求和，未计入段间处理和重复调用。此值不能代表完整任务吞吐量。

先独立探测两次调用的平均时延。低于 15 ms、15 至不足 80 ms、80 至不足 300 ms、300 ms 及以上分别使用 50、20、8、3 次。单包折算速率由工具使用未舍入时延计算。多包使用各段报告中的毫秒值相加。稳定性测试另行连续运行至少 5 秒，按执行状态统计调用次数。数字链接指向逐包报告。本次测试不验证精度。

| 模型 | 包数 | NX-3000-D008-M (ms / FPS) | NX-5000-D016-M (ms / FPS) |
|---|---:|---:|---:|
| `flashocc_m0` | 2 | 51.890 / 19.27 ([1](../benchmarks/a1000/flashocc_m0_img_enc-a1000/occupancy.md) [2](../benchmarks/a1000/flashocc_m0_bev_occ-a1000/occupancy.md)) | 30.560 / 32.72 ([1](../benchmarks/c1200/flashocc_m0_img_enc-c1200/occupancy.md) [2](../benchmarks/c1200/flashocc_m0_bev_occ-c1200/occupancy.md)) |
| `flashocc_r50` | 2 | 88.803 / 11.26 ([1](../benchmarks/a1000/flashocc_r50_img_enc-a1000/occupancy.md) [2](../benchmarks/a1000/flashocc_r50_bev_occ-a1000/occupancy.md)) | 45.160 / 22.14 ([1](../benchmarks/c1200/flashocc_r50_img_enc-c1200/occupancy.md) [2](../benchmarks/c1200/flashocc_r50_bev_occ-c1200/occupancy.md)) |

### 复测步骤

在目标板安装 g++（C++17）、libbsnnrt 和 libbsrpc 开发文件。从仓库根目录在 Bash 中执行，按板卡选择一个平台。

```bash
CHIP=c1200  # NX-5000-D016-M: c1200, NX-3000-D008-M: a1000
sh tools/bench/build.sh
sh tools/verify.sh --chip "$CHIP" flashocc_m0
sh tools/benchmark.sh flashocc_m0 --chip "$CHIP"
```
