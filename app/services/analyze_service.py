"""
Servicio de análisis de prompts.
Contiene toda la lógica de negocio para analizar un prompt:
longitud, palabras, idioma, categoría, complejidad y recomendaciones.
"""

import re
from typing import List
from app.utils.language_detector import detect_language


# ─── Categorías temáticas ─────────────────────────────────────────────────────

CATEGORY_KEYWORDS: dict[str, List[str]] = {
    "Programación": [
        "código", "code", "función", "function", "python", "javascript",
        "java", "programar", "bug", "error", "algoritmo", "algorithm",
        "api", "endpoint", "clase", "class", "variable", "loop", "bucle",
        "debug", "compilar", "script", "library", "librería", "framework",
    ],
    "Redacción": [
        "escribe", "write", "redacta", "carta", "email", "correo",
        "texto", "párrafo", "ensayo", "essay", "resumen", "summary",
        "artículo", "article", "blog", "historia", "story",
    ],
    "Análisis": [
        "analiza", "analyze", "explica", "explain", "compara", "compare",
        "evalúa", "evaluate", "por qué", "why", "diferencia", "difference",
        "ventaja", "advantage", "desventaja", "disadvantage",
    ],
    "Creatividad": [
        "crea", "create", "inventa", "diseña", "design", "idea",
        "imagina", "imagine", "genera", "generate", "brainstorm",
        "poema", "poem", "canción", "song",
    ],
    "Datos": [
        "sql", "query", "base de datos", "database", "tabla", "table",
        "json", "csv", "excel", "estadística", "statistics", "gráfica",
        "chart", "dato", "data",
    ],
    "General": [],
}


def _detect_category(text: str) -> str:
    """Detecta la categoría temática principal del prompt."""
    text_lower = text.lower()
    scores = {cat: 0 for cat in CATEGORY_KEYWORDS}

    for category, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in text_lower:
                scores[category] += 1

    # Excluir "General" del puntaje máximo salvo que todo sea 0
    filtered = {k: v for k, v in scores.items() if k != "General"}
    max_score = max(filtered.values(), default=0)

    if max_score == 0:
        return "General"

    return max(filtered, key=lambda k: filtered[k])


def _compute_complexity(word_count: int, sentence_count: int) -> str:
    """
    Calcula la complejidad del prompt basándose en palabras y oraciones.

    Reglas:
    - Simple: <10 palabras o solo 1 oración
    - Media: 10–40 palabras o hasta 3 oraciones
    - Compleja: >40 palabras o más de 3 oraciones
    """
    if word_count > 40 or sentence_count > 3:
        return "Compleja"
    elif word_count >= 10 or sentence_count >= 2:
        return "Media"
    return "Simple"


def _generate_recommendations(
    word_count: int,
    complexity: str,
    category: str,
    prompt: str,
) -> List[str]:
    """Genera recomendaciones personalizadas para mejorar el prompt."""
    recs: List[str] = []

    if word_count < 5:
        recs.append("El prompt es muy corto; agrega más contexto para obtener mejores respuestas.")

    if word_count > 200:
        recs.append("El prompt es muy largo; considera dividirlo en partes más pequeñas.")

    if not prompt.strip().endswith(("?", ".", "!")):
        recs.append("Considera terminar el prompt con puntuación adecuada (., ?, !).")

    if complexity == "Compleja":
        recs.append("Prompt complejo detectado; intenta estructurarlo con pasos numerados.")

    if category == "Programación":
        if "ejemplo" not in prompt.lower() and "example" not in prompt.lower():
            recs.append("Para prompts de programación, incluir un ejemplo de código ayuda a obtener mejores respuestas.")

    if category == "Análisis":
        if "por qué" not in prompt.lower() and "why" not in prompt.lower():
            recs.append("Especifica el criterio de análisis para obtener resultados más precisos.")

    if not recs:
        recs.append("¡Excelente prompt! Está bien estructurado y tiene un buen nivel de detalle.")

    return recs


def analyze_prompt(prompt: str) -> dict:
    """
    Analiza un prompt y retorna métricas completas.

    Args:
        prompt: Texto del prompt a analizar.

    Returns:
        Diccionario con todas las métricas y recomendaciones.
    """
    words = prompt.split()
    word_count = len(words)
    length = len(prompt)

    sentences = re.split(r"[.!?]+", prompt.strip())
    sentence_count = len([s for s in sentences if s.strip()])

    language = detect_language(prompt)
    category = _detect_category(prompt)
    complexity = _compute_complexity(word_count, sentence_count)
    recommendations = _generate_recommendations(word_count, complexity, category, prompt)

    return {
        "prompt": prompt,
        "length": length,
        "word_count": word_count,
        "language": language,
        "category": category,
        "complexity": complexity,
        "recommendations": recommendations,
    }
