# Auditoria especializada: AUD-01 a AUD-09 (nascimento 19/12/2026)

Veredito por auditor amarrado ao HEAD do nascimento. Achado vira correção na mesma passada e re-verificação, nunca só relato.

## AUD-01 Produto e dor real

Veredito: PASSA. Evidência: piso de R$ 1.743 mexe com 30,6 milhões de benefícios sem análise reproduzível pública; página responde custo, grupos e sensibilidade.

## AUD-02 Dados e reprodutibilidade

Veredito: PASSA. Evidência: snapshot com fonte e data por linha, hash nas métricas, comando único reconstrói página, relatório, notebook e exportações.

## AUD-03 Correção numérica

Veredito: PASSA. Evidência: centavos inteiros, Decimal, números conferidos à mão em teste e cross-check DuckDB e Polars.

## AUD-04 Premissas e honestidade

Veredito: PASSA. Evidência: premissas nomeadas no snapshot, nas métricas, na página e no README; arredondamento da fonte declarado; BPC sem soma dupla.

## AUD-05 Segurança da página

Veredito: PASSA. Evidência: CSP sem unsafe, sem innerHTML, frame-buster, console silencioso, axe sem critical/serious.

## AUD-06 Supply chain

Veredito: PASSA. Evidência: actions por SHA com lock, permissões mínimas, Dependabot com cooldown, Gitleaks, pip-audit, CodeQL, SBOM, zizmor, Scorecard.

## AUD-07 Design e QA visual

Veredito: PASSA. Evidência: caderno de contas com tokens próprios, screenshots em 3 viewports olhados, estados completos, regressão estrutural.

## AUD-08 Testes e mutação

Veredito: PASSA. Evidência: suíte Python e web, coverage com threshold, mutação break 100, fuzz com seed fixa, frescor com gate.

## AUD-09 Cético independente

Veredito: PASSA. Evidência: recomputação manual: 122 vezes 30,6 milhões vezes 12 igual a R$ 44,7984 bilhões, confere com o pipeline; MEI 5% de 1.743 igual a 87,15; BPC 25% igual a 435,75.
