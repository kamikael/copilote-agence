from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional, List

from app.database import get_db
from app.schemas.automation import (
    AutomationToggleCreate,
    AutomationToggleUpdate,
    AutomationToggleRead,
    AutomationToggleListItem,
    RegleRoutageCreate,
    RegleRoutageUpdate,
    RegleRoutageRead,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import automation_service
from app.utils.security import get_current_user, require_role
from app.models.user import User

router = APIRouter(prefix="/automations", tags=["Automations"])


@router.post("/toggles", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_automation_toggle(
    request: AutomationToggleCreate,
    client_id: UUID = Query(..., description="Client ID to create toggle for"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer une nouvelle automation toggle pour un client
    """
    toggle = await automation_service.create_automation_toggle(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        name=request.name,
        description=request.description,
        enabled=request.enabled
    )
    return IDResponse(id=toggle.id)


@router.get("/toggles", response_model=PaginatedResponse[AutomationToggleListItem])
async def list_automation_toggles(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    client_id: Optional[UUID] = Query(None),
    enabled: Optional[bool] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les automation toggles accessibles
    """
    return await automation_service.list_automation_toggles(
        db=db,
        user_id=current_user.id,
        client_id=client_id,
        page=page,
        page_size=page_size,
        enabled=enabled
    )


@router.get("/toggles/{toggle_id}", response_model=AutomationToggleRead)
async def get_automation_toggle(
    toggle_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'une automation toggle
    """
    toggle = await automation_service.get_automation_toggle_by_id(
        db=db,
        toggle_id=toggle_id,
        user_id=current_user.id
    )
    if not toggle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Automation toggle not found or access denied"
        )
    return toggle


@router.patch("/toggles/{toggle_id}", response_model=AutomationToggleRead)
async def update_automation_toggle(
    toggle_id: UUID,
    request: AutomationToggleUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour une automation toggle
    """
    toggle = await automation_service.update_automation_toggle(
        db=db,
        toggle_id=toggle_id,
        user_id=current_user.id,
        name=request.name,
        description=request.description,
        enabled=request.enabled
    )
    if not toggle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Automation toggle not found or access denied"
        )
    return toggle


@router.delete("/toggles/{toggle_id}", response_model=MessageResponse)
async def delete_automation_toggle(
    toggle_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer une automation toggle
    """
    await automation_service.delete_automation_toggle(
        db=db,
        toggle_id=toggle_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Automation toggle deleted successfully",
        detail=f"Toggle {toggle_id} has been deleted"
    )


@router.post("/toggles/{toggle_id}/enable", response_model=MessageResponse)
async def enable_automation_toggle(
    toggle_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Activer une automation toggle
    """
    await automation_service.enable_automation_toggle(
        db=db,
        toggle_id=toggle_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Automation enabled successfully",
        detail=f"Toggle {toggle_id} is now enabled"
    )


@router.post("/toggles/{toggle_id}/disable", response_model=MessageResponse)
async def disable_automation_toggle(
    toggle_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Désactiver une automation toggle
    """
    await automation_service.disable_automation_toggle(
        db=db,
        toggle_id=toggle_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Automation disabled successfully",
        detail=f"Toggle {toggle_id} is now disabled"
    )


@router.post("/routing-rules", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_routing_rule(
    request: RegleRoutageCreate,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer une nouvelle règle de routage (admin/owner uniquement)
    """
    rule = await automation_service.create_routing_rule(
        db=db,
        user_id=current_user.id,
        name=request.name,
        min_score=request.min_score,
        max_score=request.max_score,
        agent_id=request.agent_id,
        active=request.active
    )
    return IDResponse(id=rule.id)


@router.get("/routing-rules", response_model=PaginatedResponse[RegleRoutageRead])
async def list_routing_rules(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    active: Optional[bool] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les règles de routage
    """
    return await automation_service.list_routing_rules(
        db=db,
        user_id=current_user.id,
        page=page,
        page_size=page_size,
        active=active
    )


@router.get("/routing-rules/{rule_id}", response_model=RegleRoutageRead)
async def get_routing_rule(
    rule_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'une règle de routage
    """
    rule = await automation_service.get_routing_rule_by_id(
        db=db,
        rule_id=rule_id,
        user_id=current_user.id
    )
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Routing rule not found or access denied"
        )
    return rule


@router.patch("/routing-rules/{rule_id}", response_model=RegleRoutageRead)
async def update_routing_rule(
    rule_id: UUID,
    request: RegleRoutageUpdate,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour une règle de routage (admin/owner uniquement)
    """
    rule = await automation_service.update_routing_rule(
        db=db,
        rule_id=rule_id,
        user_id=current_user.id,
        name=request.name,
        min_score=request.min_score,
        max_score=request.max_score,
        agent_id=request.agent_id,
        active=request.active
    )
    if not rule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Routing rule not found or access denied"
        )
    return rule


@router.delete("/routing-rules/{rule_id}", response_model=MessageResponse)
async def delete_routing_rule(
    rule_id: UUID,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Supprimer une règle de routage (admin/owner uniquement)
    """
    await automation_service.delete_routing_rule(
        db=db,
        rule_id=rule_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Routing rule deleted successfully",
        detail=f"Rule {rule_id} has been deleted"
    )


@router.post("/routing-rules/{rule_id}/activate", response_model=MessageResponse)
async def activate_routing_rule(
    rule_id: UUID,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Activer une règle de routage (admin/owner uniquement)
    """
    await automation_service.activate_routing_rule(
        db=db,
        rule_id=rule_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Routing rule activated successfully",
        detail=f"Rule {rule_id} is now active"
    )


@router.post("/routing-rules/{rule_id}/deactivate", response_model=MessageResponse)
async def deactivate_routing_rule(
    rule_id: UUID,
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Désactiver une règle de routage (admin/owner uniquement)
    """
    await automation_service.deactivate_routing_rule(
        db=db,
        rule_id=rule_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Routing rule deactivated successfully",
        detail=f"Rule {rule_id} is now inactive"
    )


@router.post("/apply-routing", response_model=MessageResponse)
async def apply_routing_rules(
    client_id: Optional[UUID] = Query(None, description="Apply to specific client only"),
    current_user: User = Depends(require_role(["OWNER", "ADMIN"])),
    db: AsyncSession = Depends(get_db)
):
    """
    Appliquer les règles de routage à tous les leads non assignés
    (admin/owner uniquement)
    """
    result = await automation_service.apply_routing_rules(
        db=db,
        user_id=current_user.id,
        client_id=client_id
    )
    return MessageResponse(
        message="Routing rules applied successfully",
        detail=f"{result['routed_count']} leads have been routed"
    )
