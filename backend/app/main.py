from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app import config
from app.routes import agent, github, news, tasks, weather
from app.services.errors import ServiceError

app = FastAPI(title="AI Agent Dashboard", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"],
)


@app.exception_handler(ServiceError)
def handle_service_error(_: Request, error: ServiceError):
    return JSONResponse(status_code=error.status_code, content={"detail": error.message})


for module in (weather, news, github, tasks, agent):
    app.include_router(module.router)


@app.get("/", tags=["Health"])
def home():
    return {"message": "Backend Running Successfully"}
