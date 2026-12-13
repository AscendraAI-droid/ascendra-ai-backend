import os
from dotenv import load_dotenv
from tavily import TavilyClient
from sqlalchemy.orm import Session
from app.models import Knowledge, Memory


load_dotenv()

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


def web_search(question: str):
    response = tavily_client.search(
        query=question,
        search_depth="advanced",
        max_results=5
    )

    results = []

    for result in response["results"]:
        results.append({
            "title": result["title"],
            "url": result["url"],
            "content": result["content"][:1000]
        })

    return results


def extract_keywords(question: str):
    stop_words = {
        "the", "a", "an", "is", "are", "am",
        "how", "can", "i", "my", "to", "do",
        "what", "why", "for", "of", "and",
        "in", "on", "with", "want", "should"
    }

    words = question.lower().split()

    keywords = [
        word.strip(".,!?")
        for word in words
        if word.strip(".,!?") not in stop_words
    ]

    return keywords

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