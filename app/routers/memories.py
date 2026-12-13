from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Memory
from app.schemas import MemoryCreate
from app.auth import get_current_user


router = APIRouter()


@router.post("/memories", status_code=201)
def create_memory(
    memory: MemoryCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_memory = Memory(
        content=memory.content,
        user_id=current_user.id
    )

    db.add(new_memory)
    db.commit()
    db.refresh(new_memory)

    return {
        "id": new_memory.id,
        "content": new_memory.content
    }


@router.get("/memories")
def get_memories(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    memories = (
        db.query(Memory)
        .filter(Memory.user_id == current_user.id)
        .all()
    )

    return memories


@router.delete("/memories/{memory_id}")
def delete_memory(
    memory_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    memory = (
        db.query(Memory)
        .filter(
            Memory.id == memory_id,
            Memory.user_id == current_user.id
        )
        .first()
    )

    if not memory:
        raise HTTPException(
            status_code=404,
            detail="Memory not found."
        )

    db.delete(memory)
    db.commit()

    return {
        "message": "Memory deleted successfully."
    }