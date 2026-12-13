from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.auth import router as auth_router
from app.routers.dreams import router as dreams_router
from app.routers.memories import router as memories_router
from app.routers.conversations import router as conversations_router
from app.routers.missions import router as missions_router
from app.routers.progress import router as progress_router
from app.routers.dashboard import router as dashboard_router
from app.routers.knowledge import router as knowledge_router
from app.routers.coach import router as coach_router


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router)

app.include_router(dreams_router)

app.include_router(memories_router)

app.include_router(conversations_router)

app.include_router(missions_router)

app.include_router(progress_router)

app.include_router(dashboard_router)

app.include_router(knowledge_router)

app.include_router(coach_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Ascendra.ai!",
        "status": "Backend is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "database": "not connected",
        "openai": "not connected",
        "version": "0.1"
    }


@app.get("/about")
def about():
    return {
        "name": "Ascendra.ai",
        "mission": "Help people achieve their dreams using AI.",
        "version": "0.1"
    }
