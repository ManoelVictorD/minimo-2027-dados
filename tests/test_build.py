"""Pipeline: métricas conferidas, cross-check e exportações reais."""
import json
from pathlib import Path

from minimo_2027_dados.build import (
    EXPORT_CSV,
    EXPORT_PARQUET,
    GRUPOS,
    PARAMETROS,
    agregar,
    construir,
    cross_check,
    ler_csv,
    valor_grupo,
)
from minimo_2027_dados.validate import validar_parametros

RAIZ = Path(__file__).resolve().parents[1]


def metricas():
    p = validar_parametros(ler_csv(PARAMETROS))
    return agregar(p, ler_csv(GRUPOS))


def test_manchete_conferida():
    m = metricas()
    assert m["minimo_2026"] == "R$ 1.621,00"
    assert m["minimo_2027"] == "R$ 1.743,00"
    assert m["delta"] == "R$ 122,00"
    assert m["variacao_pct"] == 7.53
    assert m["pct_no_piso"] == 71.5


def test_custos_conferidos():
    m = metricas()
    assert m["custo_mensal"] == "R$ 3,7 bilhões"
    assert m["custo_anual_12"] == "R$ 44,8 bilhões"
    assert m["custo_anual_13"] == "R$ 48,5 bilhões"
    assert m["custo_anual_12_centavos"] == 4479840000000


def test_grupos_valores_e_sem_soma_dupla():
    m = metricas()
    por_nome = {g["grupo"]: g for g in m["por_grupo"]}
    assert por_nome["Valor do BPC/Loas"]["valor_2027"] == "R$ 1.743,00"
    assert por_nome["Valor do BPC/Loas"]["quantidade"] is None
    assert por_nome["Contribuição do MEI ao INSS"]["delta"] == "R$ 6,10"
    assert por_nome["Limite de renda per capita do BPC"]["valor_2027"] == "R$ 435,75"
    acima = por_nome["Benefícios acima do piso"]
    assert acima["valor_2027_centavos"] is None
    assert acima["quantidade"] == 12169311


def test_valor_grupo_regras():
    p = validar_parametros(ler_csv(PARAMETROS))
    assert valor_grupo("piso", 174300, p) == 174300
    assert valor_grupo("mei", 174300, p) == 8715
    assert valor_grupo("bpc_renda", 174300, p) == 43575
    assert valor_grupo("acima_piso", 174300, p) is None


def test_sensibilidade_crescente_e_ploa():
    m = metricas()
    custos = [c["custo_anual_centavos"] for c in m["sensibilidade_12"]]
    assert custos == sorted(custos)
    ploa = m["sensibilidade_12"][1]
    assert ploa["piso"] == "R$ 1.741,00"
    assert ploa["custo_anual"] == "R$ 44,1 bilhões"


def test_premissas_explicitas_nas_metricas():
    m = metricas()
    assert len(m["premissas"]) >= 5
    texto = " ".join(m["premissas"])
    assert "décimo terceiro" in texto
    assert "arredondadas na fonte" in texto


def test_cross_check_duckdb_polars():
    p = validar_parametros(ler_csv(PARAMETROS))
    assert cross_check(p)["custo_anual_12_centavos"] == 4479840000000


def test_construir_grava_metricas_e_exportacoes():
    m = construir()
    gravadas = json.loads(
        (RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    assert gravadas["custo_anual_12_centavos"] == m["custo_anual_12_centavos"]
    assert len(gravadas["fonte"]["snapshot_sha256"]) == 64
    assert EXPORT_CSV.exists() and "Benefícios do INSS no piso" in \
        EXPORT_CSV.read_text("utf-8")
    assert EXPORT_PARQUET.exists() and EXPORT_PARQUET.stat().st_size > 0
