import cv2
import cv2.aruco as aruco
import numpy as np
import os

# 1. Resolve absolute path to calibration file regardless of where script is run from
script_dir = os.path.dirname(os.path.abspath(__file__))
calib_file = os.path.join(script_dir, "calibration_data.txt")
if not os.path.exists(calib_file):
    calib_file = os.path.join(script_dir, "..", "calibration", "calibration_data.txt")

if not os.path.exists(calib_file):
    print(f"[ERROR] Calibration file not found at: {calib_file}")
    exit(1)

cv_file = cv2.FileStorage(calib_file, cv2.FILE_STORAGE_READ)
cameraMatrix = cv_file.getNode("K").mat()
distCoeffs = cv_file.getNode("D").mat()
cv_file.release()

if cameraMatrix is None or distCoeffs is None:
    print(f"[ERROR] Could not read K and D matrices from {calib_file}")
    exit(1)

print("Loaded camera calibration successfully!")

# 2. Setup ArUco Detector (Dictionary: 6x6_250 as used in Pera-Swarm)
aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_6X6_250)
parameters = aruco.DetectorParameters()

if hasattr(aruco, 'ArucoDetector'):
    detector = aruco.ArucoDetector(aruco_dict, parameters)
    detect_fn = lambda img: detector.detectMarkers(img)
else:
    detect_fn = lambda img: aruco.detectMarkers(img, aruco_dict, parameters=parameters)

# 3. Open Webcam (1 = External HD Webcam @ 1280x720, 0 = Laptop Integrated Camera)
import sys
cam_index = int(sys.argv[1]) if len(sys.argv) > 1 else 1

cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)
if not cap.isOpened():
    print(f"[WARN] Camera {cam_index} failed to open. Trying Camera 0...")
    cam_index = 0
    cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("[ERROR] Could not open any camera.")
    exit(1)

w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
cam_name = "External HD WebCam" if cam_index == 1 else "Laptop Integrated Camera"
print(f"--> [ACTIVE CAMERA]: Camera {cam_index} ({cam_name}) @ {w}x{h}")

print("Webcam live! Show Marker (DICT_6X6_250, IDs 0-5) to camera. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    corners, ids, _ = detect_fn(frame)

    if ids is not None:
        aruco.drawDetectedMarkers(frame, corners, ids)

        # IMPORTANT: Measure your real marker with a ruler in millimeters
        marker_size_mm = 50.0
        
        for i in range(len(ids)):
            marker_id = ids[i][0]
            
            obj_points = np.array([
                [-marker_size_mm/2,  marker_size_mm/2, 0],
                [ marker_size_mm/2,  marker_size_mm/2, 0],
                [ marker_size_mm/2, -marker_size_mm/2, 0],
                [-marker_size_mm/2, -marker_size_mm/2, 0]
            ], dtype=np.float32)
            
            _, rvec, tvec = cv2.solvePnP(obj_points, corners[i][0], cameraMatrix, distCoeffs)
            
            # Coordinates relative to camera (in cm)
            x_cm = tvec[0][0] / 10.0
            y_cm = tvec[1][0] / 10.0
            z_cm = tvec[2][0] / 10.0  # Distance from camera
            
            # Draw 3D coordinate axes on the marker
            cv2.drawFrameAxes(frame, cameraMatrix, distCoeffs, rvec, tvec, 30)

            info_text = f"ID: {marker_id} | X: {x_cm:.1f}cm Y: {y_cm:.1f}cm Dist: {z_cm:.1f}cm"
            cv2.putText(frame, info_text, (10, 30 + i * 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            print(f"Detected Robot {info_text}")

    cv2.imshow("Pera-Swarm Webcam Localization Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
