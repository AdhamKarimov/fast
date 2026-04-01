from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class User(BaseModel):
    name: str
    email: str


class DeleteUser(BaseModel):
    user_id: int


users_db = []


@router.get("/")
async def user_list():
    return {"users": users_db}


@router.get("/about")
async def about():
    return {"message": "Foydalanuvchilar sahifasi"}



@router.post("/add")
async def create_user(user: User):
    new_user = {
        "user_id": len(users_db) + 1,
        "name": user.name,
        "email": user.email
    }
    users_db.append(new_user)
    return {"message": "Foydalanuvchi qo'shildi", "user": new_user}


@router.post("/delete")
async def delete_user(data: DeleteUser):
    index = data.user_id - 1
    if index < 0 or index >= len(users_db):
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi")
    deleted = users_db.pop(index)
    return {"message": "O'chirildi", "user": deleted}