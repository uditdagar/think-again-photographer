from fastapi import FastAPI
from app.routes.analyze import router as analyze_router

app = FastAPI(title="Think Again Photographer")

app.include_router(analyze_router)