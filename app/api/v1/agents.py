from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional, List

from app.database import get_db
from app.schemas.automation import (
    AgentCreate,
    AgentUpdate,
    AgentRead,
    AgentListItem,
    AgentAssignClient,
    AgentUnassignClient,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import automation_service
from app.utils.security import get_current_user, require_role
from app.models.user import User

router = APIRouter(prefix="/agents", tags=["Agents"])


@router.post("/", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_agent(
    request: AgentCreate,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer un nouvel agent (admin uniquement)
    """
    agent = await automation_service.create_agent(
        db=db,
        user_id=request.user_id,
        role=request.role
    )
    return IDResponse(id=agent.id)


@router.get("/", response_model=PaginatedResponse[AgentListItem])
async def list_agents(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    role: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister tous les agents de l'équipe
    """
    return await automation_service.list_agents(
        db=db,
        user_id=current_user.id,
        page=page,
        page_size=page_size,
        role=role
    )


@router.get("/{agent_id}", response_model=AgentRead)
async def get_agent(
    agent_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'un agent
    """
    agent = await automation_service.get_agent_by_id(
        db=db,
        agent_id=agent_id,
        user_id=current_user.id
    )
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found or access denied"
        )
    return agent


@router.patch("/{agent_id}", response_model=AgentRead)
async def update_agent(
    agent_id: UUID,
    request: AgentUpdate,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour le rôle d'un agent (admin uniquement)
    """
    agent = await automation_service.update_agent(
        db=db,
        agent_id=agent_id,
        role=request.role
    )
    if not agent:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agent not found"
        )
    return agent


@router.delete("/{agent_id}", response_model=MessageResponse)
async def delete_agent(
    agent_id: UUID,
    current_user: User = Depends(require_role(["OWNER"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer un agent (admin uniquement)
    """
    await automation_service.delete_agent(db=db, agent_id=agent_id)
    return MessageResponse(
        message="Agent deleted successfully",
        detail=f"Agent {agent_id} has been deleted"
    )


@router.post("/{agent_id}/assign-client", response_model=MessageResponse)
async def assign_client_to_agent(
    agent_id: UUID,
    request: AgentAssignClient,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Assigner un client à un agent
    """
    await automation_service.assign_client_to_agent(
        db=db,
        agent_id=agent_id,
        client_id=request.client_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Client assigned successfully",
        detail=f"Client {request.client_id} has been assigned to agent {agent_id}"
    )


@router.post("/{agent_id}/unassign-client", response_model=MessageResponse)
async def unassign_client_from_agent(
    agent_id: UUID,
    request: AgentUnassignClient,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Retirer un client d'un agent
    """
    await automation_service.unassign_client_from_agent(
        db=db,
        agent_id=agent_id,
        client_id=request.client_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Client unassigned successfully",
        detail=f"Client {request.client_id} has been removed from agent {agent_id}"
    )


@router.get("/{agent_id}/clients", response_model=List[dict])
async def get_agent_clients(
    agent_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister tous les clients assignés à un agent
    """
    return await automation_service.get_agent_clients(
        db=db,
        agent_id=agent_id,
        user_id=current_user.id
    )
