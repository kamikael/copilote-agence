from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class Equipe(Base):
    __tablename__ = "equipe"
    
    id_equipe = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(String(255), nullable=False)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id_user"), nullable=False)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    owner = relationship("Utilisateur", back_populates="equipe_possedee", foreign_keys=[owner_id])
    membres = relationship("EquipeMembre", back_populates="equipe")
    clients = relationship("Client", back_populates="equipe")
    demandes = relationship("DemandeEquipe", back_populates="equipe")
    comptes_plateformes = relationship("ComptePlateforme", back_populates="equipe")
    leads = relationship("Lead", back_populates="equipe")
    regles_routage = relationship("RegleRoutage", back_populates="equipe")
    campagnes = relationship("Campagne", back_populates="equipe")
    relances = relationship("Relance", back_populates="equipe")

