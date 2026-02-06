from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional, List

from app.database import get_db
from app.schemas.lead import (
    LeadCreate,
    LeadUpdate,
    LeadRead,
    LeadListItem,
    LeadEventCreate,
    LeadEventRead,
    LeadEnrichRequest,
    LeadScoreUpdate,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse, BulkDeleteRequest, BulkOperationResponse
from app.services import lead_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/leads", tags=["Leads"])


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_lead(
    request: LeadCreate,
    client_id: UUID = Query(..., description="Client ID to associate the lead with"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer un nouveau lead pour un client
    """
    lead = await lead_service.create_lead(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        message=request.message,
        company=request.company,
        website=request.website,
        sector=request.sector,
        company_size=request.company_size,
        budget_range=request.budget_range,
        source=request.source,
        status=request.status
    )
    return IDResponse(id=lead.id)


@router.get("/", response_model=PaginatedResponse[LeadListItem])
async def list_leads(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    client_id: Optional[UUID] = Query(None),
    search: Optional[str] = Query(None, max_length=100),
    status: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    min_score: Optional[int] = Query(None, ge=0, le=100),
    max_score: Optional[int] = Query(None, ge=0, le=100),
    intent: Optional[str] = Query(None),
    enriched: Optional[bool] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister tous les leads accessibles par l'utilisateur
    Filtrage automatique par équipe (multi-tenant)
    """
    return await lead_service.list_leads(
        db=db,
        user_id=current_user.id,
        client_id=client_id,
        page=page,
        page_size=page_size,
        search=search,
        status=status,
        source=source,
        min_score=min_score,
        max_score=max_score,
        intent=intent,
        enriched=enriched
    )


@router.get("/{lead_id}", response_model=LeadRead)
async def get_lead(
    lead_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'un lead
    """
    lead = await lead_service.get_lead_by_id(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id
    )
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lead not found or access denied"
        )
    return lead


@router.patch("/{lead_id}", response_model=LeadRead)
async def update_lead(
    lead_id: UUID,
    request: LeadUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour un lead
    """
    lead = await lead_service.update_lead(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id,
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        message=request.message,
        company=request.company,
        website=request.website,
        sector=request.sector,
        company_size=request.company_size,
        budget_range=request.budget_range,
        source=request.source,
        status=request.status,
        score=request.score,
        intent=request.intent
    )
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lead not found or access denied"
        )
    return lead


@router.delete("/{lead_id}", response_model=MessageResponse)
async def delete_lead(
    lead_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer un lead
    """
    await lead_service.delete_lead(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Lead deleted successfully",
        detail=f"Lead {lead_id} has been deleted"
    )


@router.post("/bulk-delete", response_model=BulkOperationResponse)
async def bulk_delete_leads(
    request: BulkDeleteRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer plusieurs leads en masse
    """
    return await lead_service.bulk_delete_leads(
        db=db,
        lead_ids=request.ids,
        user_id=current_user.id
    )


@router.post("/{lead_id}/events", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_lead_event(
    lead_id: UUID,
    request: LeadEventCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Ajouter un événement à l'historique d'un lead
    """
    event = await lead_service.create_lead_event(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id,
        event_type=request.event_type,
        description=request.description,
        metadata=request.metadata
    )
    return IDResponse(id=event.id)


@router.get("/{lead_id}/events", response_model=List[LeadEventRead])
async def get_lead_events(
    lead_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir l'historique complet d'un lead
    """
    return await lead_service.get_lead_events(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id
    )


@router.post("/{lead_id}/enrich", response_model=MessageResponse)
async def enrich_lead(
    lead_id: UUID,
    request: LeadEnrichRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Enrichir un lead avec des données externes
    """
    await lead_service.enrich_lead(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id,
        force=request.force
    )
    return MessageResponse(
        message="Lead enrichment initiated",
        detail=f"Lead {lead_id} is being enriched"
    )


@router.post("/{lead_id}/score", response_model=LeadRead)
async def update_lead_score(
    lead_id: UUID,
    request: LeadScoreUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour le score et l'intention d'un lead
    """
    lead = await lead_service.update_lead_score(
        db=db,
        lead_id=lead_id,
        user_id=current_user.id,
        score=request.score,
        intent=request.intent
    )
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lead not found or access denied"
        )
    return lead


@router.post("/import", response_model=BulkOperationResponse, status_code=status.HTTP_201_CREATED)
async def import_leads(
    client_id: UUID = Query(..., description="Client ID to import leads for"),
    leads: List[LeadCreate] = ...,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Importer plusieurs leads en masse
    """
    return await lead_service.import_leads(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        leads_data=leads
    )


@router.get("/stats/summary", response_model=dict)
async def get_leads_summary(
    client_id: Optional[UUID] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir un résumé statistique des leads
    """
    return await lead_service.get_leads_summary(
        db=db,
        user_id=current_user.id,
        client_id=client_id
    )
