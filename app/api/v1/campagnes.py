from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional

from app.database import get_db
from app.schemas.campagne import (
    CampagneCreate,
    CampagneUpdate,
    CampagneRead,
    CampagneListItem,
    CampagneStats,
    DonneePlateformeRead,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import campagne_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/campagnes", tags=["Campagnes"])


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_campagne(
    request: CampagneCreate,
    client_id: UUID = Query(..., description="Client ID to create campagne for"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer une nouvelle campagne pour un client
    """
    campagne = await campagne_service.create_campagne(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        nom=request.nom,
        canal=request.canal,
        budget=request.budget,
        date_debut=request.date_debut,
        date_fin=request.date_fin,
        statut=request.statut,
        compte_plateforme_id=request.compte_plateforme_id
    )
    return IDResponse(id=campagne.id)


@router.get("/", response_model=PaginatedResponse[CampagneListItem])
async def list_campagnes(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    client_id: Optional[UUID] = Query(None),
    canal: Optional[str] = Query(None),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les campagnes accessibles par l'utilisateur
    """
    return await campagne_service.list_campagnes(
        db=db,
        user_id=current_user.id,
        client_id=client_id,
        page=page,
        page_size=page_size,
        canal=canal,
        statut=statut
    )


@router.get("/{campagne_id}", response_model=CampagneRead)
async def get_campagne(
    campagne_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'une campagne
    """
    campagne = await campagne_service.get_campagne_by_id(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id
    )
    if not campagne:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Campagne not found or access denied"
        )
    return campagne


@router.patch("/{campagne_id}", response_model=CampagneRead)
async def update_campagne(
    campagne_id: UUID,
    request: CampagneUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour une campagne
    """
    campagne = await campagne_service.update_campagne(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id,
        nom=request.nom,
        canal=request.canal,
        budget=request.budget,
        date_debut=request.date_debut,
        date_fin=request.date_fin,
        statut=request.statut
    )
    if not campagne:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Campagne not found or access denied"
        )
    return campagne


@router.delete("/{campagne_id}", response_model=MessageResponse)
async def delete_campagne(
    campagne_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer une campagne
    """
    await campagne_service.delete_campagne(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Campagne deleted successfully",
        detail=f"Campagne {campagne_id} has been deleted"
    )


@router.get("/{campagne_id}/stats", response_model=CampagneStats)
async def get_campagne_stats(
    campagne_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les statistiques d'une campagne
    """
    stats = await campagne_service.get_campagne_stats(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id
    )
    if not stats:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Campagne not found or access denied"
        )
    return stats


@router.post("/{campagne_id}/activate", response_model=MessageResponse)
async def activate_campagne(
    campagne_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Activer une campagne
    """
    await campagne_service.activate_campagne(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Campagne activated successfully",
        detail=f"Campagne {campagne_id} is now active"
    )


@router.post("/{campagne_id}/pause", response_model=MessageResponse)
async def pause_campagne(
    campagne_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre en pause une campagne
    """
    await campagne_service.pause_campagne(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Campagne paused successfully",
        detail=f"Campagne {campagne_id} has been paused"
    )


@router.post("/{campagne_id}/complete", response_model=MessageResponse)
async def complete_campagne(
    campagne_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Marquer une campagne comme terminée
    """
    await campagne_service.complete_campagne(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Campagne completed successfully",
        detail=f"Campagne {campagne_id} has been completed"
    )


@router.get("/{campagne_id}/donnees", response_model=PaginatedResponse[DonneePlateformeRead])
async def get_campagne_donnees(
    campagne_id: UUID,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    type: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les données plateforme liées à une campagne
    """
    return await campagne_service.get_campagne_donnees(
        db=db,
        campagne_id=campagne_id,
        user_id=current_user.id,
        page=page,
        page_size=page_size,
        type=type
    )
