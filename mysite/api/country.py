from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Country
from mysite.db.schema import CountrySchema
from typing import List

country_router = APIRouter(prefix='/country',tags=['Country'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@country_router.post('/create',response_model=CountrySchema)
async def create(country_data: CountrySchema,db: Session = Depends(get_db)):
    country_db  = Country(**country_data.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db

@country_router.get('/list',response_model=List[CountrySchema])
async def list_country(db: Session = Depends(get_db)):
    country_db = db.query(Country).all()
    return country_db

@country_router.get('/detail', response_model=CountrySchema)
async def detail_country(country_id: int, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()
    if not country_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай мамлекет жок')
    return country_db


@country_router.put('/update', response_model= CountrySchema)
async def update_country(country_id: int, country_data: CountrySchema, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()
    if not country_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай мамлекет жок')
    country_db.country_name == country_data.country_name
    db.commit()
    db.refresh(country_db)
    return country_db

@country_router.delete('/delete',response_model=dict)
async def delete_country(country_id: int, db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id)
    if not country_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Мындай мамлекет базада жок')
    db.delete(country_db)
    db.commit()
    return {'message': 'success deleted'}