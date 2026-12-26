from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from models.user import User
from schemas.user import UserCreate, UserUpdate

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def list_users(self, offset: int = 0, limit: int = 100) -> list[User]:
        stmt = select(User).order_by(User.id).offset(offset).limit(limit)
        return list(self.db.scalars(stmt).all())

    def find_user(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)

    def add_user(self, data: UserCreate) -> User:
        user = User(**data.model_dump())
        self.db.add(user)
        self._commit()
        self.db.refresh(user)
        return user

    def edit_user(self, user: User, data: UserUpdate) -> User:
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(user, key, value)
        self._commit()
        self.db.refresh(user)
        return user

    def remove_user(self, user: User) -> None:
        self.db.delete(user)
        self._commit()

    def _commit(self):
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise ValueError("Email sudah digunakan. Gunakan email lain.") from exc
