from datetime import datetime, date, timedelta

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Dream, Mission
from app.schemas import MissionCreate
from app.auth import get_current_user


router = APIRouter()


@router.post("/missions", status_code=201)
def create_mission(
    mission: MissionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    dream = db.query(Dream).filter(
        Dream.id == mission.dream_id,
        Dream.user_id == current_user.id
    ).first()

    if not dream:
        raise HTTPException(
            status_code=404,
            detail="Dream not found."
        )

    new_mission = Mission(
        user_id=current_user.id,
        dream_id=mission.dream_id,
        title=mission.title,
        description=mission.description
    )

    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)

    return new_mission


@router.put("/missions/{mission_id}/complete")
def complete_mission(
    mission_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    mission = db.query(Mission).filter(
        Mission.id == mission_id,
        Mission.user_id == current_user.id
    ).first()

    if not mission:
        raise HTTPException(
            status_code=404,
            detail="Mission not found."
        )

    mission.completed = True

    db.commit()
    db.refresh(mission)

    return mission


@router.get("/missions/daily")
def get_daily_missions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    today = date.today()
    tomorrow = today + timedelta(days=1)

    missions = db.query(Mission).filter(
        Mission.user_id == current_user.id,
        Mission.created_at >= datetime.combine(
            today,
            datetime.min.time()
        ),
        Mission.created_at < datetime.combine(
            tomorrow,
            datetime.min.time()
        )
    ).all()

    return missions