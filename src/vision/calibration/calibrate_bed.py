import cv2
import yaml
import os
import numpy as np

import sys

# Camera Index: 
# 1 = USB2.0 HD UVC WebCam (External overhead webcam, 1280x720)
# 0 = Integrated Camera (Laptop built-in camera, 640x480)
cam_index = int(sys.argv[1]) if len(sys.argv) > 1 else 0

cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)
if not cap.isOpened():
    print(f"[WARN] Camera index {cam_index} failed to open. Trying Camera 0...")
    cam_index = 0
    cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("[ERROR] Could not open any camera. Please make sure the webcam is plugged in and not in use by another app.")
    exit(1)

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
cam_name = "External HD WebCam" if cam_index == 1 else "Laptop Integrated Camera"
print(f"--> [ACTIVE CAMERA]: Camera {cam_index} ({cam_name}) @ {w}x{h}")

clicked_points = []
point_labels = ["Top-Left", "Bottom-Left", "Bottom-Right", "Top-Right"]

def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        if len(clicked_points) < 4:
            clicked_points.append([x, y])
            print(f"Recorded {point_labels[len(clicked_points)-1]}: ({x}, {y})")

cv2.namedWindow("Calibrate Bed Corners")
cv2.setMouseCallback("Calibrate Bed Corners", mouse_callback)

print("="*65)
print("BED HOMOGRAPHY CALIBRATION TOOL")
print("1. Look at the camera window showing your swarm bed.")
print("2. Click the 4 corners of the arena in this exact order:")
print("   Click 1: TOP-LEFT corner")
print("   Click 2: BOTTOM-LEFT corner")
print("   Click 3: BOTTOM-RIGHT corner")
print("   Click 4: TOP-RIGHT corner")
print("3. Press 'r' to reset points if you misclick.")
print("4. Press 's' when all 4 corners are clicked to save.")
print("="*65)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    display = frame.copy()

    # Draw clicked points and connecting polygon
    for i, pt in enumerate(clicked_points):
        cv2.circle(display, (pt[0], pt[1]), 6, (0, 0, 255), -1)
        cv2.putText(display, f"{i+1}: {point_labels[i]}", (pt[0] + 10, pt[1] - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

    if len(clicked_points) == 4:
        pts = np.array(clicked_points, np.int32).reshape((-1, 1, 2))
        cv2.polylines(display, [pts], isClosed=True, color=(0, 255, 0), thickness=2)
        cv2.putText(display, "4 corners selected! Press 's' to Save or 'r' to Reset.", 
                    (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    else:
        next_label = point_labels[len(clicked_points)]
        cv2.putText(display, f"Click {len(clicked_points)+1}/4: {next_label}", 
                    (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 200, 255), 2)

    cv2.imshow("Calibrate Bed Corners", display)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        clicked_points.clear()
        print("Reset clicked points. Click the 4 corners again.")
    elif key == ord('s') and len(clicked_points) == 4:
        break
    elif key == ord('q'):
        cap.release()
        cv2.destroyAllWindows()
        exit(0)

cap.release()
cv2.destroyAllWindows()

# 2. Get Real World Dimensions
print("\n" + "="*50)
print("ENTER PHYSICAL ARENA DIMENSIONS (in centimeters):")
try:
    width_cm = float(input("Enter Arena Width (X dimension in cm, e.g. 120): ") or "120")
    height_cm = float(input("Enter Arena Height (Y dimension in cm, e.g. 80): ") or "80")
except ValueError:
    width_cm, height_cm = 120.0, 80.0

half_w = width_cm / 2.0
half_h = height_cm / 2.0

# Destination coordinates with origin (0, 0) at the center of the bed:
# Top-Left, Bottom-Left, Bottom-Right, Top-Right
dest_points = [
    [-half_w,  half_h],   # Top-Left
    [-half_w, -half_h],   # Bottom-Left
    [ half_w, -half_h],   # Bottom-Right
    [ half_w,  half_h]    # Top-Right
]

config_data = {
    'reference_points': clicked_points,
    'dest': dest_points,
    'arena_width_cm': width_cm,
    'arena_height_cm': height_cm
}

script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, "config-mapping.yaml")

with open(config_path, "w") as f:
    yaml.dump(config_data, f, default_flow_style=False)

print("\n" + "="*50)
print(f"SUCCESS! Configuration saved to: {config_path}")
print(f"Arena Size: {width_cm} cm x {height_cm} cm (Origin (0,0) at center)")
print("="*50)
