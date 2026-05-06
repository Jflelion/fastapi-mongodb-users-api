from fastapi import APIRouter, Depends, FastAPI, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


class User(BaseModel):
    id: int
    username: str
    fullname: str
    age: int
    surname: str
    email: str
    disabled: bool
    
class UserDB(User):
    password: str
    
    
users_db = {
    "Lelion": {
        "id": 1,
        "username": "Lelion",
        "fullname": "Juan Lelion",
        "age": 30,
        "surname": "Lelion",
        "email": "juan.lelion@gmail.com",
        "password": "123456",
        "disabled": False
    },
    "Gonzalez": {
        "id": 2,
        "username": "Gonzalez",
        "fullname": "Maria Gonzalez",
        "age": 25,
        "surname": "Gonzalez",
        "email": "gon.zalez@gmail.com",
        "password": "654321",
        "disabled": True
    }
}

def search_user_db(username: str):
    if username in users_db:
        return UserDB(**users_db[username])
    
def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])
    
async def current_user(token: str = Depends(oauth2_scheme)):
    user = search_user(token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials", headers={"WWW-Authenticate": "Bearer"})
    
    if user.disabled:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user")
    return user
    
@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """user = search_user(form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    if user.password != form_data.password:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    return {"access_token": user.username, "token_type": "bearer"}"""
    
    user_db = users_db.get(form_data.username)
    if not user_db:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    user = search_user_db(form_data.username)
    """if form_data.password != user_db["password"]:
        raise HTTPException(status_code=400, detail="Incorrect username or password")"""
    if not form_data.password == user.password:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    return {"access_token": user.username, "token_type": "bearer"}

@router.get("/users/me")
async def read_users_me(user: User = Depends(current_user)):
    return user