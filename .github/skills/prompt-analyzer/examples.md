# Ejemplos de Uso — Skill: Prompt Analyzer

Este archivo contiene ejemplos prácticos de cómo la skill **prompt-analyzer** interpreta la intención del usuario y llama al endpoint correcto de la API.

---

## Ejemplo 1: Analizar un prompt

**Usuario dice:**
> "Analiza este prompt: ¿Cómo puedo aprender Python desde cero siendo principiante?"

**Skill detecta:** intención = `analyze`

**Llamada a la API:**
```http
POST /analyze
Content-Type: application/json

{
  "prompt": "¿Cómo puedo aprender Python desde cero siendo principiante?"
}
```

**Respuesta de la API:**
```json
{
  "prompt": "¿Cómo puedo aprender Python desde cero siendo principiante?",
  "length": 60,
  "word_count": 10,
  "language": "Español",
  "category": "Programación",
  "complexity": "Media",
  "recommendations": [
    "¡Excelente prompt! Está bien estructurado y tiene un buen nivel de detalle."
  ]
}
```

**Respuesta de la skill al usuario:**
> Tu prompt tiene **10 palabras** y **60 caracteres**. Está en **Español**, categoría **Programación**, complejidad **Media**.
> ✅ *¡Excelente prompt! Está bien estructurado y tiene un buen nivel de detalle.*

---

## Ejemplo 2: Validar un prompt

**Usuario dice:**
> "¿Es válido este texto?: 'xfa dame info gral del tema'"

**Skill detecta:** intención = `validate`

**Llamada a la API:**
```http
POST /validate
Content-Type: application/json

{
  "prompt": "xfa dame info gral del tema"
}
```

**Respuesta de la API:**
```json
{
  "prompt": "xfa dame info gral del tema",
  "is_valid": true,
  "errors": [],
  "warnings": [
    "El prompt tiene muy pocas palabras; considera agregar más detalle."
  ]
}
```

**Respuesta de la skill al usuario:**
> ✅ El prompt es **válido** (no tiene errores de formato).
> ⚠️ *Advertencia: El prompt tiene muy pocas palabras; considera agregar más detalle.*

---

## Ejemplo 3: Mejorar un prompt

**Usuario dice:**
> "Mejora este prompt para que sea más claro: 'bueno pues xfa dame info de python'"

**Skill detecta:** intención = `improve`

**Llamada a la API:**
```http
POST /improve
Content-Type: application/json

{
  "prompt": "bueno pues xfa dame info de python"
}
```

**Respuesta de la API:**
```json
{
  "original_prompt": "bueno pues xfa dame info de python",
  "improved_prompt": "Por favor, dame información de python.",
  "changes_applied": [
    "Se eliminaron muletillas al inicio del prompt.",
    "Se expandieron abreviaturas y términos informales.",
    "Se capitalizó la primera letra.",
    "Se agregó puntuación al final del prompt."
  ],
  "improvement_score": 100
}
```

**Respuesta de la skill al usuario:**
> 🚀 Tu prompt mejorado es:
> *"Por favor, dame información de python."*
>
> **Mejoras aplicadas (4):**
> 1. Se eliminaron muletillas al inicio del prompt.
> 2. Se expandieron abreviaturas y términos informales.
> 3. Se capitalizó la primera letra.
> 4. Se agregó puntuación al final del prompt.
>
> 📊 Puntuación de mejora: **100/100**

---

## Ejemplo 4: Intención ambigua

**Usuario dice:**
> "Ayuda con mi prompt"

**Skill detecta:** intención = `ambigua`

**Respuesta de la skill al usuario:**
> No estoy seguro de qué deseas hacer con tu prompt. ¿Podrías especificar?
> - 🔍 **Analizar** — Obtener métricas (longitud, idioma, categoría)
> - ✅ **Validar** — Verificar si el prompt es correcto
> - 🚀 **Mejorar** — Optimizar y refinar el prompt

---

## Ejemplo 5: Prompt vacío

**Usuario dice:**
> "Valida este prompt: "

**Skill detecta:** prompt vacío antes de llamar a la API

**Respuesta de la skill al usuario:**
> ❌ No puedo procesar un prompt vacío. Por favor, proporciona el texto que deseas analizar.

---

## Ejemplo 6: Prompt muy largo

**Usuario dice:**
> "Analiza este prompt: [texto de más de 5000 caracteres]"

**Skill detecta:** intención = `analyze`, pero detecta límite de longitud

**Respuesta de la API:**
```json
{
  "detail": "Error de validación en los datos enviados.",
  "errors": [
    {
      "field": "body → prompt",
      "message": "String should have at most 5000 characters"
    }
  ]
}
```

**Respuesta de la skill al usuario:**
> ❌ El prompt supera el límite de **5,000 caracteres**. Por favor, reduce su longitud e intenta nuevamente.

---

## Resumen de patrones de intención

| Palabras clave | Endpoint | Prioridad |
|---|---|---|
| mejora, optimiza, corrige, hazlo mejor, refina | `/improve` | Alta |
| analiza, métricas, idioma, longitud, categoría | `/analyze` | Media |
| valida, es válido, revisa, tiene errores, verifica | `/validate` | Baja |
