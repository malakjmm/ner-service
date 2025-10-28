import uvicorn
import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from config import Config
from middleware.logging import RequestLoggingMiddleware
from middleware.auth import auth_dependency
from middleware.analytics import AnalyticsMiddleware
from routes.health import router as health_router
from routes.example import router as example_router
from routes.analytics import router as analytics_router
from routes.ner_routes import router as ner_router

app = FastAPI(
    title="FastAPI Example App",
    version="1.0.0",
    description="A minimal scaffold to be used for JUSTECH's AI Microservices.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=Config.cors_allow_origins_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(AnalyticsMiddleware)

app.include_router(health_router, prefix="/api")
app.include_router(example_router, prefix="/api", dependencies=[Depends(auth_dependency)])
app.include_router(analytics_router, prefix="/api")
app.include_router(ner_router, prefix="/api")



@app.get("/")
def root():
    return {"message": "FastAPI Example App is running"}


if __name__ == "__main__":
    port = int(os.environ.get('PORT', 8000))
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=True)
