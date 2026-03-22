import subprocess
import time
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

XFOIL_PATH = Path(r"C:\Users\husey\Desktop\XFOIL6.99\xfoil.exe")
XFOIL_DIR = XFOIL_PATH.parent

OUTPUT_DIR = BASE_DIR / "outputs" / "comparisons"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def run_single_xfoil(naca_code: str, re: int = 200000, alpha: float = 0.0) -> dict:
    # Kısa dosya isimleri kullan
    polar_name = f"plr_{naca_code}.txt"
    input_name = f"in_{naca_code}.inp"

    polar_path_xfoil = XFOIL_DIR / polar_name
    input_path = XFOIL_DIR / input_name

    # Eski dosya varsa sil
    if polar_path_xfoil.exists():
        polar_path_xfoil.unlink()

    commands = "\n".join([
        f"NACA {naca_code}",
        "OPER",
        f"VISC {re}",
        "PACC",
        polar_name,
        "",
        f"ALFA {alpha}",
        "",
        "QUIT"
    ])

    input_path.write_text(commands, encoding="utf-8")

    process = subprocess.run(
        [str(XFOIL_PATH)],
        cwd=str(XFOIL_DIR),
        input=commands,
        text=True,
        capture_output=True,
        timeout=40
    )

    time.sleep(1)

    if not polar_path_xfoil.exists():
        raise RuntimeError(
            "XFOIL polar dosyasi olusmadi.\n"
            f"Kullanilan XFOIL yolu: {XFOIL_PATH}\n"
            f"Calisma klasoru: {XFOIL_DIR}\n"
            f"Beklenen polar: {polar_path_xfoil}\n\n"
            f"STDOUT:\n{process.stdout}\n\nSTDERR:\n{process.stderr}"
        )

    lines = polar_path_xfoil.read_text(encoding="utf-8", errors="ignore").splitlines()

    data_lines = []
    for line in lines:
        parts = line.strip().split()
        if len(parts) >= 5:
            try:
                float(parts[0])
                float(parts[1])
                float(parts[2])
                float(parts[4])
                data_lines.append(parts)
            except ValueError:
                pass

    if not data_lines:
        raise RuntimeError("XFOIL polar dosyasinda sayisal veri bulunamadi.")

    parts = data_lines[-1]

    alpha_val = float(parts[0])
    cl = float(parts[1])
    cd = float(parts[2])
    cm = float(parts[4])
    cl_cd = cl / cd if cd != 0 else None

    # İstersen rapor klasörüne de kopyalayabiliriz
    final_polar_copy = OUTPUT_DIR / f"polar_{naca_code}.txt"
    final_polar_copy.write_text(
        polar_path_xfoil.read_text(encoding="utf-8", errors="ignore"),
        encoding="utf-8"
    )

    return {
        "naca_code": naca_code,
        "alpha": alpha_val,
        "cl": cl,
        "cd": cd,
        "cm": cm,
        "cl_cd": cl_cd,
        "polar_file": str(final_polar_copy)
    }