from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Room
from mysite.db.schema import RoomSchema
from typing import List

room_router = APIRouter(prefix='/room',tags=['Room'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@room_router.post('/create',response_model=RoomSchema)
async def create_room(room_data: RoomSchema,db: Session = Depends(get_db)):
    roon_db = Room(**room_data.dict())
    db.add(roon_db)
    db.commit()
    db.refresh(roon_db)
    return roon_db

@room_router.get('/list',response_model=List[RoomSchema])
async def list_room(db: Session = Depends(get_db)):
    room_db = db.query(Room).all()
    return room_db

@room_router.get('/detail',response_model=RoomSchema)
async def detail_room(room_id: int,db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай болмо жок')
    return room_db

@room_router.put('/update',response_model=RoomSchema)
async def update_room(room_id: int,room_data: RoomSchema,db: Session=Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай болмо жок')
    room_db.image == room_data.image
    db.commit()
    db.refresh(room_db)
    return room_db

@room_router.delete('/delete',response_model=dict)
async def delete(room_id: int,db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id==room_id).first()
    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай болмо базада жок')
    db.delete(room_db)
    db.commit()
    return {'message': 'success deleted'}
