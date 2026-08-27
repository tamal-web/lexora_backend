from contextlib import asynccontextmanager

from database import create_db_and_tables
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import ai, models, threads


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create all DB tables on startup
    create_db_and_tables()
    yield


app = FastAPI(
    title="",
    description="",
    version="0.1.0",
    lifespan=lifespan,
)

# Allow Next.js dev server and Electron app
# Electron uses file:// or custom protocols, so we use regex to allow all.
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=".*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "agentic ai backend API is running "}


if __name__ == "__main__":
    import sys

    import uvicorn

    # We also disable reload=True in packaged mode.
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)
