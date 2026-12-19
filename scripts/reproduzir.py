#!/usr/bin/env python3
"""Comando único: snapshot -> métricas -> página -> relatório."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_2027_dados.build import construir
from minimo_2027_dados.report import render_dashboard, render_report
if __name__ == "__main__":
    r = construir(); render_dashboard(); render_report()
    print(f"OK minimo_2027={r['minimo_2027']} delta={r['delta']} "
          f"custo_anual_12={r['custo_anual_12']} custo_anual_13={r['custo_anual_13']}")
