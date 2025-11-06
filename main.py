from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greeting():
    return {"message": "Здравствуйте! Добро пожаловать на FastAPI with Vercel"}

@app.get("/hello/{name}")
def hello(name: str):
    return {"message": f"Рад вас видеть, {name}!"}
