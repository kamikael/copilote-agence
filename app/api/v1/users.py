from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional

from app.database import get_db
from app.schemas.user import (
    UserCreate,
    UserUpdate,
    UserRead,
    UserPublic,
    UserPrivate,
    UserProfile,
    UserListItem,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import user_service
from app.utils.security import get_current_user, require_role
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=PaginatedResponse[UserListItem])
async def list_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None, max_length=100),
    role: Optional[str] = Query(None),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister tous les utilisateurs (admin uniquement)
    Supporte pagination, recherche et filtres
    """
    return await user_service.list_users(
        db=db,
        page=page,
        page_size=page_size,
        search=search,
        role=role,
        statut=statut
    )


@router.get("/me", response_model=UserProfile)
async def get_my_profile(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir le profil complet de l'utilisateur connecté
    """
    return await user_service.get_user_profile(db=db, user_id=current_user.id)


@router.get("/{user_id}", response_model=UserPublic)
async def get_user(
    user_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les informations publiques d'un utilisateur
    """
    user = await user_service.get_user_by_id(db=db, user_id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    request: UserCreate,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer un nouvel utilisateur (admin uniquement)
    """
    user = await user_service.create_user(
        db=db,
        full_name=request.full_name,
        email=request.email,
        password=request.password,
        role_global=request.role_global,
        statut=request.statut
    )
    return IDResponse(id=user.id)


@router.patch("/{user_id}", response_model=UserRead)
async def update_user(
    user_id: UUID,
    request: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour un utilisateur
    Les utilisateurs peuvent se mettre à jour eux-mêmes
    Les admins peuvent mettre à jour n'importe qui
    """
    if user_id != current_user.id and current_user.role_global != "OWNER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this user"
        )
    
    user = await user_service.update_user(
        db=db,
        user_id=user_id,
        full_name=request.full_name,
        email=request.email,
        statut=request.statut
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user


@router.delete("/{user_id}", response_model=MessageResponse)
async def delete_user(
    user_id: UUID,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer un utilisateur (admin uniquement)
    """
    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account"
        )
    
    await user_service.delete_user(db=db, user_id=user_id)
    return MessageResponse(
        message="User deleted successfully",
        detail=f"User {user_id} has been deleted"
    )


@router.post("/{user_id}/suspend", response_model=MessageResponse)
async def suspend_user(
    user_id: UUID,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Suspendre un utilisateur (admin uniquement)
    """
    if user_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot suspend your own account"
        )
    
    await user_service.suspend_user(db=db, user_id=user_id)
    return MessageResponse(
        message="User suspended",
        detail=f"User {user_id} has been suspended"
    )


@router.post("/{user_id}/activate", response_model=MessageResponse)
async def activate_user(
    user_id: UUID,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Activer un utilisateur suspendu (admin uniquement)
    """
    await user_service.activate_user(db=db, user_id=user_id)
    return MessageResponse(
        message="User activated",
        detail=f"User {user_id} has been activated"
    )
