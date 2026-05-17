from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from datetime import datetime
from app.models.base import Base, TimestampMixin

class ProficiencyLevel(str, PyEnum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"
    EXPERT = "Expert"

class SkillCategory(str, PyEnum):
    BACKEND = "Backend"
    FRONTEND = "Frontend"
    DEVOPS = "DevOps"
    DATABASE = "Database"
    TOOLS = "Tools"
    OTHER = "Other"

class Skill(Base, TimestampMixin):
    __tablename__ = "skills"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    skill_name = Column(String(100), nullable=False, index=True)
    category = Column(String(50), default=SkillCategory.OTHER, nullable=False)
    proficiency = Column(String(20), default=ProficiencyLevel.BEGINNER, nullable=False)
    description = Column(Text, nullable=True)
    date_learned = Column(DateTime, nullable=False)
    part_number = Column(Integer, default=1, nullable=False)
    resources_used = Column(Text, nullable=True)
    
    # Relationship
    owner = relationship("User", back_populates="skills")
    
    def __repr__(self):
        return f"<Skill(id={self.id}, name={self.skill_name}, user_id={self.user_id})>"
