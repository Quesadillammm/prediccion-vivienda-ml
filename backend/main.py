from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import FileResponse


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "linear_model.joblib"

app = FastAPI(title="API de predicción de precios de vivienda", version="1.0.0")

# Cargar el modelo una sola vez al iniciar
if not MODEL_PATH.exists():
    raise RuntimeError(
        f"No se encontró el modelo en {MODEL_PATH}. Ejecuta primero: python train_model.py"
    )
model = joblib.load(MODEL_PATH)


class PredictRequest(BaseModel):
    metros_cuadrados: float = Field(..., gt=0, description="Superficie en m2", examples=[95])


class PredictResponse(BaseModel):
    metros_cuadrados: float
    precio_estimado: float

@app.get("/app", include_in_schema=False)
def frontend():
    return FileResponse(BASE_DIR / "frontend" / "index.html")

@app.get("/")
def root():
    return {"status": "ok", "mensaje": "API de predicción de precios de vivienda"}


@app.get("/predict", response_model=PredictResponse)
def predict_get(metros_cuadrados: float):
    """Ejemplo: GET /predict?metros_cuadrados=95"""
    return _predict(metros_cuadrados)


@app.post("/predict", response_model=PredictResponse)
def predict_post(data: PredictRequest):
    """Body JSON: {"metros_cuadrados": 95}"""
    return _predict(data.metros_cuadrados)


def _predict(m2: float) -> PredictResponse:
    if m2 <= 0:
        raise HTTPException(status_code=422, detail="metros_cuadrados debe ser mayor a 0")
    precio = model.predict(np.array([[m2]]))[0]
    return PredictResponse(metros_cuadrados=m2, precio_estimado=round(float(precio), 2))