"""
Router para el endpoint raíz GET /.
Devuelve el estado de la API sin lógica de negocio en el endpoint.
"""

from fastapi import APIRouter
from app.schemas import HealthResponse
from app.config import settings

router = APIRouter(tags=["Health"])


@router.get(
    "/",
    response_model=HealthResponse,
    summary="Estado de la API",
    description="Endpoint de salud. Retorna información básica sobre la API.",
)
def health_check() -> HealthResponse:
    """Retorna el estado actual y metadatos de la API."""
    return HealthResponse(
        status="ok",
        version=settings.app_version,
        name=settings.app_name,
        message="API funcionando correctamente. Visita /docs para la documentación interactiva.",
    )
