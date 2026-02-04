# app/api/v1/auth.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    RefreshTokenRequest,
    TokenResponse,
    PasswordResetRequest,
    PasswordResetConfirm,
)
from app.services.auth_service import AuthService
from app.utils.security import get_current_user
from app.schemas.user import UserPrivate

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
)
async def login(
    payload: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Authentifie un utilisateur et retourne :
    - access_token
    - refresh_token
    - informations utilisateur (privées)
    """
    result = await AuthService.login(
        db=db,
        email=payload.email,
        password=payload.password,
        ip_address=payload.ip_address,
        user_agent=payload.user_agent,
    )

    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiants invalides",
        )

    return result


@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
)
async def refresh_token(
    payload: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Génère un nouveau access token à partir d’un refresh token valide.
    """
    tokens = await AuthService.refresh_token(
        db=db,
        refresh_token=payload.refresh_token,
    )

    if not tokens:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token invalide ou expiré",
        )

    return tokens


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def logout(
    current_user: UserPrivate = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Révoque la session courante (logout device courant).
    """
    await AuthService.logout(
        db=db,
        user_id=current_user.id,
    )
    return None


@router.post(
    "/logout-all",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def logout_all_devices(
    current_user: UserPrivate = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Révoque toutes les sessions actives de l’utilisateur.
    """
    await AuthService.logout_all(
        db=db,
        user_id=current_user.id,
    )
    return None


@router.post(
    "/password-reset",
    status_code=status.HTTP_202_ACCEPTED,
)
async def request_password_reset(
    payload: PasswordResetRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Envoie un email de réinitialisation de mot de passe.
    Toujours retourner 202 pour éviter l’énumération d’emails.
    """
    await AuthService.request_password_reset(
        db=db,
        email=payload.email,
    )
    return {"message": "Si l’email existe, un lien a été envoyé"}


@router.post(
    "/password-reset/confirm",
    status_code=status.HTTP_200_OK,
)
async def confirm_password_reset(
    payload: PasswordResetConfirm,
    db: AsyncSession = Depends(get_db),
):
    """
    Confirme la réinitialisation du mot de passe via token one-time.
    """
    success = await AuthService.confirm_password_reset(
        db=db,
        token=payload.token,
        new_password=payload.new_password,
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Token invalide ou expiré",
        )

    return {"message": "Mot de passe mis à jour avec succès"}
