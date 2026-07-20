"""
Punto de entrada principal de la aplicación FastAPI.
Registra routers, manejadores de excepciones y metadatos de la API.
"""

from fastapi import FastAPI
from app.config import settings
from app.routers import health_router, prompt_router
from app.core import register_exception_handlers

# ─── Metadatos de OpenAPI ─────────────────────────────────────────────────────

tags_metadata = [
    {
        "name": "Health",
        "description": "Verificación del estado de la API.",
    },
    {
        "name": "Prompt",
        "description": (
            "Operaciones de análisis, validación y mejora de prompts. "
            "La skill agéntica **prompt-analyzer** decide cuál endpoint utilizar "
            "según la intención del usuario."
        ),
    },
]

# ─── Instancia de la aplicación ───────────────────────────────────────────────

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=settings.app_description,
    openapi_tags=tags_metadata,
    docs_url="/docs",
    redoc_url="/redoc",
)

# ─── Registro de manejadores de excepciones ───────────────────────────────────

register_exception_handlers(app)

# ─── Registro de routers ──────────────────────────────────────────────────────

app.include_router(health_router)
app.include_router(prompt_router)

# ─── Rutas de compatibilidad directa (sin prefijo /prompt) ───────────────────
# Permiten llamar a /analyze, /validate y /improve directamente,
# tal como lo especifican los requerimientos.

from fastapi import Request
from fastapi.responses import JSONResponse
from app.schemas import PromptRequest
from app.services import analyze_prompt, validate_prompt, improve_prompt
from app.schemas import AnalyzeResponse, ValidateResponse, ImproveResponse


@app.post(
    "/analyze",
    response_model=AnalyzeResponse,
    tags=["Prompt"],
    summary="Analizar un prompt (ruta directa)",
    description="Alias directo de /prompt/analyze para compatibilidad con los requerimientos.",
)
def analyze_direct(request: PromptRequest) -> AnalyzeResponse:
    return AnalyzeResponse(**analyze_prompt(request.prompt))


@app.post(
    "/validate",
    response_model=ValidateResponse,
    tags=["Prompt"],
    summary="Validar un prompt (ruta directa)",
    description="Alias directo de /prompt/validate para compatibilidad con los requerimientos.",
)
def validate_direct(request: PromptRequest) -> ValidateResponse:
    return ValidateResponse(**validate_prompt(request.prompt))


@app.post(
    "/improve",
    response_model=ImproveResponse,
    tags=["Prompt"],
    summary="Mejorar un prompt (ruta directa)",
    description="Alias directo de /prompt/improve para compatibilidad con los requerimientos.",
)
def improve_direct(request: PromptRequest) -> ImproveResponse:
    return ImproveResponse(**improve_prompt(request.prompt))
