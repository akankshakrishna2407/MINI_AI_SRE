from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.logger import get_logger

app = FastAPI()
logger = get_logger()


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(
        str(exc),
        exc_info=exc,
        extra={"endpoint": request.url.path, "status_code": 500},
    )
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"},
    )


@app.get("/health")
def health():
    logger.info(
        "Health check passed",
        extra={"endpoint": "/health", "status_code": 200},
    )
    return {"message": "Works fine"}


@app.get("/divide/{a}/{b}")
def divide(a: float, b: float):
    result = a / b
    logger.info(
        f"Divided {a} by {b} = {result}",
        extra={"endpoint": f"/divide/{a}/{b}", "status_code": 200},
    )
    return {"result": result}