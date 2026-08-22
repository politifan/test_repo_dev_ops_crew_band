from fastapi import FastAPI
from random import randint
from uvicorn import run

app = FastAPI()


@app.get("/")
def main_page():
    if randint(0,1):
        return {"status":200}
    return {"status":500}

if __name__ == "__main__":
    run(app,port=81)