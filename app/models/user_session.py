
from sqlalchemy import String, Enum, DateTime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.utils.time import utc_now
from datetime import datetime, timezone
from app.database import Base

class UserSession(Base):
    __tablename__ = "user_session"
    
    id_session = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id_user"), nullable=False)
    refresh_token = Column(String(500), nullable=False, unique=True)
    ip_address = Column(String(45))
    user_agent = Column(Text)
    created_at = Column(DateTime(timezone=True), default=utc_now)
    expires_at = Column(DateTime, nullable=False)
    revoked_at = Column(DateTime, nullable=True)
    
    # Relations
    user = relationship("Utilisateur", back_populates="sessions")

