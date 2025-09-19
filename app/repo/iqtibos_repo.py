from sqlalchemy.orm import Session
from sqlalchemy.sql import func
from app.models import Iqtibos
from app.schemas.iqtibos_schemas import IqtiboCreate,IqtibosUpdate


def add_iqtibos(db:Session,iqtibos_create:IqtiboCreate):
    db_iqtibos = Iqtibos(text=iqtibos_create.text,author = iqtibos_create.author)
    db.add(db_iqtibos)
    db.commit()
    db.refresh(db_iqtibos)
    return db_iqtibos

def get_iqtibos(db:Session,iqtibos_id:int):
    return db.query(Iqtibos).filter(Iqtibos.id == iqtibos_id).first()

def get_all_iqtiboslar(db:Session):
    return db.query(Iqtibos).all()

def get_by_author(db:Session,author:str):
    return db.query(Iqtibos).filter(Iqtibos.author == author).first()

def get_random_iqtibos(db: Session):
    return db.query(Iqtibos).order_by(func.random()).first()


def delete_iqtibos(db:Session,iqtibos_id:int):
    iqtibos = db.query(Iqtibos).filter(Iqtibos.id == iqtibos_id).first()

    if iqtibos:
        db.delete(iqtibos)
        db.commit()
    return iqtibos

def update_iqtibos(db:Session,iqtibos_id:int,update_iqtibos:IqtibosUpdate):
    iqtibos = db.query(Iqtibos).filter(Iqtibos.id==iqtibos_id).first()
    if iqtibos:
        iqtibos.text = update_iqtibos.text
        iqtibos.author = update_iqtibos.author
        db.commit()
        db.refresh(iqtibos)
    return iqtibos


