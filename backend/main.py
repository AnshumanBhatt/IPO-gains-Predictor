from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.api.endpoints import ipos
from backend.app.db.session import engine, Base

app = FastAPI(title="IPO Analytics API", version="1.0.0")

# CORS Setup
origins = [
    "http://localhost:3000",
    "http://localhost:3001",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(ipos.router, prefix="/ipos", tags=["ipos"])

@app.get("/")
async def root():
    return {"message": "IPO Analytics API is running"}
