from fastapi import APIRouter, Depends, FastAPI, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone

# 🔐 Configuración JWT
SECRET_KEY = "tu_secret_key_seguro"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

router = APIRouter()

oauth2 = OAuth2PasswordBearer(tokenUrl="token")

crypt = CryptContext(schemes=["bcrypt"])

# 👤 Modelo público (lo que se devuelve)
class User(BaseModel):
    id: int
    username: str
    fullname: str
    age: int
    surname: str
    email: str
    disabled: bool

# 🧠 Modelo interno (incluye password)
class UserDB(User):
    password: str

# 🗄 Base de datos simulada
users_db = {
    "Lelion": {
        "id": 1,
        "username": "Lelion",
        "fullname": "Juan Lelion",
        "age": 30,
        "surname": "Lelion",
        "email": "juan.lelion@gmail.com",
        "password": "$2a$12$5lJG2SFu.ubjQ0K69fTrAO/NxR.f6tezMI0gc/IEmJ1FPvhgvqBpC",
        "disabled": False
    }
}

# 🔍 Buscar usuario
def search_user_db(username: str):
    if username in users_db:
        return UserDB(**users_db[username])

# 🔐 Verificar password
def verify_password(plain_password, hashed_password):
    return crypt.verify(plain_password, hashed_password)

# 🔑 Autenticación
def authenticate_user(username: str, password: str):
    user = search_user_db(username)
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user

# 🪙 Crear token JWT
def create_access_token(username: str):
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    data = {
        "sub": username,
        "exp": expire
    }

    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

# 🔓 Login
@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = create_access_token(user.username)

    return {
        "access_token": token,
        "token_type": "bearer"
    }

# 🔐 Validar token
async def auth_user(token: str = Depends(oauth2)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"}
            )

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user = search_user_db(username)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    return user  # 🔴 devuelve UserDB

# 👤 Validar usuario activo
async def current_user(user: UserDB = Depends(auth_user)):
    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    return user

# 🔒 Endpoint protegido (NO muestra password)
@router.get("/users/me", response_model=User)
async def read_users_me(user: UserDB = Depends(current_user)):
    return user