"""Página, relatório e notebook saem das mesmas métricas."""
import json
import re
from pathlib import Path

from minimo_2027_dados.build import construir
from minimo_2027_dados.report import render_dashboard, render_report

RAIZ = Path(__file__).resolve().parents[1]


def test_data_js_igual_metricas():
    construir()
    render_dashboard()
    texto = (RAIZ / "docs/data.js").read_text("utf-8")
    assert texto.startswith("window.MINIMO_2027_DADOS = ")
    dados = json.loads(texto.removeprefix("window.MINIMO_2027_DADOS = ").rstrip(";\n"))
    assert dados["minimo_2027"] == "R$ 1.743,00"
    assert dados["custo_anual_12"] == "R$ 44,8 bilhões"


def test_relatorio_sem_js_com_premissas():
    construir()
    render_report()
    html = (RAIZ / "report/index.html").read_text("utf-8")
    assert "R$ 44,8 bilhões" in html
    assert "Premissas explícitas" in html
    assert "<script" not in html


def test_pagina_manchete_e_secoes():
    html = (RAIZ / "docs/index.html").read_text("utf-8")
    for trecho in ("R$ 1.743", "30,6 milhões", "R$ 44,8 bilhões",
                   'id="grafico-grupos"', 'id="grafico-deltas"',
                   'id="grafico-sensibilidade"', 'id="cenario-select"',
                   'id="lista-premissas"'):
        assert trecho in html, trecho


def test_sem_residuo_do_modelo():
    proibidos = ["mcp", "cve", "nvd", "servidor"]
    for caminho in list((RAIZ / "docs").glob("*.html")) + \
            list((RAIZ / "docs").glob("*.js")):
        if caminho.name == "data.js":
            continue
        texto = caminho.read_text("utf-8").lower()
        for palavra in proibidos:
            assert palavra not in texto, (caminho.name, palavra)


def test_sem_travessao_nas_paginas():
    for caminho in (RAIZ / "docs").glob("*.html"):
        assert "—" not in caminho.read_text("utf-8"), caminho.name


def test_csp_sem_unsafe_nas_paginas():
    for caminho in (RAIZ / "docs").glob("*.html"):
        html = caminho.read_text("utf-8")
        assert "Content-Security-Policy" in html
        assert "unsafe-inline" not in html
        assert "unsafe-eval" not in html


def test_notebook_executado_com_saida():
    caminho = RAIZ / "notebooks/minimo-2027-dados.ipynb"
    nb = json.loads(caminho.read_text("utf-8"))
    saidas = "".join(
        "".join(saida.get("text", []))
        for celula in nb["cells"]
        for saida in celula.get("outputs", [])
    )
    assert "minimo 2027 R$ 1.743,00" in saidas
    assert "custo anual 12 pagamentos: R$ 44,8 bilhões" in saidas


def test_exportacoes_na_pagina():
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    for trecho in ("exportar-csv", "exportar-json", "exportar-texto",
                   "MINIMO_2027_DADOS"):
        assert trecho in js
    assert not re.search(r"\.innerHTML", js)
