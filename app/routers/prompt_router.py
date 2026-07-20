"""
Router para los endpoints de análisis, validación y mejora de prompts.
Los endpoints no contienen lógica de negocio; delegan al módulo de servicios.
"""

from fastapi import APIRouter
from app.schemas import (
    PromptRequest,
    AnalyzeResponse,
    ValidateResponse,
    ImproveResponse,
)
from app.services import analyze_prompt, validate_prompt, improve_prompt

router = APIRouter(prefix="/prompt", tags=["Prompt"])


@router.post(
    "/analyze",
    response_model=AnalyzeResponse,
    summary="Analizar un prompt",
    description=(
        "Analiza un prompt y devuelve: longitud, cantidad de palabras, "
        "idioma aproximado, categoría temática, nivel de complejidad y "
        "recomendaciones de mejora."
    ),
)
def analyze(request: PromptRequest) -> AnalyzeResponse:
    """Analiza el prompt recibido y retorna métricas detalladas."""
    result = analyze_prompt(request.prompt)
    return AnalyzeResponse(**result)


@router.post(
    "/validate",
    response_model=ValidateResponse,
    summary="Validar un prompt",
    description=(
        "Valida el prompt verificando: texto vacío, longitud mínima y máxima, "
        "y presencia de caracteres inválidos. Además retorna advertencias no bloqueantes."
    ),
)
def validate(request: PromptRequest) -> ValidateResponse:
    """Valida el prompt y retorna errores y advertencias encontrados."""
    result = validate_prompt(request.prompt)
    return ValidateResponse(**result)


@router.post(
    "/improve",
    response_model=ImproveResponse,
    summary="Mejorar un prompt",
    description=(
        "Mejora un prompt aplicando un pipeline de reglas propias (sin IA): "
        "elimina espacios redundantes, expande abreviaturas, capitaliza, "
        "agrega puntuación y mejora la claridad."
    ),
)
def improve(request: PromptRequest) -> ImproveResponse:
    """Mejora el prompt usando reglas deterministas y retorna los cambios aplicados."""
    result = improve_prompt(request.prompt)
    return ImproveResponse(**result)
