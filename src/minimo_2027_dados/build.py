"""Pipeline reproduzível: snapshot versionado para métricas publicadas.

DuckDB e Polars calculam o custo anual de forma independente;
divergência entre as engines reprova o build (cross-check). Dinheiro
sempre em centavos inteiros. Nenhum número publicado nasce fora
deste pipeline, e toda premissa sai nomeada nas métricas.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any, cast

from .calculo import (
    aplicar_bp,
    custo_centavos,
    formatar_bilhoes,
    formatar_brl,
    sensibilidade,
    variacao_pct,
)
from .validate import validar_grupos, validar_parametros

RAIZ = Path(__file__).resolve().parents[2]
PARAMETROS = RAIZ / "data" / "raw" / "parametros.csv"
GRUPOS = RAIZ / "data" / "raw" / "grupos.csv"
MANIFEST = RAIZ / "data" / "raw" / "manifest.json"
METRICAS = RAIZ / "data" / "processed" / "metricas.json"
DUCKDB_PATH = RAIZ / "data" / "processed" / "minimo_2027.duckdb"
EXPORT_CSV = RAIZ / "data" / "processed" / "impacto_por_grupo.csv"
EXPORT_PARQUET = RAIZ / "data" / "processed" / "impacto_por_grupo.parquet"


def ler_csv(caminho: Path | str) -> list[dict[str, str]]:
    with Path(caminho).open(encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def valor_grupo(regra: str, minimo_centavos: int, p: dict[str, int]) -> int | None:
    """Valor mensal do grupo para um piso dado; acima do piso não tem valor fixo."""
    if regra == "piso":
        return minimo_centavos
    if regra == "mei":
        return aplicar_bp(minimo_centavos, p["mei_aliquota_bp"])
    if regra == "bpc_renda":
        return aplicar_bp(minimo_centavos, p["bpc_renda_per_capita_bp"])
    return None


def agregar(p: dict[str, int], grupos: list[dict[str, str]]) -> dict[str, Any]:
    antes = p["minimo_2026_centavos"]
    depois = p["minimo_2027_centavos"]
    delta = depois - antes
    qtd = p["beneficios_no_piso"]
    custo_mes = custo_centavos(delta, qtd, 1)
    custo_12 = custo_centavos(delta, qtd, p["pagamentos_base"])
    custo_13 = custo_centavos(delta, qtd, p["pagamentos_com_decimo"])
    por_grupo: list[dict[str, Any]] = []
    for grupo in grupos:
        v_antes = valor_grupo(grupo["regra"], antes, p)
        v_depois = valor_grupo(grupo["regra"], depois, p)
        quantidade = int(grupo["quantidade"]) if grupo["quantidade"].strip() else None
        por_grupo.append(
            {
                "grupo": grupo["grupo"],
                "regra": grupo["regra"],
                "quantidade": quantidade,
                "valor_2026_centavos": v_antes,
                "valor_2027_centavos": v_depois,
                "valor_2026": formatar_brl(v_antes) if v_antes is not None else "só INPC",
                "valor_2027": formatar_brl(v_depois) if v_depois is not None else "só INPC",
                "delta_centavos": (v_depois - v_antes)
                if v_antes is not None and v_depois is not None
                else None,
                "delta": formatar_brl(v_depois - v_antes)
                if v_antes is not None and v_depois is not None
                else "percentual do INPC",
                "nota": grupo["nota"],
            }
        )
    cenarios = [
        ("R$ 10 abaixo do confirmado", depois - 1000),
        ("PLOA de agosto de 2026", p["minimo_2027_ploa_centavos"]),
        ("Confirmado em 11/12/2026", depois),
        ("R$ 10 acima do confirmado", depois + 1000),
        ("R$ 50 acima do confirmado", depois + 5000),
    ]
    return {
        "minimo_2026_centavos": antes,
        "minimo_2027_centavos": depois,
        "minimo_2026": formatar_brl(antes),
        "minimo_2027": formatar_brl(depois),
        "delta_centavos": delta,
        "delta": formatar_brl(delta),
        "variacao_pct": variacao_pct(antes, depois),
        "beneficios_total": p["beneficios_total"],
        "beneficios_no_piso": qtd,
        "beneficios_acima_piso": p["beneficios_acima_piso"],
        "pct_no_piso": round(100.0 * qtd / p["beneficios_total"], 1),
        "custo_mensal_centavos": custo_mes,
        "custo_mensal": formatar_bilhoes(custo_mes),
        "custo_anual_12_centavos": custo_12,
        "custo_anual_12": formatar_bilhoes(custo_12),
        "custo_anual_13_centavos": custo_13,
        "custo_anual_13": formatar_bilhoes(custo_13),
        "custo_por_real_anual_12_centavos": custo_centavos(100, qtd, p["pagamentos_base"]),
        "custo_por_real_anual_12": formatar_bilhoes(
            custo_centavos(100, qtd, p["pagamentos_base"])
        ),
        "mei_2026": formatar_brl(aplicar_bp(antes, p["mei_aliquota_bp"])),
        "mei_2027": formatar_brl(aplicar_bp(depois, p["mei_aliquota_bp"])),
        "bpc_renda_2026": formatar_brl(aplicar_bp(antes, p["bpc_renda_per_capita_bp"])),
        "bpc_renda_2027": formatar_brl(aplicar_bp(depois, p["bpc_renda_per_capita_bp"])),
        "abono_limite_2027": formatar_brl(p["abono_limite_2027_centavos"]),
        "por_grupo": por_grupo,
        "sensibilidade_12": sensibilidade(antes, qtd, p["pagamentos_base"], cenarios),
        "sensibilidade_13": sensibilidade(antes, qtd, p["pagamentos_com_decimo"], cenarios),
        "premissas": [
            "Todos os 30,6 milhões de benefícios no piso recebem exatamente um salário mínimo.",
            "Quantidade de benefícios constante ao longo de 2027, sem crescimento vegetativo.",
            "Cenário de 12 pagamentos não conta décimo terceiro; o de 13 conta para todos, "
            "inclusive o BPC, que na prática não paga décimo terceiro. A verdade fica entre os dois.",
            "Quantidades de 30,6 e 42,8 milhões são arredondadas na fonte; o custo herda essa aproximação.",
            "Benefícios acima do piso, fora do custo: corrigidos só pelo INPC de 2026.",
            "MEI conta só os 5% do INSS, sem ICMS e ISS do DAS.",
        ],
    }


def cross_check(p: dict[str, int]) -> dict[str, Any]:
    """DuckDB vezes Polars: custo anual de 12 pagamentos tem que bater."""
    import duckdb
    import polars as pl

    delta = p["minimo_2027_centavos"] - p["minimo_2026_centavos"]
    tabela = pl.DataFrame(
        {
            "delta_centavos": [delta],
            "quantidade": [p["beneficios_no_piso"]],
            "pagamentos": [p["pagamentos_base"]],
        }
    )
    custo_polars = int(
        tabela.select(
            (pl.col("delta_centavos") * pl.col("quantidade") * pl.col("pagamentos")).alias("c")
        )["c"][0]
    )
    con = duckdb.connect(":memory:")
    con.register("parametros", tabela.to_arrow())
    linha = con.execute(
        "SELECT delta_centavos * quantidade * pagamentos FROM parametros"
    ).fetchone()
    con.close()
    custo_duck = int(cast(tuple, linha)[0])
    if custo_polars != custo_duck:
        raise ValueError("divergência DuckDB x Polars no custo anual")
    return {"custo_anual_12_centavos": custo_polars}


def _exportar(por_grupo: list[dict[str, Any]]) -> None:
    import polars as pl

    tabela = pl.DataFrame(
        {
            "grupo": [g["grupo"] for g in por_grupo],
            "regra": [g["regra"] for g in por_grupo],
            "quantidade": [g["quantidade"] for g in por_grupo],
            "valor_2026_centavos": [g["valor_2026_centavos"] for g in por_grupo],
            "valor_2027_centavos": [g["valor_2027_centavos"] for g in por_grupo],
            "delta_centavos": [g["delta_centavos"] for g in por_grupo],
        }
    )
    EXPORT_CSV.parent.mkdir(parents=True, exist_ok=True)
    tabela.write_csv(EXPORT_CSV, separator=";")
    tabela.write_parquet(EXPORT_PARQUET)


def _gravar_duckdb(por_grupo: list[dict[str, Any]]) -> None:
    import duckdb
    import polars as pl

    tabela = pl.DataFrame(
        {
            "grupo": [g["grupo"] for g in por_grupo],
            "regra": [g["regra"] for g in por_grupo],
            "quantidade": [g["quantidade"] for g in por_grupo],
            "valor_2027_centavos": [g["valor_2027_centavos"] for g in por_grupo],
        }
    )
    DUCKDB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DUCKDB_PATH.exists():
        DUCKDB_PATH.unlink()
    con = duckdb.connect(str(DUCKDB_PATH))
    con.register("origem", tabela.to_arrow())
    con.execute("CREATE TABLE impacto_por_grupo AS SELECT * FROM origem")
    con.close()


def construir() -> dict[str, Any]:
    parametros = ler_csv(PARAMETROS)
    grupos = ler_csv(GRUPOS)
    p = validar_parametros(parametros)
    qualidade = validar_grupos(grupos)
    metricas = agregar(p, grupos)
    conferido = cross_check(p)
    if conferido["custo_anual_12_centavos"] != metricas["custo_anual_12_centavos"]:
        raise ValueError("cross-check divergiu das métricas")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    metricas["qualidade"] = {
        **qualidade,
        "parametros": len(parametros),
        "parametros_com_fonte_e_data": len(parametros),
        "premissas_declaradas": sum(1 for linha in parametros if linha["tipo"] == "premissa"),
    }
    metricas["fonte"] = {
        "nome": manifest["fonte"],
        "coletado_em": manifest["coletado_em"],
        "consultas": manifest["consultas"],
        "snapshot_sha256": hashlib.sha256(
            PARAMETROS.read_bytes() + GRUPOS.read_bytes()
        ).hexdigest(),
    }
    METRICAS.parent.mkdir(parents=True, exist_ok=True)
    METRICAS.write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    _exportar(metricas["por_grupo"])
    _gravar_duckdb(metricas["por_grupo"])
    return metricas


if __name__ == "__main__":
    resultado = construir()
    print(
        f"minimo_2027={resultado['minimo_2027']} delta={resultado['delta']} "
        f"custo_anual_12={resultado['custo_anual_12']}"
    )
