from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class LeadEvent(Base):
    __tablename__ = "lead_event"
    
    id_event = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    lead_id = Column(UUID(as_uuid=True), ForeignKey("lead.id_lead"), nullable=False)
    event_type = Column(String(100), nullable=False)
    description = Column(Text)
    metadata = Column(JSON)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    lead = relationship("Lead", back_populates="events")
