from pydantic import BaseModel, Field, ConfigDict
from uuid import UUID
from app.utils.time import utc_now
from datetime import datetime, timezone
from typing import Optional, List, Literal


class EquipeCreate(BaseModel):
    """Création d'une équipe"""
    nom: str = Field(..., min_length=2, max_length=100, examples=["Équipe Marketing"])


class EquipeUpdate(BaseModel):
    """Mise à jour d'une équipe"""
    nom: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Équipe Ventes"])


class EquipeRead(BaseModel):
    """Lecture équipe"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Équipe Marketing"])
    owner_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class EquipeMember(BaseModel):
    """Membre d'équipe"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    full_name: str = Field(..., examples=["Jean Dupont"])
    email: str = Field(..., examples=["jean.dupont@example.com"])
    role_global: Literal["OWNER", "MEMBER"] = Field(..., examples=["MEMBER"])
    is_owner: bool = Field(..., examples=[False])


class EquipeDetail(EquipeRead):
    """Détail complet équipe avec membres"""
    owner_name: str = Field(..., examples=["Marie Martin"])
    members: List[EquipeMember] = Field(default_factory=list)
    members_count: int = Field(..., ge=0, examples=[5])


class DemandeEquipeCreate(BaseModel):
    """Création demande/invitation équipe"""
    equipe_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    user_id: Optional[UUID] = Field(None, examples=["650e8400-e29b-41d4-a716-446655440000"])
    type: Literal["INVITATION", "DEMANDE"] = Field(..., examples=["INVITATION"])


class DemandeEquipeUpdate(BaseModel):
    """Réponse à une demande"""
    statut: Literal["ACCEPTED", "REJECTED"] = Field(..., examples=["ACCEPTED"])


class DemandeEquipeRead(BaseModel):
    """Lecture demande équipe"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    type: Literal["INVITATION", "DEMANDE"] = Field(..., examples=["INVITATION"])
    statut: Literal["PENDING", "ACCEPTED", "REJECTED"] = Field(..., examples=["PENDING"])
    equipe_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    equipe_nom: str = Field(..., examples=["Équipe Marketing"])
    user_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    user_name: str = Field(..., examples=["Jean Dupont"])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    responded_at: Optional[datetime] = Field(None, examples=["2025-01-03T12:30:00Z"])


class EquipeRemoveMember(BaseModel):
    """Retrait d'un membre"""
    user_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])