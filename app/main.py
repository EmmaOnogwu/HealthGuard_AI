from fastapi import FastAPI
from app.routes.predict import router as predict_router

app = FastAPI(title="HealthGuard AI", version="1.0")

app.include_router(predict_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "HealthGuard AI is live"}
