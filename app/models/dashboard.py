from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Enum, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.database import Base

class Dashboard(Base):
    __tablename__ = "dashboard"
    
    id_dashboard = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    client_id = Column(UUID(as_uuid=True), ForeignKey("client.id_client"), nullable=False, unique=True)
    metrics = Column(JSON)
    
    # Relations
    client = relationship("Client", back_populates="dashboard")