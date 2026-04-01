from fastapi import FastAPI
from task.task import router as task_router
from user.user import router as user_router


app = FastAPI()
app.include_router(router=task_router,prefix='/task')
app.include_router(router=user_router,prefix='/user')


@app.get("/")
async def index():
    return {"massage": "Home page"}
