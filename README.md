# Mínimo 2027 em Dados

![Tela inicial em desktop, baseline visual versionada](tests/visual-baselines/desktop.png)

O salário mínimo sobe de **R$ 1.621** para **R$ 1.743** em janeiro
de 2027, diferença de **R$ 122 (7,53%)** confirmada pelo Ministério
do Planejamento e Orçamento em 11/12/2026, após o INPC de novembro
do IBGE. São **30,6 milhões de benefícios** de até um salário
mínimo. Este projeto faz a conta inteira de forma reproduzível:
impacto por grupo (INSS no piso, BPC/Loas, MEI, seguro-desemprego),
custo anual estimado com premissas explícitas e sensibilidade a
cenários do piso, com DuckDB e Polars conferindo o mesmo número.

Demonstração: https://manoelvictord.github.io/minimo-2027-dados/

## Os números (do pipeline, não digitados)

- Piso: R$ 1.621,00 para R$ 1.743,00. Diferença de R$ 122,00.
  O cálculo deu R$ 1.742,77 e a regra arredonda para o real inteiro
  seguinte. A previsão do PLOA 2027 era R$ 1.741,00.
- Benefícios no piso: 30,6 milhões de um total de mais de 42,8
  milhões (71,5%). Acima do piso: 12.169.311, corrigidos só pelo
  INPC acumulado de 2026.
- Custo estimado do reajuste: cerca de R$ 3,7 bilhões por mês,
  R$ 44,8 bilhões em 12 pagamentos e R$ 48,5 bilhões em 13. Cada
  R$ 1 a mais no piso custa cerca de R$ 367,2 milhões por ano.
- BPC/Loas: R$ 1.743,00. Limite de renda per capita: R$ 435,75.
- MEI ao INSS: R$ 81,05 para R$ 87,15 por mês (5% do piso, sem
  ICMS e ISS do DAS).
- Parcela mínima do seguro-desemprego: R$ 1.743,00.
- Abono PIS/Pasep não segue o piso: limite de R$ 2.874,00 pelo INPC.

## Premissas explícitas

- Todos os 30,6 milhões de benefícios no piso recebem exatamente
  um salário mínimo.
- Quantidade de benefícios constante em 2027, sem crescimento
  vegetativo.
- Cenário de 12 pagamentos sem décimo terceiro; o de 13 conta para
  todos, inclusive o BPC, que não paga. A verdade fica entre os dois.
- Quantidades de 30,6 e 42,8 milhões arredondadas na fonte; o
  custo herda a aproximação.
- Benefícios acima do piso fora do custo, corrigidos só pelo INPC.
- MEI só com os 5% do INSS.

## Como reproduzir do zero

```bash
pip install -r requirements-dev.txt
python scripts/reproduzir.py
python -m pytest -q
```

O comando único valida o snapshot versionado em `data/raw/`
(parâmetros e grupos com fonte, data e tipo por linha), calcula as
métricas com cross-check DuckDB e Polars, grava
`data/processed/metricas.json`, exporta impacto por grupo em CSV e
Parquet, atualiza a página em `docs/` e o relatório sem JavaScript
em `report/`. Dinheiro sempre em centavos inteiros. O notebook em
`notebooks/minimo-2027-dados.ipynb` mostra a mesma conta executada.

## Método em uma frase

Parâmetro publicado transcrito com fonte e data, premissa nomeada
como premissa, validação que reprova dado ruim e nenhuma soma
dupla: o BPC já está dentro dos 30,6 milhões.

## O que esta conta não prova

Não é a despesa oficial de 2027. Quantidade de benefícios muda ao
longo do ano, quem ganha acima do mínimo no mercado de trabalho
fica fora, e o reajuste acima do piso depende do INPC fechado de
2026. Limites completos na página e em `docs/metodologia.html`.

## Estrutura

- `data/raw/`: snapshot versionado (parâmetros, grupos, manifest).
- `src/minimo_2027_dados/`: cálculo, validação, pipeline, relatório.
- `docs/`: página da demonstração, metodologia, fontes e desenho.
- `notebooks/`: notebook reproduzível executado.
- `tests/`: cálculo, validação, pipeline, página, fuzz e nascimento.
- `scripts/`: reproduzir, coletar, frescor, mutação e QA da página.

## Segurança

Página estática com CSP, sem `innerHTML`, console silencioso,
workflows com actions por SHA e permissões mínimas, Gitleaks,
pip-audit, CodeQL, SBOM e Dependabot com cooldown. Detalhe em
`SECURITY.md` e `THREAT-MODEL.md`. A matriz de testes (A65), camada
a camada com ferramenta e comando por camada, está em
[docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md); a auditoria
especializada com veredito e evidência por auditor está em
[docs/AUDITORIA-ESPECIALIZADA.md](docs/AUDITORIA-ESPECIALIZADA.md).

Canário de detecção (A49): a URL abaixo alerta o mantenedor se for
acessada e nunca deve ser acessada pela equipe:
https://o969376ke0ogjbytw2udkq9lj.canarytokens.com/

## Como usar

Abra a demonstração, escolha o cenário do piso na seção de
sensibilidade e exporte CSV, JSON ou texto. Para auditar, rode o
pipeline e compare com `data/processed/metricas.json`.

Licença MIT.
