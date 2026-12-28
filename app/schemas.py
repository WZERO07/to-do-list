from pydantic import BaseModel, ConfigDict, EmailStr, Field


class Message(BaseModel):
    message: str = Field

class UserSchema(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(min_length=4, max_length=20)

class UserPublicSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str 
    email: EmailStr


class UserList(BaseModel):
    users: list[UserPublicSchema]