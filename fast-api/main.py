from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello_world():
    return {"welcome to my first srerver"}


@app.get("/sum")
def sum(a:int , b:int | None = 10):
    return {a+b}