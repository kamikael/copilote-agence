from pydantic import BaseModel, Field, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Optional, Literal
from decimal import Decimal


class CampagneCreate(BaseModel):
    """Création campagne"""
    nom: str = Field(..., min_length=2, max_length=255, examples=["Campagne Facebook Q1 2025"])
    canal: Optional[str] = Field(None, max_length=100, examples=["META"])
    budget: Optional[Decimal] = Field(None, ge=0, max_digits=12, decimal_places=2, examples=[5000.00])
    date_debut: Optional[datetime] = Field(None, examples=["2025-01-10T00:00:00Z"])
    date_fin: Optional[datetime] = Field(None, examples=["2025-03-31T23:59:59Z"])
    statut: Optional[str] = Field(None, max_length=50, examples=["DRAFT"])


class CampagneUpdate(BaseModel):
    """Mise à jour campagne"""
    nom: Optional[str] = Field(None, min_length=2, max_length=255, examples=["Campagne Google Q1 2025"])
    canal: Optional[str] = Field(None, max_length=100, examples=["GOOGLE"])
    budget: Optional[Decimal] = Field(None, ge=0, max_digits=12, decimal_places=2, examples=[7500.00])
    date_debut: Optional[datetime] = Field(None, examples=["2025-01-15T00:00:00Z"])
    date_fin: Optional[datetime] = Field(None, examples=["2025-04-30T23:59:59Z"])
    statut: Optional[str] = Field(None, max_length=50, examples=["ACTIVE"])


class CampagneRead(BaseModel):
    """Lecture campagne"""
    model_config = ConfigDict(from_attributes=True)
    
    id_campagne: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    client_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    equipe_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Campagne Facebook Q1 2025"])
    canal: Optional[str] = Field(None, examples=["META"])
    budget: Optional[Decimal] = Field(None, examples=[5000.00])
    date_debut: Optional[datetime] = Field(None, examples=["2025-01-10T00:00:00Z"])
    date_fin: Optional[datetime] = Field(None, examples=["2025-03-31T23:59:59Z"])
    statut: Optional[str] = Field(None, examples=["ACTIVE"])


class CampagneListItem(BaseModel):
    """Item simplifié pour listes campagnes"""
    model_config = ConfigDict(from_attributes=True)
    
    id_campagne: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Campagne Facebook Q1 2025"])
    canal: Optional[str] = Field(None, examples=["META"])
    budget: Optional[Decimal] = Field(None, examples=[5000.00])
    statut: Optional[str] = Field(None, examples=["ACTIVE"])
    date_debut: Optional[datetime] = Field(None, examples=["2025-01-10T00:00:00Z"])
    date_fin: Optional[datetime] = Field(None, examples=["2025-03-31T23:59:59Z"])


class DonneePlateformeRead(BaseModel):
    """Lecture donnée plateforme"""
    model_config = ConfigDict(from_attributes=True)
    
    id_data: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    compte_plateforme_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    type: str = Field(..., examples=["LEAD"])
    payload: dict = Field(..., examples=[{"name": "John Doe", "email": "john@example.com"}])
    collected_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])