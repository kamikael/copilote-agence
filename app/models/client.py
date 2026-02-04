from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class Client(Base):
    __tablename__ = "client"
    
    id_client = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    created_by = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id_user"), nullable=False)
    nom = Column(String(255), nullable=False)
    email = Column(String(255))
    entreprise = Column(String(255))
    secteur = Column(String(255))
    site_web = Column(String(500))
    statut = Column(String(50))
    date_creation = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    equipe = relationship("Equipe", back_populates="clients")
    created_by_user = relationship("Utilisateur", back_populates="clients_crees", foreign_keys=[created_by])
    leads = relationship("Lead", back_populates="client")
    campagnes = relationship("Campagne", back_populates="client")
    relances = relationship("Relance", back_populates="client")
    dashboard = relationship("Dashboard", back_populates="client", uselist=False)
    comptes_plateformes = relationship("ComptePlateforme", back_populates="client")
    automation_toggles = relationship("AutomationToggle", back_populates="client")

