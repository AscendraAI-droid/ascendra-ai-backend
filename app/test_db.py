from app.database import SessionLocal
from app.models import User

db = SessionLocal()

user = User(
    name="Test User",
    email="testsqlalchemy@gmail.com",
    password_hash="TestPassword123"
)

db.add(user)
db.commit()

print("User saved successfully!")

db.close()