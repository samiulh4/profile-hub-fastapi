from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import close_db
from app.migrations import run_migrations
from app.routes import register_routes


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await run_migrations()
    yield
    # Shutdown
    await close_db()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition"],
)

register_routes(app)


@app.get("/")
async def read_root():
    return {"message": "FastAPI Profile Hub Service Is Running!"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8889, reload=True)
