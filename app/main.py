from fastapi import FastAPI
from app.api.router import router

def create_application() -> FastAPI:
    _app = FastAPI(
        title="Сервис классификации обращений"
    )
    _app.include_router(router)
    return _app

app = create_application()