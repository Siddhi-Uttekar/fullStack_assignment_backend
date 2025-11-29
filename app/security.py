# app/security.py (Add to existing content)

from fastapi.security import OAuth2PasswordBearer
from fastapi import HTTPException, status, Depends
from jose import jwt

# This tells FastAPI to expect a token in the 'Authorization: Bearer <token>' header
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_email_from_token(token: str) -> str:
    """Decodes and validates the JWT token and returns the user's email."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # 1. Decode the token using your secret key
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        # 2. Extract the subject (which we set as the email in the login endpoint)
        email: str = payload.get("sub")

        if email is None:
            raise credentials_exception
        return email

    except JWTError:
        # If decoding fails (e.g., token expired, invalid signature)
        raise credentials_exception

# -----------------
# New Dependency
# -----------------

from sqlalchemy.orm import Session
from .database import get_db
from . import models

def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> models.User:
    """
    Dependency function to verify a token and fetch the corresponding User object.
    It will be used in all protected routes.
    """
    # 1. Get the user email from the token
    email = get_email_from_token(token)

    # 2. Find the user in the database
    user = db.query(models.User).filter(models.User.email == email).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user