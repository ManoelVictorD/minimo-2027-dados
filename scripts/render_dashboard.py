#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_2027_dados.report import render_dashboard
if __name__ == "__main__":
    print(render_dashboard())
