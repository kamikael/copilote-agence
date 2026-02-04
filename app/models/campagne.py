from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.database import Base
from app.utils.time import utc_now
from datetime import datetime, timezone

class Campagne(Base):
    __tablename__ = "campagne"
    
    id_campagne = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    client_id = Column(UUID(as_uuid=True), ForeignKey("client.id_client"), nullable=False)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    nom = Column(String(255), nullable=False)
    canal = Column(String(100))
    budget = Column(Numeric(12, 2))
    date_debut = Column(DateTime)
    date_fin = Column(DateTime)
    statut = Column(String(50))
    
    # Relations
    client = relationship("Client", back_populates="campagnes")
    equipe = relationship("Equipe", back_populates="campagnes")