import pandas as pd
from pathlib import Path

from src.physics.rocket_geometry import (
    get_default_geometry,
    FIN_COUNT_OPTIONS,
    FIN_POSITION_STAGES_MM,
)

from src.physics.stability_calculator import calculate_stability_metrics
from src.physics.scoring import stability_score, drag_score, combined_score


print("DATASET BUILD BASLADI")

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_PATH = BASE_DIR / "data" / "processed" / "ai_ready_dataset.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "rocket_full_dataset.csv"

df = pd.read_csv(INPUT_PATH)

geometry = get_default_geometry()

rows = []

for _, row in df.iterrows():

    m = row["m_digit"]
    p = row["p_digit"]
    t = row["t_digit"]

    cl = row["cl"]
    cd = row["cd"]
    cm = row["cm"]
    cl_cd = row["cl_cd"]

    for fin_count in FIN_COUNT_OPTIONS:

        for stage_name, fin_pos in FIN_POSITION_STAGES_MM.items():

            stability = calculate_stability_metrics(
                geometry=geometry,
                fin_count=fin_count,
                fin_le_x=fin_pos,
                cl=cl,
            )

            sm = stability["static_margin"]
            cp = stability["cp_location_mm"]

            s_score = stability_score(sm)
            d_score = drag_score(cd)
            c_score = combined_score(sm, cd)

            rows.append({
                "m_digit": m,
                "p_digit": p,
                "t_digit": t,
                "fin_count": fin_count,
                "fin_stage": stage_name,

                "cl": cl,
                "cd": cd,
                "cm": cm,
                "cl_cd": cl_cd,

                "cp_location_mm": cp,
                "static_margin": sm,

                "stability_score": s_score,
                "drag_score": d_score,
                "combined_score": c_score,
            })

full_df = pd.DataFrame(rows)

full_df.to_csv(OUTPUT_PATH, index=False)

print("DATASET OLUSTURULDU:")
print(OUTPUT_PATH)
print(f"Toplam satir: {len(full_df)}")

print("DATASET BUILD TAMAMLANDI")