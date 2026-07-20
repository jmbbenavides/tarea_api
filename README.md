# Prompt Analyzer API

> API modular desarrollada con **FastAPI** para analizar, validar y mejorar prompts de texto. Integra una **Agent Skill** (`prompt-analyzer`) que decide qué endpoint utilizar según la intención del usuario.

---

## Arquitectura

El proyecto sigue una arquitectura modular en capas con separación estricta de responsabilidades:

```
fastapi-agent-api/
├── app/
│   ├── main.py          ← Punto de entrada, registro de routers
│   ├── config.py        ← Configuración centralizada (Pydantic Settings)
│   ├── routers/         ← Endpoints HTTP (sin lógica de negocio)
│   │   ├── health_router.py
│   │   └── prompt_router.py
│   ├── services/        ← Lógica de negocio pura
│   │   ├── analyze_service.py
│   │   ├── validate_service.py
│   │   └── improve_service.py
│   ├── schemas/         ← Modelos Pydantic de entrada y salida
│   │   └── prompt_schemas.py
│   ├── core/            ← Manejadores de excepciones globales
│   │   └── exceptions.py
│   └── utils/           ← Utilidades reutilizables
│       └── language_detector.py
├── .github/
│   └── skills/
│       └── prompt-analyzer/   ← Agent Skill
│           ├── SKILL.md
│           └── examples.md
├── README.md
├── requirements.txt
└── .gitignore
```

### Principios de diseño

| Principio | Implementación |
|---|---|
| **Sin lógica en endpoints** | Los routers solo delegan a servicios |
| **Separación de capas** | routers → services → utils |
| **Schemas centralizados** | Todos los modelos en `app/schemas/` |
| **Configuración centralizada** | `app/config.py` con Pydantic Settings |
| **Manejo global de errores** | `app/core/exceptions.py` |

---

## Instalación

### Prerrequisitos

- Python 3.10 o superior
- pip

### Pasos

```bash
# 1. Clona o entra al directorio del proyecto
cd tarea_api

# 2. Crea y activa un entorno virtual
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 3. Instala las dependencias
pip install -r requirements.txt

# 4. (Opcional) Instala pydantic-settings para las variables de entorno
pip install pydantic-settings
```

---

## Uso

### Iniciar el servidor

```bash
uvicorn app.main:app --reload
```

El servidor estará disponible en `http://localhost:8000`.

### Documentación interactiva

| URL | Descripción |
|---|---|
| `http://localhost:8000/docs` | Swagger UI — prueba los endpoints directamente |
| `http://localhost:8000/redoc` | ReDoc — documentación de referencia |
| `http://localhost:8000/openapi.json` | Esquema OpenAPI en JSON |

---

## Endpoints

### `GET /`

Verifica el estado de la API.

**Respuesta:**
```json
{
  "status": "ok",
  "version": "1.0.0",
  "name": "Prompt Analyzer API",
  "message": "API funcionando correctamente. Visita /docs para la documentación interactiva."
}
```

---

### `POST /analyze`

Analiza un prompt y retorna métricas detalladas.

**Request:**
```json
{
  "prompt": "¿Cómo puedo aprender Python desde cero siendo principiante?"
}
```

**Response:**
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

| Campo | Descripción |
|---|---|
| `length` | Total de caracteres |
| `word_count` | Total de palabras |
| `language` | Español / Inglés / Portugués / Desconocido |
| `category` | Programación, Redacción, Análisis, Creatividad, Datos, General |
| `complexity` | Simple / Media / Compleja |
| `recommendations` | Lista de sugerencias de mejora |

---

### `POST /validate`

Valida el prompt verificando vacíos, longitud y caracteres inválidos.

**Request:**
```json
{
  "prompt": "dame info xfa"
}
```

**Response:**
```json
{
  "prompt": "dame info xfa",
  "is_valid": true,
  "errors": [],
  "warnings": [
    "El prompt tiene muy pocas palabras; considera agregar más detalle."
  ]
}
```

| Campo | Descripción |
|---|---|
| `is_valid` | `true` si no hay errores bloqueantes |
| `errors` | Lista de errores con campo y mensaje |
| `warnings` | Advertencias no bloqueantes |

---

### `POST /improve`

Mejora un prompt con un pipeline de reglas deterministas (sin IA).

**Request:**
```json
{
  "prompt": "bueno pues xfa dame info de python"
}
```

**Response:**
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

**Reglas aplicadas (en orden):**
1. Eliminar espacios redundantes
2. Eliminar muletillas al inicio (`bueno`, `ok`, `oye`, `pues`...)
3. Expandir abreviaturas (`xfa` → `por favor`, `info` → `información`...)
4. Capitalizar primera letra
5. Agregar contexto de cortesía si aplica
6. Agregar puntuación final

---

## Skill Agéntica

La skill **prompt-analyzer** está ubicada en `.github/skills/prompt-analyzer/` y actúa como intermediaria inteligente entre el usuario y la API.

### Función principal

Detecta la **intención del usuario** y decide qué endpoint llamar:

| Intención | Palabras clave | Endpoint |
|---|---|---|
| Analizar | analiza, métricas, idioma, categoría | `POST /analyze` |
| Validar | valida, verifica, es válido, revisa | `POST /validate` |
| Mejorar | mejora, optimiza, corrige, refina | `POST /improve` |

### Archivos de la skill

| Archivo | Descripción |
|---|---|
| `SKILL.md` | Definición completa: propósito, instrucciones, workflow, limitaciones |
| `examples.md` | 6 ejemplos detallados de uso real |

### Prioridad de desambiguación

Si el usuario expresa múltiples intenciones: `improve > analyze > validate`

---

## Uso consciente de IA

Este proyecto integra el concepto de **Agent Skills** de manera reflexiva y responsable:

### Qué hace la IA / skill

- **Interpreta la intención del usuario** para elegir el endpoint correcto.
- **Formatea las respuestas** de manera conversacional y amigable.
- **Desambigua** cuando la solicitud no es clara, preguntando al usuario.

### Qué NO hace la IA / skill

- **No mejora prompts con IA**: el endpoint `/improve` usa reglas deterministas propias.
- **No detecta idioma con ML**: la detección usa vocabulario heurístico sin modelos externos.
- **No almacena datos**: no hay persistencia de prompts entre sesiones.

### Transparencia

Todas las decisiones tomadas por la skill son explicables y auditables:
- El workflow está documentado en `SKILL.md`.
- Las reglas de mejora están en `app/services/improve_service.py`.
- Los criterios de detección están en `app/services/analyze_service.py`.

---

## Criterios cumplidos

| Criterio | Estado |
|---|---|
| Arquitectura limpia | ✅ Separación en capas: routers, services, schemas, core, utils |
| API modular | ✅ Cada componente en su módulo propio |
| Skill reutilizable | ✅ `prompt-analyzer` funciona con cualquier API compatible |
| Integración agéntica real | ✅ La skill decide el endpoint según la intención |
| Documentación completa | ✅ README, Swagger, ReDoc, SKILL.md, examples.md |
| Archivos de skill en `.github/skills/` | ✅ |

---

## Tecnologías

- **FastAPI** — Framework web moderno y de alto rendimiento
- **Pydantic v2** — Validación de datos y serialización
- **Uvicorn** — Servidor ASGI de alto rendimiento
- **Python 3.10+** — Lenguaje base
