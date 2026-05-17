from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class TimelineBase(BaseModel):
    milestone_text: str = Field(..., min_length=1, max_length=255)
    milestone_description: Optional[str] = None
    milestone_date: datetime

class TimelineCreate(TimelineBase):
    pass

class TimelineUpdate(BaseModel):
    milestone_text: Optional[str] = None
    milestone_description: Optional[str] = None
    milestone_date: Optional[datetime] = None

class TimelineResponse(TimelineBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
