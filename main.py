from fastapi import FastAPI
import uvicorn

from app.api.iqtibos_api import router

app = FastAPI()
app.include_router(router)

uvicorn.run(app)
