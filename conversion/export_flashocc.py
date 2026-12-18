import os, sys, types
sys.path.insert(0, './work/bev_repos/FlashOCC')
import torch
import torch.nn as nn
import onnx, onnxsim
from mmcv import Config
from mmcv.runner import load_checkpoint
from mmdet.models import build_detector

# Make datasets optional so mmdet3d_plugin.models loads cleanly
p = './work/bev_repos/FlashOCC/projects/mmdet3d_plugin/__init__.py'
txt = open(p).read()
if 'try:' not in txt:
    txt = txt.replace('from .datasets import *', 'try:\n    from .datasets import *\nexcept Exception:\n    pass')
    open(p, 'w').write(txt)

# Ensure PIPELINES exists in mmdet3d.datasets.builder if needed
import mmdet3d.datasets.builder as b
if not hasattr(b, 'PIPELINES'):
    from mmcv.utils import Registry
    b.PIPELINES = Registry('pipeline')

import mmdet3d.models, mmdet.models
for attr in ['BACKBONES', 'NECKS', 'HEADS', 'DETECTORS', 'LOSSES', 'build_backbone', 'build_neck', 'build_head', 'build_detector']:
    if not hasattr(mmdet3d.models, attr) and hasattr(mmdet.models, attr):
        setattr(mmdet3d.models, attr, getattr(mmdet.models, attr))
import projects.mmdet3d_plugin.models

def export_to_onnx(model, inputs, path, opset_version=17):
    torch.onnx.export(model, inputs, path, opset_version=opset_version, do_constant_folding=True)
    m, ok = onnxsim.simplify(onnx.load(path))
    assert ok
    onnx.save(m, path)

os.makedirs('./work/model/FLASHOCC/onnx', exist_ok=True)
os.chdir('./work/bev_repos/FlashOCC')

class FlashOCCImgEnc(nn.Module):
    def __init__(self, m):
        super().__init__()
        self.img_backbone = m.img_backbone
        self.img_neck = m.img_neck
        self.depth_net = m.img_view_transformer.depth_net
    def forward(self, img):
        x = self.img_backbone(img)
        if isinstance(x, dict): x = list(x.values())
        feat = self.img_neck(x)
        if isinstance(feat, (list, tuple)): feat = feat[0]
        return self.depth_net(feat)

class FlashOCCBevOcc(nn.Module):
    def __init__(self, m):
        super().__init__()
        self.bev_enc = m.img_bev_encoder_backbone
        self.bev_neck = m.img_bev_encoder_neck
        self.occ_head = m.occ_head
    def forward(self, bev_feat):
        x = self.bev_enc(bev_feat)
        x = self.bev_neck(x)
        if isinstance(x, (list, tuple)): x = x[0]
        out = self.occ_head(x)
        if isinstance(out, (list, tuple)): out = out[0]
        # Reshape 5D [B, H, W, Dz, C] -> 4D [B, Dz*C, H, W] for NPU
        if out.dim() == 5:
            B, H, W, Dz, C = out.shape
            out = out.permute(0, 3, 4, 1, 2).reshape(B, Dz * C, H, W)
        return out

for name, cfg_p, ckpt_p in [
    ('m0', 'projects/configs/flashocc/flashocc-r50-M0.py', './work/pretrained/54_flashocc/flashocc-r50-M0-256x704.pth'),
    ('r50', 'projects/configs/flashocc/flashocc-r50.py', './work/pretrained/54_flashocc/flashocc-r50-256x704.pth'),
]:
    cfg = Config.fromfile(cfg_p)
    cfg.model.img_backbone.with_cp = False
    if "img_bev_encoder_backbone" in cfg.model and "with_cp" in cfg.model.img_bev_encoder_backbone: cfg.model.img_bev_encoder_backbone.with_cp = False
    m = build_detector(cfg.model)
    load_checkpoint(m, ckpt_p, map_location='cpu')
    m.eval()
    img_enc = FlashOCCImgEnc(m).eval()
    export_to_onnx(img_enc, (torch.randn(1, 3, 256, 704),), f'./work/model/FLASHOCC/onnx/flashocc_{name}_img_enc.onnx', opset_version=17)
    in_ch_bev = m.img_bev_encoder_backbone.layers[0][0].conv1.in_channels
    bev_occ = FlashOCCBevOcc(m).eval()
    export_to_onnx(bev_occ, (torch.randn(1, in_ch_bev, 200, 200),), f'./work/model/FLASHOCC/onnx/flashocc_{name}_bev_occ.onnx', opset_version=17)
    print(f'EXPORTED flashocc_{name}_img_enc.onnx & flashocc_{name}_bev_occ.onnx OK', flush=True)
