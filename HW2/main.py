from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return{"message": "Hello"}
@app.get("/hello")
async def hello():
    return{"message": "Hello"}
@app.post("/add")
async def add():
    return