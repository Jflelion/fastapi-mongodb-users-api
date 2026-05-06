from fastapi import APIRouter, HTTPException  
from pydantic import BaseModel

router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"message": "Not found"}}
)

#Inicia el server con el comando: uvicorn users:app --reload
#cd FastAPI

#Indentity User
class User(BaseModel):
    id: int
    name: str
    age: int
    surname: str

users_list = [
    User(id=1, name="Juan", age=30, surname="Lelion"),
    User(id=2, name="Maria", age=25, surname="Gonzalez"),
    User(id=3, name="Felipe", age=27, surname="Rodriguez")
]

@router.get("/usersjson")
async def usersjson():
    return [
        {"id": 1, "name": "Juan", "age": 30, "surname": "Lelion"},
        {"id": 2, "name": "Maria", "age": 25, "surname": "Gonzalez"},
        {"id": 3, "name": "Felipe", "age": 27, "surname": "Rodriguez"}
    ]

@router.get("/")
async def users():
    return users_list


#PATH
#http://127.0.0.1:8000/user/2
@router.get("/{id}")
async def user_path(id: int):
    return search_user(id)

#QUERY
#http://127.0.0.1:8000/user/?id=2
@router.get("/search/")
async def user_query(id: int):
    return search_user(id) 
    

@router.post("/", status_code=201)
async def create_user(user: User):
    if type(search_user(user.id)) == User:
        raise HTTPException(status_code=409, detail="User already exists")
        
    else:
        users_list.append(user)
        return user
    
@router.put("/")
async def user(user: User):
    
    found = False
    
    for index,saved_user in enumerate(users_list):
        if saved_user.id == user.id:
            users_list[index] = user
            found = True
            
    if not found:
        return {"error": "User not found"}
    else:        
        return user
    
@router.delete("/{id}")
async def user(id: int):
    
    Found = False
    
    for index,saved_user in enumerate(users_list):
        if saved_user.id == id:
            del users_list[index]
            Found = True
            
    if not Found:
        return {"error": "User not eliminated"}

def search_user(id: int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {"error": "User not found"}