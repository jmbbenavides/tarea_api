---
name: prompt-analyzer
description: >
  Skill agéntica para analizar, validar y mejorar prompts de usuario.
  Detecta la intención del usuario y decide cuál endpoint de la API utilizar:
  /analyze para métricas, /validate para verificar calidad, /improve para optimizar.
version: "1.0.0"
author: "Equipo Kodigo"
tags:
  - prompt
  - nlp
  - api
  - fastapi
  - agente
---

# Skill: Prompt Analyzer

## Purpose

Esta skill agéntica actúa como intermediaria inteligente entre el usuario y la API de análisis de prompts. Su función principal es **interpretar la intención del usuario** y decidir cuál de los tres endpoints disponibles utilizar, evitando que el usuario tenga que conocer la estructura interna de la API.

La skill puede resolver las siguientes intenciones:

| Intención del usuario | Endpoint utilizado |
|---|---|
| Quiere saber métricas (longitud, idioma, categoría...) | `POST /analyze` |
| Quiere verificar si su prompt es correcto/válido | `POST /validate` |
| Quiere mejorar u optimizar su prompt | `POST /improve` |

---

## Instructions

### Cómo detectar la intención

Analiza el mensaje del usuario buscando palabras o frases clave:

**→ Usar `/analyze` cuando:**
- El usuario dice: "analiza", "qué tan largo", "cuántas palabras", "qué idioma", "categoría", "complejidad", "dame métricas", "evalúa"
- Ejemplo: "Analiza este prompt para mí"

**→ Usar `/validate` cuando:**
- El usuario dice: "valida", "es válido", "revisa si está bien", "tiene errores", "verifica", "chequea"
- Ejemplo: "¿Este prompt es válido?"

**→ Usar `/improve` cuando:**
- El usuario dice: "mejora", "optimiza", "corrige", "hazlo mejor", "perfecciona", "refina", "arregla"
- Ejemplo: "Mejora este prompt por favor"

### Reglas de desambiguación

1. Si el usuario menciona **más de una intención**, prioriza en este orden: `improve > analyze > validate`
2. Si la intención no es clara, pregunta al usuario: *"¿Deseas analizar, validar o mejorar el prompt?"*
3. Si el prompt enviado está vacío, devuelve un mensaje de error antes de llamar a la API.

---

## Workflow

```
Usuario envía mensaje
        │
        ▼
┌─────────────────────────────┐
│  Extrae el prompt del texto │
│  del usuario                │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│  Detecta intención:         │
│  analyze / validate /       │
│  improve / ambiguo          │
└────────────┬────────────────┘
             │
    ┌────────┴────────┐
    │                 │
    ▼                 ▼
Intención         Ambiguo →
clara             Pregunta al
    │             usuario
    ▼
Llama al endpoint
correspondiente de la API
    │
    ▼
Formatea y presenta
el resultado al usuario
```

### Formato de llamada a la API

```http
POST http://localhost:8000/{endpoint}
Content-Type: application/json

{
  "prompt": "<texto del prompt del usuario>"
}
```

### Formato de respuesta al usuario

Presenta la respuesta de forma conversacional, destacando los datos más relevantes. No presentes JSON crudo al usuario final.

**Ejemplo para /analyze:**
> Tu prompt tiene **15 palabras**, está en **Español**, pertenece a la categoría **Programación** y tiene complejidad **Media**.
> 💡 *Recomendación: Incluye un ejemplo de código para obtener mejores respuestas.*

---

## Limitations

- Esta skill **no utiliza IA** para mejorar los prompts; aplica reglas deterministas.
- La detección de idioma es aproximada (basada en vocabulario, no en ML).
- La categorización cubre: Programación, Redacción, Análisis, Creatividad, Datos y General.
- El límite máximo de caracteres por prompt es **5,000**.
- La skill no almacena historial de prompts entre sesiones.
- No puede procesar imágenes, código binario ni archivos adjuntos.

---

## Examples

Ver archivo [examples.md](./examples.md) para casos de uso detallados.

---

## Resources

- **API Base URL:** `http://localhost:8000`
- **Documentación interactiva:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`
- **Repositorio:** `fastapi-agent-api/`
- **Endpoints disponibles:**
  - `GET /` — Estado de la API
  - `POST /analyze` — Análisis completo
  - `POST /validate` — Validación
  - `POST /improve` — Mejora
