import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
REPORTS_DIR = BASE_DIR / "outputs" / "reports"
FIGURES_DIR = BASE_DIR / "outputs" / "figures"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)

targets = ["cl", "cd", "cm", "cl_cd"]

for target in targets:
    file_path = REPORTS_DIR / f"results_{target}.csv"

    df = pd.read_csv(file_path)

    true = df[f"true_{target}"]
    pred = df[f"pred_{target}"]

    plt.figure()

    plt.scatter(true, pred)
    plt.xlabel("Gerçek Değer")
    plt.ylabel("Tahmin")
    plt.title(f"{target.upper()} - Gerçek vs Tahmin")

    # ideal çizgi (y = x)
    min_val = min(true.min(), pred.min())
    max_val = max(true.max(), pred.max())
    plt.plot([min_val, max_val], [min_val, max_val])

    save_path = FIGURES_DIR / f"{target}_plot.png"
    plt.savefig(save_path)

    print(f"Grafik kaydedildi: {save_path}")

    plt.close()

print("TUM GRAFIKLER OLUSTURULDU")