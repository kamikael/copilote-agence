

from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class Relance(Base):
    __tablename__ = "relance"
    
    id_relance = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    client_id = Column(UUID(as_uuid=True), ForeignKey("client.id_client"), nullable=False)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    nom = Column(String(255), nullable=False)
    canal = Column(String(100))
    message_template = Column(Text)
    statut = Column(String(50))
    date_lancement = Column(DateTime)
    date_creation = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    client = relationship("Client", back_populates="relances")
    equipe = relationship("Equipe", back_populates="relances")
    envois = relationship("EnvoiRelance", back_populates="relance")
    workflows = relationship("Workflow", back_populates="relance")