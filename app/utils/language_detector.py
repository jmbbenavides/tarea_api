"""
Utilidades de detección de idioma.
Detecta el idioma aproximado de un texto usando heurísticas léxicas simples.
"""

SPANISH_KEYWORDS = {
    "qué", "cómo", "cuándo", "dónde", "quién", "cuál",
    "porque", "para", "con", "una", "uno", "los", "las",
    "del", "que", "por", "este", "esta", "ese", "esa",
    "mi", "tu", "su", "nos", "fue", "son", "hay", "pero",
    "también", "desde", "hasta", "muy", "más", "menos",
    "necesito", "quiero", "puedo", "hacer", "crear",
}

ENGLISH_KEYWORDS = {
    "what", "how", "when", "where", "who", "which",
    "because", "for", "with", "the", "and", "that",
    "this", "these", "those", "from", "until", "very",
    "more", "less", "need", "want", "can", "make",
    "create", "please", "your", "our", "their", "also",
    "but", "have", "has", "was", "were", "are", "is",
}

PORTUGUESE_KEYWORDS = {
    "como", "quando", "onde", "quem", "qual",
    "porque", "para", "com", "uma", "uns", "umas",
    "que", "por", "este", "esta", "esse", "essa",
    "meu", "teu", "seu", "nos", "foi", "são", "há",
    "mas", "também", "muito", "mais", "menos",
    "preciso", "quero", "posso", "fazer", "criar",
}


def detect_language(text: str) -> str:
    """
    Detecta el idioma aproximado de un texto.

    Estrategia:
    - Tokeniza el texto en minúsculas.
    - Cuenta coincidencias con vocabularios de palabras clave por idioma.
    - Devuelve el idioma con más coincidencias.

    Args:
        text: Texto a analizar.

    Returns:
        Nombre del idioma detectado ('Español', 'Inglés', 'Portugués' o 'Desconocido').
    """
    words = set(text.lower().split())

    scores = {
        "Español": len(words & SPANISH_KEYWORDS),
        "Inglés": len(words & ENGLISH_KEYWORDS),
        "Portugués": len(words & PORTUGUESE_KEYWORDS),
    }

    max_score = max(scores.values())
    if max_score == 0:
        return "Desconocido"

    return max(scores, key=lambda k: scores[k])
