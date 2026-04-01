from fastapi import APIRouter,Request

router = APIRouter()


@router.get('/')
async def task_list():
    return {'task': '1.django loiha,'}

@router.get('/test')
async def test_task():
    return {'task': 'test'}


@router.post('/add')
async def add_task(request: Request):
    data=await request.json()
    return {'name': data.get('name'),'status': data.get('status')}



@router.post('/delete')
async def delet_task(request: Request):
    data = await request.json()
    return {'id': data.get('id'),'message':"o'chirildi"}