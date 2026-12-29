"""ESP-14 de 29/12/2026: caso de uso do reajuste e adivinhacao de erro.

Ator: quem confere o impacto do piso de 2027. Objetivo: sair do piso
novo para o custo anual sem numero digitado. Os valores esperados sao
os publicados no README a partir do pipeline, conferidos a mao em
centavos: diferenca de R$ 122,00, 30,6 milhoes de beneficios no piso.
"""
import pytest

from minimo_2027_dados.calculo import (
    aplicar_bp,
    custo_centavos,
    formatar_bilhoes,
    formatar_brl,
    sensibilidade,
    variacao_pct,
)

PISO_2026 = 162100
PISO_2027 = 174300
BENEFICIOS_NO_PISO = 30600000


def test_caso_de_uso_fluxo_principal_custo_do_reajuste():
    delta = PISO_2027 - PISO_2026
    assert delta == 12200
    assert formatar_brl(delta) == "R$ 122,00"
    mensal = custo_centavos(delta, BENEFICIOS_NO_PISO, 1)
    assert mensal == 373320000000
    assert formatar_bilhoes(custo_centavos(delta, BENEFICIOS_NO_PISO, 12)) == (
        "R$ 44,8 bilhões"
    )


def test_caso_de_uso_fluxo_alternativo_sensibilidade_e_mei():
    cenarios = sensibilidade(
        PISO_2026, BENEFICIOS_NO_PISO, 12, [("publicado", PISO_2027)]
    )
    assert cenarios[0]["delta"] == "R$ 122,00"
    assert cenarios[0]["custo_anual"] == "R$ 44,8 bilhões"
    assert aplicar_bp(PISO_2027, 500) == 8715
    assert variacao_pct(PISO_2026, PISO_2027) == 7.53


def test_caso_de_uso_fluxo_de_excecao_piso_menor_que_o_atual():
    with pytest.raises(ValueError):
        sensibilidade(PISO_2026, BENEFICIOS_NO_PISO, 12, [("corte", 160000)])


def test_adivinhacao_de_erro_entrada_saida_calculo_e_dado():
    with pytest.raises(ValueError):
        aplicar_bp(-1, 500)
    with pytest.raises(ValueError):
        aplicar_bp(PISO_2027, 10001)
    with pytest.raises(ValueError):
        custo_centavos(12200, BENEFICIOS_NO_PISO, 0)
    with pytest.raises(ValueError):
        variacao_pct(0, PISO_2027)
    assert formatar_brl(0) == "R$ 0,00"
    assert formatar_brl(-12200) == "-R$ 122,00"
    assert aplicar_bp(PISO_2027, 0) == 0
    assert aplicar_bp(PISO_2027, 10000) == PISO_2027
