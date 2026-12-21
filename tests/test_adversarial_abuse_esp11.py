"""ESP-11 segurança ofensiva: adversarial/abuse cases executados.

Varredura semanal 2026-12-21: este era o único repo aplicável sem
evidência adversarial/abuse. Superfície real: snapshot CSV versionado
(texto externo vira número publicado, CSV exportado e página), cálculo
monetário e renderização. Cada abuso abaixo foi exercitado contra o
código; os que passavam viraram correção na raiz na mesma passada
(inteiro estrito com teto, prefixo de fórmula em grupo, bp fora de
[0, 10000]) e ficam aqui como regressão nomeada.
"""

import copy
from pathlib import Path

import pytest

from minimo_2027_dados.build import ler_csv
from minimo_2027_dados.calculo import aplicar_bp, custo_centavos, variacao_pct
from minimo_2027_dados.report import _linhas
from minimo_2027_dados.validate import validar_grupos, validar_parametros

RAIZ = Path(__file__).resolve().parents[1]
PARAMETROS = ler_csv(RAIZ / "data/raw/parametros.csv")
GRUPOS = ler_csv(RAIZ / "data/raw/grupos.csv")


def _param(chave: str, **mudancas: str) -> list[dict[str, str]]:
    linhas = copy.deepcopy(PARAMETROS)
    for linha in linhas:
        if linha["chave"] == chave:
            linha.update(mudancas)
    return linhas


def test_abuse_snapshot_envenenado_reprova():
    # Inteiro absurdo publicaria custo inventado / travaria o build.
    with pytest.raises(ValueError):
        validar_parametros(_param("beneficios_total", valor="9" * 40))
    with pytest.raises(ValueError):
        validar_parametros(_param("minimo_2027_centavos", valor="9999999999999"))
    # Formato leniente do int() não entra em snapshot fechado.
    for valor in ("1_000", "+174300", "174300.0", "1e5", "", "  ", "１７４３００"):
        with pytest.raises(ValueError):
            validar_parametros(_param("minimo_2027_centavos", valor=valor))
    # Premissa escondida: sem fonte, sem data, tipo inventado, duplicado.
    with pytest.raises(ValueError):
        validar_parametros(_param("minimo_2027_centavos", fonte=""))
    with pytest.raises(ValueError):
        validar_parametros(_param("minimo_2027_centavos", data_fonte="11/12/2026"))
    with pytest.raises(ValueError):
        validar_parametros(_param("minimo_2027_centavos", tipo="chute"))
    duplicado = copy.deepcopy(PARAMETROS) + [copy.deepcopy(PARAMETROS[0])]
    with pytest.raises(ValueError):
        validar_parametros(duplicado)
    # Inversão econômica: piso caindo ou benefício acima do total.
    with pytest.raises(ValueError):
        validar_parametros(_param("minimo_2027_centavos", valor="100000"))
    with pytest.raises(ValueError):
        validar_parametros(_param("beneficios_no_piso", valor="99999999"))
    with pytest.raises(ValueError):
        validar_parametros([])


def test_abuse_grupo_injecao_e_regra_inventada():
    def grupo(**mudancas: str) -> list[dict[str, str]]:
        linhas = copy.deepcopy(GRUPOS)
        linhas[0].update(mudancas)
        return linhas

    # Injeção de fórmula na exportação CSV (planilha de quem abre).
    for nome in ("=2+5+cmd|' /C calc'!A0", "+2+5", "-2+5", "@SUM(A1:A9)"):
        with pytest.raises(ValueError):
            validar_grupos(grupo(grupo=nome))
    with pytest.raises(ValueError):
        validar_grupos(grupo(regra="tudo_liberado"))
    with pytest.raises(ValueError):
        validar_grupos(grupo(quantidade="-5"))
    with pytest.raises(ValueError):
        validar_grupos(grupo(quantidade="9" * 30))
    with pytest.raises(ValueError):
        validar_grupos(grupo(nota="curta"))
    with pytest.raises(ValueError):
        validar_grupos([])


def test_abuse_calculo_fora_do_dominio():
    with pytest.raises(ValueError):
        aplicar_bp(174300, 10_001)  # alíquota acima de 100%
    with pytest.raises(ValueError):
        aplicar_bp(174300, -500)
    with pytest.raises(ValueError):
        aplicar_bp(-174300, 500)
    with pytest.raises(ValueError):
        custo_centavos(-1, 100, 12)
    with pytest.raises(ValueError):
        custo_centavos(100, -1, 12)
    with pytest.raises(ValueError):
        custo_centavos(100, 100, 0)
    with pytest.raises(ValueError):
        variacao_pct(0, 174300)
    # Domínio legítimo continua exato.
    assert aplicar_bp(174300, 500) == 8715
    assert custo_centavos(12200, 30600000, 12) == 4479840000000


def test_abuse_texto_do_snapshot_nao_vira_html_nem_script():
    payload = '<script>alert("xss")</script><img src=x onerror=alert(1)>'
    html = _linhas([{"grupo": payload}], ["grupo"])
    assert "<script>" not in html
    assert "&lt;script&gt;" in html
    # Front usa textContent, nunca innerHTML com dado do snapshot.
    app = (RAIZ / "docs/app.js").read_text("utf-8")
    assert ".innerHTML" not in app
    assert "textContent" in app
