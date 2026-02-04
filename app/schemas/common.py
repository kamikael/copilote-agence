from typing import  Generic, TypeVar, List
from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

T = TypeVar("T")


class MessageResponse(BaseModel):
    """Response standard pour les messages simples"""
    message: str = Field(..., examples=["Opération réussie"])
    detail: str | None = Field(None, examples=["L'élément a été créé avec succès"])


class ErrorResponse(BaseModel):
    """Response standard pour les erreurs"""
    error: str = Field(..., examples=["Erreur de validation"])
    detail: str | None = Field(None, examples=["Le champ email est requis"])
    code: str | None = Field(None, examples=["VALIDATION_ERROR"])


class PaginationParams(BaseModel):
    """Paramètres de pagination réutilisables"""
    page: int = Field(1, ge=1, examples=[1])
    page_size: int = Field(20, ge=1, le=100, examples=[20])


class PaginatedResponse(BaseModel, Generic[T]):
    """Response paginée générique"""
    items: List[T]
    total: int = Field(..., ge=0, examples=[150])
    page: int = Field(..., ge=1, examples=[1])
    page_size: int = Field(..., ge=1, examples=[20])
    total_pages: int = Field(..., ge=0, examples=[8])


class TimestampMixin(BaseModel):
    """Mixin pour les timestamps communs"""
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    updated_at: datetime | None = Field(None, examples=["2025-01-03T12:30:00Z"])


class IDResponse(BaseModel):
    """Response simple contenant un ID"""
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])


class BulkDeleteRequest(BaseModel):
    """Request pour suppression en masse"""
    ids: list[UUID] = Field(..., min_length=1, examples=[["550e8400-e29b-41d4-a716-446655440000"]])


class BulkOperationResponse(BaseModel):
    """Response pour opérations en masse"""
    success_count: int = Field(..., ge=0, examples=[10])
    failed_count: int = Field(..., ge=0, examples=[2])
    failed_ids: list[UUID] | None = Field(None, examples=[["550e8400-e29b-41d4-a716-446655440000"]])