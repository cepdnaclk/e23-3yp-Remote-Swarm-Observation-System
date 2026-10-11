# System Architecture

```
[ Overhead Global Camera ]
            │ (USB / RTSP)
            ▼
┌─────────────────────────┐        Coordinate Stream (X, Y)
│  Overhead Vision Node   │ ───────────────────────────────────┐
│ (ArUco Detection & Hom) │                                    │
└─────────────────────────┘                                    │
                                                               ▼
┌──────────────────────────────────────────────────────────────────┐
│                   Tracking Coordinator (ROS 2)                   │
│   • Zone Partitioning (Arm 1 Zone, Overlap Zone, Arm 2 Zone)     │
│   • Task Delegation & Hysteresis Handoff Protocol                │
└──────────────────────────────────┬───────────────────────────────┘
                                   │ Joint Targets (IK)
         ┌─────────────────────────┴─────────────────────────┐
         ▼                                                   ▼
┌───────────────────────┐                           ┌───────────────────────┐
│  Arm 1 Node (Left)    │                           │  Arm 2 Node (Right)   │
│ • Bus Servo Control   │                           │ • Bus Servo Control   │
│ • End-Effector Cam 1  │                           │ • End-Effector Cam 2  │
└───────────┬───────────┘                           └───────────┬───────────┘
            │                                                   │
            └───────────────────────┬───────────────────────────┘
                                    │ WebRTC Video & WebSocket Telemetry
                                    ▼
┌──────────────────────────────────────────────────────────────────┐
│                   Browser Dashboard (React/TS)                   │
│   • Interactive Arena Map with Real-time Robot Positions         │
│   • Ultra-Low Latency Video Feed (<150ms glass-to-glass)         │
│   • 1-Click Target Selection & Manual Teleoperation Override     │
└──────────────────────────────────────────────────────────────────┘
```
