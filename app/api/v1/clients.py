from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional

from app.database import get_db
from app.schemas.client import (
    ClientCreate,
    ClientUpdate,
    ClientRead,
    ClientListItem,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import client_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/clients", tags=["Clients"])


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_client(
    request: ClientCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer un nouveau client
    Le client est automatiquement associé à l'équipe de l'utilisateur
    """
    client = await client_service.create_client(
        db=db,
        nom=request.nom,
        email=request.email,
        entreprise=request.entreprise,
        secteur=request.secteur,
        site_web=request.site_web,
        statut=request.statut,
        created_by_id=current_user.id
    )
    return IDResponse(id=client.id)


@router.get("/", response_model=PaginatedResponse[ClientListItem])
async def list_clients(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    search: Optional[str] = Query(None, max_length=100),
    secteur: Optional[str] = Query(None),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister tous les clients accessibles par l'utilisateur
    Filtrage automatique par équipe (multi-tenant)
    """
    return await client_service.list_clients(
        db=db,
        user_id=current_user.id,
        page=page,
        page_size=page_size,
        search=search,
        secteur=secteur,
        statut=statut
    )


@router.get("/{client_id}", response_model=ClientRead)
async def get_client(
    client_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'un client
    """
    client = await client_service.get_client_by_id(
        db=db,
        client_id=client_id,
        user_id=current_user.id
    )
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found or access denied"
        )
    return client


@router.patch("/{client_id}", response_model=ClientRead)
async def update_client(
    client_id: UUID,
    request: ClientUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour un client
    """
    client = await client_service.update_client(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        nom=request.nom,
        email=request.email,
        entreprise=request.entreprise,
        secteur=request.secteur,
        site_web=request.site_web,
        statut=request.statut
    )
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found or access denied"
        )
    return client


@router.delete("/{client_id}", response_model=MessageResponse)
async def delete_client(
    client_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer un client
    """
    await client_service.delete_client(
        db=db,
        client_id=client_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Client deleted successfully",
        detail=f"Client {client_id} has been deleted"
    )


@router.post("/{client_id}/assign-agent", response_model=MessageResponse)
async def assign_agent(
    client_id: UUID,
    agent_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Assigner un agent à un client
    """
    await client_service.assign_agent(
        db=db,
        client_id=client_id,
        agent_id=agent_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Agent assigned successfully",
        detail=f"Agent {agent_id} has been assigned to client {client_id}"
    )


@router.post("/{client_id}/unassign-agent", response_model=MessageResponse)
async def unassign_agent(
    client_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Retirer l'agent assigné d'un client
    """
    await client_service.unassign_agent(
        db=db,
        client_id=client_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Agent unassigned successfully",
        detail=f"Agent has been removed from client {client_id}"
    )
