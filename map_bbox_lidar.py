from nuscenes.nuscenes import NuScenes
from nuscenes.utils.data_classes import LidarPointCloud
from nuscenes.utils.geometry_utils import transform_matrix
from pyquaternion import Quaternion
import open3d as o3d
import numpy as np
import argparse
import json 
parser = argparse.ArgumentParser(description="SORT3D Reasoning LIDAR")
parser.add_argument('--sample_token', type=str, help='sample_token')

args = parser.parse_args()

nusc = NuScenes(
    version='v1.0-trainval',
    dataroot='/media/share/NuScenes',
    verbose=True
)

sample_token = args.sample_token  
sample = nusc.get('sample', sample_token)

lidar_token = sample['data']['LIDAR_TOP']
lidar_data = nusc.get('sample_data', lidar_token)
lidar_path = nusc.get_sample_data_path(lidar_token)
pcl = LidarPointCloud.from_file(lidar_path)
points_xyz = pcl.points[:3, :].T 

pcd = o3d.geometry.PointCloud()
pcd.points = o3d.utility.Vector3dVector(points_xyz)

z = points_xyz[:, 2]
z_norm = (z - z.min()) / (z.max() - z.min() + 1e-6)
colors = np.stack([z_norm] * 3, axis=1) 
pcd.colors = o3d.utility.Vector3dVector(colors)

def project_2d_to_lidar(nusc, sample, box_2d, depth=20.0):
    cam_token = sample['data']['CAM_FRONT']
    lidar_token = sample['data']['LIDAR_TOP']

    cam_data = nusc.get('sample_data', cam_token)
    lidar_data = nusc.get('sample_data', lidar_token)

    cam_calib = nusc.get('calibrated_sensor', cam_data['calibrated_sensor_token'])
    cam_intrinsic = np.array(cam_calib['camera_intrinsic'])

    cam_pose = nusc.get('ego_pose', cam_data['ego_pose_token'])
    lidar_pose = nusc.get('ego_pose', lidar_data['ego_pose_token'])

    lidar_calib = nusc.get('calibrated_sensor', lidar_data['calibrated_sensor_token'])

    x1, y1, x2, y2 = box_2d
    corners_2d = np.array([
        [x1, y1],
        [x1, y2],
        [x2, y2],
        [x2, y1],
    ])

    projected_points = []

    for pt in corners_2d:
        img_pt = np.array([pt[0], pt[1], 1.0])
        ray = np.linalg.inv(cam_intrinsic) @ img_pt
        ray = ray / np.linalg.norm(ray) * depth
        point_cam = np.array([*ray, 1.0])

        cam_T = transform_matrix(cam_calib['translation'], Quaternion(cam_calib['rotation']), inverse=False)
        pt_ego_cam = cam_T @ point_cam

        global_T = transform_matrix(cam_pose['translation'], Quaternion(cam_pose['rotation']), inverse=False)
        pt_global = global_T @ pt_ego_cam

        ego_lidar_T = transform_matrix(lidar_pose['translation'], Quaternion(lidar_pose['rotation']), inverse=True)
        pt_ego_lidar = ego_lidar_T @ pt_global

        lidar_T = transform_matrix(lidar_calib['translation'], Quaternion(lidar_calib['rotation']), inverse=True)
        pt_lidar = lidar_T @ pt_ego_lidar

        projected_points.append(pt_lidar[:3])

    return np.array(projected_points)


with open("/home/pranav/Pranav/LLM-RG/bbox_2d.json", "r") as f:
    data = json.load(f)
center_dict = {}
for i in data:
    bbox_2d = data[i]
    corners_lidar = project_2d_to_lidar(nusc, sample, bbox_2d, depth=10.0)
    center_3d = corners_lidar.mean(axis=0) + np.array([0, 0, 0.75])
    center = center_3d.tolist()
    center_dict[i] = center

with open("/home/pranav/Pranav/LLM-RG/center_3d.json", 'w') as f:
    json.dump(center_dict, f, indent=4) 


