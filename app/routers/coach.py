from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Memory, Conversation, Message, Knowledge, Dream, Progress
from app.auth import get_current_user
from app.schemas.coach import CoachChatRequest
from app.coach import ask_coach
from app.services.coach import web_search, extract_keywords



router = APIRouter()


def find_knowledge(question: str, db: Session):
    keywords = extract_keywords(question)

    scores = {}

    for keyword in keywords:

        matches = db.query(Knowledge).filter(
            Knowledge.category.ilike(f"%{keyword}%") |
            Knowledge.concept.ilike(f"%{keyword}%") |
            Knowledge.principle.ilike(f"%{keyword}%")
        ).all()

        for knowledge in matches:

            if knowledge.id not in scores:
                scores[knowledge.id] = 0

            if keyword in knowledge.category.lower():
                scores[knowledge.id] += 3

            if keyword in knowledge.concept.lower():
                scores[knowledge.id] += 2

            if keyword in knowledge.principle.lower():
                scores[knowledge.id] += 1

    results = []

    for knowledge_id, score in scores.items():

        if score >= 3:

            knowledge = db.query(Knowledge).filter(
                Knowledge.id == knowledge_id
            ).first()

            results.append({
                "knowledge": knowledge,
                "score": score
            })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    if not results:
        return {
            "status": "insufficient",
            "message": "The Knowledge Base does not contain enough relevant information.",
            "knowledge": []
        }

    return {
        "status": "sufficient",
        "knowledge": results
    }


def find_relevant_memories(
    question: str,
    user_id: int,
    db: Session
):
    keywords = extract_keywords(question)

    memories = (
        db.query(Memory)
        .filter(Memory.user_id == user_id)
        .all()
    )

    scored_memories = []

    for memory in memories:

        content_lower = memory.content.lower()
        score = 0

        for keyword in keywords:
            if keyword in content_lower:
                score += 1

        if score > 0:
            scored_memories.append({
                "memory": memory.content,
                "score": score
            })

    scored_memories.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_memories


def build_coach_context(
    request: CoachChatRequest,
    current_user: User,
    conversation_history: str,
    memory_text: str,
    dream_text: str,
    progress_text: str,
    knowledge_text: str
):
    return f"""
USER INFORMATION
Name: {current_user.name}
Email: {current_user.email}

DREAM
{dream_text}

PROGRESS
{progress_text}

MEMORIES
{memory_text}

RELEVANT KNOWLEDGE
{knowledge_text}

CONVERSATION HISTORY
{conversation_history}

CURRENT QUESTION
{request.question}

COACH INSTRUCTIONS
- Follow the Ascendra personality and coaching philosophy.
- Use the user's dream when giving advice.
- Use the user's progress when relevant.
- Use memories when they are relevant.
- Use conversation history when it is relevant.
- Use relevant knowledge when available.
- Do not invent facts about the user.
- Do not assume information that is not provided.
- Be direct and action-oriented.
- Identify what is holding the user back when appropriate.
- Turn insight into a concrete next action.
"""

@router.post("/coach/chat")
def coach_chat(
    request: CoachChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    conversation = (
        db.query(Conversation)
        .filter(
            Conversation.id == request.conversation_id,
            Conversation.user_id == current_user.id
        )
        .first()
    )

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found."
        )

    messages = (
        db.query(Message)
        .filter(
            Message.conversation_id == conversation.id
        )
        .order_by(Message.id)
        .all()
    )

    if messages:
        conversation_history = "\n".join(
            f"{message.role.capitalize()}: {message.content}"
            for message in messages
        )
    else:
        conversation_history = (
            "No previous conversation messages."
        )

    relevant_memories = find_relevant_memories(
        request.question,
        current_user.id,
        db
    )

    if relevant_memories:
        memory_text = "\n".join(
            f"- {item['memory']}"
            for item in relevant_memories
        )
    else:
        memory_text = "No relevant memories found."

    dream = (
        db.query(Dream)
        .filter(
            Dream.user_id == current_user.id
        )
        .first()
    )

    if dream:
        dream_text = (
            f"Dream ID: {dream.id}\n"
            f"Dream title: {dream.title}"
        )
    else:
        dream_text = "No dream has been created yet."

    if dream:
        progress = (
            db.query(Progress)
            .filter(
                Progress.user_id == current_user.id,
                Progress.dream_id == dream.id
            )
            .order_by(Progress.updated_at.desc())
            .first()
        )

        if progress:
            progress_text = (
                f"Progress: {progress.progress}%\n"
                f"Last updated: {progress.updated_at}"
            )
        else:
            progress_text = (
                "No progress has been recorded for this dream."
            )
    else:
        progress_text = "No dream progress available."

    knowledge_response = find_knowledge(
        request.question,
        db
    )

    if knowledge_response["status"] == "sufficient":

        source = "knowledge_base"

        knowledge_items = []

        for item in knowledge_response["knowledge"]:

            knowledge = item["knowledge"]

            knowledge_items.append(
                f"Category: {knowledge.category}\n"
                f"Concept: {knowledge.concept}\n"
                f"Principle: {knowledge.principle}"
            )

        knowledge_text = "\n\n".join(
            knowledge_items
        )

    else:

        source = "web"

        web_results = web_search(
            request.question
        )

        if web_results:
            knowledge_text = "\n\n".join(
                f"Title: {result['title']}\n"
                f"URL: {result['url']}\n"
                f"Content: {result['content']}"
                for result in web_results
            )
        else:
            knowledge_text = (
                "No relevant external information found."
            )

    user_information = (
        f"Name: {current_user.name}\n"
        f"Email: {current_user.email}"
    )

    try:

        coach_response = ask_coach(
            user_information=user_information,
            memories=memory_text,
            dream=dream_text,
            progress=progress_text,
            relevant_knowledge=knowledge_text,
            conversation_history=conversation_history,
            current_question=request.question
        )

    except RuntimeError as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=request.question
    )

    db.add(user_message)

    assistant_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=coach_response
    )

    db.add(assistant_message)

    db.commit()

    return {
        "source": source,
        "response": coach_response
    }
