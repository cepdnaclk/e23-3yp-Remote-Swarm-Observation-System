# Dual-Arm Cyber-Physical Observation & Tracking System for Swarm Robotics

A 3rd Year Computer Systems Design Project (CO3060) at the Department of Computer Engineering, University of Peradeniya.

## Overview
This system provides an automated, distributed cyber-physical observation platform consisting of two stationary robotic arms mounted on opposite sides of a swarm testbed. The system dynamically tracks, inspects, and streams live, close-up video of any designated robot on demand, while also allowing remote manual control through a wireless web dashboard.

## Key Features
- **Overhead Fiducial Tracking**: Global localization and identification via ArUco/AprilTag tracking.
- **Dual-Arm Distributed Coordination**: Real-time zone partitioning, task delegation, and continuous IK tracking.
- **Dynamic Zone Handoff**: Automated, smooth handoff protocol when robots traverse coverage boundaries.
- **Ultra-Low Latency Teleoperation**: Live end-effector WebRTC video streaming and WebSocket telemetry/teleoperation.
- **Cyber-Physical Security & Failsafes**: Hardware joint bounds, collision avoidance bounding boxes, and RBAC authentication.

## Repository Architecture
See [Repo_Structure.md](Repo_Structure.md) for full directory documentation.

## Quick Start
```bash
# Clone the repository
git clone https://github.com/your-org/dual-arm-swarm-tracker.git
cd dual-arm-swarm-tracker

# Start the Docker services (backend, signaling & vision broker)
docker compose up -d
```
