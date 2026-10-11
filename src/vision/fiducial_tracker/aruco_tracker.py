"""
Overhead Fiducial Marker Tracker.
Detects ArUco / AprilTags and streams robot IDs, orientations, and coordinates.
"""
import cv2
import numpy as np

class OverheadTracker:
    def __init__(self, dict_type=cv2.aruco.DICT_4X4_50):
        self.aruco_dict = cv2.aruco.getPredefinedDictionary(dict_type)
        self.detector_params = cv2.aruco.DetectorParameters()
        self.detector = cv2.aruco.ArucoDetector(self.aruco_dict, self.detector_params)

    def process_frame(self, frame):
        corners, ids, rejected = self.detector.detectMarkers(frame)
        robots = []
        if ids is not None:
            for i, marker_id in enumerate(ids.flatten()):
                c = corners[i][0]
                center_x = float(np.mean(c[:, 0]))
                center_y = float(np.mean(c[:, 1]))
                robots.append({"id": int(marker_id), "pixel_x": center_x, "pixel_y": center_y})
        return robots
