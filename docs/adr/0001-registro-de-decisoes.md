# ADR 0001: Registro de decisões de arquitetura

## Contexto
O impacto do piso de 2027 circula em manchetes sem conta
reproduzível, com premissa escondida e risco de soma dupla do BPC.

## Decisão
Snapshot versionado com fonte e data por linha, dinheiro em
centavos inteiros, premissa como tipo de parâmetro, cross-check
DuckDB e Polars e página gerada das mesmas métricas do pipeline.

## Consequência
Qualquer pessoa reproduz a conta com um comando e discorda da
premissa certa, porque ela está nomeada. Atualizar o estudo é
trocar o snapshot e rodar o pipeline de novo.
