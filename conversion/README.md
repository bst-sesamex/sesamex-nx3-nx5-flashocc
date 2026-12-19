English | [简体中文](./README_cn.md)

# FlashOcc model conversion

The packages under `model/` are compiled from the configs in `configs/` with the BSTNNX 8.3.1 toolchain (`bstnnx_run`, compiler version `8.3.1-de1720ad`). Training code is not part of this repository.

## Upstream pretrained weights

- [Upstream checkpoints](https://github.com/Yzichen/FlashOCC) follow the export script. `flashocc_m0` uses `flashocc-r50-M0-256x704.pth` and `flashocc_r50` uses `flashocc-r50-256x704.pth`. Both use ResNet-50.

## Steps

1. **Float model.** The float ONNX used for every released package is included under `assets/` and referenced by `model_path` in its config. The scripts below export it again from the upstream checkpoint if needed.
2. **Calibration data.** Calibration data is not included. Place the calibration data in the directory specified by `input_data_set_path` (column *Calibration input* below): images for `image_folder_data_reader`, `.npy` files for `npy_folder_data_reader`. Configs marked *random* use `random_data_reader` and need no data. For split models, the calibration data of a later part is the quantized output of the previous part on the same inputs.
3. **Compile**　Run the following commands from the repository root on a host with BSTNNX 8.3.1.

```bash
cd conversion
bstnnx_run --config configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml
bstnnx_run --config configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml
```

4. **Verify the output**　Test the new package in a separate directory. Keep the distributed files and checksums intact. When publishing a new version, update the packages, configs, checksum records and test reports together.

Paths in the scripts and configs are relative to `conversion/`; the export scripts expect the upstream code, checkpoints and intermediate files under `./work/`. Adjust them to your environment.

## Scripts

- [`export_flashocc.py`](./export_flashocc.py): Export the FlashOcc `img_enc` and `bev_occ` parts to ONNX.

## Configs

| Platform | Package | Config | Float model (`model_path`) | Shipped | Calibration input |
|-|-|-|-|-|-|
| NX-3000-D008-M | `flashocc_m0_img_enc-a1000` | [configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml](configs/a1000/flashocc_m0_img_enc-a1000/occupancy.yaml) | `./assets/flashocc_m0_img_enc/flashocc_m0_img_enc.onnx` | yes | random |
| NX-3000-D008-M | `flashocc_m0_bev_occ-a1000` | [configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml](configs/a1000/flashocc_m0_bev_occ-a1000/occupancy.yaml) | `./assets/flashocc_m0_bev_occ/flashocc_m0_bev_occ.onnx` | yes | random |
| NX-5000-D016-M | `flashocc_m0_img_enc-c1200` | [configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml](configs/c1200/flashocc_m0_img_enc-c1200/occupancy.yaml) | `./assets/flashocc_m0_img_enc/flashocc_m0_img_enc.onnx` | yes | random |
| NX-5000-D016-M | `flashocc_m0_bev_occ-c1200` | [configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml](configs/c1200/flashocc_m0_bev_occ-c1200/occupancy.yaml) | `./assets/flashocc_m0_bev_occ/flashocc_m0_bev_occ.onnx` | yes | random |
| NX-3000-D008-M | `flashocc_r50_img_enc-a1000` | [configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml](configs/a1000/flashocc_r50_img_enc-a1000/occupancy.yaml) | `./assets/flashocc_r50_img_enc/flashocc_r50_img_enc.onnx` | yes | random |
| NX-3000-D008-M | `flashocc_r50_bev_occ-a1000` | [configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml](configs/a1000/flashocc_r50_bev_occ-a1000/occupancy.yaml) | `./assets/flashocc_r50_bev_occ/flashocc_r50_bev_occ.onnx` | yes | random |
| NX-5000-D016-M | `flashocc_r50_img_enc-c1200` | [configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml](configs/c1200/flashocc_r50_img_enc-c1200/occupancy.yaml) | `./assets/flashocc_r50_img_enc/flashocc_r50_img_enc.onnx` | yes | random |
| NX-5000-D016-M | `flashocc_r50_bev_occ-c1200` | [configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml](configs/c1200/flashocc_r50_bev_occ-c1200/occupancy.yaml) | `./assets/flashocc_r50_bev_occ/flashocc_r50_bev_occ.onnx` | yes | random |

## Input format

`Quant.inputs[].image_process_config` in each config defines the color conversion, mean and scale that the compiled model applies on the NPU. The runtimes feed the raw planar uint8 image described by the package `.meta`; they must not repeat these steps.
