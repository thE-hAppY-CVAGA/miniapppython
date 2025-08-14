from contextlib import asynccontextmanager

from pydantic import BaseModel
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from uvicorn import lifespan

from models import init_db
import requests as rq


@asynccontextmanager
async def lefespan(app_: FastAPI):
    await init_db()
    print("Bot is ready")
    yield
app = FastAPI(title="To Do App", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,  #безопасность
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/tasks/{tg_id}")
async def tasks(tg_id: int):
    user = await rq.add_user(tg_id)
    return await rq.get_task(user.id)


@app.get("/api/main/{tg_id}")
async def profile(tg_id: int):
    user = await rq.add_user(tg_id)
    сompleted_task_count = await rq.get_completed_tasks_count(user.id)
    return {f'completedTasks': сompleted_task_count}
