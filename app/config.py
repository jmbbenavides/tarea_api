"""
Configuración central de la aplicación.
Centraliza todas las variables de entorno y configuraciones globales.
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Prompt Analyzer API"
    app_version: str = "1.0.0"
    app_description: str = (
        "API modular para análisis, validación y mejora de prompts. "
        "Integra una Agent Skill para decidir el endpoint adecuado según la intención del usuario."
    )
    debug: bool = False
    max_prompt_length: int = 5000
    min_prompt_length: int = 1

    class Config:
        env_file = ".env"


settings = Settings()
