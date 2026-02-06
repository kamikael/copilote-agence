from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional
from datetime import date

from app.database import get_db
from app.schemas.dashboard import (
    DashboardRead,
    DashboardOverview,
    DashboardDateRange,
    DashboardExportRequest,
)
from app.schemas.common import MessageResponse
from app.services import dashboard_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/dashboards", tags=["Dashboards"])


@router.get("/client/{client_id}", response_model=DashboardRead)
async def get_client_dashboard(
    client_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir le dashboard d'un client
    """
    dashboard = await dashboard_service.get_client_dashboard(
        db=db,
        client_id=client_id,
        user_id=current_user.id
    )
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found or access denied"
        )
    return dashboard


@router.get("/client/{client_id}/overview", response_model=DashboardOverview)
async def get_dashboard_overview(
    client_id: UUID,
    date_debut: Optional[date] = Query(None),
    date_fin: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir une vue d'ensemble complète du dashboard avec toutes les métriques
    """
    overview = await dashboard_service.get_dashboard_overview(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        date_debut=date_debut,
        date_fin=date_fin
    )
    if not overview:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found or access denied"
        )
    return overview


@router.post("/client/{client_id}/refresh", response_model=MessageResponse)
async def refresh_dashboard(
    client_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Forcer le recalcul des métriques du dashboard
    """
    await dashboard_service.refresh_dashboard(
        db=db,
        client_id=client_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Dashboard refreshed successfully",
        detail=f"Dashboard for client {client_id} has been updated"
    )


@router.post("/client/{client_id}/export", response_model=dict)
async def export_dashboard(
    client_id: UUID,
    request: DashboardExportRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Exporter le dashboard dans un format spécifique (PDF, Excel, CSV)
    Retourne un lien de téléchargement ou les données selon le format
    """
    export_result = await dashboard_service.export_dashboard(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        format=request.format,
        date_debut=request.date_debut,
        date_fin=request.date_fin,
        include_charts=request.include_charts
    )
    if not export_result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found or access denied"
        )
    return export_result


@router.get("/team/overview", response_model=dict)
async def get_team_overview(
    date_debut: Optional[date] = Query(None),
    date_fin: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir une vue d'ensemble agrégée pour tous les clients de l'équipe
    """
    overview = await dashboard_service.get_team_overview(
        db=db,
        user_id=current_user.id,
        date_debut=date_debut,
        date_fin=date_fin
    )
    return overview


@router.get("/my/overview", response_model=dict)
async def get_my_overview(
    date_debut: Optional[date] = Query(None),
    date_fin: Optional[date] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir une vue d'ensemble personnalisée pour l'utilisateur connecté
    (ses clients, ses leads, etc.)
    """
    overview = await dashboard_service.get_user_overview(
        db=db,
        user_id=current_user.id,
        date_debut=date_debut,
        date_fin=date_fin
    )
    return overview
