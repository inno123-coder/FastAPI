# schema.py

from pydantic import BaseModel, EmailStr

class ProductCreate(BaseModel):
    name : str
    price : float
    quantity : int = 1
    description : str | None = None


class ProductUpdate(BaseModel):
    name : str | None = None
    price : float | None = None
    quantity : int | None = None
    description : str | None = None


class ProductResponse(ProductCreate):
    id : int
    model_config = {"from_attributes": True}

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr

    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token : str
    token_type : str

    