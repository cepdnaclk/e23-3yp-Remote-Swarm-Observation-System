# Camera & Arena Calibration Module

This module contains tools, calibration profiles, and pattern assets for the overhead global tracking system of the **Dual-Arm Swarm Tracking Platform**.

---

## Folder Structure

```
src/vision/calibration/
├── patterns/
│   └── chess_board.pdf          # 9x6 Chessboard pattern (8x5 inner corners)
├── interactive_calibrate.py     # Step 1: Camera Intrinsic Calibration tool (calculates K and D)
├── calibrate_bed.py             # Step 2: Bed Homography Calibration tool (4-corner selection)
├── calibration_data.txt         # Saved Camera Matrix K and Distortion Coefficients D
├── config-mapping.yaml          # Saved arena bed homography mapping & dimensions
└── README.md
```

---

## Calibration Workflow

### Step 1: Camera Intrinsics Calibration ($K$ and $D$)
Computes the camera focal length and undistorts lens curvature.
1. Open [`patterns/chess_board.pdf`](patterns/chess_board.pdf) on a flat screen or printed board.
2. Run:
   ```bash
   python src/vision/calibration/interactive_calibrate.py
   ```
3. Point the camera at the board, press **`SPACE`** to capture 15-20 frames from different angles, then press **`C`** to compute and save parameters.
4. Output is saved to `calibration_data.txt`.

### Step 2: Arena Bed Homography Calibration ($H$)
Maps camera pixels $(u, v)$ to real-world table coordinates $(X, Y)$ in centimeters.
1. Run:
   ```bash
   python src/vision/calibration/calibrate_bed.py
   ```
2. Click the 4 corners of the arena in this order:
   - Click 1: **Top-Left**
   - Click 2: **Bottom-Left**
   - Click 3: **Bottom-Right**
   - Click 4: **Top-Right**
3. Press **`s`** to save, then enter the physical width and height of the bed (e.g. `182.88` cm).
4. Output is saved to `config-mapping.yaml`.

---

## Active Configuration

* **Arena Bed Size**: $182.88\text{ cm} \times 182.88\text{ cm}$ ($6\text{ ft} \times 6\text{ ft}$)
* **Coordinate Frame**: Origin $(0, 0)$ at the center of the bed
* **Arm 1 Zone (Left)**: $X < 0$
* **Arm 2 Zone (Right)**: $X > 0$
