
from sqlalchemy import String, Enum, DateTime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base
from app.models.enums import RoleGlobal, UserStatus

class Utilisateur(Base):
    __tablename__ = "utilisateur"
    
    id_user = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role_global = Column(Enum(RoleGlobal), default=RoleGlobal.MEMBER)
    statut = Column(Enum(UserStatus), default=UserStatus.ACTIVE)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    equipe_possedee = relationship("Equipe", back_populates="owner", foreign_keys="Equipe.owner_id")
    membres_equipes = relationship("EquipeMembre", back_populates="user")
    clients_crees = relationship("Client", back_populates="created_by_user", foreign_keys="Client.created_by")
    sessions = relationship("UserSession", back_populates="user")
    password_resets = relationship("PasswordReset", back_populates="user")
    demandes_envoyees = relationship("DemandeEquipe", back_populates="user")
