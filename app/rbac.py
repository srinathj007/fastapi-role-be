from fastapi import Depends, HTTPException
from app.permissions import get_current_user

def require_role(role_name: str):
    def wrapper(current_user = Depends(get_current_user)):
        if current_user.role.role_name != role_name:
            raise HTTPException(403, f"Must be {role_name}")
        return current_user
    return wrapper


def require_min_role(min_role_level: int):
    def wrapper(current_user = Depends(get_current_user)):
        if current_user.role.role_level > min_role_level:
            raise HTTPException(403, "Insufficient role")
        return current_user
    return wrapper
