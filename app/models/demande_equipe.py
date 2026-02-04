
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base
from app.models.enums import StatutDemande, TypeDemande

class DemandeEquipe(Base):
    __tablename__ = "demande_equipe"
    
    id_demande = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id_user"), nullable=False)
    type = Column(Enum(TypeDemande), nullable=False)
    statut = Column(Enum(StatutDemande), default=StatutDemande.PENDING)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    responded_at = Column(DateTime, nullable=True)
    handled_by = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id_user"), nullable=True)
    
    # Relations
    equipe = relationship("Equipe", back_populates="demandes")
    user = relationship("Utilisateur", back_populates="demandes_envoyees", foreign_keys=[user_id])
