from contextlib import asynccontextmanager
from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
import os
from dotenv import load_dotenv
from pathlib import Path
import logging
from server.exceptions import register_exception_handler

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

logging.basicConfig(level=logging.INFO)

from server.models import User, RefreshToken, Exercise, ProgramDocument

from server.routes import auth_route, user_route, program_route

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient(os.getenv("MONGO_URI"))
    db = client[os.getenv("MONGO_DB")]

    await init_beanie(database=db, document_models=[User, RefreshToken, Exercise, ProgramDocument])
    
    logging.info("Приложение запущено")
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(auth_route.router)
app.include_router(user_route.router)
app.include_router(program_route.router)

register_exception_handler(app)