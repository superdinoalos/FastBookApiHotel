from fastapi import FastAPI
import uvicorn
from booking_app.api import country, bookings, city, hotelimage,review, room, room_image, service, user

hotel_api = FastAPI()
hotel_api.include_router(country.country_router)
hotel_api.include_router(bookings.booking_router)
hotel_api.include_router(city.city_router)
hotel_api.include_router(hotelimage.hotel_image_router)
hotel_api.include_router(review.review_router)
hotel_api.include_router(room.room_router)
hotel_api.include_router(room_image.room_image_router)
hotel_api.include_router(service.service_router)
hotel_api.include_router(user.user_router)



if __name__ == '__main__':
    uvicorn.run(hotel_api, host="127.0.0.1", port=8000)