from decimal import Decimal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()



class Product(BaseModel):
    name: str
    price: Decimal

class DeleteModel(BaseModel):
    product_id: int



product_db = [
    {"product_id": 1, "name": "Olma", "price": 5000},
    {"product_id": 2, "name": "Nok", "price": 8000},
    {"product_id": 3, "name": "Uzum", "price": 12000},
    {"product_id": 4, "name": "Shaftoli", "price": 10000},
    {"product_id": 5, "name": "Gilos", "price": 15000},
]
"""
Shunchaki Basic bo'lgani uchun lisdan foydlandim baza sifatida
"""

@router.get('/')
async def product_list():
    return {'products': product_db}


@router.get('/about')
async def test_product():
    return {'message': 'Biz haqimizda'}


@router.post("/add")
async def create_product(product: Product):
    new_product = {
        "product_id": len(product_db)+1,
        "name": product.name,
        "price": product.price,
    }
    product_db.append(new_product)
    return {"message": "Mahsulot qo'shildi", "product": product}



@router.post("/delete")
async def delete_product(product: DeleteModel):
    index = product.product_id-1
    if index <0 or index >= len(product_db):
        raise HTTPException(status_code=404, detail="Product topilmadi")
    deleted = product_db.pop(index)
    return {"message": "O'chirildi", "product": deleted}
