from http import HTTPStatus

from fastapi import APIRouter, HTTPException

from ..schemas import (
    UserDBSchema,
    UserListSchema,
    UserPublicSchema,
    UserSchema,
)

router = APIRouter(
    prefix='/users',
    tags=['users'],
)

database = []


@router.post(
    '/', status_code=HTTPStatus.CREATED, response_model=UserPublicSchema
)
def create_user(user: UserSchema):

    user_with_id = UserDBSchema(**user.model_dump(), id=len(database) + 1)

    database.append(user_with_id)

    return user_with_id


@router.get('/', status_code=HTTPStatus.OK, response_model=UserListSchema)
def read_users():
    return {'users': database}


@router.get(
    '/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublicSchema
)
def read_one_user(user_id: int):
    if user_id > len(database) or user_id <= 0:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail=f'User with id {user_id} not found',
        )

    return database[user_id - 1]


@router.put(
    '/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublicSchema
)
def update_user(user_id: int, user: UserSchema):
    if user_id > len(database) or user_id <= 0:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail=f'User with id {user_id} not found',
        )

    user_with_id = UserDBSchema(**user.model_dump(), id=user_id)
    database[user_id - 1] = user_with_id

    return user_with_id


@router.delete('/{user_id}', status_code=HTTPStatus.OK)
def delete_user(user_id: int):
    if user_id > len(database) or user_id <= 0:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail=f'User with id {user_id} not found',
        )

    database.pop(user_id - 1)

    return {'detail': f'User with id {user_id} deleted successfully'}
