from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth import get_current_user
from app.models import User, Dream, Mission, Progress


router = APIRouter()


@router.get("/dashboard")
def get_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    dreams = db.query(Dream).filter(
        Dream.user_id == current_user.id
    ).all()

    missions = db.query(Mission).filter(
        Mission.user_id == current_user.id
    ).all()

    progress_records = db.query(Progress).filter(
        Progress.user_id == current_user.id
    ).all()

    total_missions = len(missions)

    completed_missions = len([
        mission for mission in missions
        if mission.completed
    ])

    if total_missions > 0:
        mission_completion_rate = (
            completed_missions / total_missions
        ) * 100
    else:
        mission_completion_rate = 0

    return {
        "dreams_count": len(dreams),
        "missions_count": total_missions,
        "completed_missions": completed_missions,
        "mission_completion_rate": mission_completion_rate,
        "progress": [
            {
                "dream_id": item.dream_id,
                "progress": item.progress
            }
            for item in progress_records
        ]
    }