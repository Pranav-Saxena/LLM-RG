import subprocess
import time
import os
import json

def run_subprocess2(dict_id):
    command = f'''
    source $(conda info --base)/etc/profile.d/conda.sh && \
    conda activate sort3d && \
    python runner_captioning_sort3d_val.py --dict_id {int(dict_id)}
    '''
    try:
        result = subprocess.run(command, shell=True, executable='/bin/bash', capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:\n", result.stderr)
    except Exception as e:
        print(f"Error running instance: {e}")

with open("/home/pranav/Pranav/LLM-RG/all_ids_val_test.json", "r") as f:
    val_dict = json.load(f)

for val_dict_id in val_dict:
    print(val_dict_id)
    t1 = time.time()
    run_subprocess2(val_dict_id)
    t2 = time.time()
    time_diff = t2 - t1
    print(f"Time taken: {time_diff:.2f} seconds")
    c+=1
    time.sleep(15)

