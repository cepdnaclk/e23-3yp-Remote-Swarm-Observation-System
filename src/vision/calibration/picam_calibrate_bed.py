"""
Pi Camera Bed Homography Calibration Tool (Raspberry Pi 3B)
Selects the 4 corners of the arena bed and saves config-mapping.yaml.
"""

import cv2
import yaml
import os
import numpy as np

USE_PICAM2 = False
try:
    from picamera2 import Picamera2
    picam2 = Picamera2()
    config = picam2.create_preview_configuration(main={"size": (640, 480), "format": "BGR888"})
    picam2.configure(config)
    picam2.start()
    USE_PICAM2 = True
    print("--> Using hardware-accelerated Picamera2 stack.")
except Exception as e:
    print(f"--> Picamera2 fallback: {e}")
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

def grab_frame():
    if USE_PICAM2:
        return True, picam2.capture_array()
    else:
        return cap.read()

clicked_points = []
point_labels = ["Top-Left", "Bottom-Left", "Bottom-Right", "Top-Right"]

def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        if len(clicked_points) < 4:
            clicked_points.append([x, y])
            print(f"Recorded {point_labels[len(clicked_points)-1]}: ({x}, {y})")

cv2.namedWindow("Pi Cam Bed Calibration")
cv2.setMouseCallback("Pi Cam Bed Calibration", mouse_callback)

print("="*65)
print("PI CAM BED HOMOGRAPHY CALIBRATION")
print("Click the 4 corners of the arena bed in this exact order:")
print("  Click 1: TOP-LEFT corner")
print("  Click 2: BOTTOM-LEFT corner")
print("  Click 3: BOTTOM-RIGHT corner")
print("  Click 4: TOP-RIGHT corner")
print("Controls: 'r' = reset points | 's' = save | 'q' = quit")
print("="*65)

while True:
    ret, frame = grab_frame()
    if not ret:
        break

    display = frame.copy()

    for i, pt in enumerate(clicked_points):
        cv2.circle(display, (pt[0], pt[1]), 5, (0, 0, 255), -1)
        cv2.putText(display, f"{i+1}: {point_labels[i]}", (pt[0] + 8, pt[1] - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

    if len(clicked_points) == 4:
        pts = np.array(clicked_points, np.int32).reshape((-1, 1, 2))
        cv2.polylines(display, [pts], isClosed=True, color=(0, 255, 0), thickness=2)
        cv2.putText(display, "4 corners chosen! Press 's' to Save or 'r' to Reset.",
                    (15, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    else:
        next_label = point_labels[len(clicked_points)]
        cv2.putText(display, f"Click {len(clicked_points)+1}/4: {next_label}",
                    (15, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 200, 255), 2)

    cv2.imshow("Pi Cam Bed Calibration", display)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        clicked_points.clear()
        print("Reset clicked corners. Click again.")
    elif key == ord('s') and len(clicked_points) == 4:
        break
    elif key == ord('q'):
        if USE_PICAM2: picam2.stop()
        else: cap.release()
        cv2.destroyAllWindows()
        exit(0)

if USE_PICAM2:
    picam2.stop()
else:
    cap.release()
cv2.destroyAllWindows()

# Get Real Dimensions
print("\n" + "="*50)
try:
    width_cm = float(input("Enter Arena Width (X dimension in cm, default 182.88): ") or "182.88")
    height_cm = float(input("Enter Arena Height (Y dimension in cm, default 182.88): ") or "182.88")
except ValueError:
    width_cm, height_cm = 182.88, 182.88

half_w = width_cm / 2.0
half_h = height_cm / 2.0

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

