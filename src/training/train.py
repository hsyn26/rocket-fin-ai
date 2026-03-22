import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor

import joblib
import numpy as np

print("TRAINING BASLADI")

# =========================================================
# PATH AYARLARI
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "processed" / "ai_ready_dataset.csv"
MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(exist_ok=True)

# =========================================================
# VERIYI YUKLE
# =========================================================

df = pd.read_csv(DATA_PATH)

print("\nVeri yuklendi:")
print(df.head())

# =========================================================
# INPUT - OUTPUT AYIR
# =========================================================

X = df[["m_digit", "p_digit", "t_digit"]]

targets = ["cl", "cd", "cm", "cl_cd"]

# =========================================================
# TRAIN TEST SPLIT
# =========================================================

X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)

# =========================================================
# MODELLER
# =========================================================

models = {
    "LinearRegression": LinearRegression(),
    "RandomForest": RandomForestRegressor(n_estimators=100, random_state=42),
    "GradientBoosting": GradientBoostingRegressor(random_state=42)
}

# =========================================================
# EGITIM + DEGERLENDIRME
# =========================================================

results = []

for target in targets:
    print(f"\n=== TARGET: {target} ===")

    y = df[target]

    y_train = y.iloc[X_train.index]
    y_test = y.iloc[X_test.index]

    best_model = None
    best_score = -999

    for name, model in models.items():
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))

        print(f"{name} -> R2: {r2:.4f}, MAE: {mae:.6f}, RMSE: {rmse:.6f}")

        results.append([target, name, r2, mae, rmse])

        if r2 > best_score:
            best_score = r2
            best_model = model

    # En iyi modeli kaydet
    model_path = MODEL_DIR / f"model_{target}.joblib"
    joblib.dump(best_model, model_path)

    print(f"En iyi model kaydedildi: {model_path}")

# =========================================================
# SONUCLARI KAYDET
# =========================================================

results_df = pd.DataFrame(results, columns=["target", "model", "r2", "mae", "rmse"])

report_path = BASE_DIR / "outputs" / "reports" / "training_results.csv"
results_df.to_csv(report_path, index=False)

print("\nSonuclar kaydedildi:", report_path)

print("\nTRAINING TAMAMLANDI")