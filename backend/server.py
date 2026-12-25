from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, FiniteFloat
import json
from model import ROOT, load_model, predict

app = FastAPI(title="VinoVeritas")
app.add_middleware(CORSMiddleware, allow_origins=[
    f"http://{host}:{port}" for host in ("localhost", "127.0.0.1") for port in (5173, 4173)
], allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


class PredictionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    features: dict[str, FiniteFloat]


@app.get("/")
def read_root():
    return {"message": "Welcome to the Wine Quality Prediction API"}


@app.get("/features")
def get_features():
    model = load_model()
    return {k: model[k] for k in ("features", "minimum", "maximum", "median", "samples")}


@app.get("/metrics")
def get_metrics():
    return json.loads((ROOT / "metrics.json").read_text())


@app.post("/predict")
def predict_quality(request: PredictionRequest):
    model = load_model()
    if set(request.features) != set(model["features"]):
        raise HTTPException(422, "Supply exactly the 11 measurements listed in /features.")
    row = [request.features[k] for k in model["features"]]
    for i, value in enumerate(row):
        if not model["minimum"][i] <= value <= model["maximum"][i]:
            raise HTTPException(422, f"Outside observed range for {model['features'][i]}")
    if row[5] > row[6]:
        raise HTTPException(422, "Free sulfur dioxide cannot exceed total sulfur dioxide.")
    score = round(predict(row, model), 1)
    return {"score": score, "verdict": "Higher range" if score >= 7 else "Middle range" if score >= 5 else "Lower range",
            "advice": "Estimated sensory rating for a Vinho Verde profile."}


@app.get("/report")
def get_report():
    return {"content": (ROOT / "Wine_Quality_Report.md").read_text(encoding="utf-8")}


@app.get("/eda/{image_name}")
def get_eda_image(image_name: str):
    if image_name not in {"eda_histograms.png", "eda_correlation.png", "eda_quality_dist.png"}:
        raise HTTPException(404, "Unknown chart")
    return FileResponse(ROOT / image_name)
