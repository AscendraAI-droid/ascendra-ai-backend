# Ascendra.ai — Backend

The backend powering **Ascendra.ai**, a platform designed to help people turn their dreams into reality through personalized guidance, actionable missions, knowledge, and progress tracking.

Built with FastAPI and PostgreSQL, this backend provides authentication, dream management, personalized AI interactions, and progress management through a REST API.

## Table of Contents

- [Overview](#overview)
- [Core Features](#core-features)
- [Technology Stack](#technology-stack)
- [Project Architecture](#project-architecture)
- [API Reference](#api-reference)
- [Environment Variables](#environment-variables)
- [Installation](#installation)
- [Running the Server](#running-the-server)
- [API Documentation](#api-documentation)
- [Authentication and Security](#authentication-and-security)
- [AI Integration](#ai-integration)
- [Testing](#testing)

## Overview

Ascendra.ai is built around the idea that achieving a dream requires more than motivation. It requires understanding, knowledge, consistent action, and progress.

The backend provides the foundation for this experience by managing user data, dreams, memories, conversations, missions, and progress.

It also integrates AI capabilities to provide contextual guidance based on relevant user information and knowledge.

## Core Features

### Authentication and User Management
- User registration and login.
- Password hashing.
- JWT-based authentication.
- Protected user information.

### Dream Management
- Create and retrieve personal dreams.
- Update existing dreams.
- Delete dreams.
- Manage dream ownership.

### AI-Powered Guidance
- Contextual AI conversations.
- Integration with NVIDIA's API.
- Conversation history.
- Relevant user context and memories.
- Internal knowledge integration.
- Web search fallback using Tavily.

### Missions and Progress
- Create missions.
- Retrieve daily missions.
- Mark missions as completed.
- Update dream progress.

### Memory Management
- Store and retrieve user memories.
- Delete memories.

### Knowledge Management
- Manage knowledge entries.
- Register knowledge sources.

### Dashboard
- Retrieve dashboard information.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| JWT | Authentication |
| bcrypt | Password hashing |
| python-jose | JWT encoding and decoding |
| NVIDIA API | AI model provider |
| OpenAI Python SDK | API client used to communicate with NVIDIA |
| Tavily | Web search integration |
| python-dotenv | Environment variable management |

## Project Architecture

```text
backend/
│
├── app/
│   ├── main.py
│   ├── auth.py
│   ├── coach.py
│   ├── database.py
│   ├── security.py
│   ├── models.py
│   ├── schemas.py
│   ├── create_tables.py
│   │
│   ├── models/
│   │   ├── conversation.py
│   │   ├── dream.py
│   │   ├── knowledge.py
│   │   ├── memory.py
│   │   ├── message.py
│   │   ├── mission.py
│   │   ├── progress.py
│   │   └── user.py
│   │
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── coach.py
│   │   ├── conversation.py
│   │   ├── dream.py
│   │   ├── knowledge.py
│   │   ├── memory.py
│   │   ├── mission.py
│   │   ├── progress.py
│   │   └── user.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── coach.py
│   │   ├── conversations.py
│   │   ├── dashboard.py
│   │   ├── dreams.py
│   │   ├── knowledge.py
│   │   ├── memories.py
│   │   ├── missions.py
│   │   ├── progress.py
│   │   └── users.py
│   │
│   ├── prompts/
│   │   └── coach.py
│   │
│   ├── services/
│   │   └── coach.py
│   │
│   ├── test_auth.py
│   ├── test_coach.py
│   ├── test_db.py
│   └── test_nvidia.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Main Components

- **routers/** — API endpoints and request handling.
- **models/** — Database models.
- **schemas/** — Pydantic schemas for data validation.
- **services/** — Application service logic.
- **prompts/** — AI prompt definitions.
- **database.py** — PostgreSQL connection and database sessions.
- **security.py** — Password hashing and JWT utilities.
- **main.py** — FastAPI application configuration and router registration.

## API Reference

The following endpoints are registered in the current application.

### General

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health information |
| GET | `/about` | Application information |

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate a user |
| GET | `/me` | Retrieve authenticated user information |

### AI Coach

| Method | Endpoint | Description |
|---|---|---|
| POST | `/coach/chat` | Interact with the AI guidance system |

### Dreams

| Method | Endpoint | Description |
|---|---|---|
| POST | `/dreams` | Create a dream |
| GET | `/dreams` | Retrieve user dreams |
| PUT | `/dreams/{dream_id}` | Update a dream |
| DELETE | `/dreams/{dream_id}` | Delete a dream |
| PUT | `/dreams/{dream_id}/progress` | Update dream progress |

### Conversations

| Method | Endpoint | Description |
|---|---|---|
| POST | `/conversations` | Create a conversation |
| POST | `/conversations/{conversation_id}/messages` | Add a message |
| GET | `/conversations/{conversation_id}/messages` | Retrieve conversation messages |

### Memories

| Method | Endpoint | Description |
|---|---|---|
| POST | `/memories` | Create a memory |
| GET | `/memories` | Retrieve memories |
| DELETE | `/memories/{memory_id}` | Delete a memory |

### Missions

| Method | Endpoint | Description |
|---|---|---|
| POST | `/missions` | Create a mission |
| GET | `/missions/daily` | Retrieve daily missions |
| PUT | `/missions/{mission_id}/complete` | Complete a mission |

### Knowledge

| Method | Endpoint | Description |
|---|---|---|
| POST | `/knowledge/sources` | Register a knowledge source |
| POST | `/knowledge` | Add a knowledge entry |

### Dashboard

| Method | Endpoint | Description |
|---|---|---|
| GET | `/dashboard` | Retrieve dashboard information |

## Environment Variables

The application uses environment variables to manage sensitive configuration.

Create a `.env` file in the backend root directory using `.env.example` as a template.

Required variables:

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL connection URL |
| `JWT_SECRET_KEY` | Secret used to sign JWT tokens |
| `NVIDIA_API_KEY` | NVIDIA API authentication key |
| `TAVILY_API_KEY` | Tavily API authentication key |

Example configuration:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/ascendra
JWT_SECRET_KEY=your_secure_secret
NVIDIA_API_KEY=your_nvidia_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**Never commit your actual `.env` file or expose API keys and database credentials.**

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/ascendra-ai-backend.git
cd ascendra-ai-backend
```

Replace `YOUR_GITHUB_USERNAME` with the appropriate GitHub account name.

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
```

### 3. Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure environment variables

Create your `.env` file using `.env.example` and provide your own configuration values.

### 6. Configure PostgreSQL

Make sure PostgreSQL is installed and running, and that the database specified in `DATABASE_URL` exists.

## Running the Server

Start the development server with:

```powershell
uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically provides interactive API documentation.

Once the server is running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Authentication and Security

The backend implements:

- JWT-based authentication.
- HS256 token signing.
- Access tokens with a 30-minute expiration.
- bcrypt password hashing.
- Environment-based secret management.
- Database sessions managed through SQLAlchemy.

The JWT secret and API credentials must remain private.

## AI Integration

The AI integration uses the OpenAI Python SDK as an API client with NVIDIA's API endpoint.

The configured NVIDIA endpoint is:

```text
https://integrate.api.nvidia.com/v1
```

Tavily is integrated to support web search.

The AI guidance system is designed to use contextual information, including relevant user data, memories, conversation history, and knowledge.

## Testing

The repository includes test scripts for several backend components:

```text
app/test_auth.py
app/test_coach.py
app/test_db.py
app/test_nvidia.py
```

Tests may require a configured PostgreSQL database and valid API credentials, depending on the component being tested.

Run individual test scripts according to their implementation and configuration.

---

## Project Status

**Backend V1 — Implemented and tested.**

This repository contains the backend of Ascendra.ai. The frontend is maintained separately and is not included in this repository.

## License

No license has been specified yet.
