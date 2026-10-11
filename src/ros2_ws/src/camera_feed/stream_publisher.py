"""
Publishes video frames from the end-effector cameras to WebRTC pipeline.
"""
import cv2

class CameraStreamPublisher:
    def __init__(self, camera_device_id: int):
        self.cap = cv2.VideoCapture(camera_device_id)

    def get_frame(self):
        ret, frame = self.cap.read()
        return frame if ret else None
