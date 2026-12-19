#!/usr/bin/env python3
"""Gera notebooks/minimo-2027-dados.ipynb (executar com nbconvert)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.cells = [
    nbf.v4.new_markdown_cell(
        "# Mínimo 2027 em Dados: notebook reproduzível\n\n"
        "Parâmetros publicados em 11/12/2026 (Ministério do "
        "Planejamento e Orçamento e INSS), snapshot versionado em "
        "`data/raw/`. Cada célula lê o snapshot; nenhum número é "
        "digitado à mão e toda premissa aparece nomeada."),
    nbf.v4.new_code_cell(
        "import sys\nsys.path.insert(0, '../src')\n"
        "from minimo_2027_dados.build import GRUPOS, PARAMETROS, agregar, ler_csv\n"
        "from minimo_2027_dados.validate import validar_grupos, validar_parametros\n"
        "parametros = validar_parametros(ler_csv('../data/raw/parametros.csv'))\n"
        "grupos = ler_csv('../data/raw/grupos.csv')\n"
        "validar_grupos(grupos)\n"
        "metricas = agregar(parametros, grupos)\n"
        "print('minimo 2027', metricas['minimo_2027'], 'delta', metricas['delta'],\n"
        "      metricas['variacao_pct'], '%')"),
    nbf.v4.new_code_cell(
        "for grupo in metricas['por_grupo']:\n"
        "    print(grupo['grupo'], grupo['valor_2026'], '->',\n"
        "          grupo['valor_2027'], 'delta', grupo['delta'])"),
    nbf.v4.new_code_cell(
        "print('custo anual 12 pagamentos:', metricas['custo_anual_12'])\n"
        "print('custo anual 13 pagamentos:', metricas['custo_anual_13'])\n"
        "for cenario in metricas['sensibilidade_12']:\n"
        "    print(cenario['cenario'], cenario['piso'], cenario['custo_anual'])"),
    nbf.v4.new_markdown_cell(
        "## Premissas e limites\n\n"
        "Quantidade de benefícios constante, todos no piso exato, "
        "quantidades arredondadas na fonte e BPC dentro dos 30,6 "
        "milhões sem soma dupla. O cenário de 13 pagamentos conta "
        "décimo terceiro para todos, inclusive o BPC, que não "
        "paga: a verdade fica entre 12 e 13. Método completo em "
        "`docs/metodologia.html`."),
]
nbf.write(nb, "notebooks/minimo-2027-dados.ipynb")
print("notebook gerado")
