import sys
import yaml
from rknn.api import RKNN
from datetime import datetime
import shutil
import os

'''
ONNX转换为RKNN模型
'''

CONFIG_PATH = "config.yaml"

def load_config(): 
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def create_exp_dir(cfg):
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    exp_dir = os.path.join("experiments", f"{cfg['exp_name']}_{timestamp}")
    os.makedirs(exp_dir, exist_ok=True)
    shutil.copy(CONFIG_PATH, os.path.join(exp_dir, "config.yaml"))
    cfg["output_rknn_path"] = os.path.join(exp_dir, cfg["output_rknn_path"])
    os.makedirs(os.path.dirname(cfg["output_rknn_path"]), exist_ok=True)
    cfg["accuracy_analysis"]["output_dir"] = os.path.join(exp_dir, cfg["accuracy_analysis"]["output_dir"])
    os.makedirs(cfg["accuracy_analysis"]["output_dir"], exist_ok=True)

    return cfg, exp_dir


if __name__ == '__main__':

    cfg = load_config()

    cfg, exp_dir = create_exp_dir(cfg)

    # Create RKNN object
    rknn = RKNN(verbose=cfg["verbose"])

    # Pre-process config
    print('--> Config model')
    rknn.config(
        mean_values=[[m*255 for m in cfg["mean_values"]]],
        std_values=[[s*255 for s in cfg["std_values"]]],
        target_platform=cfg["platform"]
    )
    print('done')

    # Load model
    print('--> Loading model')
    ret = rknn.load_onnx(model=cfg["model_path"])
    if ret != 0:
        print('Load model failed!')
        exit(ret)
    print('done')

    # Build model
    print('--> Building model')
    ret = rknn.build(do_quantization=cfg["do_quant"], dataset=cfg["dataset_path"])
    if ret != 0:
        print('Build model failed!')
        exit(ret)
    print('done')

    # Export rknn model
    print('--> Export rknn model')
    ret = rknn.export_rknn(cfg["output_rknn_path"])
    if ret != 0:
        print('Export rknn model failed!')
        exit(ret)
    print('done')
    # accuaray analysis
    if cfg["accuracy_analysis"]["enable"]:
        ret = rknn.accuracy_analysis(inputs=cfg["accuracy_analysis"]["input_img_path"], output_dir=cfg["accuracy_analysis"]["output_dir"], target=cfg["accuracy_analysis"]["target"])

    # Release
    rknn.release()
