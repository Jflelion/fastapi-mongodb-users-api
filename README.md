# FastAPI MongoDB Users API

REST API desarrollada con FastAPI y MongoDB.

## Tecnologías

- FastAPI
- MongoDB
- Pydantic
- Uvicorn
- PyMongo

## Funcionalidades

- CRUD de usuarios
- Búsqueda por email
- Validación de usuarios existentes
- Integración MongoDB
- Arquitectura modular

## Estructura

```bash
FastAPI/
│
├── db/
├── routers/
├── main.py
└── requirements.txt
```

## Ejecutar proyecto

```bash
uvicorn main:app --reload
```

## MongoDB

```bash
mongodb://localhost:27017
```