from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional, List

from app.database import get_db
from app.schemas.relance import (
    RelanceCreate,
    RelanceUpdate,
    RelanceRead,
    RelanceListItem,
    RelanceAddLeads,
    RelanceRemoveLeads,
    EnvoiRelanceRead,
    EnvoiRelanceListItem,
    RelanceStats,
    WorkflowRead,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import relance_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/relances", tags=["Relances"])


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_relance(
    request: RelanceCreate,
    client_id: UUID = Query(..., description="Client ID to create relance for"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer une nouvelle relance pour un client
    """
    relance = await relance_service.create_relance(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        nom=request.nom,
        canal=request.canal,
        message_template=request.message_template,
        lead_ids=request.lead_ids,
        date_lancement=request.date_lancement
    )
    return IDResponse(id=relance.id)


@router.get("/", response_model=PaginatedResponse[RelanceListItem])
async def list_relances(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    client_id: Optional[UUID] = Query(None),
    canal: Optional[str] = Query(None),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les relances accessibles par l'utilisateur
    """
    return await relance_service.list_relances(
        db=db,
        user_id=current_user.id,
        client_id=client_id,
        page=page,
        page_size=page_size,
        canal=canal,
        statut=statut
    )


@router.get("/{relance_id}", response_model=RelanceRead)
async def get_relance(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'une relance
    """
    relance = await relance_service.get_relance_by_id(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    if not relance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relance not found or access denied"
        )
    return relance


@router.patch("/{relance_id}", response_model=RelanceRead)
async def update_relance(
    relance_id: UUID,
    request: RelanceUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour une relance
    """
    relance = await relance_service.update_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id,
        nom=request.nom,
        canal=request.canal,
        message_template=request.message_template,
        statut=request.statut,
        date_lancement=request.date_lancement
    )
    if not relance:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relance not found or access denied"
        )
    return relance


@router.delete("/{relance_id}", response_model=MessageResponse)
async def delete_relance(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer une relance
    """
    await relance_service.delete_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Relance deleted successfully",
        detail=f"Relance {relance_id} has been deleted"
    )


@router.post("/{relance_id}/leads/add", response_model=MessageResponse)
async def add_leads_to_relance(
    relance_id: UUID,
    request: RelanceAddLeads,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Ajouter des leads à une relance
    """
    count = await relance_service.add_leads_to_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id,
        lead_ids=request.lead_ids
    )
    return MessageResponse(
        message="Leads added successfully",
        detail=f"{count} leads have been added to the relance"
    )


@router.post("/{relance_id}/leads/remove", response_model=MessageResponse)
async def remove_leads_from_relance(
    relance_id: UUID,
    request: RelanceRemoveLeads,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Retirer des leads d'une relance
    """
    count = await relance_service.remove_leads_from_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id,
        lead_ids=request.lead_ids
    )
    return MessageResponse(
        message="Leads removed successfully",
        detail=f"{count} leads have been removed from the relance"
    )


@router.post("/{relance_id}/launch", response_model=MessageResponse)
async def launch_relance(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lancer une relance (passer de DRAFT/SCHEDULED à RUNNING)
    """
    await relance_service.launch_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Relance launched successfully",
        detail=f"Relance {relance_id} is now running"
    )


@router.post("/{relance_id}/pause", response_model=MessageResponse)
async def pause_relance(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre en pause une relance en cours
    """
    await relance_service.pause_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Relance paused successfully",
        detail=f"Relance {relance_id} has been paused"
    )


@router.post("/{relance_id}/cancel", response_model=MessageResponse)
async def cancel_relance(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Annuler une relance
    """
    await relance_service.cancel_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Relance cancelled successfully",
        detail=f"Relance {relance_id} has been cancelled"
    )


@router.get("/{relance_id}/envois", response_model=PaginatedResponse[EnvoiRelanceListItem])
async def list_envois_relance(
    relance_id: UUID,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister les envois d'une relance
    """
    return await relance_service.list_envois_relance(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id,
        page=page,
        page_size=page_size,
        statut=statut
    )


@router.get("/{relance_id}/envois/{envoi_id}", response_model=EnvoiRelanceRead)
async def get_envoi_relance(
    relance_id: UUID,
    envoi_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'un envoi de relance
    """
    envoi = await relance_service.get_envoi_relance(
        db=db,
        envoi_id=envoi_id,
        user_id=current_user.id
    )
    if not envoi:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Envoi not found or access denied"
        )
    return envoi


@router.get("/{relance_id}/stats", response_model=RelanceStats)
async def get_relance_stats(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les statistiques d'une relance
    """
    stats = await relance_service.get_relance_stats(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    if not stats:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relance not found or access denied"
        )
    return stats


@router.get("/{relance_id}/workflow", response_model=WorkflowRead)
async def get_relance_workflow(
    relance_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir le workflow associé à une relance
    """
    workflow = await relance_service.get_relance_workflow(
        db=db,
        relance_id=relance_id,
        user_id=current_user.id
    )
    if not workflow:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workflow not found"
        )
    return workflow
