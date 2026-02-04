
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.database import Base
from app.models.enums import NomPlateforme, TypePlateforme

class Plateforme(Base):
    __tablename__ = "plateforme"
    
    id_plateforme = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(Enum(NomPlateforme), nullable=False, unique=True)
    type = Column(Enum(TypePlateforme), nullable=False)
    logo_url = Column(String(500))
    
    # Relations
    comptes = relationship("ComptePlateforme", back_populates="plateforme")
