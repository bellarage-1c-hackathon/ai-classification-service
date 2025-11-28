from fastapi import Depends, HTTPException, status
from fastapi.security.http import HTTPAuthorizationCredentials, HTTPBearer

from typing import Optional

from app.config import settings

get_bearer_token = HTTPBearer(auto_error=False)

async def get_token(
    auth: Optional[HTTPAuthorizationCredentials] = Depends(get_bearer_token) 
) -> str:
    if auth is None or not (token := auth.credentials) == settings.TOKEN:
        raise HTTPException(
            detail="permision denied",
            status_code=status.HTTP_401_UNAUTHORIZED
        )
    return token