from fastapi import FastAPI
from app.database import SQLModel,engine
from app.routers import router
app=FastAPI()
SQLModel.metadata.create_all(engine)
app.include_router(router)
