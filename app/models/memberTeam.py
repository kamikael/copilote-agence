from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base
from app.models.enums import RoleEquipe





class EquipeMembre(Base):
    __tablename__ = "equipe_membre"
    
    id_membre = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id_user"), nullable=False)
    role_equipe = Column(Enum(RoleEquipe), nullable=False)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    equipe = relationship("Equipe", back_populates="membres")
    user = relationship("Utilisateur", back_populates="membres_equipes")
    regles_routage = relationship("RegleRoutage", back_populates="agent")
