from fastapi import FastAPI
from backend.services import get_route

app = FastAPI()

@app.get("/")
def home():
    return {"message": "TrafficSense API Running"}

@app.get("/route")
def route(source: str, destination: str):
    return get_route(source, destination)