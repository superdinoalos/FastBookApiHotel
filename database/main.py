from fastapi import FastAPI
import uvicorn
from booking_app.api import country, bookings, city

hotel_api = FastAPI()
hotel_api.include_router(country.country_router)
hotel_api.include_router(bookings.booking_router)
hotel_api.include_router(city.city_router)



if __name__ == '__main__':
    uvicorn.run(hotel_api, host="127.0.0.1", port=8000)