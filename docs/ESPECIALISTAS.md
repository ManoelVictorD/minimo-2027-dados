# Especialistas por disciplina: ESP-01 a ESP-21 (nascimento 19/12/2026)

Veredito por superfície amarrado ao HEAD do nascimento; referência, decisão e evidência em `docs/ARSENAL-2026-12-19.md`.

| Especialista | Veredito | Evidência |
|---|---|---|
| ESP-01 Produto | PASSA | dor real e pergunta respondida na primeira tela |
| ESP-02 Arquitetura | PASSA | snapshot, validação, métricas, página e exportações em camadas pequenas |
| ESP-03 UX/UI | PASSA | caderno de contas, hierarquia clara, QA em 3 viewports olhado |
| ESP-04 Front-end | PASSA | sem innerHTML nem console, estados completos, arquivos de UI abaixo de 500 linhas |
| ESP-05 Back-end/API | N/A superfície | sem backend; pipeline offline sobre snapshot versionado |
| ESP-06 Dados/BI | PASSA | DuckDB e Polars com cross-check, dicionário, qualidade e frescor com gate |
| ESP-07 Mobile | PASSA | página responsiva provada em 390x844; app nativo e PWA instalável N/A por superfície inexistente, ver `docs/MOBILE.md` |
| ESP-08 Desktop | N/A superfície | sem app desktop |
| ESP-09 IoT/embarcados | N/A superfície | sem hardware |
| ESP-10 Cloud/DevOps/SRE | PASSA | Pages por workflow, uptime, frescor agendado, ZAP |
| ESP-11 Segurança ofensiva | PASSA | texto do snapshot como vetor tratado; fuzz no validador |
| ESP-12 Segurança defensiva/AppSec | PASSA | CodeQL, Gitleaks, TruffleHog, pip-audit, Trivy, zizmor, SBOM, Scorecard |
| ESP-13 LGPD/governança | PASSA | sem dado pessoal; só parâmetros públicos agregados |
| ESP-14 QA/testes | PASSA | matriz com ferramenta real por camada; mutação break 100 |
| ESP-15 Performance | PASSA | budget de bytes medido que reprova |
| ESP-16 Acessibilidade | PASSA | axe sem critical/serious, contraste AA, foco visível, rótulo além da cor |
| ESP-17 Código limpo | PASSA | mypy, ruff, módulos pequenos, nomes em pt-BR |
| ESP-18 Docs/DX | PASSA | README reproduz do zero; metodologia, fontes e dicionário publicados |
| ESP-19 Release/supply chain | PASSA | actions por SHA com lock, Dependabot com cooldown, branch protection |
| ESP-20 Observabilidade | PASSA | uptime com alerta e frescor agendado |
| ESP-21 ML/IA | N/A superfície | cálculo determinístico auditável, sem ML, decisão registrada |

## Onda G5: classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA: Onda G5, 2026-12-19.

## Adendo varredura semanal 2026-12-21 — ESP-11

ESP-11 reexercitado no HEAD remoto
`e5b0b58efce02262a2d6eb37a02394cc4538d81c` (relido antes da edição):
adversarial/abuse executados em `tests/test_adversarial_abuse_esp11.py`
(snapshot envenenado, injeção de fórmula em CSV, cálculo fora do
domínio, XSS em texto do snapshot), com três correções na raiz e
regressão. ESP-11 PASSA com evidência; detalhe em
`docs/AUDITORIA-ESPECIALIZADA.md`. A linha ESP-11 da tabela acima
passa a ter esta evidência executada, não só menção a fuzz.

- ESP-20 Observabilidade e incidente, 2026-12-23: PASSA após reescrita de `docs/RUNBOOK.md` específico da conta do piso, com reprodução DuckDB e Polars, frescor e retificação pública de número errado; a versão anterior reprovou na re-auditoria por semelhança com molde de outros repos.

## ESP-01 Produto: passada de 26/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `4476982f6c3f7661a3763123ff6efd5a9b213e33` e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo G da passada de 26/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`: feature toggles com ciclo de vida ou N/A nomeado, árvore de oportunidade e solução com North Star sem telemetria afirmada, Kano com 10 itens nas classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3 com 5 candidatos ordenados, pré-mortem com 5 causas com mitigação, sinal ou decisão e dono, mapeamento de suposições em desejabilidade, viabilidade e factibilidade e mapa de impacto de Gojko Adzic com ator, impacto, entregável e suposição testável. Nenhum número, usuário, métrica ou amostra inventado; hipótese registrada como hipótese. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto: passada de 29/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `8820e3c5a30eb27455bcc6818bc1c724270397ba` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 29/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, as duas práticas que completam as nove do catálogo ESP-01 neste repo: teste de porta falsa com candidata específica do produto, ponto de entrada honesto, hipótese e limiar de decisão definidos antes da exposição, registro do resultado declarado como não executado até a janela rodar e retirada do artefato ao fim da janela; e sensibilidade de preço de Van Westendorp com conceito precificado e unidade de cobrança declarados antes da coleta, quatro perguntas abertas, respostas fora da ordem crescente contadas e tratadas por critério declarado, curvas acumuladas e faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal, com ponto de indiferença e ponto ótimo só como referência de percepção e decisão final cruzada com custo, margem e teste real de compra. Nenhum número, usuário, métrica, amostra ou preço inventado como fato; hipótese e estimativa registradas como tais. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-08 a ESP-14 em 29/12/2026, sobre a base `ca2338500b5c533bd39c49899fa787d65ed55728`

Produto: a conta reproduzível do piso de 2027, com DuckDB e Polars
conferindo o mesmo número e página estática de leitura.

- ESP-08, desktop: N/A justificado. Nenhum Electron, nenhuma janela de
  aplicativo, nenhum preload; a busca em código e manifestos não
  achou superfície de desktop.
- ESP-09, IoT: N/A justificado. Não há firmware, sensor nem aparelho;
  queda de energia e senha de dispositivo não têm onde incidir.
- ESP-10, cloud e SRE: N/A com decisão registrada. Pipeline de
  construção mais página estática somam 0 processos residentes; a
  decisão com números e gatilho está em docs/SLO.md e, sem
  Kubernetes, PodDisruptionBudget é superfície inexistente.
- ESP-11, ofensiva: N/A buscado. Sem servidor HTTP, sem parâmetro de
  consulta, corpo ou cookie e sem limite de uso único disputado em
  paralelo; a página lê dado já calculado.
- ESP-12, defensiva e AppSec: PASSA na metade que existe. A versão
  publicada tem SBOM SPDX com atestação de proveniência na release
  por tag, verificável por
  `gh attestation verify sbom.spdx.json --repo ManoelVictorD/minimo-2027-dados`,
  SSDF PS.2. Autorização por objeto com duas contas é N/A, porque não
  há contas nem objetos guardados de pessoa alguma.
- ESP-13, privacidade e LGPD: PASSA. Prazos do snapshot público e do
  registro de sessão, ausência de dado pessoal e análise de impacto
  sem alto risco estão no PRIVACY.md, artigos 15, 16, 5 XVII e 38.
- ESP-14, QA: PASSA. tests/test_esp08_14_2026_12_29.py cobre o caso de
  uso do custo do reajuste nos fluxos principal, alternativo e de
  exceção, e a adivinhação de erro em entrada negativa, alíquota fora
  da faixa, pagamentos zerados e formatação de zero e de negativo.

## ESP-15 a ESP-21 (2026-12-30)

Caderno de contas sem fotografia: img, picture, fundo raster e new
Image foram buscados e nao ha imagem de conteudo, ESP-15 N/A nomeado.
As quatro paginas, indice, fontes, metodologia e relatorio, ja tem
titulo proprio e distinto, entao ESP-16 passou na conferencia. O
unico except silencioso era o do check-links, agora com o motivo do
arquivo pulado escrito ao lado (ESP-17). Criado .env.example apenas
com o sinal de CI que o lint le, pois o painel estatico nao guarda
segredo, e o .gitignore passou a fechar .env e variantes com excecao
do exemplo (ESP-18). ESP-19 ja estava correto: dependency review so
em pull_request, severidade alta bloqueando, action por SHA completo.
ESP-20 mora no SLO e trata de piso publicado errado. Sem treino, sem
inferencia e sem modelo local na busca executada, ESP-21 fica N/A: os
numeros vem de fonte versionada, nao de previsao.

## ESP-01 Produto, passada de 02/01/2027

Base relida no remoto antes da edição: `9d58fb8ac561` (`9d58fb8ac5615dc132e435de326ca4e355910d34`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, com as cinco práticas que faltavam para fechar as 14 práticas ESP-01: análise conjunta de escolha com atributos e níveis do produto real, proibição declarada, hipótese registrada antes da coleta e leitura por utilidades parciais só depois dela, sem coleta afirmada; priorização MoSCoW por prazo fixo com data nomeada, repartição de esforço declarada como estimativa e exclusões registradas; pontuação RICE das iniciativas candidatas com alcance declarado como estimativa de planejamento, impacto na escala fixa, confiança por evidência, esforço em pessoas-mês, citação pronta por número, com fonte, data e premissa coladas ao valor copiado no topo e limiar de corte de 300 pontos; OKR do ciclo primeiro trimestre de 2027 com objetivo de quem cita o custo do piso de 2027 cita com fonte, premissa e grupo, sem depender de manchete solta, três resultados-chave com partida verificável no estado atual, meta e evidência; e mapeamento de histórias do usuário (story mapping, A206) da pessoa que vive o produto, de ouvir que o piso subiu para R$ 1.743 até citar o custo e o valor por grupo com a origem ao lado, com espinha dorsal de passos em verbo, detalhes pendurados por prioridade, cortes de entrega que atravessam a jornada e lacuna nomeada. Nenhum número de cliente, demanda ou uso afirmado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.
