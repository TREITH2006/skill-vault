from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base, TimestampMixin

class Timeline(Base, TimestampMixin):
    __tablename__ = "timeline"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    milestone_text = Column(String(255), nullable=False)
    milestone_description = Column(Text, nullable=True)
    milestone_date = Column(DateTime, nullable=False)
    
    # Relationship
    user = relationship("User", back_populates="timeline_events")
    
    def __repr__(self):
        return f"<Timeline(id={self.id}, user_id={self.user_id}, milestone={self.milestone_text})>"
