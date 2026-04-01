from fastapi import APIRouter,Request

router = APIRouter()




@router.get("/")
async def user_list():
    return {"users": "ali"}


@router.get("/about")
async def about():
    return {"message": "Foydalanuvchilar sahifasi"}



@router.post('/add')
async def add_user(request: Request):
    data=await request.json()
    return {'ism': data.get('ism'),'familya': data.get('familya')}


@router.post("/apptest")
async def test(request: Request):
    data = await request.json()
    return {'name': data.get('name'), 'status': data.get('status')}