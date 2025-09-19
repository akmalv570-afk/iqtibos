from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Iqtibos(Base):

    __tablename__ = "iqtiboslar"

    id:Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    text:Mapped[str] = mapped_column(String)
    author:Mapped[str] = mapped_column(String)


