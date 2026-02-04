from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class Workflow(Base):
    __tablename__ = "workflow"
    
    id_workflow = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    relance_id = Column(UUID(as_uuid=True), ForeignKey("relance.id_relance"), nullable=False)
    type = Column(String(100))
    actif = Column(Boolean, default=True)
    date_creation = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    relance = relationship("Relance", back_populates="workflows")
