from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import RoomImage
from mysite.db.schema import RoomImageSchema
from typing import List

room_image_router = APIRouter(prefix='/room_image',tags=['RoomImage'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@room_image_router.post('/create',response_model=RoomImageSchema)
async def create_image(room_image_data: RoomImageSchema,db: Session = Depends(get_db)):
    roon_image_db = RoomImage(**room_image_data.dict())
    db.add(roon_image_db)
    db.commit()
    db.refresh(roon_image_db)
    return roon_image_db

@room_image_router.get('/list',response_model=List[RoomImageSchema])
async def list_image(db: Session = Depends(get_db)):
    room_image_db = db.query(RoomImage).all()
    return room_image_db

@room_image_router.get('/detail',response_model=RoomImageSchema)
async def detail_image(room_image_id: int,db: Session = Depends(get_db)):
    room_image_db = db.query(RoomImage).filter(RoomImage.id == room_image_id).first()
    if not room_image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай болмонун суроту жок')
    return room_image_db

@room_image_router.put('/update',response_model=RoomImageSchema)
async def update_image(room_image_id: int,room_image_data: RoomImageSchema,db: Session=Depends(get_db)):
    room_image_db = db.query(RoomImage).filter(RoomImage.id == room_image_id).first()
    if not room_image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай болмонун суроту жок')
    room_image_db.room_id == room_image_data.room_id
    db.commit()
    db.refresh(room_image_db)
    return room_image_db

@room_image_router.delete('/delete',response_model=dict)
async def delete(room_image_id: int,db: Session = Depends(get_db)):
    room_image_db = db.query(RoomImage).filter(RoomImage.id==room_image_id).first()
    if not room_image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай болмонун суроту базада жок')
    db.delete(room_image_db)
    db.commit()
    return {'message': 'success deleted'}