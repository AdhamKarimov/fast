from decimal import Decimal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()



class Book(BaseModel):
    name: str
    price: Decimal

class DeleteModel(BaseModel):
    book_id: int


book_db = [
    {"book_id": 1, "name": "Atom odatrlar", "price": 5000},
    {"book_id": 2, "name": "COC", "price": 8000},
    {"book_id": 3, "name": "Men", "price": 12000},
    {"book_id": 4, "name": "Muqadima", "price": 10000},
    {"book_id": 5, "name": "Python asoslari", "price": 15000},
]


@router.get('/')
async def book_list():
    return {'book':book_db}


@router.get('/about')
async def test():
    return {'message': 'Biz haqimizda'}


@router.post("/add")
async def create_book(book: Book):
    new_book = {
        "book_id": len(book_db)+1,
        "name": book.name,
        "price": book.price,
    }
    book_db.append(new_book)
    return {"message": "Mahsulot qo'shildi", "book": book}



@router.post("/delete")
async def delete_book(book: DeleteModel):
    index = book.book_id-1
    if index <0 or index >= len(book_db):
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    deleted = book_db.pop(index)
    return {"message": "O'chirildi", "book": deleted}
