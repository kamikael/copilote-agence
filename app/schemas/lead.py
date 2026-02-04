from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID
from app.utils.time import utc_now
from datetime import datetime, timezone
from typing import Optional, Literal


class LeadCreate(BaseModel):
    """Création lead"""
    full_name: str = Field(..., min_length=2, max_length=100, examples=["Sophie Laurent"])
    email: Optional[EmailStr] = Field(None, examples=["sophie.laurent@example.com"])
    phone: Optional[str] = Field(None, max_length=20, examples=["+33612345678"])
    message: Optional[str] = Field(None, max_length=2000, examples=["Je suis intéressé par vos services"])
    company: Optional[str] = Field(None, max_length=100, examples=["Tech Solutions"])
    website: Optional[str] = Field(None, max_length=255, examples=["https://techsolutions.com"])
    sector: Optional[str] = Field(None, max_length=100, examples=["Technologie"])
    company_size: Optional[str] = Field(None, max_length=50, examples=["50-100"])
    budget_range: Optional[str] = Field(None, max_length=50, examples=["10k-50k"])
    source: Optional[str] = Field(None, max_length=100, examples=["Facebook Ads"])
    status: Literal["NEW", "CONTACTED", "QUALIFIED", "CONVERTED", "LOST"] = Field(default="NEW", examples=["NEW"])


class LeadUpdate(BaseModel):
    """Mise à jour lead"""
    full_name: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Sophie Martin"])
    email: Optional[EmailStr] = Field(None, examples=["sophie.martin@example.com"])
    phone: Optional[str] = Field(None, max_length=20, examples=["+33698765432"])
    message: Optional[str] = Field(None, max_length=2000)
    company: Optional[str] = Field(None, max_length=100, examples=["Innovation Corp"])
    website: Optional[str] = Field(None, max_length=255)
    sector: Optional[str] = Field(None, max_length=100)
    company_size: Optional[str] = Field(None, max_length=50)
    budget_range: Optional[str] = Field(None, max_length=50)
    source: Optional[str] = Field(None, max_length=100)
    status: Optional[Literal["NEW", "CONTACTED", "QUALIFIED", "CONVERTED", "LOST"]] = Field(None, examples=["CONTACTED"])
    score: Optional[int] = Field(None, ge=0, le=100, examples=[75])
    intent: Optional[Literal["LOW", "MEDIUM", "HIGH"]] = Field(None, examples=["HIGH"])


class LeadRead(BaseModel):
    """Lecture lead"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    client_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    full_name: str = Field(..., examples=["Sophie Laurent"])
    email: Optional[str] = Field(None, examples=["sophie.laurent@example.com"])
    phone: Optional[str] = Field(None, examples=["+33612345678"])
    message: Optional[str] = Field(None)
    company: Optional[str] = Field(None, examples=["Tech Solutions"])
    website: Optional[str] = Field(None)
    sector: Optional[str] = Field(None, examples=["Technologie"])
    company_size: Optional[str] = Field(None, examples=["50-100"])
    budget_range: Optional[str] = Field(None, examples=["10k-50k"])
    source: Optional[str] = Field(None, examples=["Facebook Ads"])
    status: str = Field(..., examples=["NEW"])
    score: Optional[int] = Field(None, examples=[75])
    intent: Optional[str] = Field(None, examples=["HIGH"])
    enriched: bool = Field(default=False, examples=[False])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    updated_at: Optional[datetime] = Field(None, examples=["2025-01-03T12:30:00Z"])
    compte_plateforme_id: Optional[UUID] = Field(None, examples=["750e8400-e29b-41d4-a716-446655440000"])


class LeadListItem(BaseModel):
    """Item simplifié pour listes leads"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    full_name: str = Field(..., examples=["Sophie Laurent"])
    email: Optional[str] = Field(None, examples=["sophie.laurent@example.com"])
    company: Optional[str] = Field(None, examples=["Tech Solutions"])
    status: str = Field(..., examples=["NEW"])
    score: Optional[int] = Field(None, examples=[75])
    intent: Optional[str] = Field(None, examples=["HIGH"])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class LeadEventCreate(BaseModel):
    """Création événement lead"""
    event_type: str = Field(..., max_length=50, examples=["EMAIL_SENT", "CALL_MADE", "STATUS_CHANGED"])
    description: Optional[str] = Field(None, max_length=500, examples=["Email de relance envoyé"])
    metadata: Optional[dict] = Field(None, examples=[{"template_id": "welcome_email"}])


class LeadEventRead(BaseModel):
    """Lecture événement lead"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    lead_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    event_type: str = Field(..., examples=["EMAIL_SENT"])
    description: Optional[str] = Field(None, examples=["Email de relance envoyé"])
    metadata: Optional[dict] = Field(None)
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class LeadEnrichRequest(BaseModel):
    """Demande d'enrichissement lead"""
    lead_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    force: bool = Field(default=False, examples=[False])


class LeadScoreUpdate(BaseModel):
    """Mise à jour score lead"""
    score: int = Field(..., ge=0, le=100, examples=[85])
    intent: Literal["LOW", "MEDIUM", "HIGH"] = Field(..., examples=["HIGH"])