# Matriz de testes: minimo-2027-dados

Ferramenta real com comando; menção não conta. N/A só por
superfície inexistente, com motivo.

| Camada | Ferramenta/comando | Estado |
|---|---|---|
| Unidade (cálculo, validação, agregação) | `pytest -q` | PASSA |
| Números conferidos à mão (MEI, BPC, custo) | `tests/test_calculo.py` | PASSA |
| Qualidade de dados (duplicata, fonte vazia, data inválida) | `tests/test_validate.py` | PASSA |
| Reprodução determinística e cross-engine | `scripts/reproduzir.py`, `scripts/analyze.py` (DuckDB e Polars) | PASSA |
| Coverage com threshold (ratchet) | `coverage run -m pytest` com `fail_under = 90` | PASSA |
| Mutação com break | `scripts/mutation_check.py` (break 100, 4 mutantes nomeados) | PASSA |
| Typecheck e lint | `mypy src`, ruff no CI, `scripts/lint_format.py` | PASSA |
| Fuzz e propriedades | `tests/test_fuzz.py` (seed fixa) | PASSA |
| Axe e acessibilidade | `node scripts/axe-check.mjs` (axe-core, 0 critical/serious) | PASSA |
| Regressão visual e QA em 3 viewports | snapshot estrutural; screenshots 1440x900, 768x1024 e 390x844 olhados | PASSA |
| Performance budget | `node scripts/perf-budget.mjs` (bytes medidos mais 15%) | PASSA |
| Frescor de dados | `scripts/check_frescor.py` e workflow agendado (validade de 45 dias) | PASSA |
| innerHTML seguro | teste reprova `innerHTML`, `eval` e `document.write` | PASSA |
| Console silencioso | sem `console.` na página e CSP sem unsafe | PASSA |
| Estados de UI e extremos | `tests/test_estados_ui.py` (carregando, vazio, erro) | PASSA |
| SAST, segredos e dependências | CodeQL, Gitleaks, TruffleHog, pip-audit, Trivy, zizmor, dependency review, SBOM, Scorecard, Socket | PASSA (CI) |
| DAST | ZAP baseline, falha em HIGH | PASSA (CI) |
| Notebook executado | nbconvert sobre `notebooks/minimo-2027-dados.ipynb` | PASSA |
| E2E de backend ou API própria | sem backend | N/A: página estática e pipeline offline |
| Mobile ou desktop nativo, IoT/HIL | sem superfície | N/A: superfície inexistente |
