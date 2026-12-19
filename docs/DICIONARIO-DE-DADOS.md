# Dicionário de dados: Mínimo 2027 em Dados

## data/raw/parametros.csv

| Campo | Tipo | Significado |
|---|---|---|
| chave | texto | Nome único do parâmetro |
| valor | inteiro | Centavos, quantidade, pontos-base ou pagamentos, conforme a unidade |
| unidade | texto | Unidade do valor |
| fonte | texto | Fonte publicada ou premissa declarada |
| data_fonte | data ISO | Data da fonte |
| tipo | publicado, regra ou premissa | Natureza do parâmetro |
| nota | texto | Contexto auditável da linha |

## data/raw/grupos.csv

| Campo | Tipo | Significado |
|---|---|---|
| grupo | texto | Nome do grupo afetado |
| quantidade | inteiro ou vazio | Pessoas ou benefícios; vazio significa não publicado na fonte, nunca zero |
| regra | piso, bpc_renda, mei ou acima_piso | Como o valor mensal deriva do piso |
| nota | texto | Leitura do grupo e cuidado contra soma dupla |

## data/processed/metricas.json

Saída do pipeline: piso dos dois anos, diferença, variação,
quantidades, custo mensal e anual em centavos e formatado, custo
por real a mais, valores de MEI e BPC, impacto por grupo,
sensibilidade em 12 e 13 pagamentos, premissas, qualidade e fonte
com hash SHA-256 do snapshot.

## data/processed/impacto_por_grupo.csv e .parquet

Exportação do impacto por grupo com valores em centavos, gerada
pelo pipeline para reuso em planilha, DuckDB ou Polars.
