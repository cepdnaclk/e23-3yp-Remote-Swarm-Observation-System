"""
Authentication & Role-Based Access Control (RBAC) (CO3060 ILO3 - Security)
Roles:
- Admin: System calibration & configuration
- Researcher: Full teleoperation & target tracking control
- Observer: View-only telemetry & live video feeds
"""
from datetime import datetime, timedelta
from jose import jwt

SECRET_KEY = "temporary_dev_secret_key_change_in_production"
ALGORITHM = "HS256"

def create_access_token(data: dict, expires_delta: timedelta = timedelta(hours=8)):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
