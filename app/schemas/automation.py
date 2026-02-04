from pydantic import BaseModel, Field, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Optional, Literal


class AutomationToggleCreate(BaseModel):
    """Création automation toggle"""
    name: str = Field(..., min_length=2, max_length=100, examples=["Auto-qualification leads"])
    description: Optional[str] = Field(None, max_length=500, examples=["Qualification automatique basée sur le score"])
    enabled: bool = Field(default=False, examples=[False])


class AutomationToggleUpdate(BaseModel):
    """Mise à jour automation toggle"""
    name: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Auto-scoring leads"])
    description: Optional[str] = Field(None, max_length=500)
    enabled: Optional[bool] = Field(None, examples=[True])


class AutomationToggleRead(BaseModel):
    """Lecture automation toggle"""
    model_config = ConfigDict(from_attributes=True)
    
    id_toggle: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    client_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    name: str = Field(..., examples=["Auto-qualification leads"])
    description: Optional[str] = Field(None, examples=["Qualification automatique basée sur le score"])
    enabled: bool = Field(..., examples=[True])


class AutomationToggleListItem(BaseModel):
    """Item simplifié pour listes automations"""
    model_config = ConfigDict(from_attributes=True)
    
    id_toggle: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    name: str = Field(..., examples=["Auto-qualification leads"])
    description: Optional[str] = Field(None, examples=["Qualification automatique basée sur le score"])
    enabled: bool = Field(..., examples=[True])


class RegleRoutageCreate(BaseModel):
    """Création règle de routage"""
    name: str = Field(..., min_length=2, max_length=100, examples=["Leads premium"])
    conditions: dict = Field(..., examples=[{"min_score": 80, "max_score": 100, "sector": "tech"}])
    priority: int = Field(default=0, ge=0, examples=[1])
    agent_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    active: bool = Field(default=True, examples=[True])


class RegleRoutageUpdate(BaseModel):
    """Mise à jour règle de routage"""
    name: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Leads VIP"])
    conditions: Optional[dict] = Field(None, examples=[{"min_score": 85, "max_score": 100}])
    priority: Optional[int] = Field(None, ge=0, examples=[2])
    agent_id: Optional[UUID] = Field(None, examples=["650e8400-e29b-41d4-a716-446655440000"])
    active: Optional[bool] = Field(None, examples=[False])


class RegleRoutageRead(BaseModel):
    """Lecture règle de routage"""
    model_config = ConfigDict(from_attributes=True)
    
    id_rule: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    equipe_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    name: str = Field(..., examples=["Leads premium"])
    conditions: dict = Field(..., examples=[{"min_score": 80, "max_score": 100}])
    priority: int = Field(..., examples=[1])
    agent_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    active: bool = Field(..., examples=[True])


class EquipeMembreCreate(BaseModel):
    """Ajout d'un membre à l'équipe"""
    user_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    role_equipe: Literal["OWNER", "ADMIN", "AGENT"] = Field(default="AGENT", examples=["AGENT"])


class EquipeMembreUpdate(BaseModel):
    """Mise à jour rôle membre équipe"""
    role_equipe: Literal["OWNER", "ADMIN", "AGENT"] = Field(..., examples=["ADMIN"])


class EquipeMembreRead(BaseModel):
    """Lecture membre équipe"""
    model_config = ConfigDict(from_attributes=True)
    
    id_membre: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    equipe_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    user_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    role_equipe: str = Field(..., examples=["AGENT"])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class EquipeMembreListItem(BaseModel):
    """Item simplifié pour listes membres"""
    model_config = ConfigDict(from_attributes=True)
    
    id_membre: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    user_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    role_equipe: str = Field(..., examples=["AGENT"])