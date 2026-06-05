# RecargaYa S.A.S. — Módulo de Cálculo de Recargas

Módulo backend para calcular el valor final de recargas de celular, desarrollado con **TDD**, expuesto como **API REST con FastAPI**, probado con **BDD/Gherkin** y validado en carga con **Locust**.

---

## Reglas de negocio

| Condición                        | Bonificación de datos |
|----------------------------------|-----------------------|
| Monto < $1.000 o > $50.000       | ❌ Rechazado           |
| $1.000 ≤ monto < $10.000         | 0 %                   |
| $10.000 ≤ monto < $30.000        | 10 %                  |
| monto ≥ $30.000                  | 25 %                  |
| Usuario premium (cualquier monto)| +5 % adicional        |

**Fórmula:** `valor_final = monto + (monto × porcentaje_total / 100)`

---

## Requisitos previos

- Python 3.12+
- pip

---

## Instalación

```bash
# Clonar el repositorio
git clone <URL_DEL_REPO>
cd parcial_pruebas_dos

# Crear y activar entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

# Instalar dependencias
pip install -r requirements.txt
```

---

## Ejecutar la API localmente

```bash
uvicorn src.main:app --reload --host 127.0.0.1 --port 8000
```

Documentación interactiva disponible en:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

**Ejemplo de petición:**
```bash
curl -X POST http://127.0.0.1:8000/calculate-recharge \
     -H "Content-Type: application/json" \
     -d '{"amount": 30000, "is_premium": true}'
```

---

## Pruebas unitarias (pytest)

```bash
# Ejecutar todas las pruebas unitarias
pytest tests/ --ignore=tests/features -v

# Con reporte de cobertura
pytest tests/ --ignore=tests/features -v --cov=src --cov-report=term-missing
```

---

## Pruebas BDD (Behave / Gherkin)

Los escenarios están en [`tests/features/recharge.feature`](tests/features/recharge.feature) e incluyen:
- 5 escenarios explícitos (rechazo por límites, bonos 10%/25%, premium)
- 1 `Esquema del escenario` (Scenario Outline) con 6 combinaciones en tabla `Ejemplos`

```bash
# Ejecutar todos los escenarios BDD
behave tests/features/

# Con salida detallada
behave tests/features/ --no-capture -v
```

---

## Pruebas de carga (Locust)

**Requisito:** P95 < 300ms con 30 usuarios simultáneos.
**Resultado obtenido:** P95 = 5ms ✅

### Modo headless (CI/automatizado)

```bash
# 1. Levantar la API (terminal 1)
uvicorn src.main:app --host 127.0.0.1 --port 8000

# 2. Ejecutar Locust headless (terminal 2)
locust -f performance/locustfile.py \
       --headless \
       --users 30 \
       --spawn-rate 10 \
       --run-time 30s \
       --host http://127.0.0.1:8000 \
       --csv performance/locust_results
```

### Modo interactivo (UI web en http://localhost:8089)

```bash
uvicorn src.main:app --host 127.0.0.1 --port 8000 &
locust -f performance/locustfile.py --host http://127.0.0.1:8000
```

Los resultados de la última ejecución están en [`performance/results.txt`](performance/results.txt).

---

## Estructura del proyecto

```
parcial_pruebas_dos/
├── src/
│   ├── calculator.py          # Lógica de negocio (TDD)
│   └── main.py                # API REST FastAPI
├── tests/
│   ├── test_calculator.py     # Pruebas unitarias (pytest)
│   └── features/
│       ├── recharge.feature   # Escenarios BDD (Gherkin/español)
│       ├── environment.py     # Setup de contexto Behave
│       └── steps/
│           └── recharge_steps.py  # Step definitions
├── performance/
│   ├── locustfile.py          # Script de carga Locust
│   └── results.txt            # Resultados de prueba P95
├── docs/
│   └── test_cases.md          # Tabla Partición de Equivalencia + BVA
├── .github/
│   └── workflows/
│       └── ci.yml             # Pipeline GitHub Actions
├── REQUISITOS_ORIGINALES.txt  # Transcripción exacta del enunciado
├── requirements.txt
└── setup.cfg                  # Configuración pytest / flake8 / behave
```

---

## Pipeline CI/CD

El pipeline de GitHub Actions (`.github/workflows/ci.yml`) se ejecuta en cada `push` y `pull_request` a `main`/`master` y realiza:

1. Lint con **flake8**
2. Pruebas unitarias con **pytest**
3. Pruebas BDD con **behave**
