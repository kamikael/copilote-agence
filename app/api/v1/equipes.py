from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional, List

from app.database import get_db
from app.schemas.equipe import (
    EquipeCreate,
    EquipeUpdate,
    EquipeRead,
    EquipeDetail,
    EquipeMember,
    DemandeEquipeCreate,
    DemandeEquipeUpdate,
    DemandeEquipeRead,
    EquipeRemoveMember,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import equipe_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/equipes", tags=["Equipes"])


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_equipe(
    request: EquipeCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer une nouvelle équipe
    L'utilisateur connecté devient automatiquement le propriétaire
    """
    equipe = await equipe_service.create_equipe(
        db=db,
        nom=request.nom,
        owner_id=current_user.id
    )
    return IDResponse(id=equipe.id)


@router.get("/", response_model=PaginatedResponse[EquipeRead])
async def list_equipes(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None, max_length=100),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les équipes accessibles par l'utilisateur
    """
    return await equipe_service.list_equipes(
        db=db,
        user_id=current_user.id,
        page=page,
        page_size=page_size,
        search=search
    )


@router.get("/my", response_model=EquipeDetail)
async def get_my_equipe(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir l'équipe de l'utilisateur connecté
    """
    equipe = await equipe_service.get_user_equipe(db=db, user_id=current_user.id)
    if not equipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You are not part of any team"
        )
    return equipe


@router.get("/{equipe_id}", response_model=EquipeDetail)
async def get_equipe(
    equipe_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'une équipe avec ses membres
    """
    equipe = await equipe_service.get_equipe_detail(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id
    )
    if not equipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found or access denied"
        )
    return equipe


@router.patch("/{equipe_id}", response_model=EquipeRead)
async def update_equipe(
    equipe_id: UUID,
    request: EquipeUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour une équipe (propriétaire uniquement)
    """
    equipe = await equipe_service.update_equipe(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id,
        nom=request.nom
    )
    if not equipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found or you are not the owner"
        )
    return equipe


@router.delete("/{equipe_id}", response_model=MessageResponse)
async def delete_equipe(
    equipe_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer une équipe (propriétaire uniquement)
    """
    await equipe_service.delete_equipe(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Team deleted successfully",
        detail=f"Team {equipe_id} has been deleted"
    )


@router.post("/{equipe_id}/invite", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def invite_member(
    equipe_id: UUID,
    request: DemandeEquipeCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Inviter un utilisateur à rejoindre l'équipe (propriétaire uniquement)
    """
    if not request.user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="user_id is required for invitations"
        )
    
    demande = await equipe_service.create_invitation(
        db=db,
        equipe_id=equipe_id,
        user_id=request.user_id,
        invited_by=current_user.id
    )
    return IDResponse(id=demande.id)


@router.post("/{equipe_id}/join", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def request_to_join(
    equipe_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Demander à rejoindre une équipe
    """
    demande = await equipe_service.create_join_request(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id
    )
    return IDResponse(id=demande.id)


@router.get("/{equipe_id}/invitations", response_model=List[DemandeEquipeRead])
async def list_invitations(
    equipe_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister les invitations envoyées par l'équipe (propriétaire uniquement)
    """
    return await equipe_service.list_team_invitations(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id
    )


@router.get("/{equipe_id}/requests", response_model=List[DemandeEquipeRead])
async def list_join_requests(
    equipe_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister les demandes reçues pour rejoindre l'équipe (propriétaire uniquement)
    """
    return await equipe_service.list_join_requests(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id
    )


@router.get("/my/invitations", response_model=List[DemandeEquipeRead])
async def get_my_invitations(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister les invitations reçues par l'utilisateur connecté
    """
    return await equipe_service.list_user_invitations(
        db=db,
        user_id=current_user.id
    )


@router.post("/invitations/{demande_id}/respond", response_model=MessageResponse)
async def respond_to_invitation(
    demande_id: UUID,
    request: DemandeEquipeUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Répondre à une invitation (accepter ou refuser)
    """
    await equipe_service.respond_to_invitation(
        db=db,
        demande_id=demande_id,
        user_id=current_user.id,
        statut=request.statut
    )
    return MessageResponse(
        message="Response recorded",
        detail=f"Invitation {request.statut.lower()}"
    )


@router.post("/requests/{demande_id}/respond", response_model=MessageResponse)
async def respond_to_join_request(
    demande_id: UUID,
    request: DemandeEquipeUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Répondre à une demande de rejoindre l'équipe (propriétaire uniquement)
    """
    await equipe_service.respond_to_join_request(
        db=db,
        demande_id=demande_id,
        owner_id=current_user.id,
        statut=request.statut
    )
    return MessageResponse(
        message="Response recorded",
        detail=f"Join request {request.statut.lower()}"
    )


@router.post("/{equipe_id}/members/remove", response_model=MessageResponse)
async def remove_member(
    equipe_id: UUID,
    request: EquipeRemoveMember,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Retirer un membre de l'équipe (propriétaire uniquement)
    """
    await equipe_service.remove_member(
        db=db,
        equipe_id=equipe_id,
        user_id=request.user_id,
        owner_id=current_user.id
    )
    return MessageResponse(
        message="Member removed",
        detail=f"User {request.user_id} has been removed from the team"
    )


@router.post("/{equipe_id}/leave", response_model=MessageResponse)
async def leave_equipe(
    equipe_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Quitter une équipe (membres uniquement, pas le propriétaire)
    """
    await equipe_service.leave_equipe(
        db=db,
        equipe_id=equipe_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Team left successfully",
        detail=f"You have left the team"
    )   