from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class Lead(Base):
    __tablename__ = "lead"
    
    id_lead = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    client_id = Column(UUID(as_uuid=True), ForeignKey("client.id_client"), nullable=False)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    compte_plateforme_id = Column(UUID(as_uuid=True), ForeignKey("compte_plateforme.id_compte_plateforme"), nullable=True)
    full_name = Column(String(255))
    email = Column(String(255))
    phone = Column(String(50))
    message = Column(Text)
    company = Column(String(255))
    website = Column(String(500))
    sector = Column(String(255))
    company_size = Column(String(50))
    budget_range = Column(String(100))
    source = Column(String(255))
    status = Column(String(50))
    score = Column(Integer)
    intent = Column(String(100))
    enriched = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    client = relationship("Client", back_populates="leads")
    equipe = relationship("Equipe", back_populates="leads")
    compte_plateforme = relationship("ComptePlateforme", back_populates="leads")
    events = relationship("LeadEvent", back_populates="lead")
    envois_relance = relationship("EnvoiRelance", back_populates="lead")

