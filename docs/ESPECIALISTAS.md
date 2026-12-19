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
| ESP-07 Mobile | N/A superfície | página responsiva provada em 390x844; sem app nativo |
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
