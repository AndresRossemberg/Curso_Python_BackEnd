from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(tags=["users"])

# Inicia el server: uvicorn users:app --reload

#entidad user
class User(BaseModel):
    id: int
    name: str
    surname: str
    url: str
    age: int

users_list = [User(id= 1, name= "Andres", surname= "Rossemberg", url= "https://moure.dev", age= 24),
         User(id= 2, name= "Felipe", surname= "Hernandez", url= "https://mouredev.com", age= 25),
         User(id= 3, name= "Wilson", surname= "Sierra", url= "https://Wilson.com", age= 52)]

@router.get("/usersjson")
async def usersjson():
    return [{"name": "Andres", "surname": "Rossemberg", "url": "https://moure.dev", "age": 24},
            {"name": "Felipe", "surname": "Hernandez", "url": "https://mouredev.com", "age": 25},
            {"name": "Wilson", "surname": "Sierra", "url": "https://Wilson.com", "age": 52}]

#Obtener informacion de usuario = GET
@router.get("/users")
async def users():
    return users_list

#Path
@router.get("/user/{id}")
async def user(id: int):
    return search_user(id)
    
#Query
@router.get("/user/")
async def user(id: int):
    return search_user(id)
    
#Crear nuevo usuario = POST
@router.post("/user/", response_model=User, status_code=201)
async def user(user: User):
    if type(search_user(user.id)) == User:
        raise HTTPException(status_code=404, detail="El usuario ya existe")
    else:
        users_list.append(user)
        return user

#Actualiza informacion de un usuario = PUT
@router.put("/user/")
async def user(user: User):

    found = False

    for index, saved_user in enumerate(users_list):
        if saved_user.id == user.id:
            users_list[index] = user
            found = True

    if not found:
        return {"error":"No se ha actualizado el usuario"}
    else:
        return user
    
#Eliminar usuario = DELETE
@router.delete("/user/{id}")
async def user(id: int):

    found = False

    for index, saved_user in enumerate(users_list):
        if saved_user.id == id:
            del users_list[index]
            found = True

    if not found:
        return {"error":"No se ha eliminado el usuario"}

def search_user(id:int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return {"error":"No se ha encontrado el usuario"}
    
    