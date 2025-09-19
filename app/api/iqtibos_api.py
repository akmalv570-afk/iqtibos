from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from app.service import iqtibos_service
from app.db.base import get_db
from app.schemas.iqtibos_schemas import IqtibisResponse, IqtiboCreate, IqtibosUpdate

router = APIRouter()


@router.post("/iqtibos",response_model=IqtibisResponse)
def add_iqtibos(create:IqtiboCreate,db:Session= Depends(get_db)):
    return iqtibos_service.create_iqtibos(db,create)

@router.get("/iqtibos",response_model=list[IqtibisResponse])
def get_all_iqtiboslar(db:Session = Depends(get_db)):
    return iqtibos_service.get_all_iqtiboslar(db)

@router.get("/random",response_model=IqtibisResponse)
def get_iqtibos_random(db:Session = Depends(get_db)):
    return iqtibos_service.get_random_iqtibos(db)


@router.get("/{iqtibos_id}")
def get_iqtibos(iqtibos_id:int,db:Session= Depends(get_db)):
    return iqtibos_service.get_iqtibos_id(db,iqtibos_id)

@router.get("/iqtibos/by_author/{author}")
def get_iqtibos_by_author(author:str,db:Session=Depends(get_db)):
    return iqtibos_service.get_iqtibos_by_author(db, author)

@router.put("/iqtibos/{iqtibos_id}",response_model=IqtibisResponse)
def iqtibos_update(update:IqtibosUpdate,iqtibos_id:int,db:Session = Depends(get_db)):
    return iqtibos_service.update_iqtibos(db,iqtibos_id,update)

@router.delete("/iqtibos/{iqtibos_id}")
def delete_iqtibos(iqtibos_id:int,db:Session = Depends(get_db)):
    return iqtibos_service.delete_iqtibos(db, iqtibos_id)
