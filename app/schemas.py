from pydantic import BaseModel, EmailStr

# Schema for incoming data when a user signs up
class UserCreate(BaseModel):
    email: EmailStr  # Requires pip install 'pydantic[email]'
    password: str

# Schema for data returned after user creation or when viewing profile
class User(BaseModel):
    id: int
    email: EmailStr
    name: str | None = None
    bio: str | None = None

    class Config:
        # This tells Pydantic to read data as if it were a dictionary
        # (even if it's a SQLAlchemy model)
        from_attributes = True

# Schema for incoming data when a user logs in
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Schema for the response after a successful login (the JWT token)
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

# Schema for updating a user's profile
class UserUpdate(BaseModel):
    name: str
    bio: str