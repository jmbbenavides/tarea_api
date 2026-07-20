"""
Esquemas Pydantic para la API de análisis de prompts.
Define los modelos de entrada y salida para cada endpoint.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


# ─── Request Schemas ──────────────────────────────────────────────────────────

class PromptRequest(BaseModel):
    """Modelo de entrada para todos los endpoints que reciben un prompt."""
    prompt: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="El texto del prompt a procesar",
        examples=["¿Cómo puedo mejorar mi código Python?"]
    )


# ─── Response Schemas ─────────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    """Respuesta del endpoint de salud."""
    status: str = Field(..., description="Estado actual de la API")
    version: str = Field(..., description="Versión de la API")
    name: str = Field(..., description="Nombre de la API")
    message: str = Field(..., description="Mensaje descriptivo")


class AnalyzeResponse(BaseModel):
    """Respuesta del endpoint de análisis de prompts."""
    prompt: str = Field(..., description="Prompt original recibido")
    length: int = Field(..., description="Número total de caracteres")
    word_count: int = Field(..., description="Número total de palabras")
    language: str = Field(..., description="Idioma detectado aproximadamente")
    category: str = Field(..., description="Categoría temática del prompt")
    complexity: str = Field(..., description="Nivel de complejidad: simple, media, compleja")
    recommendations: List[str] = Field(..., description="Lista de recomendaciones para mejorar el prompt")


class ValidationError(BaseModel):
    """Detalle de un error de validación encontrado."""
    field: str = Field(..., description="Campo o aspecto que falló la validación")
    message: str = Field(..., description="Descripción del error")


class ValidateResponse(BaseModel):
    """Respuesta del endpoint de validación de prompts."""
    prompt: str = Field(..., description="Prompt original recibido")
    is_valid: bool = Field(..., description="True si el prompt es válido, False si tiene errores")
    errors: List[ValidationError] = Field(default=[], description="Lista de errores encontrados")
    warnings: List[str] = Field(default=[], description="Advertencias no bloqueantes")


class ImproveResponse(BaseModel):
    """Respuesta del endpoint de mejora de prompts."""
    original_prompt: str = Field(..., description="Prompt original sin modificar")
    improved_prompt: str = Field(..., description="Prompt mejorado con las reglas aplicadas")
    changes_applied: List[str] = Field(..., description="Lista de mejoras aplicadas al prompt")
    improvement_score: int = Field(..., ge=0, le=100, description="Puntuación de mejora del 0 al 100")
