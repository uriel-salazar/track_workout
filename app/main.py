from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from .database import Base,engine
import uvicorn

app=FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def get_hello():
    return "Hello Word"


@app.get("/",response_class=HTMLResponse)
async def welcome():

    return "<h1> Welcome ! </h1>"



if __name__ == "__main__":
    uvicorn.run("main:app",
    host="localhost", reload=True)