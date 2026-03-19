from fastapi import FastAPI
import joblib

app = FastAPI()

@app.get("/")
def home():
    return {"message": "ArvyaX AI Running 🚀"}

@app.post("/predict")
def predict(data: dict):
    text = data["text"]
    stress = data["stress"]
    energy = data["energy"]

    # dummy logic (replace with model)
    state = "neutral"
    intensity = 3

    return {
        "state": state,
        "intensity": intensity,
        "action": "light_planning",
        "time": "later_today"
    }