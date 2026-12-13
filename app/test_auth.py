from app.auth import get_current_user
from app.database import SessionLocal
from fastapi.security import HTTPAuthorizationCredentials


token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJib2JAZXhhbXBsZS5jb20ifQ.gEe_F9Jb0Ye0jWwznYyBEYai8kLS0VK5_alYtQxgLAw"

credentials = HTTPAuthorizationCredentials(
    scheme="Bearer",
    credentials=token
)

db = SessionLocal()

try:
    user = get_current_user(credentials=credentials, db=db)

    print("Authenticated user:")
    print("Name:", user.name)
    print("Email:", user.email)

finally:
    db.close()