#### USERS DB API ####

from fastapi import APIRouter, HTTPException, status
from bson import ObjectId

from db.models.user import User
from db.schemas.user import user_schema, users_schema
from db.client import db_client


router = APIRouter(
    prefix="/users_db",
    tags=["users_db"],
    responses={404: {"message": "Not found"}}
)


@router.get("/", response_model=list[User])
async def users():
    return users_schema(db_client.local.users.find())


@router.get("/{id}", response_model=User)
async def user(id: str):
    return search_user_by_email("_id", ObjectId(id))


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: User):

    if type(search_user_by_email(user.email)) == User:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    user_dict = user.model_dump()
    del user_dict["id"]

    inserted_id = db_client.local.users.insert_one(user_dict).inserted_id

    new_user = user_schema(
        db_client.local.users.find_one({"_id": inserted_id})
    )

    return User(**new_user)


@router.put("/", response_model=User)
async def update_user(user: User):

    user_dict = user.model_dump()
    del user_dict["id"]

    found = db_client.local.users.find_one_and_replace(
        {"_id": ObjectId(user.id)},
        user_dict
    )

    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return search_user_by_email("_id", ObjectId(user.id))


@router.delete("/{id}")
async def delete_user(id: str):

    found = db_client.local.users.find_one_and_delete(
        {"_id": ObjectId(id)}
    )

    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return {"message": "User deleted"}


def search_user_by_email(email: str):
    try:
        user = db_client.local.users.find_one({"email": email})
        return User(**user_schema(user))

    except:
        return {"message": "User not found"}