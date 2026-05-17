from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.skill import Skill
from app.models.user import User
from app.schemas.skill import SkillCreate, SkillUpdate, SkillResponse
from app.dependencies import get_current_user
from typing import List

router = APIRouter()

@router.post("/", response_model=SkillResponse)
async def create_skill(
    skill: SkillCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new skill
    """
    db_skill = Skill(
        user_id=current_user.id,
        skill_name=skill.skill_name,
        category=skill.category,
        proficiency=skill.proficiency,
        description=skill.description,
        date_learned=skill.date_learned,
        part_number=skill.part_number,
        resources_used=skill.resources_used,
    )
    
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    
    return db_skill

@router.get("/", response_model=List[SkillResponse])
async def get_skills(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all skills for current user
    """
    skills = db.query(Skill).filter(Skill.user_id == current_user.id).all()
    return skills

@router.get("/{skill_id}", response_model=SkillResponse)
async def get_skill(
    skill_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get skill by ID
    """
    skill = db.query(Skill).filter(
        (Skill.id == skill_id) & (Skill.user_id == current_user.id)
    ).first()
    
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    return skill

@router.put("/{skill_id}", response_model=SkillResponse)
async def update_skill(
    skill_id: int,
    skill_update: SkillUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update a skill
    """
    skill = db.query(Skill).filter(
        (Skill.id == skill_id) & (Skill.user_id == current_user.id)
    ).first()
    
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    # Update fields
    if skill_update.skill_name:
        skill.skill_name = skill_update.skill_name
    if skill_update.category:
        skill.category = skill_update.category
    if skill_update.proficiency:
        skill.proficiency = skill_update.proficiency
    if skill_update.description is not None:
        skill.description = skill_update.description
    if skill_update.date_learned:
        skill.date_learned = skill_update.date_learned
    if skill_update.part_number:
        skill.part_number = skill_update.part_number
    if skill_update.resources_used is not None:
        skill.resources_used = skill_update.resources_used
    
    db.commit()
    db.refresh(skill)
    
    return skill

@router.delete("/{skill_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_skill(
    skill_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a skill
    """
    skill = db.query(Skill).filter(
        (Skill.id == skill_id) & (Skill.user_id == current_user.id)
    ).first()
    
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    db.delete(skill)
    db.commit()
    
    return None
