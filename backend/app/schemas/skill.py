from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class SkillCategoryEnum(str, Enum):
    BACKEND = "Backend"
    FRONTEND = "Frontend"
    DEVOPS = "DevOps"
    DATABASE = "Database"
    TOOLS = "Tools"
    OTHER = "Other"

class ProficiencyEnum(str, Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"
    EXPERT = "Expert"

class SkillBase(BaseModel):
    skill_name: str = Field(..., min_length=1, max_length=100)
    category: SkillCategoryEnum = SkillCategoryEnum.OTHER
    proficiency: ProficiencyEnum = ProficiencyEnum.BEGINNER
    description: Optional[str] = None
    date_learned: datetime
    part_number: int = Field(default=1, ge=1)
    resources_used: Optional[str] = None

class SkillCreate(SkillBase):
    pass

class SkillUpdate(BaseModel):
    skill_name: Optional[str] = None
    category: Optional[SkillCategoryEnum] = None
    proficiency: Optional[ProficiencyEnum] = None
    description: Optional[str] = None
    date_learned: Optional[datetime] = None
    part_number: Optional[int] = None
    resources_used: Optional[str] = None

class SkillResponse(SkillBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
