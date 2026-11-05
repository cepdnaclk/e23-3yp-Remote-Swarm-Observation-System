"""
Pi Camera Intrinsic Calibration Tool (Raspberry Pi 3B)
Computes Camera Matrix K and Distortion Coefficients D using Picamera2 / OpenCV.
"""

import cv2
import numpy as np
import os
import sys

# Try hardware-accelerated Picamera2, fallback to VideoCapture(0)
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
    print(f"--> Picamera2 not available ({e}). Falling back to standard cv2.VideoCapture.")
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

def grab_frame():
    if USE_PICAM2:
        return True, picam2.capture_array()
    else:
        return cap.read()

# 9x6 Chessboard pattern has 8x5 inner corners
CHECKERBOARD = (8, 5)
SQUARE_SIZE_MM = 25.0  # Measure the physical square with a ruler in mm

criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

objp = np.zeros((CHECKERBOARD[0] * CHECKERBOARD[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:CHECKERBOARD[0], 0:CHECKERBOARD[1]].T.reshape(-1, 2) * SQUARE_SIZE_MM

objpoints = []
imgpoints = []
captured_count = 0

print("="*60)
print("PI CAMERA INTRINSIC CALIBRATION")
print("1. Point Pi Cam at the chessboard.")
print("2. When corners are detected (colored overlay), press [SPACE].")
print("3. Capture 15-20 frames from different angles/heights.")
print("4. Press [C] to calculate and save calibration data.")
print("5. Press [Q] to quit.")
print("="*60)

while True:
    ret, frame = grab_frame()
    if not ret:
        print("Failed to grab frame.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    ret_corners, corners = cv2.findChessboardCorners(
        gray, CHECKERBOARD,
        cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_FAST_CHECK + cv2.CALIB_CB_NORMALIZE_IMAGE
    )

    display = frame.copy()

    if ret_corners:
        corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), criteria)
        cv2.drawChessboardCorners(display, CHECKERBOARD, corners2, ret_corners)
        status_text = f"Pattern Detected! Captured: {captured_count}/15. Press SPACE."
        color = (0, 255, 0)
    else:
        status_text = f"Searching for pattern... Captured: {captured_count}"
        color = (0, 0, 255)

    cv2.putText(display, status_text, (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
    cv2.imshow("Pi Camera Calibration", display)

    key = cv2.waitKey(1) & 0xFF
    if key == 32 and ret_corners:  # SPACE
        objpoints.append(objp)
        imgpoints.append(corners2)
        captured_count += 1
        print(f"Captured frame #{captured_count}")
    elif key == ord('c'):
        if captured_count < 10:
            print("Please capture at least 10 frames before computing calibration!")
            continue
        print("Computing camera calibration matrices...")
        ret_val, K, D, rvecs, tvecs = cv2.calibrateCamera(objpoints, imgpoints, gray.shape[::-1], None, None)
        
        script_dir = os.path.dirname(os.path.abspath(__file__))
        output_path = os.path.join(script_dir, "calibration_data.txt")
        
        cv_file = cv2.FileStorage(output_path, cv2.FILE_STORAGE_WRITE)
        cv_file.write("K", K)
        cv_file.write("D", D)
        cv_file.release()
        
        print("\n" + "="*50)
        print("CALIBRATION SUCCESSFUL!")
        print(f"Reprojection Error: {ret_val:.4f} pixels")
        print(f"Camera Matrix K:\n{K}")
        print(f"Distortion Coefficients D:\n{D}")
        print(f"Saved to: {output_path}")
        print("="*50)
        break
    elif key == ord('q'):
        break

if USE_PICAM2:
    picam2.stop()
else:
    cap.release()
cv2.destroyAllWindows()

