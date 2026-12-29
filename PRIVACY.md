# Privacidade: Mínimo 2027 em Dados

- **Telemetria de terceiros: nenhuma.** Sem analytics, pixel ou fonte
  externa rastreável na demonstração.
- **Dado local fica local.** O que a interface guarda no navegador
  (localStorage/IndexedDB, quando usa) serve só ao funcionamento no
  próprio dispositivo, com expiração e caminho de apagar/exportar na
  própria interface quando há dado do usuário.
- **Minimização:** só o campo necessário à tarefa; nada de CPF, senha
  ou dado sensível em log, URL ou armazenamento em claro.
- **Base legal e finalidade:** execução da tarefa pedida pelo usuário;
  nenhum compartilhamento com terceiros além do serviço que o próprio
  usuário configurar explicitamente.
- **Direitos:** apagar os dados locais do navegador encerra o
  tratamento local; dúvidas pelo canal do SECURITY.md.

## Registro de tratamento (LGPD, ESP-13)
- Finalidade: executar a tarefa pedida pelo usuário neste produto.
- Base legal: execução de contrato/legítimo interesse conforme o uso;
  dado sensível só com base legal específica declarada na interface.
- Retenção: dado local expira/apaga pelo próprio usuário; sem cópia
  em servidor além do que o serviço configurado por ele exigir.
- Direitos: acesso, correção, exportação e eliminação pelo canal do
  SECURITY.md; encarregado/DPO responde por esse canal.
- IA Aplicada: quando houver modelo/IA, a interface declara uso,
  limites e revisão humana para decisão sobre pessoa.

## Prazos deste conjunto de dados públicos (29/12/2026)

O pipeline trabalha com números agregados e públicos do reajuste do
salário mínimo, sem beneficiário identificado, sem CPF e sem conta de
quem lê a página. Retenção por finalidade: o snapshot versionado fica
enquanto sustentar o número publicado, porque apagar a fonte apagaria
a prova da conta; o registro de relatório de violação de CSP fica só
na sessão do navegador, limitado às últimas 20 ocorrências, e some ao
fechar a aba. Não há eliminação programada de dado pessoal porque não
há dado pessoal, e nenhuma hipótese do artigo 16 é usada para guardar
dado de pessoa. Impacto, artigos 5, XVII, e 38: o risco seria publicar
agregado que permitisse identificar alguém, o que não ocorre com
totais nacionais de dezenas de milhões; a mitigação é publicar só
agregado com premissa explícita. Sem alto risco, sem relatório a
produzir para a autoridade; se entrar dado por município pequeno ou
por pessoa, a análise precisa ser refeita antes da publicação.
