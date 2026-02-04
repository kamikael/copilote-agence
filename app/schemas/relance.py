from pydantic import BaseModel, Field, ConfigDict
from uuid import UUID
from app.utils.time import utc_now
from datetime import datetime, timezone
from typing import Optional, List, Literal


class RelanceCreate(BaseModel):
    """Création relance"""
    nom: str = Field(..., min_length=2, max_length=100, examples=["Relance Email Janvier"])
    canal: Literal["EMAIL", "SMS", "WHATSAPP", "APPEL"] = Field(..., examples=["EMAIL"])
    message_template: str = Field(..., min_length=10, max_length=5000, examples=["Bonjour {{nom}}, nous vous recontactons..."])
    lead_ids: List[UUID] = Field(..., min_length=1, examples=[["550e8400-e29b-41d4-a716-446655440000"]])
    date_lancement: Optional[datetime] = Field(None, examples=["2025-01-10T09:00:00Z"])


class RelanceUpdate(BaseModel):
    """Mise à jour relance"""
    nom: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Relance Email Février"])
    canal: Optional[Literal["EMAIL", "SMS", "WHATSAPP", "APPEL"]] = Field(None, examples=["SMS"])
    message_template: Optional[str] = Field(None, min_length=10, max_length=5000)
    statut: Optional[Literal["DRAFT", "SCHEDULED", "RUNNING", "COMPLETED", "PAUSED", "CANCELLED"]] = Field(None, examples=["SCHEDULED"])
    date_lancement: Optional[datetime] = Field(None, examples=["2025-01-15T09:00:00Z"])


class RelanceRead(BaseModel):
    """Lecture relance"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    client_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Relance Email Janvier"])
    canal: str = Field(..., examples=["EMAIL"])
    message_template: str = Field(...)
    statut: str = Field(..., examples=["SCHEDULED"])
    date_lancement: Optional[datetime] = Field(None, examples=["2025-01-10T09:00:00Z"])
    date_creation: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    workflow_id: Optional[UUID] = Field(None, examples=["750e8400-e29b-41d4-a716-446655440000"])


class RelanceListItem(BaseModel):
    """Item simplifié pour listes relances"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Relance Email Janvier"])
    canal: str = Field(..., examples=["EMAIL"])
    statut: str = Field(..., examples=["SCHEDULED"])
    date_lancement: Optional[datetime] = Field(None, examples=["2025-01-10T09:00:00Z"])
    leads_count: int = Field(..., ge=0, examples=[150])


class RelanceAddLeads(BaseModel):
    """Ajout de leads à une relance"""
    lead_ids: List[UUID] = Field(..., min_length=1, examples=[["550e8400-e29b-41d4-a716-446655440000"]])


class RelanceRemoveLeads(BaseModel):
    """Retrait de leads d'une relance"""
    lead_ids: List[UUID] = Field(..., min_length=1, examples=[["550e8400-e29b-41d4-a716-446655440000"]])


class EnvoiRelanceRead(BaseModel):
    """Lecture envoi relance"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    relance_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    lead_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    lead_name: str = Field(..., examples=["Sophie Laurent"])
    canal: str = Field(..., examples=["EMAIL"])
    message_personnalise: str = Field(...)
    statut: Literal["PENDING", "SENT", "DELIVERED", "FAILED", "OPENED", "CLICKED"] = Field(..., examples=["SENT"])
    date_envoi: Optional[datetime] = Field(None, examples=["2025-01-10T09:15:00Z"])
    error_message: Optional[str] = Field(None, examples=["Adresse email invalide"])


class EnvoiRelanceListItem(BaseModel):
    """Item simplifié pour listes envois"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    lead_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    lead_name: str = Field(..., examples=["Sophie Laurent"])
    statut: str = Field(..., examples=["SENT"])
    date_envoi: Optional[datetime] = Field(None, examples=["2025-01-10T09:15:00Z"])


class RelanceStats(BaseModel):
    """Statistiques relance"""
    model_config = ConfigDict(from_attributes=True)
    
    relance_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    total_leads: int = Field(..., ge=0, examples=[150])
    sent: int = Field(..., ge=0, examples=[145])
    delivered: int = Field(..., ge=0, examples=[140])
    failed: int = Field(..., ge=0, examples=[5])
    opened: int = Field(..., ge=0, examples=[80])
    clicked: int = Field(..., ge=0, examples=[25])
    open_rate: float = Field(..., ge=0, le=100, examples=[57.14])
    click_rate: float = Field(..., ge=0, le=100, examples=[17.86])


class WorkflowRead(BaseModel):
    """Lecture workflow"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    relance_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    type: str = Field(..., max_length=50, examples=["EMAIL_SEQUENCE"])
    actif: bool = Field(..., examples=[True])
    date_creation: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])