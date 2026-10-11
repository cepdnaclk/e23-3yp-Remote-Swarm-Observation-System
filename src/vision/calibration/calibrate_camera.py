"""
Camera Calibration script using a checkerboard pattern.
Outputs camera intrinsic matrix K and distortion coefficients D.
"""
import cv2
import numpy as np

def calibrate(images_path):
    print("Calibrating camera from checkerboard images...")
