from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Мой первый сервер работает!"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Привет, {name}! Добро пожаловать в мой бэкенд!"}

@app.get("/love/{name}")
def love_message(name: str):
    return {"message": f"Твоя вторая полвинка {name}? Удачи вам))"}