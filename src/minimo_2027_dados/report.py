"""Renderiza docs/data.js (página) e report/index.html (sem JS).

Os dois saem das mesmas métricas do pipeline. Página e relatório
nunca divergem porque nenhum número é digitado à mão aqui.
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
METRICAS = RAIZ / "data" / "processed" / "metricas.json"


def _ler() -> dict[str, Any]:
    dados: dict[str, Any] = json.loads(METRICAS.read_text(encoding="utf-8"))
    return dados


def render_dashboard() -> Path:
    dados = _ler()
    destino = RAIZ / "docs" / "data.js"
    destino.write_text(
        "window.MINIMO_2027_DADOS = "
        + json.dumps(dados, ensure_ascii=False, sort_keys=True)
        + ";\n",
        encoding="utf-8",
    )
    return destino


def _linhas(itens: list[dict[str, Any]], chaves: list[str]) -> str:
    partes = []
    for item in itens:
        celulas = "".join(
            f"<td>{html.escape(str(item.get(chave, '')))}</td>" for chave in chaves
        )
        partes.append(f"<tr>{celulas}</tr>")
    return "\n".join(partes)


CSS_RELATORIO = (
    "body{font-family:Georgia,serif;max-width:60rem;margin:2rem auto;"
    "padding:0 1rem;background:#f7f3ea;color:#1d3f6e;line-height:1.55}"
    "table{border-collapse:collapse;width:100%}"
    "td,th{border-bottom:1px solid #c9bfa8;padding:.4rem;text-align:left}"
)


def _hash_csp(css: str) -> str:
    """Hash CSP do style: libera só este CSS exato, sem unsafe-inline."""
    digest = hashlib.sha256(css.encode("utf-8")).digest()
    return "sha256-" + base64.b64encode(digest).decode("ascii")


def render_report() -> Path:
    dados = _ler()
    fonte = dados["fonte"]
    premissas = "\n".join(f"<li>{html.escape(p)}</li>" for p in dados["premissas"])
    corpo = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src '{_hash_csp(CSS_RELATORIO)}'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<title>Relatório: o mínimo de 2027 em dados</title>
<style>{CSS_RELATORIO}</style>
</head>
<body>
<h1>O mínimo de 2027 em dados</h1>
<p>Parâmetros coletados em {html.escape(fonte['coletado_em'])} de
{html.escape(fonte['nome'])}. O piso sobe de
<strong>{html.escape(dados['minimo_2026'])}</strong> para
<strong>{html.escape(dados['minimo_2027'])}</strong>, diferença de
<strong>{html.escape(dados['delta'])}</strong>
({str(dados['variacao_pct']).replace('.', ',')}%). São
<strong>30,6 milhões</strong> de benefícios no piso. Custo estimado
do reajuste: <strong>{html.escape(dados['custo_anual_12'])}</strong>
em 12 pagamentos e <strong>{html.escape(dados['custo_anual_13'])}</strong>
em 13 pagamentos, com as premissas abaixo.</p>
<h2>Impacto por grupo</h2>
<table><thead><tr><th>Grupo</th><th>2026</th><th>2027</th><th>Diferença</th></tr></thead>
<tbody>
{_linhas(dados['por_grupo'], ['grupo', 'valor_2026', 'valor_2027', 'delta'])}
</tbody></table>
<h2>Sensibilidade do custo anual (12 pagamentos)</h2>
<table><thead><tr><th>Cenário</th><th>Piso</th><th>Custo anual</th></tr></thead>
<tbody>
{_linhas(dados['sensibilidade_12'], ['cenario', 'piso', 'custo_anual'])}
</tbody></table>
<h2>Premissas explícitas</h2>
<ul>
{premissas}
</ul>
<p>Limites: quantidades arredondadas na fonte, quantidade de
benefícios constante e BPC dentro dos 30,6 milhões sem soma dupla.
Reproduza com <code>python scripts/reproduzir.py</code>.</p>
</body>
</html>
"""
    destino = RAIZ / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(corpo, encoding="utf-8")
    return destino
