"""Identidade caderno de contas públicas, nunca paleta Armadaine."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_identidade_caderno_sem_armadaine():
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    for token in ("--papel:#f7f3ea", "--tinta:#1d3f6e",
                  "--verde:#2f7d4f", "--vermelho:#a63d2a",
                  "repeating-linear-gradient"):
        assert token in css
    for proibido in ("#0a1628", "#00d4b8", "#ffb020"):
        assert proibido not in css.lower()
    design = (RAIZ / "docs/DESIGN.md").read_text("utf-8")
    assert "caderno de contas" in design


def test_rotulo_grafico_fora_da_barra():
    css = (RAIZ / "docs/styles.css").read_text("utf-8")
    assert ".barra-rotulo" in css
    js = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "barra-rotulo" in js and "barra-nota" in js
