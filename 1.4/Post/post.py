from fastapi import APIRouter,Request

router = APIRouter()




@router.get("/")
async def user_list():
    return {"users": "post1"}


@router.get("/about")
async def about():
    return {"message": "Post sahifasi"}



@router.post('/add')
async def add_post(request: Request):
    data=await request.json()
    return {'nomi': data.get('nomi'),'description': data.get('description')}


@router.post("/apptest")
async def test(request: Request):
    data = await request.json()
    return {'name': data.get('name'), 'status': data.get('status')}