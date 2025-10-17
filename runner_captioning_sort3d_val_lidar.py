from clip import OpenCLIP
from captioning_model import QwenHFBackend
from llm_langchain import LLMQueryHandler
import torch
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os 
from torchvision import transforms
from PIL import Image
import time
import json
from gen_bbox import gen_bbox
import imageio
import matplotlib.patches as patches
import argparse
import subprocess

parser = argparse.ArgumentParser(description="SORT3D Reasoning")
parser.add_argument('--dict_id', type=str, help='dict obj ID')

args = parser.parse_args()

def run_subprocess(sample_token):
    command = f'''
    source $(conda info --base)/etc/profile.d/conda.sh && \
    conda activate talk2car && \
    python map_bbox_lidar.py --sample_token {sample_token}
    '''
    try:
        result = subprocess.run(command, shell=True, executable='/bin/bash', capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:\n", result.stderr)
    except Exception as e:
        print(f"Error running instance: {e}")


clip_model = OpenCLIP(device='cuda')
llm = LLMQueryHandler()
captioning_model = QwenHFBackend()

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


with open("/home/pranav/Pranav/LLM-RG/all_ids_val.json", "r") as f:
    val_dict = json.load(f)

if True:
    dict_id = str(args.dict_id)
    print(f"Processing scene {int(dict_id)+1}/{len(val_dict)}")
    scene = val_dict[dict_id]
    scene_id = scene["scene_id"]
    print(f"Scene ID : {scene_id}")

    img_path = scene["img_path"]
    query = scene["query"]
    gt_bbox = scene["gt_bbox"]
    sample_token = scene['sample_token']
    output_dir = f"/home/pranav/Pranav/LLM-RG/run1_val_dino_lidar/crops_{scene_id}"
    os.makedirs(output_dir,exist_ok = True)
    det_result = gen_bbox(image_path=img_path, output_path=f"{output_dir}/whole.png")
    image = cv2.imread(img_path)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    semantic_dict = {}
    for i in range(len(det_result['bboxes'])):
        x0, y0, x1, y1 = (
        det_result['bboxes'][i][0],
        det_result['bboxes'][i][1],
        det_result['bboxes'][i][2],
        det_result['bboxes'][i][3],)
        w = x1-x0
        h = y1-y0
        height, width = image_rgb.shape[:2]
        xa, ya = int(max(0, x0 - 15)), int(max(0, y0 - 15)) 
        xb, yb = int(min(width, x1 + 15)), int(min(height, y1 + 15)) 
        cropped = image_rgb[ya:yb,xa:xb]
        label = det_result['labels'][i]

        crop_path = f"{output_dir}/{i}.jpg"
        cv2.imwrite(crop_path, cv2.cvtColor(cropped, cv2.COLOR_RGB2BGR))

        center = [(x0+x1)/2,(y0+y1)/2]
        dict_list = {'label': label, 'crop_path': crop_path, 'caption' : None, 'bbox':det_result['bboxes'][i].tolist(), 'img_path':img_path, 'center' : center , 'query' : query}
        semantic_dict[i] = dict_list

    print(f"Query : {query}")
    queried_objects = []
    while len(queried_objects) == 0:
        queried_objects = llm.extract_objects(query)
        print(f"Queried Objects : {queried_objects}")
        if len(queried_objects) == 0:
            time.sleep(8)

    query_emb =[]
    for obj_queried in queried_objects:
        emb = clip_model.encode_text(obj_queried)
        query_emb.append(emb)
    relevant_obj_ids = []
    all_semantic_ids = tuple(semantic_dict.keys())

    for semantic_id in all_semantic_ids:

        sem_dict = semantic_dict[semantic_id]

        name = sem_dict['label']
        names = name.split('.')
        done = False
        for i in names:
            name_emb = clip_model.encode_text(i)
            for embs in query_emb:
                cos_sim = torch.matmul(embs,name_emb.T).item()
                if cos_sim > 0.9:
                    if semantic_id in relevant_obj_ids:
                        continue
                    relevant_obj_ids.append(semantic_id)
                    semantic_dict[semantic_id]['relevant_name'] = i
                    done = True
            if done ==True:
                continue

    crops = []
    names = []
    positions = []
    for i in relevant_obj_ids:
        crop_path = semantic_dict[i]['crop_path']
        crop = Image.open(crop_path)

        crops.append(crop)
        name = semantic_dict[i]['label']
        names.append(name)

    captions = captioning_model.generate_captions(crops, names)
    c = 0
    center_2d_dict = {}
    for i in relevant_obj_ids:
        ## TODO : Add lidar code here
        center_2d_dict[i] = semantic_dict[i]['bbox']
        semantic_dict[i]['caption'] = captions[c]
        # print(f"['{i}','{semantic_dict[i]['label']}','{captions[c]}',[{semantic_dict[i]['center']}]]")
        c+=1
    with open("/home/pranav/Pranav/LLM-RG/bbox_2d.json", "w") as f:
        json.dump(center_2d_dict, f, indent=4) 
    run_subprocess(sample_token)
    with open("/home/pranav/Pranav/LLM-RG/center_3d.json", 'r') as f:
        data = json.load(f)
    for i in relevant_obj_ids:
        print(f"['{i}','{semantic_dict[i]['label']}','{semantic_dict[i]['caption']}',{data[str(i)]}]")

    objects = []
    for i in relevant_obj_ids:
        print(type(i))
        # l = [i, semantic_dict[i]['label'], semantic_dict[i]['caption'],semantic_dict[i]["center"]]
        l = [i, semantic_dict[i]['label'], semantic_dict[i]['caption'],data[str(i)]]
        objects.append(l)

    def get_llm_response(objects,input_query):
        try:
            response = llm.generate_query(objects = objects,input_query = input_query)
            return response
        except:
            time.sleep(8)
            return None
    response = None
    while response == None:
        response = get_llm_response(objects,query)

    response_chat = response.split('\n')
    for i in response_chat:
        print(i)

    output_obj_id = response.split('\n')[-1]
    if output_obj_id == 'None' or len(objects)==0:
        output_obj_id = -1
    
    # print(response.split('\n')[-1])
    success = 0
    if output_obj_id != -1:
        output_bbox = semantic_dict[int(output_obj_id)]['bbox']
        
        gt_bbox_ends = gt_bbox[0],gt_bbox[1],gt_bbox[0]+gt_bbox[2],gt_bbox[1]+gt_bbox[3]
        iou = compute_iou(gt_bbox_ends,output_bbox)
        print(f"IoU : {iou}")
        if iou>0.1:
            print(True)
            success = int(True)

        x1, y1, x2, y2 = map(int,output_bbox)
        gx1, gy1, gx2, gy2 = map(int, gt_bbox_ends)  
        cv2.rectangle(image_rgb, (x1, y1), (x2, y2), color=(0, 255, 0), thickness=2)
        cv2.rectangle(image_rgb, (gx1, gy1), (gx2, gy2), color=(255, 0, 0), thickness=2)

        image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
        cv2.imwrite(f"{output_dir}/output.jpg", image_bgr)

    result_json_path = '/home/pranav/Pranav/LLM-RG/results_val_lidar.json'

    result_dict = {}
    result_dict['scene_id'] = scene_id
    result_dict['sample_token'] = sample_token
    result_dict['query'] = query

    if output_obj_id!=-1:
        result_dict['output_id'] = int(output_obj_id)
        result_dict['iou'] = iou
        result_dict['crop_path'] = semantic_dict[int(output_obj_id)]['crop_path']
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
    # time.sleep(15)