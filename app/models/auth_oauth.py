from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.database import Base

class AuthOAuth(Base):
    __tablename__ = "auth_oauth"
    
    id_auth = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    compte_plateforme_id = Column(UUID(as_uuid=True), ForeignKey("compte_plateforme.id_compte_plateforme"), nullable=False, unique=True)
    access_token = Column(Text, nullable=False)
    refresh_token = Column(Text)
    scope = Column(String(500))
    expires_at = Column(DateTime, nullable=False)
    
    # Relations
    compte_plateforme = relationship("ComptePlateforme", back_populates="auth_oauth")
