from fastapi import FastAPI
from products.urls import router as products_router



app = FastAPI()
app.include_router(router=products_router)
@app.get("/")
async def index():
    return {"massage": "Home page"}


@app.get('/test/')
async def test():
    return {"massage": "test"}