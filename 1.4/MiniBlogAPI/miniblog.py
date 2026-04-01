from fastapi import APIRouter,Request

router = APIRouter()




@router.get("/")
async def user_list():
    return {"users": "miniblog"}


@router.get("/about")
async def about():
    return {"message": "miniblog sahifasi"}



@router.post('/add')
async def add_user(request: Request):
    data=await request.json()
    return {'ism': data.get('ism'),'familya': data.get('familya')}


@router.post("/appblog")
async def test(request: Request):
    data = await request.json()
    return {'blog': data.get('blog'), 'status': data.get('status')}