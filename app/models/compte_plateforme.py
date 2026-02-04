
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base
from app.models.enums import StatutCompte

class ComptePlateforme(Base):
    __tablename__ = "compte_plateforme"
    
    id_compte_plateforme = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    client_id = Column(UUID(as_uuid=True), ForeignKey("client.id_client"), nullable=False)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    plateforme_id = Column(UUID(as_uuid=True), ForeignKey("plateforme.id_plateforme"), nullable=False)
    external_account_id = Column(String(255))
    nom_compte = Column(String(255))
    statut = Column(Enum(StatutCompte), default=StatutCompte.CONNECTED)
    connected_at = Column(DateTime(timezone=True), default=utc_now)
    last_sync_at = Column(DateTime, nullable=True)
    
    # Relations
    client = relationship("Client", back_populates="comptes_plateformes")
    equipe = relationship("Equipe", back_populates="comptes_plateformes")
    plateforme = relationship("Plateforme", back_populates="comptes")
    auth_oauth = relationship("AuthOAuth", back_populates="compte_plateforme", uselist=False)
    sync_jobs = relationship("SyncJob", back_populates="compte_plateforme")
    donnees = relationship("DonneePlateforme", back_populates="compte_plateforme")
    leads = relationship("Lead", back_populates="compte_plateforme")
