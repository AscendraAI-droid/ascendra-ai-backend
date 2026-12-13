from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Dream
from app.schemas import DreamCreate, DreamUpdate
from app.auth import get_current_user


router = APIRouter()


@router.post("/dreams", status_code=201)
def create_dream(
    dream: DreamCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_dream = Dream(
        title=dream.title,
        user_id=current_user.id
    )

    db.add(new_dream)
    db.commit()
    db.refresh(new_dream)

    return {
        "id": new_dream.id,
        "title": new_dream.title
    }


@router.get("/dreams")
def get_dreams(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    dreams = (
        db.query(Dream)
        .filter(Dream.user_id == current_user.id)
        .all()
    )

    return dreams


@router.put("/dreams/{dream_id}")
def update_dream(
    dream_id: int,
    dream: DreamUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing_dream = (
        db.query(Dream)
        .filter(
            Dream.id == dream_id,
            Dream.user_id == current_user.id
        )
        .first()
    )

    if not existing_dream:
        raise HTTPException(
            status_code=404,
            detail="Dream not found."
        )

    existing_dream.title = dream.title

    db.commit()
    db.refresh(existing_dream)

    return {
        "id": existing_dream.id,
        "title": existing_dream.title
    }


@router.delete("/dreams/{dream_id}")
def delete_dream(
    dream_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    existing_dream = (
        db.query(Dream)
        .filter(
            Dream.id == dream_id,
            Dream.user_id == current_user.id
        )
        .first()
    )

    if not existing_dream:
        raise HTTPException(
            status_code=404,
            detail="Dream not found."
        )

    db.delete(existing_dream)
    db.commit()

    return {
        "message": "Dream deleted successfully."
    }