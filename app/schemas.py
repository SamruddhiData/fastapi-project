from pydantic import BaseModel
from typing import List
class UserCreate(BaseModel):
    name:str
    email:str
    password:str
class ClientCreate(BaseModel):
    name:str
class ProjectCreate(BaseModel):
    title:str
    client_id:int
    users:List[int]        