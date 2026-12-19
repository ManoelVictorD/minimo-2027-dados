"""Fuzz e propriedades: cálculo nunca quebra nem inventa centavo."""
import random
import string

import pytest

from minimo_2027_dados.calculo import aplicar_bp, custo_centavos, formatar_brl
from minimo_2027_dados.validate import validar_parametros


def test_propriedade_custo_linear():
    rng = random.Random(20261219)
    for _ in range(300):
        delta = rng.randint(0, 50000)
        qtd = rng.randint(0, 50000000)
        pagamentos = rng.randint(1, 13)
        assert custo_centavos(delta, qtd, pagamentos) == \
            custo_centavos(delta, qtd, 1) * pagamentos


def test_propriedade_aliquota_limitada():
    rng = random.Random(7)
    for _ in range(300):
        centavos = rng.randint(0, 1000000)
        bp = rng.randint(0, 10000)
        resultado = aplicar_bp(centavos, bp)
        assert 0 <= resultado <= centavos


def test_propriedade_formatar_brl_roundtrip():
    rng = random.Random(11)
    for _ in range(200):
        centavos = rng.randint(0, 99999999)
        texto = formatar_brl(centavos)
        limpo = texto.removeprefix("R$ ").replace(".", "").replace(",", "")
        assert int(limpo) == centavos


def test_fuzz_validador_rejeita_lixo():
    rng = random.Random(13)
    for _ in range(100):
        lixo = "".join(rng.choices(string.printable, k=20))
        linhas = [{"chave": lixo, "valor": lixo, "fonte": lixo,
                   "data_fonte": lixo, "tipo": lixo}]
        with pytest.raises(ValueError):
            validar_parametros(linhas)
