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

## Escolha, prazo, pontuação, metas e jornada, 02/01/2027

### Análise conjunta de escolha

Decisão que esta análise sustenta: montar a edição mantida da conta do piso sem adivinhar o que redação, escritório contábil e equipe de estudos valorizam quando citam o impacto do reajuste de janeiro de 2027. Em vez de perguntar atributo por atributo, a pessoa escolhe entre perfis completos combinados, e a troca aceita em cada escolha revela o peso de cada atributo.
Quem escolhe: jornalista, contador e gestor que precisam citar quanto o piso de R$ 1.743 custa e quem recebe, e hoje dependem de manchete solta sem premissa visível. Só entra na amostra quem vive a situação descrita, com triagem registrada junto das respostas.
Atributos e níveis, tirados do produto real e das candidatas registradas neste documento:

- cobertura por grupo: INSS no piso, BPC/Loas, MEI e seguro-desemprego com abono PIS/Pasep ao lado; ou só INSS e BPC; ou total agregado sem grupo.
- premissas e sensibilidade: premissas explícitas com cenários de 12 e 13 pagamentos e custo por real a mais; ou premissas listadas sem cenário; ou número único sem premissa.
- formato de entrega: painel com CSV, Parquet e relatório sem JavaScript; ou só painel; ou só planilha exportada.
- atualização da base: a cada INPC mensal com projeção do piso seguinte; ou só no reajuste anual; ou edição única de janeiro de 2027.
- preço da edição mantida por ano: menor, intermediário ou maior dentro da faixa que a coleta de sensibilidade de preço indicar, sem valor fechado antes dela.

Proibição declarada antes de montar os perfis: nenhum perfil apresenta cenário como previsão oficial nem número sem fonte, data e tipo por linha, porque a conta reproduzível é o produto e não moeda de troca. Combinação proibida não entra em perfil nenhum, nem para testar limite.
Tarefa de escolha: em cada tarefa, dois ou três perfis completos lado a lado, mais a opção de não escolher nenhum. Estimativa de planejamento: 10 tarefas por pessoa, ordem dos perfis variando entre pessoas e perfil repetido de conferência no meio, sem aviso.
Hipótese declarada antes da coleta: premissas explícitas com sensibilidade pesam mais que o formato de entrega, e a cobertura dos quatro grupos é tratada como obrigação de citação, não diferencial. Hipótese é aposta registrada, não resultado.
Amostra alvo: estimativa de planejamento de 25 pessoas válidas do perfil acima, antes de ler qualquer utilidade. Não é contagem de gente já ouvida.
Leitura, só depois da coleta: utilidades parciais por nível e importância relativa de cada atributo, com a incerteza declarada ao lado. Simulação de perfil novo só dentro dos níveis testados, nunca extrapolando nível que ninguém escolheu. A decisão final cruza utilidade e importância com o custo de construir e manter cada nível e com teste real de uso ou de compra, porque escolha declarada em tarefa não é compra.
Registro: análise não executada até 02/01/2027, sem coleta, sem respondente e sem utilidade calculada. Nenhum número de demanda, preferência ou preço é afirmado aqui. Quando a coleta rodar, amostra real, tarefas aplicadas, utilidades parciais, importância relativa, simulações dentro dos níveis testados e a decisão tomada entram nesta seção, e a hipótese acima é conferida contra o resultado.

### Priorização MoSCoW por prazo fixo

Prazo fechado nomeado: o fechamento da edição de janeiro de 2027 até o fim de janeiro de 2027, quando o benefício com o piso novo é pago e a citação precisa estar certa. A data não se move quando o trabalho aperta; quem cede é o escopo, rebaixando ou cortando requisito pelas categorias abaixo. Nenhuma data de cliente, demanda, usuário, métrica ou preço é afirmada como fato: o marco é do próprio produto e a classificação vale para esse prazo.
Repartição do esforço do prazo, como estimativa de planejamento: Must Have com 55 por cento, no teto de sessenta por cento ou abaixo dele; Should Have com 25 por cento; Could Have com 20 por cento, em torno de vinte por cento como contingência que absorve atraso sem tocar no núcleo. Must Have só entra quando, sem o item, a entrega perde o sentido ou fica ilegal, insegura ou inviável.

#### Must Have, sem o qual a entrega não sai neste prazo

- piso de R$ 1.743 com a regra de arredondamento de R$ 1.742,77 e a fonte do Ministério do Planejamento e Orçamento: sem o valor e a regra, a edição inteira cita o número errado.
- impacto por grupo com DuckDB e Polars conferindo o mesmo resultado em centavos inteiros: divergência entre motores destruiria a confiança de quem cita.
- premissas explícitas dos 30,6 milhões de benefícios no piso e dos cenários de pagamento: número sem premissa vira manchete, que é exatamente a dor atacada.

#### Should Have, importante e cortável se o prazo apertar

- sensibilidade do custo por real a mais no piso, hoje cerca de R$ 367,2 milhões por ano: ajuda a discutir reajuste futuro, mas a conta de janeiro já se sustenta sem ela.
- exportação em CSV e Parquet do impacto por grupo para a equipe cruzar com a própria base: acelera o reuso, sem bloquear a leitura do painel.

#### Could Have, contingência em torno de vinte por cento do esforço

- notebook executado com a mesma conta passo a passo: ensina o método a quem estuda, e entra só com folga no prazo.
- relatório sem JavaScript para imprimir e arquivar: serve ao arquivo da redação, sem mudar nenhum número.

#### Won't Have this time, exclusão registrada para este prazo

- previsão do piso de 2028 apresentada como valor fechado: o INPC futuro não existe ainda e chutar valor trairia a regra de fonte e data.
- dado individual de beneficiário ou consulta por CPF: a conta é agregada por desenho e dado pessoal não entra neste produto.

Item novo que aparecer no meio do prazo entra na fila e não empurra a data: quem cede é o escopo, nunca o prazo nomeado acima. Mudança de categoria só com registro datado nesta seção e motivo escrito, para a exclusão registrada não voltar por conversa informal.

### Pontuação RICE das iniciativas candidatas

Janeiro concentra a citação: todo mundo quer o custo do reajuste na semana do pagamento. As candidatas foram pontuadas para esse pico e para a manutenção da base depois dele.

Período nomeado: primeiro trimestre de 2027. Alcance em leituras e citações estimadas no cenário de planejamento: número declarado como estimativa de planejamento para comparar candidatas, nunca métrica de usuário, demanda ou receita afirmada como fato, porque não há medição de uso registrada neste documento. Impacto por pessoa na escala fixa de 3 maciço, 2 alto, 1 médio, 0,5 baixo e 0,25 mínimo. Confiança em 100, 80 ou 50 por cento conforme a evidência da estimativa. Esforço total de produto, design e engenharia em pessoas-mês, com mínimo de meio mês. Fórmula refeita em cada linha: pontuação igual a alcance vezes impacto vezes confiança, dividido pelo esforço.

| Iniciativa candidata | Alcance estimado | Impacto | Confiança | Esforço em pessoas-mês | Pontuação RICE |
|---|---|---|---|---|---|
| citação pronta por número, com fonte, data e premissa coladas ao valor copiado | 650 | 2 | 80 por cento | 0,5 | 2080 |
| atualização mensal com o INPC e projeção declarada do piso seguinte | 700 | 2 | 80 por cento | 1,5 | 746,7 |
| calculadora por grupo para MEI, BPC e seguro-desemprego com o valor da pessoa | 900 | 1 | 80 por cento | 1 | 720 |
| série histórica do piso em termos reais com a mesma premissa em todos os anos | 500 | 1 | 80 por cento | 1 | 400 |
| alerta quando portaria ou índice mudar qualquer parâmetro da base | 400 | 1 | 50 por cento | 1 | 200 |

Motivo de cada estimativa, na mesma ordem da tabela:

- citação pronta por número, com fonte, data e premissa coladas ao valor copiado: número copiado sem origem é como a manchete errada nasce.
- atualização mensal com o INPC e projeção declarada do piso seguinte: mantém a edição viva entre um reajuste e outro em vez de virar arquivo de janeiro.
- calculadora por grupo para MEI, BPC e seguro-desemprego com o valor da pessoa: traduz o agregado nacional para a conta de quem recebe ou recolhe.
- série histórica do piso em termos reais com a mesma premissa em todos os anos: separa ganho real de reposição de inflação na discussão pública.
- alerta quando portaria ou índice mudar qualquer parâmetro da base: avisa quem citou antes que a base mudou debaixo da citação.

Ordenação resultante: 1º citação pronta por número, com fonte, data e premissa coladas ao valor copiado (2080); 2º atualização mensal com o INPC e projeção declarada do piso seguinte (746,7); 3º calculadora por grupo para MEI, BPC e seguro-desemprego com o valor da pessoa (720); 4º série histórica do piso em termos reais com a mesma premissa em todos os anos (400); 5º alerta quando portaria ou índice mudar qualquer parâmetro da base (200). Limiar de corte deste ciclo: pontuação de 300 ou mais entra no próximo ciclo, o que seleciona 4 de 5 candidatas; abaixo do limiar, a iniciativa fica na fila e só sobe com estimativa nova registrada. A ordem não é regra rígida diante de dependência obrigatória ou item indispensável: item fora da ordem exige motivo escrito e datado nesta seção, e a tabela é reavaliada quando qualquer estimativa mudar.

### OKR do ciclo

O rumo do ciclo é a conta do piso ser citável sem medo: quem copia um número leva junto a origem dele. Alcance bonito com premissa escondida reprova o objetivo inteiro.

Ciclo declarado: primeiro trimestre de 2027. Objetivo qualitativo: quem cita o custo do piso de 2027 cita com fonte, premissa e grupo, sem depender de manchete solta.
Resultados-chave mensuráveis, cada um com valor de partida verificável no estado atual do produto, meta do ciclo e evidência fácil de conferir. Nenhum cliente, demanda ou métrica de uso é inventado como fato: partida é o que o repositório mostra hoje e meta é compromisso de produto, não promessa a terceiro.

- Resultado-chave 1: grupos com impacto calculado e conferido pelos dois motores. Partida: 4 grupos nomeados, INSS no piso, BPC/Loas, MEI e seguro-desemprego, mais o abono ao lado. Meta: 4 de 4 grupos conferidos a cada atualização da base, sem divergência de centavo. Evidência: saída do comando único de reprodução e suíte verde no CI.
- Resultado-chave 2: parâmetros da base com fonte, data e tipo preenchidos por linha. Partida: snapshot versionado em data/raw com fonte e data por linha. Meta: 100 por cento das linhas com os três campos, contados a cada versão. Evidência: contagem automática publicada junto da versão dos dados.
- Resultado-chave 3: cenários de sensibilidade publicados com premissa nomeada. Partida: cenários de 12 e 13 pagamentos e custo por real a mais já existem. Meta: 5 cenários nomeados, incluindo quantidade de benefícios maior e menor. Evidência: relatório gerado com os cenários e as premissas de cada um.

Conferência ao longo do ciclo registrada e datada nesta seção, sem transformar a lista em lista de tarefas: resultado-chave descreve resultado, não atividade. Ao fim do ciclo, nota de 0 a 1 por resultado a partir da evidência, com média em torno de 0,6 a 0,7 tratada como sinal de ambição saudável e nota cheia repetida tratada como meta pouco ambiciosa para o ciclo seguinte. A nota nunca avalia pessoa.

### Mapeamento de histórias do usuário (story mapping, A206)

Pessoa da história: jornalista em fechamento de pauta e contador respondendo cliente no mesmo dia. Começo nomeado: ouvir que o piso subiu para R$ 1.743. Fim nomeado: citar o custo e o valor por grupo com a origem ao lado. A espinha dorsal abaixo conta os passos na ordem em que a pessoa os vive, da esquerda para a direita, cada passo com frase curta de verbo e não nome de funcionalidade. Os detalhes pendurados em cada passo vão de cima para baixo, do indispensável ao refinamento, e os cortes horizontais formam fatias de entrega que atravessam a jornada inteira em vez de entregar uma parte perfeita com o resto faltando.

1. Conferir o valor novo do piso:
   - ver a regra de arredondamento e a previsão do PLOA ao lado.
   - conferir a fonte e a data do anúncio.
2. Enxergar quem recebe no piso:
   - separar INSS, BPC/Loas, MEI e seguro-desemprego.
   - ver o abono PIS/Pasep fora da regra do piso.
3. Testar a premissa da conta:
   - alternar 12 e 13 pagamentos.
   - variar o custo por real a mais no piso.
4. Levar o número para o trabalho:
   - exportar CSV e Parquet por grupo.
   - copiar a citação com fonte e data.
5. Voltar quando a base mudar:
   - ver o que o INPC do mês mexeu.
   - reler a edição com o parâmetro novo marcado.

Cortes de entrega, do esqueleto que anda ao refinamento:
- Esqueleto que anda: conferir o piso, ver os quatro grupos e citar com fonte, de ponta a ponta sem cenário nenhum.
- Fatia seguinte: testar premissas e exportar por grupo para cruzar com base própria.
- Fatia posterior: voltar a cada INPC com projeção declarada e alerta de parâmetro mudado.

Lacuna nomeada no mapa: a volta mensal ainda não tem alerta; quem citou em janeiro não é avisado quando o índice mexe na projeção. Lacuna escrita é trabalho visível na fila, nunca passo escondido da jornada. Quando um passo mudar de lugar ou uma fatia for cortada, o mapa é atualizado nesta seção com data e motivo, e a fatia entregue continua atravessando a história do começo ao fim.
