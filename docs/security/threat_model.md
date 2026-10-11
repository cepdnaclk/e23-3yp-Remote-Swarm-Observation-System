# Threat Model & Security Controls (CO3060 ILO3)

| Threat | Impact | Mitigation Strategy |
| :--- | :--- | :--- |
| **Unauthorized Teleoperation** | Physical arm collision or damage | Role-Based Access Control (RBAC) with JWT authentication. Only verified researchers can issue commands. |
| **Network Interruption during Motion** | Arm runaway or unconstrained trajectory | Heartbeat watchdog: if no command received within 250ms, arm executes soft-stop. |
| **Dual-Arm Physical Collision** | Mechanical breakage | Software bounding boxes and mutually exclusive workspace zones enforced in kinematics solver. |
| **Overcurrent / Servo Stall** | Overheating or motor failure | Continuous current and temperature monitoring with automatic torque cutoff. |
