from app.models.iqtibos import *
from app.db.base import Base,engine

Base.metadata.create_all(engine)