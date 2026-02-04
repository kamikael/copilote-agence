from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.database import Base

class RegleRoutage(Base):
    __tablename__ = "regle_routage"
    
    id_rule = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    equipe_id = Column(UUID(as_uuid=True), ForeignKey("equipe.id_equipe"), nullable=False)
    agent_id = Column(UUID(as_uuid=True), ForeignKey("equipe_membre.id_membre"), nullable=False)
    name = Column(String(255), nullable=False)
    conditions = Column(JSON, nullable=False)
    priority = Column(Integer, default=0)
    active = Column(Boolean, default=True)
    
    # Relations
    equipe = relationship("Equipe", back_populates="regles_routage")
    agent = relationship("EquipeMembre", back_populates="regles_routage")