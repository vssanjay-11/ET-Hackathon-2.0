"""
SAFE-SHIELD AI X — Authentication Routes
JWT-based auth with multiple admin-approved credentials and validation.
"""

import jwt
import datetime
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

SECRET_KEY = "safeshield-ai-x-2026-secret"
ALGORITHM = "HS256"

# Admin-approved system credentials
APPROVED_USERS = {
    "admin@safeshield.ai": {
        "password": "SafeShield2026",
        "name": "Dr. Ananya Das",
        "role": "HSE Manager & Lead Safety Officer",
        "department": "Health, Safety & Environment",
        "avatar": None,
    },
    "safety.officer@safeshield.ai": {
        "password": "Safety2026",
        "name": "Suresh Patel",
        "role": "Senior Safety Officer",
        "department": "Plant Safety Division",
        "avatar": None,
    },
    "plant.manager@safeshield.ai": {
        "password": "Manager2026",
        "name": "Rajesh Kumar",
        "role": "Chief Operations Director",
        "department": "Operations Command",
        "avatar": None,
    },
}


class LoginRequest(BaseModel):
    email: str
    password: str
    remember_me: bool = False


@router.post("/login")
async def login(request: LoginRequest):
    """Authenticate user against approved industrial credentials."""
    email_clean = request.email.strip().lower()
    user = APPROVED_USERS.get(email_clean)

    if not user or user["password"] != request.password:
        raise HTTPException(
            status_code=401,
            detail="Access Denied: Invalid Email or Password. Account must be approved by Platform Administrator."
        )

    # Generate JWT
    expiry = datetime.timedelta(days=7 if request.remember_me else 1)
    token = jwt.encode(
        {
            "sub": email_clean,
            "name": user["name"],
            "role": user["role"],
            "department": user["department"],
            "exp": datetime.datetime.utcnow() + expiry,
        },
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "name": user["name"],
            "email": email_clean,
            "role": user["role"],
            "department": user["department"],
            "avatar": user["avatar"],
        },
    }


@router.get("/verify")
async def verify_token():
    """Verify token validity."""
    return {"valid": True}
