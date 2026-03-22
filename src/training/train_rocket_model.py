import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib
from pathlib import Path

print("ROCKET MODEL TRAIN BASLADI")

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "processed" / "rocket_full_dataset.csv"
MODEL_DIR = BASE_DIR / "models"

df = pd.read_csv(DATA_PATH)

# fin_stage sayısala çevir
df["fin_stage"] = df["fin_stage"].map({
    "stage_1": 1,
    "stage_2": 2,
    "stage_3": 3
})

# INPUT
X = df[[
    "m_digit",
    "p_digit",
    "t_digit",
    "fin_count",
    "fin_stage"
]]

# TARGET
y = df["combined_score"]

# split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=200, random_state=42)

model.fit(X_train, y_train)

score = model.score(X_test, y_test)

print(f"Model R2 score: {score:.4f}")

joblib.dump(model, MODEL_DIR / "rocket_model.joblib")

print("MODEL KAYDEDILDI")
print("ROCKET MODEL TRAIN TAMAMLANDI")