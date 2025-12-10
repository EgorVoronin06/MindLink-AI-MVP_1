import secrets
from datetime import datetime, timedelta
from typing import Any, Dict

import jwt

from app.core.config import get_settings


def create_anonymous_token() -> str:
    settings = get_settings()
    payload: Dict[str, Any] = {
        "sub": "anonymous",
        "exp": datetime.utcnow() + timedelta(hours=12),
        "nonce": secrets.token_hex(8),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


