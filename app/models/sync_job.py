from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base
from app.models.enums import TypeSync, StatutSync

class SyncJob(Base):
    __tablename__ = "sync_job"
    
    id_sync = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    compte_plateforme_id = Column(UUID(as_uuid=True), ForeignKey("compte_plateforme.id_compte_plateforme"), nullable=False)
    type = Column(Enum(TypeSync), nullable=False)
    statut = Column(Enum(StatutSync), default=StatutSync.PENDING)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)
    
    # Relations
    compte_plateforme = relationship("ComptePlateforme", back_populates="sync_jobs")



