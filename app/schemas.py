from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str
    role_id: int


class UserOut(BaseModel):
    id: int
    username: str
    role_id: int
    parent_id: int | None

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: int | None = None

class ProductOut(BaseModel):
    id: int
    name: str
    price: float
    class Config:
        orm_mode = True


class OrderOut(BaseModel):
    id: int
    product_id: int
    quantity: int
    class Config:
        orm_mode = True
