from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.schemas import OrderOut, ProductOut, UserCreate, UserOut, Token
from app.models import Order, Product, User
from app.auth import login_for_token
from app.permissions import get_current_user, can_manage_user
from app.rbac import require_role, require_min_role
from app.crud import (
    create_user,
    update_username,
    reset_password,
    delete_user,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Role-Based User Management API")


# AUTH
@app.post("/auth/login", response_model=Token)
def login_route(token=Depends(login_for_token)):
    return token


@app.get("/me", response_model=UserOut)
def me_route(current: User = Depends(get_current_user)):
    return current


# USER MANAGEMENT
@app.post(
    "/users/create",
    response_model=UserOut,
    dependencies=[Depends(require_min_role(2))]  # L1 & L2 can create
)
def create_new_user(
    data: UserCreate,
    db: Session = Depends(get_db),
    current: User = Depends(get_current_user)
):
    try:
        return create_user(db, current, data.username, data.password, data.role_id)
    except Exception as e:
        raise HTTPException(403, str(e))


@app.get(
    "/users",
    response_model=list[UserOut],
    dependencies=[Depends(require_role("L1"))]
)
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@app.patch("/users/{user_id}/reset-password")
def reset_user_password(
    user_id: int,
    new_password: str,
    db: Session = Depends(get_db),
    target: User = Depends(can_manage_user)
):
    reset_password(db, target, new_password)
    return {"message": f"Password updated for {target.username}"}


@app.patch("/users/{user_id}/update", response_model=UserOut)
def update_user(
    user_id: int,
    new_username: str,
    db: Session = Depends(get_db),
    target: User = Depends(can_manage_user)
):
    return update_username(db, target, new_username)


@app.delete("/users/{user_id}")
def delete_user_route(
    user_id: int,
    db: Session = Depends(get_db),
    target: User = Depends(can_manage_user)
):
    delete_user(db, target)
    return {"message": "User deleted"}

@app.get(
    "/products",
    response_model=list[ProductOut],
    dependencies=[Depends(require_min_role(2))]  # L1 + L2 allowed
)
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@app.get(
    "/orders",
    response_model=list[OrderOut],
    dependencies=[Depends(require_role("L1"))]  # Only L1
)
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()
