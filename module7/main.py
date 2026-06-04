from fastapi import FastAPI
from contextlib import asynccontextmanager
import asyncio


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("[FASTAPI] Сервер запущено.", flush=True)
    yield
    print("\n[FASTAPI] Сервер припиняє свою роботу.", flush=True)
    await asyncio.sleep(2)
    print("[FASTAPI] Усі фонові задачі завершено.", flush=True)


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return {"status": "работает", "framework": "FastAPI"}
