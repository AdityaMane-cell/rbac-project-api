from sqlalchemy import select

from app.core.security import hash_password
from app.db.base import Base
from app.db.database import SessionLocal, engine
from app.models.user import User, UserRole

Base.metadata.create_all(bind=engine)

email = input("Admin email: ").strip().lower()
username = input("Admin username: ").strip()
password = input("Admin password: ").strip()

with SessionLocal() as db:
    existing = db.scalar(
        select(User).where((User.email == email) | (User.username == username))
    )
    if existing:
        raise SystemExit("Email or username already exists.")

    admin = User(
        email=email,
        username=username,
        hashed_password=hash_password(password),
        role=UserRole.ADMIN.value,
    )
    db.add(admin)
    db.commit()

print("Admin created.")
