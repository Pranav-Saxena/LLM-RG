#!/usr/bin/env python
# coding: utf-8
import json
import os
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"
os.environ["TORCH_CUDA_ARCH_LIST"] = "8.9"
import numpy as np
import torch
import warnings
warnings.filterwarnings("ignore", category=UserWarning)
import cv2
from sam2.sam2_image_predictor import SAM2ImagePredictor
from mmdet.apis import DetInferencer
from pathlib import Path
import yaml

def load_models(mm_config, mm_weight, sam2_id="facebook/sam2-hiera-large", device='cuda'):
    mask_predictor = SAM2ImagePredictor.from_pretrained(sam2_id, device=device)

    mmdet_model = DetInferencer(model=mm_config, weights=mm_weight, device=device, show_progress=False)

    return mask_predictor, mmdet_model


def gen_bbox(config_path = "/home/pranav/Pranav/sort3d_talk2car_dino/config/talk2car.yaml",mm_config_dir = "/home/pranav/SORT3D/semantic_mapper/mmconfig/base", image_path = 'image.png', output_path = 'output.png'):

    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)
    except FileNotFoundError:
        print(f"Config file {config_path} not found.")
        exit(1)

    if torch.cuda.is_available():
        device = torch.device("cuda")
    else:
        device = torch.device("cpu")

    print(f"using device: {device}")

    if device.type == "cuda":
        torch.autocast("cuda", dtype=torch.float16).__enter__()
        # turn on tfloat32 for Ampere GPUs (https://pytorch.org/docs/stable/notes/cuda.html#tensorfloat-32-tf32-on-ampere-devices)
        if torch.cuda.get_device_properties(0).major >= 8:
            torch.backends.cuda.matmul.allow_tf32 = True
            torch.backends.cudnn.allow_tf32 = True

    mm_dir = Path(mm_config_dir)
    for f in mm_dir.glob("*.*"):
        if f.suffix == ".py":
            mm_config = str(f)
        elif f.suffix == ".pth":
            mm_weight = str(f)

    mask_predictor, grounding_model = load_models(mm_config=mm_config, mm_weight=mm_weight, device=device)
    
    label_template = config['prompts']
    text_prompt_list = []
    filtered_text_prompt_list = []
    for value in label_template.values():
        if len(value['prompts']) >1:
            for i in range(len(value['prompts'])):
                filtered_text_prompt_list.append(value['prompts'][0])
        else:
            filtered_text_prompt_list += value['prompts']
        text_prompt_list += value['prompts']
        
    text_prompt_list = ["parking spot"]
        
    text_prompt = ". ".join(text_prompt_list) + "."
    text_prompt_list = np.array(text_prompt_list)
    filtered_text_prompt_list = np.array(["parking spot"])

    print(text_prompt)
    print("Filtered Text Prompts:", filtered_text_prompt_list)
    image_path = image_path

    cv_image = cv2.imread(image_path)  
    # Convert BGR to RGB
    image = cv_image[:, :, ::-1].copy()

    results = grounding_model(inputs=image, 
                                       texts=text_prompt, 
                                       pred_score_thr=0.25, 
                                       custom_entities=True, 
                                       draw_pred=False)['predictions']
    class_names = np.array(filtered_text_prompt_list[results[0]["labels"]])
    bboxes = np.array(results[0]["bboxes"]) 
    confidences = np.array(results[0]["scores"])  

    valid_detections_mask = confidences > 0.25
    bboxes = bboxes[valid_detections_mask]
    confidences = confidences[valid_detections_mask]
    class_names = class_names[valid_detections_mask]
            
    det_result = {
        "bboxes": bboxes,
        "labels": class_names,
        "confidences": confidences,
    }
    image_bgr = image[:, :, ::-1].copy()  # RGB -> BGR

    for bbox, label, conf in zip(det_result["bboxes"], det_result["labels"], det_result["confidences"]):
        x1, y1, x2, y2 = bbox.astype(int)
        cv2.rectangle(image_bgr, (x1, y1), (x2, y2), color=(0, 255, 0), thickness=2)
        
        text = f"{label}: {conf:.2f}"
        
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.6
        thickness = 1
        (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
        
        cv2.rectangle(image_bgr, (x1, y1 - text_height - baseline), (x1 + text_width, y1), (0, 255, 0), thickness=cv2.FILLED)
        
        cv2.putText(image_bgr, text, (x1, y1 - baseline), font, font_scale, (0, 0, 0), thickness, lineType=cv2.LINE_AA)

    cv2.imwrite(output_path, image_bgr)
    torch.cuda.empty_cache()
    return det_result

