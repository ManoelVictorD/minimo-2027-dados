# Produto: Mínimo 2027 em Dados

## Persona
Quem precisa entender o efeito do piso de R$ 1.743 sem depender de
manchete solta: beneficiário, MEI, contador, jornalista, gestor
público e quem estuda contas públicas.

## Métrica de sucesso
Responder em uma tela quanto custa o reajuste, quem sente por grupo
e o que muda em outro cenário, com cada número reproduzível do
snapshot versionado e premissa explícita.

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo sem necessidade declarada.
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## ESP-01 Produto: práticas vigentes (passada de 26/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem amostra, usuário ou métrica afirmada. Medição é local quando existir, sem telemetria de terceiros.

### Feature toggles com ciclo de vida

Fonte: Hodgson e Fowler, Feature Toggles. Todo toggle admitido tem tipo, dono, prazo ou condição de remoção e teste nos dois estados; experimento só liga com hipótese e métrica de guarda registradas antes.

N/A nomeado: feature toggles de experimento ou lançamento não se aplicam porque a superfície é pipeline reproduzível mais página estática e relatório sem JavaScript, sem servidor, sem conta e sem variação por usuário. Variação legítima aqui é cenário de premissa declarada, como 12 ou 13 pagamentos, e ela entra como parâmetro explícito do cálculo com premissa nomeada, nunca como toggle escondido. Se um dia houver servidor ou experimento, o toggle nasce com tipo, dono, remoção e teste nos dois estados.

### Árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): contas do reajuste do piso respondidas com número reproduzível do snapshot versionado, premissa explícita e impacto por grupo, sem manchete solta. Definição registrada sem telemetria coletada hoje; medição local, sem inventar dado.

Oportunidades a partir da dor real:
- manchete anuncia o piso novo sem dizer quem sente nem quanto custa
- premissa escondida faz duas contas certas parecerem contraditórias
- grupo contado duas vezes infla o custo, como BPC dentro do total
- número digitado à mão envelhece sem ninguém perceber

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| pipeline reproduzível com DuckDB e Polars conferindo o mesmo número | adotada | número vem do snapshot, nunca digitado na página |
| planilha solta com valor colado da manchete | descartada | premissa some e a conta não se reproduz |
| só o custo total, sem impacto por grupo | descartada | quem sente é metade da resposta |
| apresentar a estimativa como despesa oficial de 2027 | descartada | o limite honesto declara que não é a despesa oficial |

Hipótese e teste de suposição com limiar antes de construir: premissa explícita ao lado do número faz quem lê confiar e discordar no ponto certo. Teste: ler custo e premissas na página; limiar hipotético de nomear o que muda entre 12 e 13 pagamentos. Sem amostra coletada.

### Kano (hipótese, sem amostra)

Classificação hipotética nas classes obrigatória, desempenho, atrativa, indiferente e reversa, sem questionário aplicado e sem coeficiente inventado. Regra de decisão: obrigatória incompleta reprova lançamento; indiferente e reversa só permanecem ou são recusadas com a justificativa registrada.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| número sempre vindo do pipeline e do snapshot versionado | obrigatória | conta reproduzível é a promessa central |
| premissa explícita ao lado de cada estimativa | obrigatória | sem premissa, número vira manchete |
| impacto por grupo, INSS no piso, BPC, MEI e seguro desemprego | desempenho | quanto mais claro quem sente, mais útil a conta |
| sensibilidade a cenário do piso | desempenho | mostra o custo de cada real a mais |
| cross-check DuckDB e Polars do mesmo número | atrativa | duas engines concordando sem a pessoa pedir |
| relatório sem JavaScript e notebook executado | atrativa | prova aberta para quem não roda código |
| tema visual da página de demonstração | indiferente | não muda a conta; justificativa registrada |
| exportar gráfico em imagem | indiferente | CSV e Parquet resolvem; mantida só se custo baixo |
| afirmar a despesa oficial de 2027 | reversa | quantidade de benefícios muda no ano; recusada |
| somar BPC por fora do total de benefícios no piso | reversa | contagem dupla infla o custo; recusada |

### CD3: custo de atraso dividido pela duração

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto, unidade relativa de 1 a 10, sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão; dependência obrigatória e item de data fixa não são substituídos pela razão.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| cenário interativo do piso com premissa visível ao lado do resultado | 9 | 1 | 9,00 |
| impacto por grupo em uma tela com fonte de cada parâmetro | 8 | 2 | 4,00 |
| conferência de frescor do snapshot com validade declarada | 6 | 2 | 3,00 |
| comparação entre previsão do PLOA e valor confirmado | 6 | 3 | 2,00 |
| resumo em linguagem simples para beneficiário e MEI | 4 | 2 | 2,00 |

### Pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, cada uma convertida em mitigação, sinal de alerta precoce ou decisão registrada, com dono:

- Causa: parâmetro oficial muda e o snapshot envelhece. Resposta: mitigação: fonte, data e tipo por linha do snapshot versionado; dono: mantenedor.
- Causa: leitor toma a estimativa como despesa oficial. Resposta: mitigação: limite honesto declarado junto do custo; dono: mantenedor.
- Causa: grupo é contado duas vezes numa atualização. Resposta: sinal precoce: validação que reprova dado ruim e soma dupla nomeada; decisão: BPC dentro do total sempre; dono: mantenedor.
- Causa: arredondamento do piso é lido como erro de conta. Resposta: mitigação: cálculo e regra de arredondamento declarados; dono: mantenedor.
- Causa: dinheiro em ponto flutuante desloca centavo do custo. Resposta: mitigação: dinheiro sempre em centavos inteiros; dono: mantenedor.

### Mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e evidência observável. O quadrante importante e sem evidência é testado primeiro; opinião sem observação conta como ausência de evidência.

| Suposição | Tipo | Importância | Evidência | Teste do quadrante importante sem evidência | Decisão registrada |
|---|---|---|---|---|---|
| quem lê quer quem sente e quanto custa, não só o piso novo | desejabilidade | alta | baixa | ler a página e nomear grupo e custo sem voltar à manchete | perseverar se a resposta fechar; pivotar a abertura se não fechar |
| snapshot versionado sustenta a conta inteira sem dado solto | viabilidade | alta | média | reproduzir do zero com um comando e conferir os números | fechar a lacuna onde a reprodução pedir dado externo |
| cross-check de duas engines cabe no pipeline gratuito | factibilidade | média | média | rodar o pipeline e comparar DuckDB e Polars | encerrar a duplicidade se ela não pegar divergência alguma |
| premissa explícita aumenta confiança em vez de confundir | desejabilidade | alta | baixa | ler premissas e nomear a que mais muda o custo | reescrever a premissa que confundir |
| cenário de 12 e 13 pagamentos cobre a dúvida do custo anual | viabilidade | média | média | comparar os dois cenários declarados na página | nomear o meio termo se os extremos confundirem |
| notebook executado basta como prova para quem programa | factibilidade | baixa | média | abrir o notebook e seguir a conta | perseverar se a conta fechar sem passo escondido |

### Mapa de impacto

Objetivo mensurável no centro, atores que podem ajudar ou bloquear, impacto como mudança de comportamento observável, entregável ligado a impacto nomeado e suposição testável, sem entrega órfã. Fonte: Gojko Adzic, Impact Mapping. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento.

Objetivo: contas do reajuste do piso respondidas com número reproduzível do snapshot versionado, premissa explícita e impacto por grupo, sem manchete solta.

| Ator | Impacto (comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| beneficiário e MEI | entendem o próprio valor novo sem depender de manchete | resumo por grupo em linguagem simples | o valor do grupo é nomeado sem ajuda |
| jornalista e gestor público | citam custo com premissa e fonte declaradas | página com premissa ao lado do número | a citação carrega a premissa junto |
| mantenedor | atualiza parâmetro só com fonte e data novas no snapshot | snapshot versionado validado | dado ruim reprova antes de publicar |
| quem estuda contas públicas | reproduz a conta do zero com um comando | pipeline com cross-check de duas engines | os números reproduzidos igualam os publicados |

## ESP-01 Produto: teste de porta falsa e sensibilidade de preço de Van Westendorp (passada de 29/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem exposição feita, sem amostra coletada e sem demanda, clique ou preço afirmado como fato. As duas práticas desta passada completam as nove do catálogo ESP-01 neste repo.

### Teste de porta falsa

Candidata ainda sem demanda provada: aviso quando um dado oficial novo mudar uma premissa da conta do piso de 2027, INPC, quantidade de benefícios ou regra de arredondamento, com a conta republicada e a diferença mostrada. Ponto de entrada real na demonstração, junto ao impacto por grupo e aos cenários de sensibilidade do piso, sugerindo disponibilidade sem cobrar por algo inexistente. Fonte: Testing Business Ideas, seção 2.5 Fake Door.

- Hipótese declarada antes da exposição: quem citou o custo do reajuste quer saber quando a premissa mudar, em vez de repetir número de dezembro com fonte velha em janeiro.
- Limiar de decisão definido antes da exposição: construir só se, na janela registrada, os pedidos de aviso superarem os cliques sem pedido e houver pedidos de mais de um perfil de uso, como redação e escritório; expostos, cliques e pedidos anotados antes de decidir.
- Clique leva a aviso honesto de que ainda não existe, com pedido de aviso opcional, sem cobrança e sem coleta além do pedido.
- Registro do resultado: hipótese, limiar, expostos, cliques e pedidos anotados nesta seção ao fim da janela; sem exposição feita até 29/12/2026, nenhum número é afirmado e a decisão fica pendente da janela.
- Retirada do artefato: a porta sai do ar ao fim da janela do teste, construída ou não a candidata, sem manter promessa no lugar onde a necessidade aparece.

### Sensibilidade de preço de Van Westendorp

Decisão de preço ainda sem faixa provada. Conceito precificado declarado antes da coleta: base e relatório atualizados do impacto do salário mínimo por grupo, INSS no piso, BPC/Loas, MEI e seguro-desemprego, com premissas explícitas e sensibilidade a cenários. Unidade de cobrança declarada: reais por ano, por redação, escritório ou equipe que cita a conta. Perfil e tamanho da amostra: jornalista, contador, gestor público e equipe de estudos que hoje depende de manchete solta para o custo do piso; amostra alvo declarada como estimativa de coleta: 25 respondentes desse perfil, sem amostra coletada até 29/12/2026. Fonte: CRAN, pacote pricesensitivitymeter, Van Westendorp Price Sensitivity Meter Analysis.

Quatro perguntas abertas, nesta ordem, sem valor sugerido na pergunta:
1. Barato demais a ponto de duvidar da qualidade: abaixo de que valor anual você duvidaria que cada número é reproduzível do snapshot versionado, com premissa explícita?
2. Barato: a partir de que valor a base atualizada pareceria barata diante de publicar o custo do reajuste com premissa vencida?
3. Caro: a partir de que valor ela começaria a parecer cara, mas ainda cogitável a cada novo dado oficial do piso?
4. Caro demais para considerar: acima de que valor você nem cogitaria assinar e voltaria a montar a conta do reajuste na planilha, premissa por premissa?

- Respostas fora da ordem crescente entre as quatro perguntas são contadas como inválidas, registradas com a contagem e excluídas das curvas por critério declarado antes da coleta, sem correção silenciosa do valor respondido.
- Leitura: curvas acumuladas das quatro respostas sobre a mesma escala de preço; faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal; ponto de indiferença e ponto ótimo lidos só como referência de percepção, nunca como demanda provada.
- Decisão final cruzada com custo de manter o conceito, margem necessária e teste real de compra antes de qualquer preço virar oferta; percepção de preço sozinha não autoriza cobrar.
- Registro do resultado: conceito, unidade, perfil, tamanho da amostra, respostas inválidas, curvas, os quatro pontos e a decisão tomada anotados nesta seção quando a coleta rodar; sem coleta feita até 29/12/2026, nenhuma faixa é afirmada.
