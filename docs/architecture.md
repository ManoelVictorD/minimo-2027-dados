# Arquitetura: Mínimo 2027 em Dados

Snapshot versionado em `data/raw/` (parâmetros e grupos com fonte,
data e tipo) passa por validação estrita, cálculo em centavos com
Decimal e cross-check DuckDB e Polars. As métricas geradas alimentam
página estática, relatório sem JavaScript, notebook e exportações
CSV e Parquet. Sem backend, sem contas e sem segredos: a superfície
é página estática, pipeline offline e workflows do GitHub Actions
com actions fixadas por SHA.
