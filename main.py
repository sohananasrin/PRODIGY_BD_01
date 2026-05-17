from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()
class User(BaseModel):
    id:str
    name:str
    email:str
    age:int
class UserCreate(BaseModel):
    name:str
    email:str
    age:int

# temporary storage
users = []

@app.get("/")
def home():
    return {"message": "My first backend API is running!"}

@app.get("/users")
def get_users():
    return users

@app.post("/users")
def create_user(user:UserCreate):
    new_user={

    
    "id": str(uuid.uuid4()),
    "name":user.name,
    "email": user.email,
    "age": user.age
    }
    users.append(new_user)
    return{
        "message": "User created successfully",
        "user":new_user
        }
@app.put("/users/{user_id}")
def update_user(user_id: str, updated_user: UserCreate):

    for user in users:

        if user["id"] == user_id:

            user["name"] = updated_user.name
            user["email"] = updated_user.email
            user["age"] = updated_user.age

            return {
                "message": "User updated successfully",
                "user": user
            }

    return {"error": "User not found"}
@app.delete("/users/{user_id}")
def delete_user(user_id: str):

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return {
                "message": "User deleted successfully"
            }

    return {"error": "User not found"}
