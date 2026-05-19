from fastapi import FastAPI
from pydantic import BaseModel
from database import Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)


class PayloadType(BaseModel):
    name: str
    age: int
    isEmployee: bool


@app.get("/")
def hello_world():
    return {"message": "hello world"}


@app.get("/show-param/{param}")
def show_param(param: str, q: str | None = None):
    return {"message": param, "query": q}


@app.put("/edit-param/{param}")
def edit_param(param: str, payload: PayloadType):
    return {"message": param, "payload": payload}


@app.post("/create-user")
def create_user(payload: PayloadType):
    return payload
