from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from application.api.router import router
from application.config import settings
from application.middleware import CustomAuthBackend, CustomAuthenticationMiddleware

config = {
    "title": settings.APP_NAME,
    "description": settings.APP_DESCRIPTION,
    "version": settings.APP_VERSION,
    "root_path": "/api/file",
}

app = FastAPI(**config)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(CustomAuthenticationMiddleware, backend=CustomAuthBackend())

app.include_router(router)
