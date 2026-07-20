"""
Servicio de validación de prompts.
Valida longitud, caracteres inválidos y texto vacío.
No contiene lógica de presentación.
"""

import re
from typing import List, Tuple


MAX_LENGTH = 5000
MIN_LENGTH = 1

# Caracteres permitidos: letras (cualquier idioma), números, espacios y puntuación estándar
INVALID_CHARS_PATTERN = re.compile(r"[^\w\s.,;:!?¿¡()\"'\-/\+\=\*\#\@\%\&\[\]\{\}\<\>]", re.UNICODE)

# Secuencias de caracteres repetidos sospechosas (e.g., "aaaaaaa")
SPAM_PATTERN = re.compile(r"(.)\1{9,}")


def _check_empty(prompt: str) -> Tuple[bool, str]:
    """Verifica si el prompt está vacío o solo contiene espacios."""
    if not prompt or not prompt.strip():
        return False, "El prompt no puede estar vacío o contener solo espacios."
    return True, ""


def _check_length(prompt: str) -> Tuple[bool, str]:
    """Verifica que el prompt cumpla los límites de longitud."""
    length = len(prompt)
    if length < MIN_LENGTH:
        return False, f"El prompt debe tener al menos {MIN_LENGTH} carácter(es)."
    if length > MAX_LENGTH:
        return False, f"El prompt no puede superar los {MAX_LENGTH} caracteres (actual: {length})."
    return True, ""


def _check_invalid_chars(prompt: str) -> Tuple[bool, str]:
    """Detecta caracteres inusuales o potencialmente inválidos."""
    matches = INVALID_CHARS_PATTERN.findall(prompt)
    if matches:
        unique = list(set(matches))[:5]
        return False, f"El prompt contiene caracteres no permitidos: {unique}"
    return True, ""


def _generate_warnings(prompt: str) -> List[str]:
    """Genera advertencias no bloqueantes sobre el prompt."""
    warnings: List[str] = []

    if SPAM_PATTERN.search(prompt):
        warnings.append("Se detectaron caracteres repetidos en exceso; podría afectar la calidad del análisis.")

    if len(prompt.split()) < 3:
        warnings.append("El prompt tiene muy pocas palabras; considera agregar más detalle.")

    if prompt == prompt.upper() and len(prompt) > 5:
        warnings.append("El prompt está todo en MAYÚSCULAS; considera usar capitalización normal.")

    return warnings


def validate_prompt(prompt: str) -> dict:
    """
    Valida un prompt según las reglas definidas.

    Args:
        prompt: Texto del prompt a validar.

    Returns:
        Diccionario con is_valid, lista de errores y advertencias.
    """
    errors = []
    checks = [_check_empty, _check_length, _check_invalid_chars]

    for check in checks:
        ok, message = check(prompt)
        if not ok:
            # Inferir el campo del nombre de la función
            field = check.__name__.replace("_check_", "")
            errors.append({"field": field, "message": message})

    warnings = _generate_warnings(prompt)

    return {
        "prompt": prompt,
        "is_valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
    }
