from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import City
from mysite.db.schema import CitySchema
from typing import List


city_router = APIRouter(prefix='/city', tags=['City'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@city_router.post('/create',response_model=CitySchema)
async def create_city(city_data: CitySchema, db: Session = Depends(get_db)):
    city_db = City(**city_data.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get('/list', response_model=List[CitySchema])
async def list_city(db: Session=Depends(get_db)):
    city_db = db.query(City).all()
    return city_db

@city_router.get('/detail',response_model=CitySchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай шаар жок')
    return city_db

@city_router.put('/update',response_model=CitySchema)
async def update_city(city_id: int,city_data: CitySchema, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай шаар жок')
    city_db.city_name == city_data.city_name
    db.commit()
    db.refresh(city_db)
    return city_db

@city_router.delete('/delete',response_model=dict)
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай шаар базада жок')
    db.delete(city_db)
    db.commit()
    return {'massage': 'success deleted'}