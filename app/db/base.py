from sqlalchemy.orm import DeclarativeBase,sessionmaker
from sqlalchemy import create_engine

engine = create_engine("sqlite:///motiv.db")

class Base(DeclarativeBase):
    pass


Session = sessionmaker(bind=engine)

def get_db():
   db = Session()
   try:
      yield db
   finally: db.close()