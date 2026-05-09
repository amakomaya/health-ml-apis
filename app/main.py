import joblib
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()
MODELS_DIR = "./models"
model_cache = {}

# Load all models once into memory on startup
@app.on_event("startup")
def load_models():
    for file in os.listdir(MODELS_DIR):
        if file.endswith(".pkl"):
            name = file.replace(".pkl", "")
            model_cache[name] = joblib.load(os.path.join(MODELS_DIR, file))
            print(f"Model '{name}' is live at /predict/{name}")

class DataInput(BaseModel):
    features: List[float]

# The {model_name} in the path makes it dynamic
@app.post("/predict/{model_name}")
async def dynamic_predict(model_name: str, input_data: DataInput):
    # Check if the requested model exists
    if model_name not in model_cache:
        available = list(model_cache.keys())
        raise HTTPException(
            status_code=404, 
            detail=f"Model '{model_name}' not found. Available: {available}"
        )
    
    model = model_cache[model_name]
    
    try:
        # Run inference
        prediction = model.predict([input_data.features])
        return {
            "model": model_name,
            "prediction": prediction.tolist()[0],
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")