from fastapi import FastAPI

app = FastAPI()

def hello():
    return "Hello World"

@app.get("/hello")
def api_hello():
    return {'message':hello()}