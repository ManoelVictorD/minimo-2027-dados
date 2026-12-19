#!/usr/bin/env python3
"""Coleta documentada dos parâmetros publicados (transcrição auditável).

Fonte primária: confirmação do Ministério do Planejamento e
Orçamento em 11/12/2026, apos o INPC de novembro do IBGE, com o
valor calculado de R$ 1.742,77 arredondado para R$ 1.743, e as
quantidades do INSS (42,8 milhões de benefícios, 30,6 milhões de
ate um salario minimo, 12.169.311 acima do piso). A previsão do
PLOA 2027 era R$ 1.741. Este script não raspa página nenhuma:
parâmetro novo entra em data/raw/parâmetros.csv com fonte, data e
tipo (publicado, regra ou premissa), e o pipeline valida tudo.
Rodar este script apenas confere o snapshot atual.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from minimo_2027_dados.build import GRUPOS, PARAMETROS, ler_csv
from minimo_2027_dados.validate import validar_grupos, validar_parâmetros
if __name__ == "__main__":
    p = validar_parâmetros(ler_csv(PARAMETROS))
    g = validar_grupos(ler_csv(GRUPOS))
    print(f"snapshot válido: {len(p)} parâmetros, {g['total_grupos']} grupos")
