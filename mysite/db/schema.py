from pydantic import BaseModel
from .models import UserStatus,RoomStatus,RoomType
from typing import Optional
from datetime import date

class UserProfileSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    age: Optional[int]
    phone_number: str
    profile_image: str
    status: UserStatus
    password: str

class RegisterSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    phone_number: str
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class CountrySchema(BaseModel):
    country_name: str
    country_image: str

class CitySchema(BaseModel):
    country_id: int
    city_name: str
    city_image: str

class ServiceSchema(BaseModel):
    service_name: str
    service_image: str

class HotelSchema(BaseModel):
    user_id: int
    country_id: int
    city_id: int
    hotel_name: str
    hotel_image: str
    address: str
    description: str
    price: int

class ImageHotelSchema(BaseModel):
    hotel_id: int
    image: str

class RoomSchema(BaseModel):
    hotel_id: int
    image: str
    type: RoomType
    status_room: RoomStatus

class RoomImageSchema(BaseModel):
    room_id: int
    room_image: str

class ReviewSchema(BaseModel):
    user_id: int
    hotel_id: int
    images:str | None
    video: str | None
    comment: str | None
    stars: int | None

class BookingSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in_date: date
    check_out_date:date
    grown_ups:int
    children:int