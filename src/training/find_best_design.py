import pandas as pd
import joblib
from pathlib import Path

print("OPTIMIZATION BASLADI")

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "processed" / "rocket_full_dataset.csv"
MODEL_PATH = BASE_DIR / "models" / "rocket_model.joblib"

df = pd.read_csv(DATA_PATH)

# stage encode
df["fin_stage"] = df["fin_stage"].map({
    "stage_1": 1,
    "stage_2": 2,
    "stage_3": 3
})

X = df[[
    "m_digit",
    "p_digit",
    "t_digit",
    "fin_count",
    "fin_stage"
]]

model = joblib.load(MODEL_PATH)

df["predicted_score"] = model.predict(X)

# en iyi tasarım
best = df.sort_values(by="predicted_score", ascending=False).iloc[0]

print("\nEN IYI TASARIM:")
print(best)

print("\nOPTIMIZATION TAMAMLANDI") 