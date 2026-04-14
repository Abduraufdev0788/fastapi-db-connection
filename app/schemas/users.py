from pydantic import BaseModel, ConfigDict, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    city: str
    country: str
    phone_number: str
    password: str


class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    city: str | None = None
    country: str | None = None
    phone_number: str | None = None
    password: str | None = None


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    city: str
    country: str
    phone_number: str
    

    model_config = ConfigDict(from_attributes=True)