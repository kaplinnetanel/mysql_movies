from routes.movies import *
from fastapi import FastAPI
import uvicorn 
import logging

loggr = logging.basicConfig(filename='myapp.log', level=logging.DEBUG,format="%(asctime)s %(filename)s %(levelname)s-%(message)s")

app = FastAPI()

app.include_router(router,prefix="/movies")

if __name__ == "__main__":
    uvicorn.run(uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True))