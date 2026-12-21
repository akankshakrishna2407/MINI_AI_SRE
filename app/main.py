from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"message": "Works fine"}


@app.get("/divide/{a}/{b}")
def divide(a: float, b: float):
    return {"result": a / b}