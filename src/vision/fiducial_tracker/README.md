# Fiducial Marker Tracking Module

This module handles real-time ArUco detection, pose estimation, and global arena coordinate tracking for swarm robots.

---

## Folder Structure

```
src/vision/fiducial_tracker/
├── markers/
│   ├── ar_markers_0-5.pdf       # ArUco markers (IDs 0 to 5, DICT_6X6_250)
│   └── ar_markers_5-9.pdf       # ArUco markers (IDs 5 to 9, DICT_6X6_250)
├── live_arena_tracker.py        # Real-time overhead arena tracker with zone assignment
├── test_webcam_localization.py  # 3D pose and distance estimation test tool
└── README.md
```

---

## How to Run Live Tracking

Run the live arena tracker:
```bash
python src/vision/fiducial_tracker/live_arena_tracker.py
```

* Displays the calibrated $182.88\text{ cm} \times 182.88\text{ cm}$ arena boundaries in green.
* Detects robots (ArUco markers) and computes:
  * Table position $(X, Y)$ in centimeters with center $(0, 0)$.
  * Heading angle $\theta$ in degrees.
  * Arm zone assignment: **Arm 1 Zone (Left)** vs **Arm 2 Zone (Right)**.
