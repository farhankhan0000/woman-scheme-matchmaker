import os
import jwt
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from backend.models import User
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY is missing from .env")

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"],
                           deprecated="auto")


async def verify_user(user_name: str, user_password: str, db: AsyncSession):
    result = await db.execute(select(User).where(User.user_name == user_name))
    user = result.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid Username or Password")
    password_verify = pwd_context.verify(user_password, user.password)
    if not password_verify:
        raise HTTPException(status_code=401, detail="Invalid Username or Password")
    return user

def create_access_token(user_id: int):
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub" : str(user_id),
        "iat" : now,
        "exp" : expire
    }

    token = jwt.encode(payload, SECRET_KEY, ALGORITHM)

    return token
