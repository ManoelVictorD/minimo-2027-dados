"""Validação do snapshot: defeito reprova, ausência declarada não vira zero."""
import copy

import pytest

from minimo_2027_dados.build import GRUPOS, PARAMETROS, ler_csv
from minimo_2027_dados.validate import validar_grupos, validar_parametros


def parametros():
    return ler_csv(PARAMETROS)


def grupos():
    return ler_csv(GRUPOS)


def test_snapshot_real_valido():
    valores = validar_parametros(parametros())
    assert valores["minimo_2027_centavos"] == 174300
    assert valores["beneficios_no_piso"] == 30600000
    qualidade = validar_grupos(grupos())
    assert qualidade["total_grupos"] == 6
    assert qualidade["grupos_sem_quantidade_publicada"] == 4


def test_parametro_duplicado_reprova():
    linhas = parametros()
    linhas.append(copy.deepcopy(linhas[0]))
    with pytest.raises(ValueError, match="duplicado"):
        validar_parametros(linhas)


def test_fonte_vazia_reprova():
    linhas = parametros()
    linhas[0]["fonte"] = ""
    with pytest.raises(ValueError, match="fonte vazia"):
        validar_parametros(linhas)


def test_data_da_fonte_invalida_reprova():
    linhas = parametros()
    linhas[0]["data_fonte"] = "11/12/2026"
    with pytest.raises(ValueError, match="data da fonte"):
        validar_parametros(linhas)


def test_valor_nao_positivo_reprova():
    linhas = parametros()
    linhas[0]["valor"] = "0"
    with pytest.raises(ValueError, match="positivo"):
        validar_parametros(linhas)


def test_obrigatorio_ausente_reprova():
    linhas = [l for l in parametros() if l["chave"] != "mei_aliquota_bp"]
    with pytest.raises(ValueError, match="ausentes"):
        validar_parametros(linhas)


def test_piso_sem_subir_reprova():
    linhas = parametros()
    for linha in linhas:
        if linha["chave"] == "minimo_2027_centavos":
            linha["valor"] = "162100"
    with pytest.raises(ValueError, match="maior"):
        validar_parametros(linhas)


def test_no_piso_acima_do_total_reprova():
    linhas = parametros()
    for linha in linhas:
        if linha["chave"] == "beneficios_no_piso":
            linha["valor"] = "99999999"
    with pytest.raises(ValueError, match="acima do total"):
        validar_parametros(linhas)


def test_grupo_regra_desconhecida_reprova():
    linhas = grupos()
    linhas[0]["regra"] = "magica"
    with pytest.raises(ValueError, match="regra desconhecida"):
        validar_grupos(linhas)


def test_grupo_duplicado_reprova():
    linhas = grupos()
    linhas.append(copy.deepcopy(linhas[0]))
    with pytest.raises(ValueError, match="duplicado"):
        validar_grupos(linhas)


def test_snapshot_vazio_reprova():
    with pytest.raises(ValueError):
        validar_parametros([])
    with pytest.raises(ValueError):
        validar_grupos([])
