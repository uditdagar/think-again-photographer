from fastapi import FastAPI
from app.routes.analyze import router as analyze_router

app = FastAPI(title="Think Again Photographer")


@app.get("/")
def home():
    return {
        "message": "Think Again Photographer API is running"
    }


app.include_router(analyze_router)