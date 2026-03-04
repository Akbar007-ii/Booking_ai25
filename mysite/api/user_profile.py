from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import UserProfile
from mysite.db.schema import UserProfileSchema
from typing import List


user_router = APIRouter(prefix='/user_profile',tags=['/UserProfile'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# @user_router.post('/create',response_model= UserProfileSchema)
# async def create(user_data: UserProfileSchema, db: Session = Depends(get_db)):
#     user_profile_db = UserProfile(**user_data.dict())
#     db.add(user_profile_db)
#     db.commit()
#     db.refresh(user_profile_db)
#     return user_profile_db

@user_router.get('/list',response_model=List[UserProfileSchema])
async def list_user(db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).all()
    return user_db

@user_router.get('/detail',response_model=UserProfileSchema)
async def detail_user(user_id: int,db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай адам жок')
    return user_db

@user_router.put('/update',response_model=UserProfileSchema)
async def update(user_id:int, user_data: UserProfileSchema, db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай адам жок')
    for user_key, user_value in user_data.dict().items():
        setattr(user_db,user_key, user_value)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.delete('/delete',response_model=dict)
async def delete(user_id: int,db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Мындай адам базада жок')
    db.delete(user_db)
    db.commit()
    return {'message':'success deleted'}

