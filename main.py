from fastapi import FastAPI
from random import randint

app = FastAPI()


@app.get("/")
def main_page():
    if randint(0,1):
        return {"status":200}
    return {"status":500}