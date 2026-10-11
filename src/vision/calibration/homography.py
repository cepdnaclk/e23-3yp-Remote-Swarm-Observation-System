"""
Computes homography matrix H to transform pixel coordinates (u, v) into arena ground plane (X, Y) in meters.
"""
import cv2
import numpy as np

class ArenaHomography:
    def __init__(self, pixel_corners, world_corners):
        self.H, _ = cv2.findHomography(np.array(pixel_corners), np.array(world_corners))

    def pixel_to_world(self, u: float, v: float):
        pt = np.array([u, v, 1.0]).reshape(3, 1)
        res = np.dot(self.H, pt)
        return (res[0, 0] / res[2, 0], res[1, 0] / res[2, 0])
