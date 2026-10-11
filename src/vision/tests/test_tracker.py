import numpy as np
from fiducial_tracker.aruco_tracker import OverheadTracker

def test_tracker_initialization():
    tracker = OverheadTracker()
    assert tracker is not None
