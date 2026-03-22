import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

print("EVALUATE BASLADI")

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "processed" / "ai_ready_dataset.csv"
MODELS_DIR = BASE_DIR / "models"
REPORTS_DIR = BASE_DIR / "outputs" / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

X = df[["m_digit", "p_digit", "t_digit"]]
targets = ["cl", "cd", "cm", "cl_cd"]

summary = []

for target in targets:
    print(f"\n=== TARGET: {target} ===")

    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = joblib.load(MODELS_DIR / f"model_{target}.joblib")
    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    r2 = r2_score(y_test, y_pred)

    print(f"R2   : {r2:.6f}")
    print(f"MAE  : {mae:.6f}")
    print(f"RMSE : {rmse:.6f}")

    result_df = X_test.copy()
    result_df[f"true_{target}"] = y_test.values
    result_df[f"pred_{target}"] = y_pred
    result_df[f"error_{target}"] = result_df[f"true_{target}"] - result_df[f"pred_{target}"]

    result_df.to_csv(REPORTS_DIR / f"results_{target}.csv", index=False)

    summary.append({
        "target": target,
        "R2": r2,
        "MAE": mae,
        "RMSE": rmse
    })

summary_df = pd.DataFrame(summary)
summary_df.to_csv(REPORTS_DIR / "model_summary.csv", index=False)

print("\nOzet tablo:")
print(summary_df)

print(f"\nRaporlar kaydedildi: {REPORTS_DIR}")
print("EVALUATE TAMAMLANDI")