import cv2
import cv2.aruco as aruco
import numpy as np
import yaml
import os
import math

script_dir = os.path.dirname(os.path.abspath(__file__))

# Check local dir first, then ../calibration/
config_path = os.path.join(script_dir, "config-mapping.yaml")
if not os.path.exists(config_path):
    config_path = os.path.join(script_dir, "..", "calibration", "config-mapping.yaml")

calib_path = os.path.join(script_dir, "calibration_data.txt")
if not os.path.exists(calib_path):
    calib_path = os.path.join(script_dir, "..", "calibration", "calibration_data.txt")

if not os.path.exists(config_path):
    print(f"[ERROR] '{config_path}' not found! Please run calibrate_bed.py in src/vision/calibration/ first.")
    exit(1)

with open(config_path, 'r') as f:
    mapping_data = yaml.safe_load(f)

ref_points = np.float32(mapping_data['reference_points'])
dest_points = np.float32(mapping_data['dest'])

# Compute 3x3 Homography Matrix: maps pixel (u, v) -> arena (X, Y in cm)
H, _ = cv2.findHomography(ref_points, dest_points)

# Load camera intrinsics
cameraMatrix = None
distCoeffs = None
if os.path.exists(calib_path):
    cv_file = cv2.FileStorage(calib_path, cv2.FILE_STORAGE_READ)
    cameraMatrix = cv_file.getNode("K").mat()
    distCoeffs = cv_file.getNode("D").mat()
    cv_file.release()

# Setup ArUco Detector
aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_6X6_250)
parameters = aruco.DetectorParameters()
if hasattr(aruco, 'ArucoDetector'):
    detector = aruco.ArucoDetector(aruco_dict, parameters)
    detect_fn = lambda img: detector.detectMarkers(img)
else:
    detect_fn = lambda img: aruco.detectMarkers(img, aruco_dict, parameters=parameters)

# Open Camera (1 = External HD Webcam @ 1280x720, 0 = Laptop Integrated Camera)
import sys
cam_index = int(sys.argv[1]) if len(sys.argv) > 1 else 0

cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)
if not cap.isOpened():
    print(f"[WARN] Camera {cam_index} failed to open. Trying Camera 0...")
    cam_index = 0
    cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("[ERROR] Could not open camera.")
    exit(1)

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
cam_name = "External HD WebCam" if cam_index == 1 else "Laptop Integrated Camera"
print(f"--> [ACTIVE CAMERA]: Camera {cam_index} ({cam_name}) @ {w}x{h}")

print("="*60)
print("LIVE SWARM ARENA TRACKER RUNNING")
print("Place an ArUco marker anywhere on the bed.")
print("Green polygon indicates your calibrated arena workspace.")
print("Press 'q' to quit.")
print("="*60)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Draw calibrated arena boundary
    poly_pts = ref_points.astype(np.int32).reshape((-1, 1, 2))
    cv2.polylines(frame, [poly_pts], isClosed=True, color=(0, 255, 0), thickness=2)

    corners, ids, _ = detect_fn(frame)

    if ids is not None:
        aruco.drawDetectedMarkers(frame, corners, ids)

        for i, marker_id in enumerate(ids.flatten()):
            c = corners[i][0]
            # Center of marker in camera pixels
            u_center = float(np.mean(c[:, 0]))
            v_center = float(np.mean(c[:, 1]))

            # Transform pixel center to real table (X, Y) in cm using Homography
            pt = np.array([u_center, v_center, 1.0], dtype=np.float32).reshape(3, 1)
            world_pt = np.dot(H, pt)
            x_table = world_pt[0, 0] / world_pt[2, 0]
            y_table = world_pt[1, 0] / world_pt[2, 0]

            # Compute Heading Angle (degrees) from top two corners
            dx = c[1, 0] - c[0, 0]
            dy = c[1, 1] - c[0, 1]
            heading_deg = math.degrees(math.atan2(dy, dx))

            # Draw center point and coordinate text
            cv2.circle(frame, (int(u_center), int(v_center)), 5, (0, 0, 255), -1)
            coord_str = f"Robot #{marker_id}: X={x_table:.1f}cm, Y={y_table:.1f}cm, Theta={heading_deg:.0f}deg"
            
            cv2.putText(frame, coord_str, (int(u_center) - 80, int(v_center) - 15),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 0), 2)
            
            # Highlight which arm zone the robot is currently in
            zone = "ARM 1 ZONE (LEFT)" if x_table < 0 else "ARM 2 ZONE (RIGHT)"
            cv2.putText(frame, f"Active: {zone}", (int(u_center) - 80, int(v_center) + 25),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

    cv2.imshow("Live Swarm Arena Tracker", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
