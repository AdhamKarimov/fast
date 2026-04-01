from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class Author(BaseModel):
    name: str
    email: str


class DeleteUser(BaseModel):
    author_: int


author_db = []


@router.get("/")
async def user_list():
    return {"users": author_db}


@router.get("/about")
async def about():
    return {"message": "author sahifasi"}



@router.post("/add")
async def create_user(user: Author):
    new_user = {
        "user_id": len(author_db) + 1,
        "name": user.name,
        "email": user.email
    }
    author_db.append(new_user)
    return {"message": "author qo'shildi", "user": new_user}


@router.post("/delete")
async def delete_user(data: DeleteUser):
    index = data.user_id - 1
    if index < 0 or index >= len(author_db):
        raise HTTPException(status_code=404, detail="author topilmadi")
    deleted = author_db.pop(index)
    return {"message": "O'chirildi", "user": deleted}