# Operação do Mínimo 2027 em Dados

Quem abre este painel quer conferir uma conta, não admirar um gráfico.
Por isso o incidente mais sério aqui não é a página cair: é o piso
aparecer com valor diferente de R$ 1.743, ou o custo anual mudar sem
premissa nova registrada. Página fora do ar se vê; número errado se
espalha. Este roteiro trata os dois, nesta ordem de gravidade.

## Conferir o número antes de qualquer outra coisa

Rode `python3 scripts/reproduzir.py` e compare a saída com
`data/metricas.json`. DuckDB e Polars precisam fechar no mesmo total;
divergência entre os dois motores indica erro em `src/calculo.py` ou
em `data/parametros.csv`, nunca arredondamento aceitável. Depois
`python3 scripts/check_frescor.py` diz se a fonte do INPC e a
confirmação do Ministério do Planejamento continuam dentro da
validade declarada em `data/manifest.json`.

## Sintomas que pedem ação imediata

- Piso, diferença de R$ 122 ou percentual de 7,53% diferentes do
  README: trate como incidente de dado, congele a divulgação do
  painel e corrija a fonte, não o texto da tela.
- Grupo sumindo do recorte (INSS no piso, BPC/Loas, MEI,
  seguro-desemprego): confira `data/grupos.csv` e
  `data/impacto_por_grupo.csv` antes de mexer no desenho.
- Gráfico vazio com a página respondendo: quase sempre é
  `docs/data.js` gerado de um manifesto velho; regenere com
  `python3 scripts/render_dashboard.py` e compare o diff.
- Workflow `frescor-dados.yml` vermelho: a validade venceu. Atualize
  a fonte citada ou retire a afirmação vencida; nunca estenda a data
  na mão para silenciar o alarme.

## Subida de uma correção

A publicação é estática: o merge na main dispara `pages.yml` e o
GitHub Pages serve a pasta `docs/`. Antes de subir, `python -m pytest -q`
precisa passar inteiro, incluindo os testes que travam os valores do
piso e do custo por real adicional. Subiu, abra a demonstração em
janela anônima e leia os quatro números do topo como leitor: piso,
diferença, benefícios no piso e custo em 12 pagamentos.

## Saúde acompanhada

O objetivo em `docs/SLO.md` é 99% das verificações horárias de
`uptime.yml` no mês, orçamento de erro de 1%. Saúde aqui tem duas
pernas: disponibilidade da página e integridade da conta. A segunda
se mede pelo frescor e pela reprodução; página no ar com dado vencido
conta como falha, mesmo com uptime verde.

## Voltar atrás sem apagar a história

Rollback é republicar o commit da última tag boa pelo fluxo de Pages,
conforme `docs/ROLLBACK.md`. Dado errado não se corrige com rollback
silencioso: a correção entra como commit novo citando a fonte, com
registro no CHANGELOG, porque quem já leu o número errado precisa
encontrar a retificação. Nenhum dado do visitante é tocado: o painel
não guarda nada no aparelho de quem lê.

## Quem acionar

O mantenedor é Manoel Victor Duarte, dono do repositório. Divergência
de valor contra fonte oficial entra como issue com o link da fonte e
a data da conferência; relato de segurança segue o canal privado do
`SECURITY.md`. Escala-se para ele na hora quando o piso exibido difere
do decreto ou quando DuckDB e Polars discordam, porque os dois casos
quebram a promessa central do projeto.
