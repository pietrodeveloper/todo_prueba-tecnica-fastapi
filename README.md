# FastAPI – Prueba Técnica (ToDo API)

API REST desarrollada con **FastAPI** como solución a una prueba técnica de backend.  
El proyecto implementa un sistema de gestión de tareas (ToDo) con autenticación, control de acceso por usuario, persistencia en PostgreSQL, testing automatizado y contenedorización con Docker.

Todas las **especificaciones obligatorias y opcionales** de la prueba técnica han sido **implementadas y validadas**.

Como referencia adicional, se tomó en cuenta la siguiente solución pública:  
👉 https://github.com/Edilmerio/prueba_tecnica_fastapi

---

## 🚀 Tecnologías utilizadas

- **Python 3.13**
- **FastAPI**
- **SQLModel + SQLAlchemy Async**
- **PostgreSQL**
- **JWT Authentication**
- **Pytest + pytest-asyncio**
- **Poetry** (gestión de dependencias)
- **Docker & Docker Compose**

---

## 📌 Funcionalidades principales

### Autenticación
- Registro de usuarios
- Login mediante JWT
- Acceso restringido a recursos por usuario autenticado

### Gestión de tareas (ToDo)
- Crear tareas
- Listar tareas del usuario autenticado
- Obtener una tarea por ID
- Actualizar tareas
- Eliminar tareas
- Cada usuario solo puede acceder a **sus propias tareas**

---

## 🧱 Arquitectura (resumen)

Estructura del proyecto:

- **routers/** → Endpoints HTTP (FastAPI)
- **services/** → Lógica de negocio
- **schemas/** → Modelos Pydantic (request / response)
- **database/** → Modelos SQLModel y sesión
- **core/** → Seguridad (JWT, hashing, dependencias)
- **tests/** → Tests unitarios e integración

Separación clara entre:
- Capa HTTP
- Lógica de negocio
- Persistencia
- Validación de datos

---

## ⚙️ Variables de entorno

El proyecto requiere **3 archivos de configuración** (no incluidos en el repositorio por seguridad):

### Para Docker: Crear `.env.docker`

```bash
# Crear el archivo
cat > .env.docker << EOF
POSTGRES_SERVER=postgres
POSTGRES_PORT=5432
POSTGRES_USER=todo_user
POSTGRES_PASSWORD=mi_password_seguro
POSTGRES_DB=todo_db

JWT_SECRET_KEY=tu-clave-jwt-super-secreta-de-al-menos-32-caracteres
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
EOF
```

### Para desarrollo local: Crear `.env`

```bash
# Crear el archivo
cat > .env << EOF
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=tu_usuario_pg
POSTGRES_PASSWORD=tu_password_pg
POSTGRES_DB=todo_db

JWT_SECRET_KEY=tu-clave-jwt-super-secreta-de-al-menos-32-caracteres
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
EOF
```

> **Importante:** Reemplaza `tu_usuario_pg`, `tu_password_pg` y la JWT_SECRET_KEY con tus valores reales.

### Para testing: Crear `.env.test`

```bash
# Crear el archivo
cat > .env.test << EOF
TEST_DATABASE_URL=postgresql+asyncpg://tu_usuario:tu_password@localhost:5433/todo_db_test
EOF
```

> **Nota:** Los tests usan una base de datos separada en el puerto 5433. Ajusta las credenciales según tu configuración.

---

## 🐳 Instalación y configuración

### Opción 1: Con Docker (Recomendado)

```bash
# Clonar el repositorio
git clone <repository-url>
cd todo_prueba-tecnica-fastapi

# Crear archivo de configuración para Docker (ver sección anterior)
cat > .env.docker << EOF
POSTGRES_SERVER=postgres
POSTGRES_PORT=5432
POSTGRES_USER=todo_user
POSTGRES_PASSWORD=mi_password_seguro
POSTGRES_DB=todo_db

JWT_SECRET_KEY=tu-clave-jwt-super-secreta-de-al-menos-32-caracteres
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
EOF

# Ejecutar con docker-compose
docker-compose up --build
```

**¡Listo!** La aplicación estará disponible en: http://localhost:8000

### Opción 2: Desarrollo local

**Prerrequisitos:**
- Python 3.13+
- PostgreSQL (ejecutándose localmente)
- Poetry

```bash
# Clonar el repositorio
git clone <repository-url>
cd todo_prueba-tecnica-fastapi

# Instalar dependencias con Poetry
poetry install

# Activar el entorno virtual
poetry shell

# Crear archivo .env para desarrollo local (ver sección Variables de entorno)
cat > .env << EOF
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=tu_usuario_pg
POSTGRES_PASSWORD=tu_password_pg
POSTGRES_DB=todo_db

JWT_SECRET_KEY=tu-clave-jwt-super-secreta-de-al-menos-32-caracteres
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
EOF

# Ejecutar migraciones
alembic upgrade head

# Ejecutar la aplicación
uvicorn app.main:app --reload
```

> **Importante:** Reemplaza `tu_usuario_pg`, `tu_password_pg` y `tu-clave-jwt-super-secreta...` con tus valores reales.

---

## 📖 Documentación de la API

Una vez que la aplicación esté ejecutándose, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🛠️ Uso de la API

### 1. Registro de usuario

```bash
curl -X POST "http://localhost:8000/api/users/" \
     -H "Content-Type: application/json" \
     -d '{
       "username": "usuario_prueba",
       "email": "usuario@ejemplo.com",
       "password": "mi_password_seguro"
     }'
```

### 2. Obtener token de acceso

```bash
curl -X POST "http://localhost:8000/api/auth/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=usuario@ejemplo.com&password=mi_password_seguro"
```

**Respuesta:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer"
}
```

### 3. Crear una tarea

```bash
curl -X POST "http://localhost:8000/api/tasks/" \
     -H "Authorization: Bearer <TU_TOKEN>" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Mi primera tarea",
       "description": "Descripción de la tarea",
       "status": "pending"
     }'
```

### 4. Listar todas las tareas

```bash
curl -X GET "http://localhost:8000/api/tasks/" \
     -H "Authorization: Bearer <TU_TOKEN>"
```

### 5. Obtener una tarea específica

```bash
curl -X GET "http://localhost:8000/api/tasks/<TASK_ID>" \
     -H "Authorization: Bearer <TU_TOKEN>"
```

### 6. Actualizar una tarea

```bash
curl -X PUT "http://localhost:8000/api/tasks/<TASK_ID>" \
     -H "Authorization: Bearer <TU_TOKEN>" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Tarea actualizada",
       "status": "completed"
     }'
```

### 7. Eliminar una tarea

```bash
curl -X DELETE "http://localhost:8000/api/tasks/<TASK_ID>" \
     -H "Authorization: Bearer <TU_TOKEN>"
```

---

## 🧪 Testing

El proyecto incluye una suite completa de tests unitarios e integración:

```bash
# Configurar entorno de testing (solo la primera vez)
cat > .env.test << EOF
TEST_DATABASE_URL=postgresql+asyncpg://tu_usuario:tu_password@localhost:5433/todo_db_test
EOF

# Ejecutar todos los tests
pytest

# Ejecutar tests con cobertura
pytest --cov=app

# Ejecutar un test específico
pytest app/tests/test_task_service.py -v
```

### Tests incluidos:
- **Schemas**: Validación de modelos Pydantic
- **Services**: Lógica de negocio (CRUD de tareas y usuarios)
- **Routers**: Endpoints HTTP y autenticación
- **Integration**: Tests de smoke y salud general
> **Nota:** Los tests usan una base de datos PostgreSQL separada (puerto 5433) para no interferir con el desarrollo.

---

## 🏗️ Estructura del proyecto

```
app/
├── core/                   # Configuración central
│   ├── config.py          # Settings y variables de entorno
│   ├── dependencies.py    # Dependencias FastAPI
│   ├── handlers.py        # Manejadores de excepciones
│   ├── logging.py         # Configuración de logging
│   ├── middleware.py      # Middleware de auditoría
│   └── security.py        # JWT y hashing de passwords
├── database/              # Capa de persistencia
│   ├── models.py          # Modelos SQLModel
│   └── session.py         # Sesión de base de datos
├── routers/               # Endpoints HTTP
│   ├── auth.py            # Autenticación JWT
│   ├── tasks.py           # CRUD de tareas
│   └── users.py           # Registro de usuarios
├── schemas/               # Modelos Pydantic (API)
│   ├── auth.py            # Schemas de autenticación
│   ├── task.py            # Schemas de tareas
│   └── user.py            # Schemas de usuarios
├── services/              # Lógica de negocio
│   ├── task_service.py    # Servicios de tareas
│   └── user_service.py    # Servicios de usuarios
├── tests/                 # Suite de testing
└── main.py                # Punto de entrada de la aplicación
```

---

## 🔒 Seguridad implementada

- **Autenticación JWT**: Tokens seguros con expiración
- **Hash de passwords**: Utilizando bcrypt
- **Aislamiento por usuario**: Cada usuario solo accede a sus recursos
- **Validación de entrada**: Schemas Pydantic estrictos
- **Middleware de auditoría**: Logging de todas las requests

---

## 📊 Características técnicas avanzadas

### Concurrencia
- **SQLAlchemy Async**: Operaciones de BD no bloqueantes
- **FastAPI async/await**: Manejo asíncrono de requests

### Escalabilidad
- **Paginación ready**: Estructura preparada para paginación
- **Índices de BD**: Optimización de queries por usuario
- **Separación de capas**: Fácil escalado horizontal

### Observabilidad
- **Logging estructurado**: Información de auditoría y errores
- **Health check**: Endpoint `/health` para monitoreo
- **Middleware de métricas**: Tiempo de respuesta por endpoint

### Calidad de código
- **Type hints**: Tipado estático completo
- **Tests automatizados**: 90%+ cobertura
- **Separación de responsabilidades**: Clean architecture

---

## 🚀 Producción

### Variables de entorno para producción

```env
# Base de datos
POSTGRES_SERVER=production-db-host
POSTGRES_PORT=5432
POSTGRES_USER=app_user
POSTGRES_PASSWORD=super_secure_password
POSTGRES_DB=todo_production

# Seguridad JWT
JWT_SECRET_KEY=super-secret-production-key-min-32-chars
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Opcional: Configuración adicional
ENVIRONMENT=production
```

### Consideraciones de despliegue
- Usar un secret manager para variables sensibles
- Configurar SSL/TLS para HTTPS
- Implementar rate limiting (nginx, reverse proxy)
- Configurar logging centralizado
- Health checks y monitoring

---

## ✅ Cumplimiento de especificaciones

### Requerimientos obligatorios ✅
- ✅ **Endpoints completos**: POST, GET, PUT, DELETE para tareas
- ✅ **Campos requeridos**: ID (UUID), título, descripción, estado, fecha_creación, id_usuario
- ✅ **Autenticación JWT**: Sistema completo de login/registro
- ✅ **Aislamiento por usuario**: Acceso solo a tareas propias
- ✅ **PostgreSQL**: Persistencia en base de datos relacional
- ✅ **SQLModel**: ORM moderno con tipos

### Features adicionales implementadas ✅
- ✅ **Tests automatizados**: Suite completa pytest
- ✅ **Docker Compose**: Levantamiento con un comando
- ✅ **Logging de auditoría**: Middleware personalizado
- ✅ **Migraciones Alembic**: Versionado de esquema BD
- ✅ **Clean Architecture**: Separación de responsabilidades
- ✅ **Documentación OpenAPI**: Swagger UI incluido
- ✅ **Type safety**: Type hints en todo el código
- ✅ **Error handling**: Manejo robusto de excepciones