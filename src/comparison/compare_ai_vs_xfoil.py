import pandas as pd
from pathlib import Path

from src.training.predict_airfoil_metrics import predict_airfoil_metrics
from src.xfoil_analysis.run_single_xfoil import run_single_xfoil
from src.physics.rocket_geometry import get_default_geometry, FIN_POSITION_STAGES_MM
from src.physics.stability_calculator import calculate_stability_metrics
from src.physics.scoring import stability_score, drag_score, combined_score


BASE_DIR = Path(__file__).resolve().parents[2]
COMPARISON_DIR = BASE_DIR / "outputs" / "comparisons"
COMPARISON_DIR.mkdir(parents=True, exist_ok=True)


def compare_ai_vs_xfoil(
    m_digit: int,
    p_digit: int,
    t_digit: int,
    fin_count: int,
    fin_stage_name: str,
    re: int = 200000,
    alpha: float = 0.0,
) -> pd.DataFrame:

    naca_code = f"{m_digit}{p_digit}{t_digit:02d}"

    ai_result = predict_airfoil_metrics(m_digit, p_digit, t_digit)
    xfoil_result = run_single_xfoil(naca_code=naca_code, re=re, alpha=alpha)

    geometry = get_default_geometry()
    fin_pos = FIN_POSITION_STAGES_MM[fin_stage_name]

    ai_stability = calculate_stability_metrics(
        geometry=geometry,
        fin_count=fin_count,
        fin_le_x=fin_pos,
        cl=ai_result["cl"],
    )

    xfoil_stability = calculate_stability_metrics(
        geometry=geometry,
        fin_count=fin_count,
        fin_le_x=fin_pos,
        cl=xfoil_result["cl"],
    )

    ai_combined = combined_score(ai_stability["static_margin"], ai_result["cd"])
    xfoil_combined = combined_score(xfoil_stability["static_margin"], xfoil_result["cd"])

    rows = [
        ("cl", ai_result["cl"], xfoil_result["cl"]),
        ("cd", ai_result["cd"], xfoil_result["cd"]),
        ("cm", ai_result["cm"], xfoil_result["cm"]),
        ("cl_cd", ai_result["cl_cd"], xfoil_result["cl_cd"]),
        ("cp_location_mm", ai_stability["cp_location_mm"], xfoil_stability["cp_location_mm"]),
        ("static_margin", ai_stability["static_margin"], xfoil_stability["static_margin"]),
        ("stability_score", stability_score(ai_stability["static_margin"]), stability_score(xfoil_stability["static_margin"])),
        ("drag_score", drag_score(ai_result["cd"]), drag_score(xfoil_result["cd"])),
        ("combined_score", ai_combined, xfoil_combined),
    ]

    result_rows = []
    for metric, ai_val, xfoil_val in rows:
        abs_error = abs(ai_val - xfoil_val)
        percent_error = abs_error / abs(xfoil_val) * 100 if xfoil_val not in [0, None] else None

        result_rows.append({
            "metric": metric,
            "ai_value": ai_val,
            "xfoil_value": xfoil_val,
            "abs_error": abs_error,
            "percent_error": percent_error,
        })

    df = pd.DataFrame(result_rows)

    csv_path = COMPARISON_DIR / f"comparison_{naca_code}_f{fin_count}_{fin_stage_name}.csv"
    txt_path = COMPARISON_DIR / f"summary_{naca_code}_f{fin_count}_{fin_stage_name}.txt"

    df.to_csv(csv_path, index=False)

    summary_text = []
    summary_text.append(f"NACA: {naca_code}")
    summary_text.append(f"fin_count: {fin_count}")
    summary_text.append(f"fin_stage: {fin_stage_name}")
    summary_text.append("")
    summary_text.append(df.to_string(index=False))

    txt_path.write_text("\n".join(summary_text), encoding="utf-8")

    return df