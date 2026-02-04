from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base
from app.models.enums import TypeDonnee

class DonneePlateforme(Base):
    __tablename__ = "donnee_plateforme"
    
    id_data = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    compte_plateforme_id = Column(UUID(as_uuid=True), ForeignKey("compte_plateforme.id_compte_plateforme"), nullable=False)
    type = Column(Enum(TypeDonnee), nullable=False)
    payload = Column(JSON, nullable=False)
    collected_at = Column(DateTime(timezone=True), default=utc_now)
    
    # Relations
    compte_plateforme = relationship("ComptePlateforme", back_populates="donnees")
