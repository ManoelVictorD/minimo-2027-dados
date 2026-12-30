# SLO e recuperação: Mínimo 2027 em Dados

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Capacidade do pipeline e da página (29/12/2026)

Serviço com demanda variável não existe aqui: o cálculo roda no
pipeline de construção e o resultado é página estática, com 0
processos residentes e 0 conexões. A demanda real é a de leitura da
página publicada, absorvida pela hospedagem estática, e a de
reconstrução quando a fonte muda, que é trabalho de CI com entrada
versionada. Margem para pico e perda de instância não se aplicam sem
instância; sem Kubernetes, também não há orçamento de interrupção de
pods. O gatilho de revisão é transformar a consulta em API ou cálculo
sob demanda no servidor.

## Quando chamar uma pessoa (ESP-20, 2026-12-30)

Chame alguem quando o piso publicado estiver errado para quem decide
folha e preco, houver conserto imediato possivel, como corrigir o
recorte e republicar, e o erro estiver visivel na pagina ou no
relatorio baixado. Os tres sinais juntos: valor divergente da fonte
oficial, prazo curto de quem usa o numero e caminho claro de
correcao. Atraso de fonte nova ainda nao publicada, sem numero errado
no ar, e assunto de rotina registrada, nao de chamado.
