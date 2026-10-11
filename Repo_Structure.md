```
dual-arm-swarm-tracker/
├── .github/
│   ├── ISSUE_TEMPLATE/              # Bug report, feature request, milestone task templates
│   ├── PULL_REQUEST_TEMPLATE.md     # Mandatory checklists (tests, code review, safety)
│   └── workflows/
│       ├── ros2_ci.yml              # Build & test ROS 2 packages via colcon
│       ├── web_ci.yml               # Lint, build & test React dashboard + FastAPI backend
│       └── vision_ci.yml            # Unit tests for CV algorithms and coordinate transforms
│
├── hardware/                        # CAD, 3D printing & electronics (ILO2, CAD/CAM)
│   ├── cad/
│   │   ├── stl/                     # 3D printable files for arm links and brackets
│   │   ├── step/                    # Parametric CAD models (SolidWorks / Fusion 360)
│   │   └── drawings/                # Dimensional drawings & mounting tolerances
│   ├── electronics/
│   │   ├── schematics/              # KiCad schematics (power distro, servo logic)
│   │   ├── pcb/                     # PCB layouts & Gerber production files
│   │   └── bom.csv                  # Bill of Materials (servos, buck converters, MCUs)
│   └── docs/                        # Assembly manuals, torque calculations & wiring diagrams
│
├── simulation/                      # Early verification before physical hardware
│   ├── matlab/                      # Kinematic simulations (MATLAB scripts already started)
│   │   ├── forward_kinematics.m
│   │   └── inverse_kinematics.m
│   ├── webots/                      # Webots / Gazebo simulation world & arm URDF models
│   │   ├── worlds/
│   │   └── controllers/
│   └── urdf/                        # Robot URDF/Xacro descriptions with joint limits
│
├── src/                             # Core distributed software
│   ├── ros2_ws/                     # ROS 2 Workspace (Colcon build root)
│   │   └── src/
│   │       ├── arm_interfaces/      # Custom ROS 2 msgs, srvs, actions (e.g., Handoff.action)
│   │       ├── arm_kinematics/      # IK/FK solvers, trajectory generators, collision checking
│   │       ├── arm_controller/      # Serial bus servo hardware drivers & safety e-stop
│   │       ├── tracking_coordinator/# Dual-arm zone manager, state machine & handoff arbiter
│   │       └── camera_feed/         # End-effector camera capture & RTSP/GStreamer pipeline
│   │
│   ├── vision/                      # Overhead tracking service (ILO2)
│   │   ├── calibration/             # Camera matrix, distortion coefficients, homography
│   │   ├── fiducial_tracker/        # ArUco / AprilTag detector and world coordinate mapper
│   │   └── tests/                   # Frame accuracy & benchmark scripts
│   │
│   ├── backend/                     # API & streaming server (FastAPI / Node.js)
│   │   ├── api/                     # REST/WebSocket endpoints for telemetry and teleoperation
│   │   ├── webrtc/                  # WebRTC signaling server (aiortc / Mediasoup / Janus)
│   │   ├── auth/                    # JWT authentication & role-based access control (ILO3)
│   │   └── Dockerfile
│   │
│   └── frontend/                    # Web-based Operator Dashboard (React + TypeScript) (ILO4)
│       ├── public/
│       ├── src/
│       │   ├── components/          # Arena map, arm 3D visualizer, WebRTC video player
│       │   ├── hooks/               # useWebRTC, useTelemetryWebSocket
│       │   └── pages/               # Dashboard, manual teleoperation, calibration, logs
│       └── package.json
│
├── docs/                            # Project documentation (MkDocs or Docusaurus for ILO6)
│   ├── architecture/                # System architecture diagrams, state machines, network topology
│   ├── api/                         # OpenAPI specs, ROS 2 topics/services spec
│   ├── security/                    # Threat model and mitigation report (ILO3)
│   ├── usability/                   # UX testing protocol and heuristic evaluations (ILO4)
│   └── testing/                     # Test cases, integration test logs & benchmark data
│
├── tests/                           # System integration & end-to-end testing
│   ├── e2e_latency_test.py          # Vision-to-arm latency & WebRTC stream delay benchmarks
│   └── handoff_simulation_test.py
│
├── docker-compose.yml               # Local orchestration for backend, signaling & vision nodes
├── .gitignore
├── LICENSE
└── README.md                        # Project overview, architecture graphic, setup guide
```