"""
Módulo core — manejadores globales de excepciones y middleware.
Centraliza el comportamiento transversal de la aplicación.
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


def register_exception_handlers(app: FastAPI) -> None:
    """Registra los manejadores de excepciones globales en la aplicación."""

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        """Formatea los errores de validación de Pydantic en un formato consistente."""
        errors = []
        for error in exc.errors():
            field = " → ".join(str(loc) for loc in error["loc"])
            errors.append({"field": field, "message": error["msg"]})

        return JSONResponse(
            status_code=422,
            content={
                "detail": "Error de validación en los datos enviados.",
                "errors": errors,
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        """Captura excepciones no controladas y retorna un error 500 limpio."""
        return JSONResponse(
            status_code=500,
            content={
                "detail": "Error interno del servidor.",
                "message": str(exc),
            },
        )
