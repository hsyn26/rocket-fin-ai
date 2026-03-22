import pandas as pd
import joblib
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
MODELS_DIR = BASE_DIR / "models"


def predict_airfoil_metrics(m_digit: int, p_digit: int, t_digit: int) -> dict:
    new_data = pd.DataFrame([{
        "m_digit": m_digit,
        "p_digit": p_digit,
        "t_digit": t_digit
    }])

    model_cl = joblib.load(MODELS_DIR / "model_cl.joblib")
    model_cd = joblib.load(MODELS_DIR / "model_cd.joblib")
    model_cm = joblib.load(MODELS_DIR / "model_cm.joblib")
    model_cl_cd = joblib.load(MODELS_DIR / "model_cl_cd.joblib")

    pred_cl = float(model_cl.predict(new_data)[0])
    pred_cd = float(model_cd.predict(new_data)[0])
    pred_cm = float(model_cm.predict(new_data)[0])
    pred_cl_cd = float(model_cl_cd.predict(new_data)[0])

    return {
        "cl": pred_cl,
        "cd": pred_cd,
        "cm": pred_cm,
        "cl_cd": pred_cl_cd,
    }