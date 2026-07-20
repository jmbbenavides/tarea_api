"""Módulo de routers."""

from .health_router import router as health_router
from .prompt_router import router as prompt_router

__all__ = ["health_router", "prompt_router"]
