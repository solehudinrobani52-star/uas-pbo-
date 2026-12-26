from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserBase(BaseModel):
    nama: str = Field(min_length=2, max_length=100)
    email: EmailStr
    no_telepon: str | None = None
    alamat: str | None = None

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    nama: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    no_telepon: str | None = None
    alamat: str | None = None

class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
