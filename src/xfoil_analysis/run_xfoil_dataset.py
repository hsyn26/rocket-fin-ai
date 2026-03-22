import subprocess
from pathlib import Path
import pandas as pd
import time

print("SCRIPT BASLADI")

# === AYARLAR ===
XFOIL_PATH = Path(r"C:\xfoil\XFOIL6.99\xfoil.exe")
DATASET_DIR = Path(r"C:\python_ai\naca4_dataset")
DAT_DIR = DATASET_DIR / "airfoils_dat"
METADATA_PATH = DATASET_DIR / "naca4_dataset_metadata.csv"

RE = 200000
ALPHA = 0.0

df = pd.read_csv(METADATA_PATH)

# Kolonlar yoksa ekle
for col in ["cl", "cd", "cm", "cl_cd", "xfoil_status"]:
    if col not in df.columns:
        df[col] = None

def run_xfoil(dat_file: Path):
    polar_path = XFOIL_PATH.parent / "polar_temp.txt"

    # Eski polar dosyasını sil
    if polar_path.exists():
        try:
            polar_path.unlink()
        except Exception:
            pass

    # XFOIL, Windows path konusunda bazen nazlıdır
    dat_file_str = dat_file.as_posix()
    polar_file_str = polar_path.name  # aynı klasöre yazsın

    commands = f"""LOAD {dat_file_str}
PANE
OPER
VISC {RE}
ITER 200
INIT
PACC
{polar_file_str}

ALFA {ALPHA}

PACC

QUIT
"""

    try:
        result = subprocess.run(
            [str(XFOIL_PATH)],
            input=commands,
            text=True,
            capture_output=True,
            cwd=XFOIL_PATH.parent,
            timeout=20
        )
    except Exception as e:
        return None, f"subprocess exception: {e}"

    # stdout/stderr debug
    stdout_text = result.stdout
    stderr_text = result.stderr

    if not polar_path.exists():
        msg = "polar file oluşmadı"
        if stderr_text.strip():
            msg += f" | stderr: {stderr_text[:300]}"
        return None, msg

    try:
        lines = polar_path.read_text(encoding="utf-8", errors="ignore").splitlines()

        # sayısal veri satırını sondan ara
        data_line = None
        for line in reversed(lines):
            parts = line.split()
            if len(parts) >= 7:
                try:
                    float(parts[0])  # alpha
                    float(parts[1])  # cl
                    float(parts[2])  # cd
                    float(parts[4])  # cm
                    data_line = parts
                    break
                except ValueError:
                    continue

        if data_line is None:
            preview = "\n".join(lines[-15:]) if lines else "polar boş"
            return None, f"polar dosyasında veri satırı bulunamadı | son satırlar:\n{preview}"

        cl = float(data_line[1])
        cd = float(data_line[2])
        cm = float(data_line[4])
        cl_cd = cl / cd if cd != 0 else None

        return (cl, cd, cm, cl_cd), "ok"

    except Exception as e:
        return None, f"parse exception: {e}"


for i, row in df.iterrows():
    airfoil_name = str(row["airfoil_name"]).strip()
    dat_file = DAT_DIR / f"{airfoil_name}.dat"

    print(f"{i+1}/{len(df)} -> {airfoil_name}")

    if not dat_file.exists():
        print("HATA: dat dosyası yok ->", dat_file)
        df.loc[i, "xfoil_status"] = "dat file missing"
        continue

    result, status = run_xfoil(dat_file)

    if result is not None:
        df.loc[i, "cl"] = result[0]
        df.loc[i, "cd"] = result[1]
        df.loc[i, "cm"] = result[2]
        df.loc[i, "cl_cd"] = result[3]
        df.loc[i, "xfoil_status"] = "ok"
    else:
        print("HATA:", airfoil_name, "|", status)
        df.loc[i, "xfoil_status"] = status

    # Her 25 profilde bir ara kayıt
    if (i + 1) % 25 == 0:
        temp_save = DATASET_DIR / "dataset_with_results_partial.csv"
        df.to_csv(temp_save, index=False)
        print("Ara kayıt yapıldı ->", temp_save)

    time.sleep(0.1)

output_path = DATASET_DIR / "dataset_with_results.csv"
df.to_csv(output_path, index=False)

print("BITTI ->", output_path)