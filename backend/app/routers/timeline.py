from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.timeline import Timeline
from app.models.user import User
from app.schemas.timeline import TimelineCreate, TimelineUpdate, TimelineResponse
from app.dependencies import get_current_user
from typing import List

router = APIRouter()

@router.post("/", response_model=TimelineResponse)
async def create_timeline(
    timeline: TimelineCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new timeline milestone
    """
    db_timeline = Timeline(
        user_id=current_user.id,
        milestone_text=timeline.milestone_text,
        milestone_description=timeline.milestone_description,
        milestone_date=timeline.milestone_date,
    )
    
    db.add(db_timeline)
    db.commit()
    db.refresh(db_timeline)
    
    return db_timeline

@router.get("/", response_model=List[TimelineResponse])
async def get_timeline(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all timeline events for current user
    """
    events = db.query(Timeline).filter(Timeline.user_id == current_user.id).order_by(Timeline.milestone_date).all()
    return events

@router.get("/{timeline_id}", response_model=TimelineResponse)
async def get_timeline_event(
    timeline_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get timeline event by ID
    """
    event = db.query(Timeline).filter(
        (Timeline.id == timeline_id) & (Timeline.user_id == current_user.id)
    ).first()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Timeline event not found"
        )
    
    return event

@router.put("/{timeline_id}", response_model=TimelineResponse)
async def update_timeline(
    timeline_id: int,
    timeline_update: TimelineUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update a timeline event
    """
    event = db.query(Timeline).filter(
        (Timeline.id == timeline_id) & (Timeline.user_id == current_user.id)
    ).first()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Timeline event not found"
        )
    
    if timeline_update.milestone_text:
        event.milestone_text = timeline_update.milestone_text
    if timeline_update.milestone_description is not None:
        event.milestone_description = timeline_update.milestone_description
    if timeline_update.milestone_date:
        event.milestone_date = timeline_update.milestone_date
    
    db.commit()
    db.refresh(event)
    
    return event

@router.delete("/{timeline_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_timeline(
    timeline_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a timeline event
    """
    event = db.query(Timeline).filter(
        (Timeline.id == timeline_id) & (Timeline.user_id == current_user.id)
    ).first()
    
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Timeline event not found"
        )
    
    db.delete(event)
    db.commit()
    
    return None
