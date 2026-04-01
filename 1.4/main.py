from fastapi import FastAPI
from MiniBlogAPI.miniblog import router as miniblog_router
from Post.post import router as post_router


app = FastAPI()
app.include_router(router=miniblog_router,prefix='/miniblog')
app.include_router(router=post_router,prefix='/post')


@app.get("/")
async def index():
    return {"massage": "Home page"}
