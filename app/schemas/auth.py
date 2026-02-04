from pydantic import BaseModel, EmailStr, Field, ConfigDict
from uuid import UUID
from datetime import datetime
from typing import Optional, Literal


class RegisterRequest(BaseModel):
    """Création d'un nouveau compte utilisateur"""
    full_name: str = Field(..., min_length=2, max_length=100, examples=["Jean Dupont"])
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])
    password: str = Field(..., min_length=8, max_length=100, examples=["SecurePass123!"])


class LoginRequest(BaseModel):
    """Authentification utilisateur"""
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])
    password: str = Field(..., examples=["SecurePass123!"])
    ip_address: Optional[str] = Field(None, examples=["192.168.1.1"])
    user_agent: Optional[str] = Field(None, max_length=500, examples=["Mozilla/5.0..."])


class TokenResponse(BaseModel):
    """Tokens JWT après authentification"""
    access_token: str = Field(..., examples=["eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."])
    refresh_token: str = Field(..., examples=["eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."])
    token_type: str = Field(default="bearer", examples=["bearer"])
    expires_in: int = Field(..., examples=[3600])


class RefreshTokenRequest(BaseModel):
    """Renouvellement du token d'accès"""
    refresh_token: str = Field(..., examples=["eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."])


class PasswordResetRequest(BaseModel):
    """Demande de réinitialisation de mot de passe"""
    email: EmailStr = Field(..., examples=["jean.dupont@example.com"])


class PasswordResetConfirm(BaseModel):
    """Confirmation de réinitialisation avec nouveau mot de passe"""
    token: str = Field(..., min_length=32, examples=["a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6"])
    new_password: str = Field(..., min_length=8, max_length=100, examples=["NewSecurePass123!"])


class PasswordChangeRequest(BaseModel):
    """Changement de mot de passe authentifié"""
    current_password: str = Field(..., examples=["OldPassword123!"])
    new_password: str = Field(..., min_length=8, max_length=100, examples=["NewSecurePass123!"])


class UserSessionRead(BaseModel):
    """Session utilisateur active"""
    model_config = ConfigDict(from_attributes=True)
    
    id_session: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    ip_address: Optional[str] = Field(None, examples=["192.168.1.1"])
    user_agent: Optional[str] = Field(None, examples=["Mozilla/5.0..."])
    created_at: datetime = Field(..., examples=["2025-01-03T10:00:00Z"])
    expires_at: datetime = Field(..., examples=["2025-01-10T10:00:00Z"])
    revoked_at: Optional[datetime] = Field(None, examples=["2025-01-05T14:30:00Z"])


class LogoutRequest(BaseModel):
    """Déconnexion d'une ou toutes les sessions"""
    logout_all: bool = Field(default=False, examples=[False])
    session_id: Optional[UUID] = Field(None, examples=["550e8400-e29b-41d4-a716-446655440000"])


class TokenPayload(BaseModel):
    """Payload du token JWT (usage interne)"""
    sub: UUID = Field(..., examples=["550e8400-e29b-41d4-a716-446655440000"])
    email: str = Field(..., examples=["jean.dupont@example.com"])
    role: Literal["OWNER", "MEMBER"] = Field(..., examples=["MEMBER"])
    exp: int = Field(..., examples=[1735987200])