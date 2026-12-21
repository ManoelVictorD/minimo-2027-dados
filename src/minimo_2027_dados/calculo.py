"""Cálculo monetário exato: centavos inteiros e Decimal, nunca float.

Toda premissa entra como parâmetro nomeado vindo do snapshot
versionado. Nenhum número publicado nasce de constante escondida.
"""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal


def aplicar_bp(centavos: int, pontos_base: int) -> int:
    """Aplica alíquota em pontos-base sobre centavos, com meio para cima."""
    if centavos < 0 or not 0 <= pontos_base <= 10_000:
        raise ValueError("aplicar_bp exige centavos não negativos e bp em [0, 10000]")
    resultado = (Decimal(centavos) * Decimal(pontos_base) / Decimal(10000)).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP
    )
    return int(resultado)


def variacao_pct(antes_centavos: int, depois_centavos: int) -> float:
    """Variação percentual com duas casas, calculada em Decimal."""
    if antes_centavos <= 0:
        raise ValueError("valor base precisa ser positivo")
    pct = (Decimal(depois_centavos - antes_centavos) * Decimal(100)
           / Decimal(antes_centavos)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return float(pct)


def custo_centavos(delta_centavos: int, quantidade: int, pagamentos: int) -> int:
    """Custo do reajuste: diferença mensal vezes pessoas vezes pagamentos."""
    if delta_centavos < 0 or quantidade < 0 or pagamentos <= 0:
        raise ValueError("custo exige delta e quantidade não negativos e pagamentos positivos")
    return delta_centavos * quantidade * pagamentos


def formatar_brl(centavos: int) -> str:
    """Formata centavos como moeda brasileira: 174300 vira R$ 1.743,00."""
    sinal = "-" if centavos < 0 else ""
    reais, cent = divmod(abs(centavos), 100)
    inteiro = f"{reais:,}".replace(",", ".")
    return f"{sinal}R$ {inteiro},{cent:02d}"


def formatar_bilhoes(centavos: int) -> str:
    """Formata centavos em bilhões de reais com uma casa: R$ 44,8 bilhões."""
    bilhoes = (Decimal(centavos) / Decimal(100) / Decimal(1_000_000_000)).quantize(
        Decimal("0.1"), rounding=ROUND_HALF_UP
    )
    return f"R$ {str(bilhoes).replace('.', ',')} bilhões"


def sensibilidade(
    minimo_2026_centavos: int,
    quantidade_piso: int,
    pagamentos: int,
    cenarios_centavos: list[tuple[str, int]],
) -> list[dict[str, object]]:
    """Custo anual para cada valor candidato do piso, mesma quantidade."""
    saida: list[dict[str, object]] = []
    for nome, piso in cenarios_centavos:
        delta = piso - minimo_2026_centavos
        custo = custo_centavos(delta, quantidade_piso, pagamentos)
        saida.append(
            {
                "cenario": nome,
                "piso_centavos": piso,
                "piso": formatar_brl(piso),
                "delta_centavos": delta,
                "delta": formatar_brl(delta),
                "custo_anual_centavos": custo,
                "custo_anual": formatar_bilhoes(custo),
            }
        )
    return saida
