from fastapi import Request, HTTPException
from app.core.constants import SESSION_COOKIE_NAME
from app.utils.jwt import decode_token
from jose import JWTError

def get_current_user(request: Request):
    token = request.cookies.get(SESSION_COOKIE_NAME)
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        print("get_current_user", token)
        payload = decode_token(token)
        user_id = payload.get("id")
        is_active = payload.get("is_active")

        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        if not is_active:
            raise HTTPException(status_code=401, detail="Inactive user")
        
        return payload

    except Exception as e:
        print(e)
        raise HTTPException(status_code=401, detail="Invalid token")