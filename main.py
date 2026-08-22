from fastapi import FastAPI
from fastapi import Request
from fastapi.templating import Jinja2Templates
from random import randint
from uvicorn import run

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/")
def main_page(request: Request):
    if randint(0,1):
        status = 200
    else:
        status = 500
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"status": status},
    )

if __name__ == "__main__":
    run(app,port=81)
