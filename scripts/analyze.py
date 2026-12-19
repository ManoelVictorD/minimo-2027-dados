#!/usr/bin/env python3
"""Cross-engine DuckDB x Polars sobre o snapshot (divergência reprova)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_2027_dados.build import PARAMETROS, cross_check, ler_csv
from minimo_2027_dados.validate import validar_parametros
if __name__ == "__main__":
    print(cross_check(validar_parametros(ler_csv(PARAMETROS))))
