from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.auth import (
    RefreshTokenRequest,
    LoginRequest,
    TokenResponse,
    RefreshTokenRequest,
    PasswordResetRequest,
    PasswordResetConfirm,
    PasswordChangeRequest,
    UserSessionRead,
    LogoutRequest,  
    RegisterRequest
)
from app.schemas.common import MessageResponse
from app.services import auth_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(
    request: RegisterRequest,
    req: Request,
    db: AsyncSession = Depends(get_db)
): 
    """
    Enregistrement d'un nouvel utilisateur
    """
    ip_address = req.client.host if req.client else None
    user_agent = req.headers.get("User-Agent") if req else None
    return await auth_service.register_user(
        db=db,
        full_name=request.full_name,
        email=request.email,
        password=request.password,
        ip_address=ip_address,
        user_agent=user_agent
    )



@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
async def login(
    request: LoginRequest,
    req: Request,
    db: AsyncSession = Depends(get_db)
):
    """
    Authentification utilisateur
    """
    ip_address = request.ip_address or (req.client.host if req.client else None)
    user_agent = request.user_agent or req.headers.get("user-agent")
    
    return await auth_service.authenticate_user(
        db=db,
        email=request.email,
        password=request.password,
        ip_address=request.ip_address,
        user_agent=request.user_agent
    )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    request: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Renouveler l'access token avec le refresh token
    """
    return await auth_service.refresh_access_token(
        db=db,
        refresh_token=request.refresh_token
    )


@router.post("/logout", response_model=MessageResponse)
async def logout(
    request: LogoutRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Déconnecter l'utilisateur (invalider sessions)
    """
    await auth_service.logout_user(
        db=db,
        user_id=current_user.id,
        logout_all=request.logout_all,
        session_id=request.session_id
    )
    return MessageResponse(
        message="Logged out successfully",
        detail="All sessions revoked" if request.logout_all else "Session revoked"
    )


@router.get("/sessions", response_model=List[UserSessionRead])
async def list_sessions(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les sessions actives de l'utilisateur
    """
    return await auth_service.get_user_sessions(db=db, user_id=current_user.id)


@router.post("/password-reset", response_model=MessageResponse)
async def request_password_reset(
    request: PasswordResetRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Demander un lien de réinitialisation de mot de passe
    """
    await auth_service.request_password_reset(db=db, email=request.email)
    return MessageResponse(
        message="Password reset requested",
        detail="If the email exists, a reset link has been sent"
    )


@router.post("/password-reset/confirm", response_model=MessageResponse)
async def confirm_password_reset(
    request: PasswordResetConfirm,
    db: AsyncSession = Depends(get_db)
):
    """
    Confirmer la réinitialisation avec le token et le nouveau mot de passe
    """
    await auth_service.confirm_password_reset(
        db=db,
        token=request.token,
        new_password=request.new_password
    )
    return MessageResponse(
        message="Password reset successful",
        detail="You can now login with your new password"
    )


@router.post("/password-change", response_model=MessageResponse)
async def change_password(
    request: PasswordChangeRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Changer le mot de passe (utilisateur authentifié)
    """
    await auth_service.change_password(
        db=db,
        user_id=current_user.id,
        current_password=request.current_password,
        new_password=request.new_password
    )
    return MessageResponse(
        message="Password changed successfully",
        detail="Your password has been updated"
    )


@router.get("/me", response_model=dict)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Obtenir les informations de l'utilisateur connecté
    """
    return {
        "id": current_user.id,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "role_global": current_user.role_global,
        "statut": current_user.statut,
        "created_at": current_user.created_at
    }

