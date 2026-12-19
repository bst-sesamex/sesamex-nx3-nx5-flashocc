[English](./README.md) | 简体中文

# FlashOcc 模型转换

`model/` 下的模型包由 `configs/` 中的配置经 BSTNNX 8.3.1 工具链（`bstnnx_run`，编译器版本 `8.3.1-de1720ad`）编译得到。训练代码不包含在本仓库中。

## 上游预训练权重下载

- [上游权重](https://github.com/Yzichen/FlashOCC) 按导出脚本映射。`flashocc_m0` 使用 `flashocc-r50-M0-256x704.pth`，`flashocc_r50` 使用 `flashocc-r50-256x704.pth`。两者均为 ResNet-50。

## 步骤

1. **浮点模型**：每个发布模型包所用的浮点 ONNX 都在 `assets/` 下，配置中的 `model_path` 指向它。需要时可用下列脚本从上游权重重新导出。
2. **校准数据**：校准数据不随仓库提供，请自行准备，放到配置中 `input_data_set_path` 指定的目录（见下表“校准输入”列）：`image_folder_data_reader` 用图像，`npy_folder_data_reader` 用 `.npy` 文件。标为“随机”的配置使用 `random_data_reader`，不需要数据。分段模型的后续段，校准数据是前一段对同一批输入的量化输出。
3. **编译**　在已安装 BSTNNX 8.3.1 的主机环境中，从仓库根目录执行以下命令。

```bash
cd conversion
bstnnx_run --config configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml
bstnnx_run --config configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml
```

4. **验证产物**　将新生成的模型包保存在独立目录中验证，保留发布包及原始校验值。维护者发布新版本时再一起更新模型、配置、校验清单和测试报告。

脚本与配置中的路径均相对于 `conversion/`；导出脚本默认上游代码、权重与中间文件位于 `./work/`，请按实际环境调整。

## 脚本

- [`export_flashocc.py`](./export_flashocc.py)：导出 FlashOcc 的 `img_enc` 与 `bev_occ` 两段 ONNX。

## 编译配置

| 平台 | 包目录 | 配置 | 浮点模型（`model_path`） | 随附 | 校准输入 |
|-|-|-|-|-|-|
| NX-3000-D008-M | `flashocc_m0_img_enc-a1000` | [configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml](configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml) | `./assets/flashocc_m0_img_enc/flashocc_m0_img_enc.onnx` | 是 | 随机 |
| NX-3000-D008-M | `flashocc_m0_bev_occ-a1000` | [configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml](configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml) | `./assets/flashocc_m0_bev_occ/flashocc_m0_bev_occ.onnx` | 是 | 随机 |
| NX-5000-D016-M | `flashocc_m0_img_enc-c1200` | [configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml](configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml) | `./assets/flashocc_m0_img_enc/flashocc_m0_img_enc.onnx` | 是 | 随机 |
| NX-5000-D016-M | `flashocc_m0_bev_occ-c1200` | [configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml](configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml) | `./assets/flashocc_m0_bev_occ/flashocc_m0_bev_occ.onnx` | 是 | 随机 |
| NX-3000-D008-M | `flashocc_r50_img_enc-a1000` | [configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml](configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml) | `./assets/flashocc_r50_img_enc/flashocc_r50_img_enc.onnx` | 是 | 随机 |
| NX-3000-D008-M | `flashocc_r50_bev_occ-a1000` | [configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml](configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml) | `./assets/flashocc_r50_bev_occ/flashocc_r50_bev_occ.onnx` | 是 | 随机 |
| NX-5000-D016-M | `flashocc_r50_img_enc-c1200` | [configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml](configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml) | `./assets/flashocc_r50_img_enc/flashocc_r50_img_enc.onnx` | 是 | 随机 |
| NX-5000-D016-M | `flashocc_r50_bev_occ-c1200` | [configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml](configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml) | `./assets/flashocc_r50_bev_occ/flashocc_r50_bev_occ.onnx` | 是 | 随机 |

## 输入格式

各配置中的 `Quant.inputs[].image_process_config` 定义了编译后模型在 NPU 上执行的颜色转换、均值与缩放。运行时按包内 `.meta` 描述送入原始的平面 uint8 图像，不能重复这些步骤。
