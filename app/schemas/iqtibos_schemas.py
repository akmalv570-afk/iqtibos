from pydantic import BaseModel

class IqtibosBase(BaseModel):
    text: str
    author: str

class IqtiboCreate(IqtibosBase):
   pass

class IqtibosUpdate(IqtibosBase):
    pass

class IqtibisResponse(IqtibosBase):
    id: int
