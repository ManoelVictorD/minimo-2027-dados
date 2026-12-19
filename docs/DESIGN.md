# Design: caderno de contas públicas

Identidade própria do projeto: folha de caderno pautada onde a
conta pública é feita à mão e conferida. Nunca paleta de outro
projeto e nunca modelo genérico.

## Tokens (docs/styles.css, `:root`)

- Fundo papel pautado `#f7f3ea`, pauta `#d8cfba`, margem vermelha
  vertical no desktop.
- Tinta azul `#1d3f6e` para texto e títulos.
- Verde moeda `#2f7d4f` para ganho e cenário confirmado.
- Vermelho de nota `#a63d2a` para custo e alertas, sempre com
  rótulo em texto, nunca só cor.
- Tipografia Georgia para leitura e Courier para números e
  rótulos de gráfico, como conta datilografada no caderno.

## Componentes

- Manchete com três números grandes e explicação curta.
- Gráficos de barras próprios com rótulo fora da barra, valor e
  nota de leitura; sem biblioteca externa.
- Explorador de cenários com select acessível e veredito em texto.
- Estados carregando (skeleton), vazio e erro desenhados.
- Alvo de toque de pelo menos 44px, foco visível, movimento
  reduzido respeitado e contraste AA.

## QA visual

Screenshots desktop 1440x900, tablet 768x1024 e celular 390x844
olhados no nascimento, sem sobreposição, corte ou overflow.
Regressão estrutural em `tests/visual-regression-snapshots/` e
gate conjunto de axe, console silencioso e budget de bytes.

## Diferenciação AUD-01 em 2026-12-19

Vizinho do par semelhante: `mcp-cve-dados` (semelhança de assinatura de
layout 0,821 antes e 0,386 depois, limiar 0,80). A
diferenciação é de composição, não de paleta: o caderno virou razão contábil: índice lateral fixo das seções no lugar da navegação sob o título, capa em duas colunas com o resumo ao lado do título, os três números como extrato em linhas com valor à esquerda e explicação à direita, e cada seção como lançamento com o título no trilho da margem.
Semelhança máxima contra o conjunto das 119 Pages depois da mudança:
0,386 (o próprio par, empatado com divida-que-pesa).
