from fastapi import FastAPI
from routers.products import router as products_router
from routers.users import router as users_router
from fastapi.staticfiles import StaticFiles
from routers.auth_users import router as auth_users_router
from routers.jwt_auth_users import router as jwt_auth_users_router
from routers.users_db import router as users_db_router

#DOCUEMNTACION: http://fastapi.tiangolo.com/

app = FastAPI()

# ROUTERS -Clase video: https://www.youtube.com/watch?v=_y9qQZXE24A&t=12845s
app.include_router(products_router)
app.include_router(users_router)
app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(auth_users_router)
app.include_router(jwt_auth_users_router)
app.include_router(users_db_router)

# http://127.0.0.1:8000/static/images/prueba.jpg

@app.get("/")
async def root():
    return {"message": "Hello World!"}

@app.get("/url")
async def url():
    return {"url": "https://www.youtube.com/watch?v=_y9qQZXE24A&t=3154s"}

#url local: http://127.0.0.1:8000/url

#Ruta de directorio: cd "C:\Users\juanf\OneDrive\Documentos\Backend Python\FastAPI"
#Inicia el server con el comando: python -m uvicorn main:app --reload
#Detener el server con Ctrl + C

#Docuementacion con Swagger UI: http://127.0.0.1:8000/docs
#Documentacion con ReDoc: http://127.0.0.1:8000/redoc
#url local: http://127.0.0.1:8000
