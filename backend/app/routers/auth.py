from fastapi import APIRouter
from app.schemas import AuthRequest, AuthVerifyRequest, TokenResponse
from app.utils.security import create_access_token, create_refresh_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/request-otp")
async def request_otp(payload: AuthRequest):
    return {"status": "sent", "channel": "email" if payload.email else "phone"}


@router.post("/verify", response_model=TokenResponse)
async def verify_otp(payload: AuthVerifyRequest):
    subject = payload.email or payload.phone or "anonymous"
    return TokenResponse(
        access_token=create_access_token(subject),
        refresh_token=create_refresh_token(subject),
    )
