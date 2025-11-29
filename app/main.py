from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from datetime import timedelta

from .database import get_db
from . import models, schemas, security

# -----------------
# 1. APPLICATION SETUP
# -----------------
app = FastAPI()

# Defines hashing algorithm
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    """Hashes the plain text password."""
    return pwd_context.hash(password)

# -----------------
# 2. ENDPOINT: SIGNUP
# -----------------
@app.post("/auth/signup", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):

    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    hashed_password = hash_password(user.password)

    new_user = models.User(
        email=user.email,
        password_hash=hashed_password,
        name="",
        bio=""
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

# -----------------
# 3. ENDPOINT: LOGIN
# -----------------
@app.post("/auth/login", response_model=schemas.Token)
def login_for_access_token(
    user_data: schemas.UserLogin,
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == user_data.email).first()

    if not user or not security.verify_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=security.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = security.create_access_token(
        data={"sub": user.email},
        expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}

# -----------------
# 4. PROTECTED ENDPOINT: VIEW PROFILE
# -----------------
@app.get("/profile/me", response_model=schemas.User)
def read_current_user(
    current_user: models.User = Depends(security.get_current_user)
):
    """
    Retrieve the profile details of the currently authenticated user.
    """
    return current_user

# -----------------
# 5. PROTECTED ENDPOINT: UPDATE PROFILE
# -----------------
@app.put("/profile/me", response_model=schemas.User)
def update_current_user(
    user_update: schemas.UserUpdate,
    current_user: models.User = Depends(security.get_current_user),
    db: Session = Depends(get_db),
):
    """
    Update the name and bio of the currently authenticated user.
    """
    current_user.name = user_update.name
    current_user.bio = user_update.bio

    db.commit()
    db.refresh(current_user)

    return current_user