from typing import Optional

from fastapi import Depends, Header, HTTPException, status
from config import Config


def _validate_token(token: Optional[str]) -> None:
    if token is None:
        return

    if token != "dev-token":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")


def auth_dependency(authorization: Optional[str] = Header(default=None, alias="Authorization")):
    token = None
    if authorization and authorization.startswith("Bearer "):
        token = authorization.split(" ", 1)[1]
    _validate_token(token)


def admin_required(admin_key: Optional[str] = Header(default=None, alias="X-Admin-Key")):
    configured = (Config.ADMIN_API_KEY or "").strip()
    if not configured:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Admin key not configured")
    if not admin_key or admin_key.strip() != configured:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin key")


