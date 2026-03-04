from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import ImageHotel
from mysite.db.schema import ImageHotelSchema
from typing import List

image_hotel_router = APIRouter(prefix='/image_hotel',tags=['ImageHotel'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@image_hotel_router.post('/create',response_model=ImageHotelSchema)
async def create_image(image_data: ImageHotelSchema,db: Session = Depends(get_db)):
    image_db = ImageHotel(**image_data.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db

@image_hotel_router.get('/list', response_model=List[ImageHotelSchema])
async def list_image(db: Session = Depends(get_db)):
    image_db = db.query(ImageHotel).all()
    return image_db

@image_hotel_router.get('/detail',response_model=ImageHotelSchema)
async def detail_image(image_id: int,db: Session = Depends(get_db)):
    image_db = db.query(ImageHotel).filter(ImageHotel.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай отельдин суроту жок')
    return image_db

@image_hotel_router.put('/update',response_model=ImageHotelSchema)
async def update_image(image_id: int,image_data: ImageHotelSchema,db: Session = Depends(get_db)):
    image_db = db.query(ImageHotel).filter(ImageHotel.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай отельдин суроту жок')
    image_db.hotel_id == image_data.hotel_id
    db.commit()
    db.refresh(image_db)
    return image_db

@image_hotel_router.delete('/delete', response_model=dict)
async def delete_image(image_id: int,db: Session = Depends(get_db)):
    image_db = db.query(ImageHotel).filter(ImageHotel.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай отельдин суроту базада жок')
    db.delete(image_db)
    db.commit()
    return {'message': 'success deleted'}