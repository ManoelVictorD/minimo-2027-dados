#!/usr/bin/env python3
"""Reconstrói métricas, DuckDB e exportações a partir do snapshot."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_2027_dados.build import construir
if __name__ == "__main__":
    r = construir()
    print(f"minimo_2027={r['minimo_2027']} custo_anual_12={r['custo_anual_12']}")
