# API Specification

## REST Endpoints
- `GET /api/health`: Health status of all distributed nodes.
- `POST /api/auth/login`: Authenticate operator and acquire JWT token.
- `GET /api/robots`: List currently detected active swarm robots.
- `POST /api/tracking/target`: Assign target robot ID for observation.

## WebSocket Channels
- `/ws/telemetry`: Real-time robot coordinates, arm joint states, and active zone status.
- `/ws/teleoperation`: Manual Cartesian / Joint velocity commands from operator UI.
