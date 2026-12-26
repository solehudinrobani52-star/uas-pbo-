from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.user import UserCreate, UserRead, UserUpdate
from services.user_service import UserService

router = APIRouter(prefix="/api/users", tags=["Manajemen Pengguna"])

def get_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)

@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, service: UserService = Depends(get_service)):
    try:
        return service.add_user(payload)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc

@router.get("", response_model=list[UserRead])
def read_users(offset: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=500), service: UserService = Depends(get_service)):
    return service.list_users(offset, limit)

@router.get("/{user_id}", response_model=UserRead)
def read_user(user_id: int, service: UserService = Depends(get_service)):
    user = service.find_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User tidak ditemukan.")
    return user

@router.patch("/{user_id}", response_model=UserRead)
def patch_user(user_id: int, payload: UserUpdate, service: UserService = Depends(get_service)):
    user = service.find_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User tidak ditemukan.")
    try:
        return service.edit_user(user, payload)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc

@router.delete("/{user_id}")
def delete_user(user_id: int, service: UserService = Depends(get_service)):
    user = service.find_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User tidak ditemukan.")
    service.remove_user(user)
    return {"message": "Data user berhasil dihapus", "user_id": user_id}
