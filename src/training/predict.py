import pandas as pd
import joblib
from pathlib import Path

print("PREDICT BASLADI")

BASE_DIR = Path(__file__).resolve().parents[2]
MODELS_DIR = BASE_DIR / "models"

# Yeni profil girdisi
new_data = pd.DataFrame([{
    "m_digit": 2,
    "p_digit": 4,
    "t_digit": 12
}])

# Modelleri yükle
model_cl = joblib.load(MODELS_DIR / "model_cl.joblib")
model_cd = joblib.load(MODELS_DIR / "model_cd.joblib")
model_cm = joblib.load(MODELS_DIR / "model_cm.joblib")
model_cl_cd = joblib.load(MODELS_DIR / "model_cl_cd.joblib")

# Tahminler
pred_cl = model_cl.predict(new_data)[0]
pred_cd = model_cd.predict(new_data)[0]
pred_cm = model_cm.predict(new_data)[0]
pred_cl_cd = model_cl_cd.predict(new_data)[0]

print("\nYeni NACA profili:")
print(new_data)

print("\nTahmin Sonuclari")
print(f"cl     : {pred_cl:.6f}")
print(f"cd     : {pred_cd:.6f}")
print(f"cm     : {pred_cm:.6f}")
print(f"cl_cd  : {pred_cl_cd:.6f}")

print("\nPREDICT TAMAMLANDI")