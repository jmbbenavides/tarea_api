"""
Servicio de mejora de prompts.
Aplica reglas deterministas para mejorar la calidad y claridad de un prompt.
No utiliza IA externa — solo transformaciones basadas en reglas propias.
"""

import re
from typing import List, Tuple


# ─── Reglas de mejora ─────────────────────────────────────────────────────────

def _rule_strip_whitespace(text: str) -> Tuple[str, str]:
    """Elimina espacios redundantes al inicio, final y dentro del texto."""
    improved = re.sub(r" {2,}", " ", text).strip()
    changed = improved != text
    return improved, "Se eliminaron espacios redundantes." if changed else ""


def _rule_capitalize_first(text: str) -> Tuple[str, str]:
    """Asegura que el prompt comience con mayúscula."""
    if text and text[0].islower():
        return text[0].upper() + text[1:], "Se capitalizó la primera letra."
    return text, ""


def _rule_add_punctuation(text: str) -> Tuple[str, str]:
    """Agrega punto final si el prompt no termina con puntuación."""
    if text and text[-1] not in (".", "?", "!", ":", ";"):
        return text + ".", "Se agregó puntuación al final del prompt."
    return text, ""


def _rule_replace_slang(text: str) -> Tuple[str, str]:
    """Reemplaza abreviaturas y términos informales comunes."""
    replacements = {
        r"\bxfa\b": "por favor",
        r"\bpq\b": "porque",
        r"\bq\b": "que",
        r"\btb\b": "también",
        r"\bxq\b": "por qué",
        r"\bk\b": "que",
        r"\bbnos\b": "buenos",
        r"\binfo\b": "información",
        r"\bgral\b": "general",
    }
    original = text
    for pattern, replacement in replacements.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    changed = text != original
    return text, "Se expandieron abreviaturas y términos informales." if changed else ""


def _rule_add_context_cue(text: str) -> Tuple[str, str]:
    """
    Si el prompt no comienza con una palabra de cortesía o interrogativa,
    agrega 'Por favor,' al inicio para hacer la solicitud más clara y cortés.
    """
    question_words = ("qué", "cómo", "cuándo", "dónde", "quién", "cuál",
                      "what", "how", "when", "where", "who", "which", "why", "por qué")
    starts_with_question = any(text.lower().startswith(w) for w in question_words)
    ends_with_question = text.strip().endswith("?")
    starts_with_courtesy = text.lower().startswith(
        ("por favor", "please", "explica", "describe", "indica", "dime", "necesito", "quiero")
    )

    if not starts_with_question and not ends_with_question and not starts_with_courtesy and len(text.split()) >= 3:
        improved = "Por favor, " + text[0].lower() + text[1:]
        return improved, "Se agregó 'Por favor,' para hacer el prompt más cortés y claro."

    return text, ""


def _rule_remove_filler_words(text: str) -> Tuple[str, str]:
    """Elimina muletillas y rellenos innecesarios del inicio del prompt."""
    # Patrón combinado que puede eliminar varias muletillas seguidas al inicio
    filler_pattern = re.compile(
        r"^(?:(?:bueno|ok|oye|eh|umm?|pues|a ver|mira)[,\s]+)+",
        re.IGNORECASE,
    )
    original = text
    new_text = filler_pattern.sub("", text).strip()
    if new_text and new_text != text:
        text = new_text[0].upper() + new_text[1:]
    changed = text != original
    return text, "Se eliminaron muletillas al inicio del prompt." if changed else ""


# ─── Ordered pipeline ────────────────────────────────────────────────────────

RULES = [
    _rule_strip_whitespace,
    _rule_remove_filler_words,
    _rule_replace_slang,
    _rule_capitalize_first,
    _rule_add_context_cue,
    _rule_add_punctuation,
]


def _compute_improvement_score(changes: List[str]) -> int:
    """
    Calcula una puntuación de mejora del 0 al 100
    basándose en el número de cambios aplicados.
    """
    base = 60  # Puntuación base si no se aplicaron cambios
    bonus_per_change = 10
    score = base + len(changes) * bonus_per_change
    return min(score, 100)


def improve_prompt(prompt: str) -> dict:
    """
    Aplica un pipeline de reglas para mejorar un prompt.

    Args:
        prompt: Texto original del prompt.

    Returns:
        Diccionario con el prompt mejorado, los cambios aplicados y la puntuación.
    """
    current = prompt
    changes_applied: List[str] = []

    for rule in RULES:
        result, change_description = rule(current)
        if change_description:
            changes_applied.append(change_description)
        current = result

    return {
        "original_prompt": prompt,
        "improved_prompt": current,
        "changes_applied": changes_applied,
        "improvement_score": _compute_improvement_score(changes_applied),
    }
