from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import Service
from mysite.db.schema import ServiceSchema
from typing import List


service_router = APIRouter(prefix='/service', tags=['Service'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@service_router.post('/create', response_model=ServiceSchema)
async def create_service(service_data: ServiceSchema, db: Session = Depends(get_db)):
    service_db = Service(**service_data.dict())
    db.add(service_db)
    db.commit()
    db.refresh(service_db)
    return service_db

@service_router.get('/list', response_model=List[ServiceSchema])
async def list_service(db: Session = Depends(get_db)):
    service_db = db.query(Service).all()
    return service_db

@service_router.get('/detail',response_model=ServiceSchema)
async def detail_service(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()
    if not service_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай сервис жок')
    return service_db

@service_router.put('/update',response_model=ServiceSchema)
async def update_service(service_id: int,service_data: ServiceSchema, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()
    if not service_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай сервис жок')
    service_db.service_name == service_data.service_name
    db.commit()
    db.refresh(service_db)
    return service_db

@service_router.delete('/delete',response_model=dict)
async def delete(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id== service_id).first()
    if not service_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай адам базада жок')
    db.delete(service_db)
    db.commit()
    return {'message': 'success deleted'}

