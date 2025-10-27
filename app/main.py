from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import logging

from app.operations import add, subtract, multiply, divide, power, root
from app.logging_config import setup_logging

setup_logging()
logger = logging.getLogger("calculator")

app = FastAPI(title="FastAPI Calculator", version="1.0.0")

class TwoOperands(BaseModel):
    a: float = Field(..., description="First number")
    b: float = Field(..., description="Second number")

class OneOperand(BaseModel):
    a: float = Field(..., description="Single number")

# Serve a tiny UI (index.html)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", include_in_schema=False)
def index():
    return FileResponse("app/static/index.html")

@app.get("/health")
def health():
    logger.info("Health checked")
    return {"status": "ok"}

@app.post("/add")
def add_route(body: TwoOperands):
    logger.info("ADD called: %s", body.model_dump())
    return {"result": add(body.a, body.b)}

@app.post("/subtract")
def subtract_route(body: TwoOperands):
    logger.info("SUBTRACT called: %s", body.model_dump())
    return {"result": subtract(body.a, body.b)}

@app.post("/multiply")
def multiply_route(body: TwoOperands):
    logger.info("MULTIPLY called: %s", body.model_dump())
    return {"result": multiply(body.a, body.b)}

@app.post("/divide")
def divide_route(body: TwoOperands):
    logger.info("DIVIDE called: %s", body.model_dump())
    try:
        return {"result": divide(body.a, body.b)}
    except ZeroDivisionError as e:
        logger.exception("Divide by zero")
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/power")
def power_route(body: TwoOperands):
    logger.info("POWER called: %s", body.model_dump())
    return {"result": power(body.a, body.b)}

@app.post("/root")
def root_route(body: OneOperand):
    logger.info("ROOT called: %s", body.model_dump())
    try:
        return {"result": root(body.a)}
    except ValueError as e:
        logger.exception("Invalid root operation")
        raise HTTPException(status_code=400, detail=str(e))