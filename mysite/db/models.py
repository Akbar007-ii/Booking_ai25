from datetime import date
from .database import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,Enum,ForeignKey,Text,SmallInteger,Date,Column,Table
from typing import Optional,List
from enum import Enum as PyEnum


class UserStatus(str,PyEnum):
    client = 'client'
    owner = 'owner'

class RoomType(str,PyEnum):
    family = 'family'
    single_seated = 'single_seated'
    two_seater = 'two_seater'
    lux = 'lux'

class RoomStatus(str,PyEnum):
    free = 'free'
    booked = 'booked'

hotel_service = Table(
'hotel_service',
    Base.metadata,
    Column('hotel_id',Integer,ForeignKey('hotel.id'),primary_key=True),
    Column('service_id', Integer,ForeignKey('service.id'),primary_key=True),
)

class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True,primary_key=True)
    first_name: Mapped[str] = mapped_column(String(36))
    last_name: Mapped[str] = mapped_column(String(36))
    username: Mapped[str] = mapped_column(String(36),unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer,nullable=True)
    phone_number: Mapped[str] = mapped_column(String)
    profile_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    status: Mapped[UserStatus] = mapped_column(Enum(UserStatus),default=UserStatus.client)
    password: Mapped[str] = mapped_column(String)

    review_user: Mapped[List['Review']] = relationship('Review',back_populates='user_review',cascade='all, delete-orphan')
    user_booking: Mapped[List['Booking']] = relationship('Booking',back_populates='user',cascade='all, delete-orphan')
    user_hotel: Mapped[List['Hotel']] = relationship('Hotel', back_populates='user', cascade='all, delete-orphan')
    refresh_token: Mapped[List['RefreshToken']] = relationship('RefreshToken',back_populates='user',cascade='all, delete-orphan')

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    token: Mapped[str] = mapped_column(String,nullable=True)

    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))

    user: Mapped['UserProfile'] = relationship('UserProfile',back_populates='refresh_token')


class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True,primary_key=True)
    country_name: Mapped[str] = mapped_column(String(30))
    country_image: Mapped[str] = mapped_column(String)

    hotel_country: Mapped[List['Hotel']] = relationship('Hotel',back_populates='country',cascade='all, delete-orphan' )
    city_country: Mapped[List['City']] = relationship('City', back_populates='country',cascade='all, delete-orphan')

class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    city_name: Mapped[str] = mapped_column(String(30))
    city_image: Mapped[str] = mapped_column(String)

    country: Mapped['Country'] = relationship('Country', back_populates='city_country')
    hotel_city: Mapped[List['Hotel']] = relationship('Hotel', back_populates='city', cascade='all, delete-orphan')

class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    service_name: Mapped[str] = mapped_column(String(32))
    service_image: Mapped[str] = mapped_column(String)

    hotels: Mapped[List['Hotel']] = relationship('Hotel',secondary="hotel_service",back_populates='service')


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    hotel_name: Mapped[str] = mapped_column(String(36))
    hotel_image: Mapped[str] = mapped_column(String)
    address: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text)
    price: Mapped[int] = mapped_column(SmallInteger,default=0)

    country: Mapped['Country'] = relationship('Country',back_populates='hotel_country')
    city: Mapped['City'] = relationship('City' , back_populates='hotel_city')
    service: Mapped['Service'] = relationship('Service' ,secondary='hotel_service',back_populates='hotels')
    user: Mapped['UserProfile'] = relationship('UserProfile',back_populates='user_hotel')

    hotel_images: Mapped[List['ImageHotel']] = relationship('ImageHotel',back_populates='hotel',cascade='all, delete-orphan')
    hotel_room: Mapped[List['Room']] = relationship('Room',back_populates='room_hotel',cascade='all, delete-orphan')
    review_hotel: Mapped[List['Review']] = relationship('Review',back_populates='hotel_review',cascade='all, delete-orphan')
    hotel_booking: Mapped[List['Booking']] = relationship('Booking', back_populates='hotel',cascade='all, delete-orphan')


class ImageHotel(Base):
    __tablename__ = 'image_hotel'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    image: Mapped[str] = mapped_column(String)

    hotel: Mapped['Hotel'] = relationship('Hotel',back_populates='hotel_images')

class Room(Base):
     __tablename__ = 'room'

     id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
     hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
     image: Mapped[str] = mapped_column(String)
     type: Mapped[RoomType] = mapped_column(Enum(RoomType))
     status_room: Mapped[RoomStatus] = mapped_column(Enum(RoomStatus),default=RoomStatus.free)

     room_hotel: Mapped['Hotel'] = relationship('Hotel',back_populates='hotel_room')

     image_room: Mapped[List['RoomImage']] = relationship('RoomImage',back_populates='room',cascade='all, delete-orphan')
     room_booking: Mapped[List['Booking']] = relationship('Booking', back_populates='room' ,cascade='all, delete-orphan')

class RoomImage(Base):
    __tablename__ = 'room_image'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room_image: Mapped[str] = mapped_column(String)

    room: Mapped['Room'] = relationship('Room',back_populates='image_room')

class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer,autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    images: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    stars: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)

    user_review: Mapped['UserProfile'] = relationship('UserProfile',back_populates='review_user')
    hotel_review: Mapped['Hotel'] = relationship('Hotel',back_populates='review_hotel')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer,autoincrement=True,primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    check_in_date: Mapped[date] = mapped_column(Date)
    check_out_date: Mapped[date] =mapped_column(Date)
    grown_ups: Mapped[int] = mapped_column(SmallInteger,default=0)
    children: Mapped[int] = mapped_column(SmallInteger,default=0)

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='user_booking')
    hotel: Mapped['Hotel'] = relationship('Hotel',back_populates='hotel_booking')
    room: Mapped['Room'] = relationship('Room',back_populates='room_booking')
