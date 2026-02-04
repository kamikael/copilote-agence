from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID
from app.utils.time import utc_now
from datetime import datetime, timezone
from typing import Optional, Literal


class UserBase(BaseModel):
    """Champs communs utilisateur"""
    full_name: str = Field(..., min_length=2, max_length=100, examples=["Jean Dupont"])
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])


class UserCreate(UserBase):
    """Création utilisateur (usage admin)"""
    password: str = Field(..., min_length=8, max_length=100)
    role_global: Literal["OWNER", "MEMBER"] = Field(default="MEMBER", examples=["MEMBER"])
    statut: Literal["ACTIVE", "SUSPENDED"] = Field(default="ACTIVE", examples=["ACTIVE"])


class UserUpdate(BaseModel):
    """Mise à jour utilisateur"""
    full_name: Optional[str] = Field(None, min_length=2, max_length=100, examples=["Jean Martin"])
    email: Optional[EmailStr] = Field(None, examples=["jean.martin@example.com"])
    statut: Optional[Literal["ACTIVE", "SUSPENDED"]] = Field(None, examples=["ACTIVE"])


class UserPublic(BaseModel):
    """Données utilisateur publiques (visible par autres membres)"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    full_name: str = Field(..., examples=["Jean Dupont"])
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])
    role_global: Literal["OWNER", "MEMBER"] = Field(..., examples=["MEMBER"])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class UserPrivate(UserPublic):
    """Données utilisateur privées (pour l'utilisateur lui-même)"""
    statut: Literal["ACTIVE", "SUSPENDED"] = Field(..., examples=["ACTIVE"])


class UserRead(UserPrivate):
    """Lecture complète utilisateur (admin)"""
    pass


class UserProfile(BaseModel):
    """Profil utilisateur avec informations d'équipe"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    full_name: str = Field(..., examples=["Jean Dupont"])
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])
    role_global: Literal["OWNER", "MEMBER"] = Field(..., examples=["MEMBER"])
    statut: Literal["ACTIVE", "SUSPENDED"] = Field(..., examples=["ACTIVE"])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    equipe_id: Optional[UUID] = Field(None, examples=["650e8400-e29b-41d4-a716-446655440000"])
    equipe_nom: Optional[str] = Field(None, examples=["Équipe Marketing"])
    is_owner: bool = Field(default=False, examples=[False])


class UserListItem(BaseModel):
    """Item simplifié pour listes d'utilisateurs"""
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    full_name: str = Field(..., examples=["Jean Dupont"])
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])
    role_global: Literal["OWNER", "MEMBER"] = Field(..., examples=["MEMBER"])
    statut: Literal["ACTIVE", "SUSPENDED"] = Field(..., examples=["ACTIVE"])