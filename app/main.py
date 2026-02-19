from fastapi import FastAPI
from pydantic import BaseModel
from typing import Annotated

app= FastAPI()

# Async function
@app.get("/")
async def home():
    return{"msg":"Welcome Home"}

@app.get("/contacts")
async def contacts():
    return{"msg":"Welcome Contact"}

@app.get("/users")
def get_users():
    return{"users": ["Snehal","Aryan"]}

# path parameter
@app.get("/users/{user_id}")
async def get_users(user_id: int):
    return{"UserID": user_id}


# Query parameter
@app.get("/search")
async def search_item(q:str = None):
    return{"result":f"found {q}"}


# Combined path and query parameters
@app.get("/product_list/{cat_id}")
async def product_list(cat_id:int, q:str = None):
    return{"Cat ID":cat_id,"Search for": q}


# Request Body
class UserCreate(BaseModel):
    name: str
    age: int
    is_active: bool

# Response Body
class UserOut(BaseModel):
    name: str
    age: int

@app.post("/create",response_model=UserOut)
def create_users(user:UserCreate):
    return user

