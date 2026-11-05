"""
Pi Camera Live Swarm Arena Tracker (Raspberry Pi 3B)
Streams live overhead video, tracks ArUco markers, calculates real-world
(X, Y, Theta), and publishes arm zone assignments (Arm 1 vs Arm 2).
"""

import cv2
import cv2.aruco as aruco
import numpy as np
import yaml
import os
import math
import time

script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, "config-mapping.yaml")
if not os.path.exists(config_path):
    config_path = os.path.join(script_dir, "..", "calibration", "config-mapping.yaml")

calib_path = os.path.join(script_dir, "calibration_data.txt")
if not os.path.exists(calib_path):
    calib_path = os.path.join(script_dir, "..", "calibration", "calibration_data.txt")

if not os.path.exists(config_path):
    print(f"[ERROR] '{config_path}' not found! Run picam_calibrate_bed.py first.")
    exit(1)

with open(config_path, 'r') as f:
    mapping_data = yaml.safe_load(f)

ref_points = np.float32(mapping_data['reference_points'])
dest_points = np.float32(mapping_data['dest'])

# Compute 3x3 Homography Matrix: maps pixel (u, v) -> table (X, Y in cm)
H, _ = cv2.findHomography(ref_points, dest_points)

# Setup ArUco Detector (6x6_250)
aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_6X6_250)
parameters = aruco.DetectorParameters()
if hasattr(aruco, 'ArucoDetector'):
    detector = aruco.ArucoDetector(aruco_dict, parameters)
    detect_fn = lambda img: detector.detectMarkers(img)
else:
    detect_fn = lambda img: aruco.detectMarkers(img, aruco_dict, parameters=parameters)

# Initialize Pi Camera (Hardware Accelerated Picamera2 or V4L2 fallback)
USE_PICAM2 = False
try:
    from picamera2 import Picamera2
    picam2 = Picamera2()
    # 640x480 is the optimal resolution on Pi 3B for consistent 30 FPS processing
    config = picam2.create_preview_configuration(main={"size": (640, 480), "format": "BGR888"})
    picam2.configure(config)
    picam2.start()
    USE_PICAM2 = True
    print("--> [ACTIVE CAMERA]: Pi Camera via Picamera2 @ 640x480")
except Exception as e:
    print(f"--> Picamera2 fallback: {e}. Trying cv2.VideoCapture(0)...")
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    print("--> [ACTIVE CAMERA]: Camera 0 (V4L2) @ 640x480")

def grab_frame():
    if USE_PICAM2:
        return True, picam2.capture_array()
    else:
        return cap.read()

print("="*60)
print("LIVE ARENA TRACKER RUNNING ON RASPBERRY PI 3B")
print("Press 'q' in the window to quit.")
print("="*60)

prev_time = time.time()

while True:
    ret, frame = grab_frame()
    if not ret:
        break

    curr_time = time.time()
    fps = 1.0 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else 0
    prev_time = curr_time

    # Draw arena boundary polygon
    poly_pts = ref_points.astype(np.int32).reshape((-1, 1, 2))
    cv2.polylines(frame, [poly_pts], isClosed=True, color=(0, 255, 0), thickness=2)

    corners, ids, _ = detect_fn(frame)

    if ids is not None:
        aruco.drawDetectedMarkers(frame, corners, ids)

        for i, marker_id in enumerate(ids.flatten()):
            c = corners[i][0]
            u_center = float(np.mean(c[:, 0]))
            v_center = float(np.mean(c[:, 1]))

            # Homography transform: pixel -> real bed coordinates in cm
            pt = np.array([u_center, v_center, 1.0], dtype=np.float32).reshape(3, 1)
            world_pt = np.dot(H, pt)
            x_table = world_pt[0, 0] / world_pt[2, 0]
            y_table = world_pt[1, 0] / world_pt[2, 0]

            # Orientation angle in degrees
            dx = c[1, 0] - c[0, 0]
            dy = c[1, 1] - c[0, 1]
            heading_deg = math.degrees(math.atan2(dy, dx))

            # Arm zone assignment
            zone = "ARM 1 (LEFT)" if x_table < 0 else "ARM 2 (RIGHT)"

            # Draw visual telemetry overlay
            cv2.circle(frame, (int(u_center), int(v_center)), 4, (0, 0, 255), -1)
            coord_str = f"ID #{marker_id}: ({x_table:.1f}, {y_table:.1f})cm"
            cv2.putText(frame, coord_str, (int(u_center) - 60, int(v_center) - 15),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 0), 2)
            cv2.putText(frame, f"Zone: {zone}", (int(u_center) - 60, int(v_center) + 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 2)

    # Show live FPS counter
    cv2.putText(frame, f"FPS: {fps:.1f}", (15, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow("Pi Cam Arena Tracker", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

if USE_PICAM2:
    picam2.stop()
else:
    cap.release()
cv2.destroyAllWindows()

