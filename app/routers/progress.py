from datetime import datetime

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth import get_current_user
from app.models import Dream, Progress
from app.schemas.progress import ProgressUpdate


router = APIRouter()


@router.put("/dreams/{dream_id}/progress")
def update_progress(
    dream_id: int,
    progress_data: ProgressUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    dream = db.query(Dream).filter(
        Dream.id == dream_id,
        Dream.user_id == current_user.id
    ).first()

    if not dream:
        raise HTTPException(
            status_code=404,
            detail="Dream not found."
        )

    progress = db.query(Progress).filter(
        Progress.dream_id == dream_id,
        Progress.user_id == current_user.id
    ).first()

    if not progress:
        progress = Progress(
            user_id=current_user.id,
            dream_id=dream_id,
            progress=progress_data.progress
        )
        db.add(progress)
    else:
        progress.progress = progress_data.progress
        progress.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(progress)

    return progress