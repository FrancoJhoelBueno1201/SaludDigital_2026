"""Orquestador del flujo SaludDigital_2026 (opcional).

Uso:
    python main.py              # ejecuta las 6 fases
    python main.py --sin-mongo  # omite la fase 5 (útil en Jenkins sin MongoDB)
"""
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
SCRIPTS = BASE / "scripts"

NOTEBOOKS = [
    "1_Crear_Carpetas.ipynb",
    "2_Crear_Estructura.ipynb",
    "3_Generar_Data_Turismo.ipynb",
    "4_Proceso_ETL.ipynb",
    "5_Loading_MongoDB.ipynb",
    "6_Reportes.ipynb",
]


def ejecutar(nombre: str) -> None:
    print(f"\n▶ Ejecutando {nombre} ...")
    subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
         "--inplace", "--ExecutePreprocessor.timeout=900", nombre],
        cwd=SCRIPTS, check=True,
    )
    print(f"✔ {nombre} OK")


if __name__ == "__main__":
    sin_mongo = "--sin-mongo" in sys.argv
    for nb in NOTEBOOKS:
        if sin_mongo and nb.startswith("5_"):
            print(f"\n⏭ Omitiendo {nb} (--sin-mongo)")
            continue
        ejecutar(nb)
    print("\n✅ Flujo completo terminado")
