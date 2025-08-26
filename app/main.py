from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.api import health, items
from app.core.errors import register_error_handlers

app_instance = FastAPI(title="Model Project", version="1.0.0")

# CORS
app_instance.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["POST", "GET", "DELETE", "PATCH"],
	allow_headers=["*"]
)

# Rotas
app_instance.include_router(health.router)
app_instance.include_router(items.router)

# Handlers globais de erro
register_error_handlers(app_instance)
