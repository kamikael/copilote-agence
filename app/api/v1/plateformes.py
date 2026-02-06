from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from typing import Optional, List

from app.database import get_db
from app.schemas.client import (
    PlateformeRead,
    ComptePlateformeCreate,
    ComptePlateformeUpdate,
    ComptePlateformeRead,
    OAuthConnect,
    OAuthRefresh,
    SyncJobCreate,
    SyncJobRead,
)
from app.schemas.common import MessageResponse, PaginatedResponse, IDResponse
from app.services import plateforme_service, sync_service
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/plateformes", tags=["Plateformes"])


@router.get("/", response_model=List[PlateformeRead])
async def list_plateformes(
    db: AsyncSession = Depends(get_db)
):
    """
    Lister toutes les plateformes disponibles (Meta, Google, LinkedIn)
    """
    return await plateforme_service.list_plateformes(db=db)


@router.get("/{plateforme_id}", response_model=PlateformeRead)
async def get_plateforme(
    plateforme_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'une plateforme
    """
    plateforme = await plateforme_service.get_plateforme_by_id(
        db=db,
        plateforme_id=plateforme_id
    )
    if not plateforme:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plateforme not found"
        )
    return plateforme


@router.post("/connect", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def connect_plateforme_account(
    request: ComptePlateformeCreate,
    client_id: UUID = Query(..., description="Client ID to connect account for"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Connecter un compte plateforme pour un client
    """
    compte = await plateforme_service.create_compte_plateforme(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        plateforme_id=request.plateforme_id,
        external_account_id=request.external_account_id,
        nom_compte=request.nom_compte
    )
    return IDResponse(id=compte.id)


@router.post("/oauth/connect", response_model=dict)
async def oauth_connect(
    request: OAuthConnect,
    plateforme_id: UUID = Query(..., description="Plateforme ID to connect"),
    client_id: UUID = Query(..., description="Client ID to connect for"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Finaliser la connexion OAuth et stocker les tokens
    Retourne les informations du compte connecté
    """
    result = await plateforme_service.finalize_oauth_connection(
        db=db,
        client_id=client_id,
        user_id=current_user.id,
        plateforme_id=plateforme_id,
        authorization_code=request.authorization_code,
        redirect_uri=request.redirect_uri
    )
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OAuth connection failed"
        )
    return result


@router.get("/accounts", response_model=PaginatedResponse[ComptePlateformeRead])
async def list_connected_accounts(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    client_id: Optional[UUID] = Query(None),
    plateforme_id: Optional[UUID] = Query(None),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister tous les comptes plateformes connectés accessibles par l'utilisateur
    """
    return await plateforme_service.list_comptes_plateformes(
        db=db,
        user_id=current_user.id,
        client_id=client_id,
        plateforme_id=plateforme_id,
        page=page,
        page_size=page_size,
        statut=statut
    )


@router.get("/accounts/{compte_id}", response_model=ComptePlateformeRead)
async def get_connected_account(
    compte_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'un compte plateforme connecté
    """
    compte = await plateforme_service.get_compte_plateforme_by_id(
        db=db,
        compte_id=compte_id,
        user_id=current_user.id
    )
    if not compte:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Connected account not found or access denied"
        )
    return compte


@router.patch("/accounts/{compte_id}", response_model=ComptePlateformeRead)
async def update_connected_account(
    compte_id: UUID,
    request: ComptePlateformeUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Mettre à jour un compte plateforme
    """
    compte = await plateforme_service.update_compte_plateforme(
        db=db,
        compte_id=compte_id,
        user_id=current_user.id,
        nom_compte=request.nom_compte,
        statut=request.statut
    )
    if not compte:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Connected account not found or access denied"
        )
    return compte


@router.delete("/accounts/{compte_id}", response_model=MessageResponse)
async def disconnect_account(
    compte_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Déconnecter et supprimer un compte plateforme
    """
    await plateforme_service.delete_compte_plateforme(
        db=db,
        compte_id=compte_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Account disconnected successfully",
        detail=f"Account {compte_id} has been disconnected"
    )


@router.post("/accounts/{compte_id}/refresh-token", response_model=MessageResponse)
async def refresh_oauth_token(
    compte_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Rafraîchir le token OAuth d'un compte plateforme
    """
    success = await plateforme_service.refresh_oauth_token(
        db=db,
        compte_id=compte_id,
        user_id=current_user.id
    )
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to refresh OAuth token"
        )
    return MessageResponse(
        message="OAuth token refreshed successfully",
        detail=f"Token for account {compte_id} has been refreshed"
    )


@router.post("/sync", response_model=IDResponse, status_code=status.HTTP_201_CREATED)
async def create_sync_job(
    request: SyncJobCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Créer un job de synchronisation pour un compte plateforme
    """
    job = await sync_service.create_sync_job(
        db=db,
        compte_plateforme_id=request.compte_plateforme_id,
        user_id=current_user.id,
        type=request.type
    )
    return IDResponse(id=job.id)


@router.get("/sync/jobs", response_model=PaginatedResponse[SyncJobRead])
async def list_sync_jobs(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    compte_plateforme_id: Optional[UUID] = Query(None),
    type: Optional[str] = Query(None),
    statut: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Lister les jobs de synchronisation
    """
    return await sync_service.list_sync_jobs(
        db=db,
        user_id=current_user.id,
        compte_plateforme_id=compte_plateforme_id,
        page=page,
        page_size=page_size,
        type=type,
        statut=statut
    )


@router.get("/sync/jobs/{job_id}", response_model=SyncJobRead)
async def get_sync_job(
    job_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Obtenir les détails d'un job de synchronisation
    """
    job = await sync_service.get_sync_job_by_id(
        db=db,
        job_id=job_id,
        user_id=current_user.id
    )
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sync job not found or access denied"
        )
    return job


@router.post("/sync/jobs/{job_id}/retry", response_model=MessageResponse)
async def retry_sync_job(
    job_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Réessayer un job de synchronisation échoué
    """
    await sync_service.retry_sync_job(
        db=db,
        job_id=job_id,
        user_id=current_user.id
    )
    return MessageResponse(
        message="Sync job retry initiated",
        detail=f"Job {job_id} has been queued for retry"
    )
