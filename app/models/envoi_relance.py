from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class EnvoiRelance(Base):
    __tablename__ = "envoi_relance"
    
    id_envoi = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    relance_id = Column(UUID(as_uuid=True), ForeignKey("relance.id_relance"), nullable=False)
    lead_id = Column(UUID(as_uuid=True), ForeignKey("lead.id_lead"), nullable=False)
    canal = Column(String(100))
    message_personnalise = Column(Text)
    statut = Column(String(50))
    date_envoi = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    relance = relationship("Relance", back_populates="envois")
    lead = relationship("Lead", back_populates="envois_relance")
    
