from fastapi import APIRouter, HTTPException
from http import HTTPStatus

from ..schemas import User

router = APIRouter(
    prefix='/users',
    tags=['users'],
)

db = []

@router.post('/', status_code=HTTPStatus.CREATED)
def create_user(user: User):
    for existing_user in db:
        if existing_user.id == user.id:
            raise HTTPException(status_code=HTTPStatus.BAD_REQUEST, detail="User with this ID already exists")
    db.append(user)
    return user

@router.get('/', status_code=HTTPStatus.OK)
def get_users():
    return db

@router.get('/{user_id}', status_code=HTTPStatus.OK)
def get_user(user_id: int):
    for user in db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")

@router.put('/{user_id}', status_code=HTTPStatus.OK)
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(db):
        if user.id == user_id:
            db[index] = updated_user
            return updated_user
    raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")

@router.delete('/{user_id}', status_code=HTTPStatus.OK)
def delete_user(user_id: int):
    for index, user in enumerate(db):
        if user.id == user_id:
            del db[index]
            return {"message": "User deleted"}
    raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="User not found")