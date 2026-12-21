# Auditoria especializada (nascimento 19/12/2026, reauditoria 19/12/2026)

Veredito por auditor, cada um com a evidência localizável na mesma
linha. Evidência amarrada ao HEAD `df4734b14c4b180f8f530026f2ff7d889ddb6cd7`,
cujo CI completo fechou verde; esta correção é só documental e o CI
do novo HEAD revalida o conjunto. Achado vira correção na mesma
passada e re-verificação, nunca só relato.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 design e personalidade anti-padrão genérico | PASSA | evidência: folha de contato com screenshots baseline em `tests/visual-baselines/` (desktop, tablet, celular), identidade própria caderno de contas públicas com tokens em `docs/DESIGN.md` e teste que reprova paleta de outro projeto em `tests/test_design_personalidade.py`, conferido no HEAD acima |
| AUD-02 layout visual | PASSA | evidência: screenshots 1440x900, 768x1024 e 390x844 olhados na reauditoria de 19/12/2026 com rubrica de zero sobreposição, zero corte e zero overflow; regressão visual em `scripts/visual-baseline.sh` e snapshot estrutural em `tests/visual-regression-snapshots/` |
| AUD-03 UX, navegação e responsivo | PASSA | evidência: percurso exercido pela navegação por âncoras (a conta, por grupo, custo anual, sensibilidade) mais metodologia e fontes, explorador de cenário com select acessível e exportações CSV, JSON e texto no navegador; screenshot celular 390x844 conferido sem quebra, alvo de toque de 44px e foco visível em `docs/DESIGN.md` |
| AUD-04 acessibilidade e performance visual | PASSA | evidência: relatório axe-core com 0 violações critical/serious via `scripts/axe-check.mjs` no CI, contraste AA declarado nos tokens e budget numérico de 18.841 de 21.667 bytes em `scripts/perf-budget.json` |
| AUD-05 front-end, código, estado e console | PASSA | evidência: console silencioso com teste no CI que reprova `console.` em `docs/app.js`, sem `innerHTML` por teste em `tests/test_elevacao.py`, estados carregando, vazio e erro em `tests/test_estados_ui.py` e `docs/app.js` com 156 linhas, sem monolito |
| AUD-06 dados e segurança da superfície | PASSA | evidência: sem backend nem API própria; pipeline offline com validação de fonte, data e duplicata em `tests/test_validate.py`, fuzz com seed fixa em `tests/test_fuzz.py`, frescor com validade de 45 dias em `scripts/check_frescor.py`, CSP sem unsafe e supply chain com actions por SHA no CI |
| AUD-07 integração ponta a ponta e contratos | PASSA | evidência: fluxo snapshot versionado para pipeline para `data/processed/metricas.json` para `docs/data.js` para página, com CI reconstruindo e comparando com o commitado; teste de reprodução em `tests/test_build.py` e estado de erro de carregamento desenhado na página |
| AUD-08 arsenal e referências aplicadas | PASSA | evidência: cadeia referência, decisão e evidência em `docs/ARSENAL-2026-12-19.md`, com DuckDB e Polars em cross-check, Decimal e centavos inteiros, snapshot com manifest e gate de axe, regressão visual e budget aplicados de verdade |
| AUD-09 cético independente | PASSA | evidência: refutação tentada na reauditoria de 19/12/2026 por quem não construiu o lote: recomputação manual de 122 vezes 30,6 milhões vezes 12 igual a R$ 44,7984 bilhões confere com o pipeline, MEI de 5% de 1.743 igual a 87,15 e BPC de 25% igual a 435,75 conferem, e a soma dupla foi refutada porque o BPC já está dentro dos 30,6 milhões |

## Conferências de domínio do nascimento

- Produto e dor real: piso de R$ 1.743 mexe com 30,6 milhões de
  benefícios sem análise reproduzível pública; a página responde
  custo, grupos e sensibilidade.
- Dados e reprodutibilidade: snapshot com fonte e data por linha,
  hash nas métricas, comando único reconstrói página, relatório,
  notebook e exportações.
- Correção numérica: centavos inteiros, Decimal, números conferidos
  à mão em teste e cross-check DuckDB e Polars.
- Premissas e honestidade: premissas nomeadas no snapshot, nas
  métricas, na página e no README; arredondamento da fonte declarado;
  BPC sem soma dupla.
- Segurança da página: CSP sem unsafe, sem `innerHTML`,
  frame-buster, console silencioso, axe sem critical/serious.
- Supply chain: actions por SHA com lock, permissões mínimas,
  Dependabot com cooldown, Gitleaks, pip-audit, CodeQL, SBOM,
  zizmor, Scorecard.
- Testes e mutação: suíte Python e web, coverage com threshold,
  mutação com break 100, fuzz com seed fixa, frescor com gate.

## Onda G5: classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA: Onda G5, 2026-12-19.

## Varredura semanal 2026-12-21 — ESP-11 adversarial/abuse exercitado

Motivo: único repo aplicável sem evidência adversarial/abuse case.
HEAD remoto relido antes da edição:
`e5b0b58efce02262a2d6eb37a02394cc4538d81c`, snapshot sincronizado.
Suíte nova `tests/test_adversarial_abuse_esp11.py` (4 testes verdes)
sobre a superfície real (snapshot CSV → número publicado, exportação
CSV, página). Abusos que passavam, corrigidos na raiz na mesma passada:

- Inteiro de snapshot sem teto e com formato leniente (`1_000`,
  `+174300`, dígitos fullwidth, 40 dígitos): envenenamento publicaria
  custo inventado ou travaria o build. Correção: `_inteiro` estrito
  `-?[0-9]+` com teto de sanidade 10^12 (maior valor real: 42,8
  milhões) em `validate.py`.
- Nome de grupo com prefixo de fórmula (`=`, `+`, `-`, `@`) entrava na
  exportação CSV: injeção em planilha de quem abre. Correção:
  `validar_grupos` reprova prefixo de fórmula.
- `aplicar_bp` aceitava alíquota acima de 100% e centavos negativos.
  Correção: domínio fechado bp em [0, 10000], centavos não negativos.

Também exercitados e já fail-closed: premissa sem fonte/data, tipo
inventado, parâmetro duplicado, piso de 2027 abaixo do de 2026,
benefícios no piso acima do total, regra de grupo inventada,
quantidade negativa, nota curta, payload XSS em texto do snapshot
(escape no relatório, `textContent` sem `innerHTML` no front).
Suíte completa local: 63 testes verdes, 2 skipped preexistentes.

| Auditor | Veredito | Evidência |
|---|---|---|
| ESP-11 Segurança ofensiva | PASSA (exercitado 2026-12-21) | abuse cases acima executados no HEAD `e5b0b58`, correções com regressão |
| AUD-09 Cético | PASSA | abusos reproduzidos antes da correção e zerados depois |
