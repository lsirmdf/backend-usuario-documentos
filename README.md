Backend Test – FastAPI + MySQL + JWT

Backend desarrollado en FastAPI que permite:

-Registro de usuarios

-Autenticación mediante JWT

-Subida de documentos

-Consulta de documentos por usuario autenticado

-Protección de endpoints con token Bearer

-Contenerización con Docker


Tecnologías utilizadas:

Python 3.11

FastAPI

SQLAlchemy

MySQL 8

JWT (python-jose)

Docker & Docker Compose

Ejecutar el proyecto con Docker

1.Clonar repositorio:
git clone <repo_url>
cd backend-test

2.Crear archivo de entorno:
cp .env.example .env
3. Levantar servicios:
docker compose up --build


Acceso a la API:

Swagger UI disponible en:

http://localhost:8000/docs

Base de datos

El esquema se inicializa automáticamente desde schema.sql
cuando el contenedor de MySQL se ejecuta por primera vez.

La base de datos se expone en:

Host: 127.0.0.1

Puerto: 3307

Usuario: appuser

Password: apppassword

Base de datos: backend_test


Autenticación

El sistema utiliza JWT.

El token debe enviarse en el header:

Authorization: Bearer <token>


	Detener servicios
docker compose down


Estructura del proyecto
backend-test/
│
├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── routers/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── schema.sql
└── README.md