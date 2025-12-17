FROM python:3.13-slim

WORKDIR /app

# Dependencias del sistema mínimas (para compilar wheels si hiciera falta)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

# Instalar Poetry
RUN pip install --no-cache-dir poetry

# Copiar solo archivos de dependencias primero (mejor cache)
COPY pyproject.toml poetry.lock* ./

# Instalar dependencias (sin crear venv dentro del contenedor)
RUN poetry config virtualenvs.create false \
 && poetry install --no-interaction --no-ansi --only main --no-root

# Copiar el código
COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]