from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.schemas.iqtibos_schemas import IqtiboCreate, IqtibosUpdate
from app.repo import iqtibos_repo


def create_iqtibos(db:Session,create:IqtiboCreate):
    return iqtibos_repo.add_iqtibos(db,create)

def get_iqtibos_id(db:Session,iqtibos_id:int):
    iqtibos = iqtibos_repo.get_iqtibos(db,iqtibos_id)

    if not iqtibos:
        raise HTTPException(status_code=404,detail="Iqtibos topilmadi!")
    return iqtibos

def get_all_iqtiboslar(db:Session):
    iqtiboslar = iqtibos_repo.get_all_iqtiboslar(db)

    if not iqtiboslar:
       raise HTTPException(status_code=404,detail="Iqtiboslar topilmadi!")
    return iqtiboslar

def get_iqtibos_by_author(db:Session,iqtibos_author:str):
    author = iqtibos_repo.get_by_author(db,iqtibos_author)

    if not author:
        raise HTTPException(status_code=404,detail="Author topilmadi")
    return author

def get_random_iqtibos(db: Session):
    iqtibos = iqtibos_repo.get_random_iqtibos(db)
    if not iqtibos:
        raise HTTPException(status_code=404, detail="Iqtibos topilmadi!")
    return iqtibos


def delete_iqtibos(db:Session,iqtibos_id:int):
    iqtibos = iqtibos_repo.delete_iqtibos(db,iqtibos_id)

    if not iqtibos:
        raise HTTPException(
            status_code=404,detail="Iqtibos topilmadi"
        )
    return iqtibos

def update_iqtibos(db:Session,iqtibos_id:int,update:IqtibosUpdate):
    iqtibos = iqtibos_repo.update_iqtibos(db,iqtibos_id,update)

    if not iqtibos:
        raise HTTPException(
            status_code=404,detail="Iqtibos topilmadi"
        )
    return iqtibos
