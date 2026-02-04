from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Optional, Literal


class ClientCreate(BaseModel):
    """Création client"""
    nom: str = Field(..., min_length=2, max_length=255, examples=["Entreprise ABC"])
    email: Optional[EmailStr] = Field(None, examples=["contact@entreprise-abc.com"])
    entreprise: Optional[str] = Field(None, max_length=255, examples=["ABC Corp"])
    secteur: Optional[str] = Field(None, max_length=255, examples=["Technologie"])
    site_web: Optional[str] = Field(None, max_length=500, examples=["https://entreprise-abc.com"])
    statut: Optional[str] = Field(None, max_length=50, examples=["PROSPECT"])


class ClientUpdate(BaseModel):
    """Mise à jour client"""
    nom: Optional[str] = Field(None, min_length=2, max_length=255, examples=["Entreprise XYZ"])
    email: Optional[EmailStr] = Field(None, examples=["contact@entreprise-xyz.com"])
    entreprise: Optional[str] = Field(None, max_length=255, examples=["XYZ Corp"])
    secteur: Optional[str] = Field(None, max_length=255, examples=["Finance"])
    site_web: Optional[str] = Field(None, max_length=500, examples=["https://entreprise-xyz.com"])
    statut: Optional[str] = Field(None, max_length=50, examples=["ACTIF"])


class ClientRead(BaseModel):
    """Lecture client"""
    model_config = ConfigDict(from_attributes=True)
    
    id_client: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    equipe_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    created_by: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Entreprise ABC"])
    email: Optional[str] = Field(None, examples=["contact@entreprise-abc.com"])
    entreprise: Optional[str] = Field(None, examples=["ABC Corp"])
    secteur: Optional[str] = Field(None, examples=["Technologie"])
    site_web: Optional[str] = Field(None, examples=["https://entreprise-abc.com"])
    statut: Optional[str] = Field(None, examples=["PROSPECT"])
    date_creation: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class ClientListItem(BaseModel):
    """Item simplifié pour listes clients"""
    model_config = ConfigDict(from_attributes=True)
    
    id_client: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["Entreprise ABC"])
    email: Optional[str] = Field(None, examples=["contact@entreprise-abc.com"])
    secteur: Optional[str] = Field(None, examples=["Technologie"])
    statut: Optional[str] = Field(None, examples=["PROSPECT"])
    date_creation: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])


class PlateformeRead(BaseModel):
    """Lecture plateforme"""
    model_config = ConfigDict(from_attributes=True)
    
    id_plateforme: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    nom: str = Field(..., examples=["META"])
    type: str = Field(..., examples=["ADS"])
    logo_url: Optional[str] = Field(None, examples=["https://cdn.example.com/meta-logo.png"])


class ComptePlateformeCreate(BaseModel):
    """Création compte plateforme"""
    plateforme_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    external_account_id: Optional[str] = Field(None, max_length=255, examples=["act_123456789"])
    nom_compte: Optional[str] = Field(None, max_length=255, examples=["Compte Ads Principal"])


class ComptePlateformeUpdate(BaseModel):
    """Mise à jour compte plateforme"""
    nom_compte: Optional[str] = Field(None, max_length=255, examples=["Compte Ads Secondaire"])
    statut: Optional[str] = Field(None, max_length=50, examples=["CONNECTED"])


class ComptePlateformeRead(BaseModel):
    """Lecture compte plateforme"""
    model_config = ConfigDict(from_attributes=True)
    
    id_compte_plateforme: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    client_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    equipe_id: UUID = Field(..., examples=["850e8400-e29b-41d4-a716-446655440000"])
    plateforme_id: UUID = Field(..., examples=["750e8400-e29b-41d4-a716-446655440000"])
    external_account_id: Optional[str] = Field(None, examples=["act_123456789"])
    nom_compte: Optional[str] = Field(None, examples=["Compte Ads Principal"])
    statut: str = Field(..., examples=["CONNECTED"])
    connected_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    last_sync_at: Optional[datetime] = Field(None, examples=["2025-01-03T14:30:00Z"])


class OAuthConnect(BaseModel):
    """Connexion OAuth"""
    authorization_code: str = Field(..., examples=["4/0AY0e-g7..."])
    redirect_uri: str = Field(..., examples=["https://app.example.com/oauth/callback"])


class OAuthRefresh(BaseModel):
    """Rafraîchissement token OAuth"""
    compte_plateforme_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])


class SyncJobCreate(BaseModel):
    """Création job de synchronisation"""
    compte_plateforme_id: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    type: str = Field(..., max_length=50, examples=["LEADS"])


class SyncJobRead(BaseModel):
    """Lecture job de synchronisation"""
    model_config = ConfigDict(from_attributes=True)
    
    id_sync: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    compte_plateforme_id: UUID = Field(..., examples=["650e8400-e29b-41d4-a716-446655440000"])
    type: str = Field(..., examples=["LEADS"])
    statut: str = Field(..., examples=["SUCCESS"])
    started_at: Optional[datetime] = Field(None, examples=["2025-01-03T10:00:00Z"])
    finished_at: Optional[datetime] = Field(None, examples=["2025-01-03T10:05:00Z"])