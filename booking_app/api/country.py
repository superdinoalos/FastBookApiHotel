from fastapi import Depends, HTTPException, APIRouter
from database.db import SessionLocal
from database.models import Country
from database.schema import CountryCreateSchema, CountryOutSchema
from sqlalchemy.orm import session
from typing import List



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



country_router = APIRouter(prefix='/country', tags=['Country'])


@country_router.post('/', response_model=CountryOutSchema)
async def create_country(country_data: CountryCreateSchema, db: session = Depends(get_db)):

    new_country = Country(country_name=country_data.country_name,
                          country_image=country_data.country_image)

    db.add(new_country)
    db.commit()
    db.refresh(new_country)
    return new_country



@country_router.get('/', response_model=List[CountryOutSchema])
async def list_country(db: session = Depends(get_db)):
    return db.query(Country).all()


@country_router.get('/{country_id}/', response_model=CountryOutSchema)
async def detail_country(country_id: int, db: session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if country_db is None:
        raise HTTPException(status_code=404, detail='Country not found')
    return country_db



@country_router.put('/{country_id}/', response_model=CountryOutSchema)
async def update_country(country_data: CountryCreateSchema, country_id: int,
                         db: session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if country_db is None:
        raise HTTPException(status_code=404, detail='Country not updated')

    country_db.country_name =  country_data.country_name
    country_db.country_image = country_data.country_image

    db.commit()
    db.refresh(country_db)

    return country_db



@country_router.delete('/{country_id}/')
async def delete_country(country_id: int, db: session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if country_db is None:
        raise HTTPException(status_code=404, detail='User not found')

    db.delete(country_db)
    db.commit()
    return {'message': f'Country {country_id} deleted successfully'}