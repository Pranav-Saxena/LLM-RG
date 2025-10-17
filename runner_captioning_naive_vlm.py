import torch
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os 
from PIL import Image
import time
import google.generativeai as genai
import PIL.Image
import os
import io
import ast
import json
import argparse

parser = argparse.ArgumentParser(description="SORT3D Reasoning")
parser.add_argument('--dict_id', type=str, help='dict obj ID')

args = parser.parse_args()

API_KEY = "api_key"

genai.configure(api_key=API_KEY)

GEMINI_MODEL = 'gemini-2.5-flash'
model = genai.GenerativeModel(GEMINI_MODEL)


def load_image_from_path(img_path):
    try:
        with open(img_path, 'rb') as f:
            return PIL.Image.open(io.BytesIO(f.read()))
    except FileNotFoundError:
        print(f"Warning: Image file not found at {img_path}. Skipping this image.")
        return None
    except Exception as e:
        print(f"Error loading image {img_path}: {e}")
        return None

def compute_iou(boxA, boxB):
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])
    interArea = max(0, xB - xA) * max(0, yB - yA)
    if interArea == 0:
        return 0.0
    boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])
    return interArea / float(boxAArea + boxBArea - interArea)

def get_vlm_response(model, img_path,input_query):
    prompt_parts = []
    prompt_parts.append("You are an intelligent agent, tasked with getting the relevant bounding box to move an autonomous robot around in an environment from natural language instructions.")

    prompt_parts.append("You are given an image of the scene taken from a camera mounted on top front of the car. You need to identify the objects. Note that the objects car, truck are counted as different categories. Some of the relevant object categories are truck, car, tree,pole, crosswalk, ambulance, police, motorcycle, trailer, construction worker, police officer, stroller, wheelchair, barrier, debris, bicycle, bicycle rack, bus, animal, adult, child")
    prompt_parts.append('If in the statement there are words like find a parking spot near that. do not look for neighboring areas, just ground the relevant object given in query.')
    prompt_parts.append("After identify the list of objects in the environment, you are given a natural language command asking the robot to navigate around the environment given from the visual perspective of an observer commanding the robot, and you are tasked with giving the output bounding box IDs. Use the image to extract all the features of the objects. Use context clues from the environment to understand some of the commands. Use chain-of-thought reasoning, and explain your reasoning. Write out your reasoning and then give the final output bounding box in the format [x1,y1,x2,y2] which is also the format received as output from grounding dino. The dimensions of image is 1600x900, so use that while generating the bounding boxes. Here is an example of the input and output formats:")
    prompt_parts.append("Example 1:")
    prompt_parts.append("Image:")
    # prompt_parts.append(example_obj_list1_vlm)
    prompt_parts.append("")
    prompt_parts.append("User Input:")
    prompt_parts.append("park in front of that white car on other side of the road.")
    prompt_parts.append("Your Output:")
    prompt_parts.append("Reasoning:")
    prompt_parts.append("[Explain your reasoning here]")
    prompt_parts.append("Output Bounding Box:")
    prompt_parts.append("[x1,y1,x2,y2]")
    prompt_parts.append("Respond ONLY in the following format. Make sure you think step by step, and write out your reasoning, then the code as shown below.")
    prompt_parts.append("Your Output:")
    prompt_parts.append("Reasoning: ")
    prompt_parts.append("[Thoroughly explain the reasoning behind your answer.]")
    prompt_parts.append("Output Bounding Box: \n")
    prompt_parts.append("# The relevant Bounding Box.")
    prompt_parts.append("Given the following image and the input language command, give me the bounding box coordinates which should be the last line of your output separated by a line space:")
    prompt_parts.append("Image:")
    img = load_image_from_path(img_path)
    prompt_parts.append(img)
    prompt_parts.append("User Input")
    prompt_parts.append(input_query)
    response = model.generate_content(prompt_parts)
    return response.text.strip()


with open("/home/pranav/Pranav/LLM-RG/park_ids.json", "r") as f:
    val_dict = json.load(f)

c = True
if c:
    dict_id = str(args.dict_id)
    print(f"Processing scene {int(dict_id)+1}/{len(val_dict)}")
    scene = val_dict[dict_id]
    scene_id = scene["scene_id"]
    print(f"Scene ID : {scene_id}")

    img_path = scene["img_path"]
    query = scene["query"]
    gt_bbox = scene["gt_bbox"]
    sample_token = scene['sample_token']

    output_dir = f"/home/pranav/Pranav/LLM-RG/run1_naive_vlm/{scene_id}"
    os.makedirs(output_dir,exist_ok = True)
    # det_result = gen_bbox(image_path=img_path, output_path=f"{output_dir}/whole.png")

    image = cv2.imread(img_path)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    response = None
    while response == None:
        response = get_vlm_response(model, img_path,query)
        bbox_coords = response.split('\n')[-1]
    print(response)
    print('bbox:',bbox_coords)
    output_bbox = ast.literal_eval(bbox_coords)

    success = 0
    c = False
        
    gt_bbox_ends = gt_bbox[0],gt_bbox[1],gt_bbox[0]+gt_bbox[2],gt_bbox[1]+gt_bbox[3]
    iou = compute_iou(gt_bbox_ends,output_bbox)
    print(f"IoU : {iou}")
    if iou>0.5:
        print(True)
        success = int(True)

    x1, y1, x2, y2 = map(int,output_bbox)
    gx1, gy1, gx2, gy2 = map(int, gt_bbox_ends)  
    cv2.rectangle(image_rgb, (x1, y1), (x2, y2), color=(0, 255, 0), thickness=2)
    cv2.rectangle(image_rgb, (gx1, gy1), (gx2, gy2), color=(255, 0, 0), thickness=2)

    image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
    cv2.imwrite(f"{output_dir}/output.jpg", image_bgr)

    result_json_path = '/home/pranav/Pranav/LLM-RG/results_naive_vlm.json'

    result_dict = {}
    result_dict['scene_id'] = scene_id
    result_dict['sample_token'] = sample_token
    result_dict['query'] = query

    result_dict['iou'] = iou
    result_dict['response'] = response
    result_dict['success'] = success

    if os.path.exists(result_json_path):
        with open(result_json_path, 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
    else:
        data = []

    data.append(result_dict)

    with open(result_json_path, 'w') as f:
        json.dump(data, f, indent=4)
