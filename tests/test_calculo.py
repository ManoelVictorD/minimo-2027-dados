"""Cálculo monetário exato: centavos e Decimal conferidos à mão."""
import pytest

from minimo_2027_dados.calculo import (
    aplicar_bp,
    custo_centavos,
    formatar_bilhoes,
    formatar_brl,
    sensibilidade,
    variacao_pct,
)


def test_mei_cinco_por_cento_dos_dois_pisos():
    assert aplicar_bp(162100, 500) == 8105
    assert aplicar_bp(174300, 500) == 8715


def test_bpc_renda_vinte_e_cinco_por_cento():
    assert aplicar_bp(162100, 2500) == 40525
    assert aplicar_bp(174300, 2500) == 43575


def test_aplicar_bp_arredonda_meio_para_cima():
    assert aplicar_bp(101, 5000) == 51  # 50,5 centavos vira 51
    assert aplicar_bp(100, 5000) == 50


def test_variacao_do_piso():
    assert variacao_pct(162100, 174300) == 7.53
    assert variacao_pct(10000, 10000) == 0.0


def test_variacao_base_invalida_reprova():
    with pytest.raises(ValueError):
        variacao_pct(0, 100)


def test_custo_mensal_e_anual_do_reajuste():
    assert custo_centavos(12200, 30600000, 1) == 373320000000
    assert custo_centavos(12200, 30600000, 12) == 4479840000000
    assert custo_centavos(12200, 30600000, 13) == 4853160000000


def test_custo_por_real_a_mais():
    assert custo_centavos(100, 30600000, 12) == 36720000000


def test_custo_invalido_reprova():
    with pytest.raises(ValueError):
        custo_centavos(-1, 10, 12)
    with pytest.raises(ValueError):
        custo_centavos(100, 10, 0)


def test_formatar_brl():
    assert formatar_brl(174300) == "R$ 1.743,00"
    assert formatar_brl(8715) == "R$ 87,15"
    assert formatar_brl(43575) == "R$ 435,75"
    assert formatar_brl(0) == "R$ 0,00"
    assert formatar_brl(-610) == "-R$ 6,10"


def test_formatar_bilhoes():
    assert formatar_bilhoes(4479840000000) == "R$ 44,8 bilhões"
    assert formatar_bilhoes(4853160000000) == "R$ 48,5 bilhões"


def test_sensibilidade_ploa_e_confirmado():
    cenarios = sensibilidade(162100, 30600000, 12,
                             [("PLOA", 174100), ("Confirmado", 174300)])
    assert cenarios[0]["custo_anual_centavos"] == 4406400000000
    assert cenarios[1]["custo_anual_centavos"] == 4479840000000
    assert cenarios[1]["delta"] == "R$ 122,00"
