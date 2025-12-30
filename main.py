
from fastapi import  FastAPI, Query,HTTPException, status
from typing import Optional
from  datetime import  date
from pydantic import BaseModel

app = FastAPI()




class Shotel(BaseModel):
    address:str
    name:str
    stars:int

@app.get("/hotels", response_model=list[Shotel])
def get_hotels(
        location:str,
        date_from: date,
        date_to: date,
        has_spa:Optional[bool] = None,
        stars: Optional[int] = Query(None, ge=1, le=5),

) :
    hotels = [
        {
            "address": "Ул  Гагарина 30, Москва",
            "name": "Super Resost Hotel",
            "stars": 5,
        },
    ]
    return  hotels

class Sbooking(BaseModel):
    room_id:int
    date_from:date
    date_to:date

@app.post("/Bookings")
def add_booking(booking:Sbooking):
    if booking.date_to <= booking.date_from:
        raise  HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Дата выезда не может быть раньше или равна дате заезда!"
        )
    if booking.room_id == 13:
        raise  HTTPException(
            status_code= status.HTTP_403_FORBIDDEN,
            detail="Эта комната заблокирована"
        )
    return {
        "status": "Бронирование успешно создано",
        "data": booking
    }
