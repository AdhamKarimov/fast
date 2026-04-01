from fastapi import FastAPI
from product.product import router as products_router
from users.users import router as users_router



app = FastAPI()
app.include_router(router=products_router,prefix='/products')
app.include_router(router=users_router,prefix='/users')

@app.get("/")
async def index():
    return {"massage": "Home page"}


@app.get('/test/')
async def test():
    return {"massage": "test"}