'use strict';
/* Mínimo 2027 em Dados: gráficos anotados e explorador de cenários.
   Sem innerHTML: só createElement/textContent (dado externo nunca
   vira HTML). Console silencioso por contrato (A39). */
if (window.top !== window.self) {
  document.documentElement.textContent = '';
}

function el(tag, classe, texto) {
  var node = document.createElement(tag);
  if (classe) node.className = classe;
  if (texto !== undefined) node.textContent = texto;
  return node;
}

function barras(alvo, itens, rotulo, valor, textoValor, nota, classeBarra) {
  alvo.textContent = '';
  var maximo = 0;
  itens.forEach(function (item) { maximo = Math.max(maximo, valor(item)); });
  if (!itens.length || maximo === 0) {
    alvo.appendChild(el('p', 'nota-margem', 'Nenhum registro nesta série.'));
    return;
  }
  itens.forEach(function (item) {
    var linha = el('div', 'barra-linha');
    var cabeca = el('div', 'barra-rotulo');
    cabeca.appendChild(el('span', '', rotulo(item)));
    cabeca.appendChild(el('b', '', textoValor(item)));
    linha.appendChild(cabeca);
    var trilho = el('div', 'barra-trilho');
    var barra = el('div', 'barra' + (classeBarra ? ' ' + classeBarra(item) : ''));
    barra.style.width = (100 * valor(item) / maximo).toFixed(1) + '%';
    trilho.appendChild(barra);
    linha.appendChild(trilho);
    if (nota) linha.appendChild(el('p', 'barra-nota', nota(item)));
    alvo.appendChild(linha);
  });
}

function baixar(nome, conteudo, tipo) {
  var blob = new Blob([conteudo], { type: tipo });
  var url = URL.createObjectURL(blob);
  var a = el('a');
  a.href = url;
  a.download = nome;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

function iniciar() {
  var dados = window.MINIMO_2027_DADOS;
  var erro = document.getElementById('erro-explorador');
  if (!dados || !dados.por_grupo) {
    erro.textContent = 'Não foi possível carregar as métricas. ' +
      'Recarregue a página ou reproduza pelo repositório.';
    return;
  }

  var comValor = dados.por_grupo.filter(function (g) {
    return g.valor_2027_centavos !== null;
  });
  barras(document.getElementById('grafico-grupos'), comValor,
    function (g) { return g.grupo; },
    function (g) { return g.valor_2027_centavos; },
    function (g) { return g.valor_2027; },
    function (g) { return 'em 2026: ' + g.valor_2026; },
    function (g) { return g.regra === 'mei' ? 'vermelha' : 'verde'; });

  barras(document.getElementById('grafico-deltas'), comValor,
    function (g) { return g.grupo; },
    function (g) { return g.delta_centavos; },
    function (g) { return '+' + g.delta; },
    function (g) { return g.nota; },
    function (g) { return g.regra === 'mei' ? 'vermelha' : ''; });

  var lista = document.getElementById('lista-premissas');
  dados.premissas.forEach(function (premissa) {
    lista.appendChild(el('li', '', premissa));
  });

  barras(document.getElementById('grafico-sensibilidade'),
    dados.sensibilidade_12,
    function (c) { return c.cenario + ' (' + c.piso + ')'; },
    function (c) { return c.custo_anual_centavos; },
    function (c) { return c.custo_anual; },
    function (c) { return 'diferença de ' + c.delta + ' por mês'; },
    function (c) {
      return c.cenario.indexOf('Confirmado') === 0 ? 'verde' : '';
    });

  var select = document.getElementById('cenario-select');
  dados.sensibilidade_12.forEach(function (cenario) {
    var opcao = el('option', '', cenario.cenario + ': ' + cenario.piso);
    opcao.value = cenario.cenario;
    select.appendChild(opcao);
  });
  select.value = 'Confirmado em 11/12/2026';

  var resultado = document.getElementById('resultado-explorador');
  function mostrarCenario() {
    var item = null;
    var item13 = null;
    dados.sensibilidade_12.forEach(function (candidato) {
      if (candidato.cenario === select.value) item = candidato;
    });
    dados.sensibilidade_13.forEach(function (candidato) {
      if (candidato.cenario === select.value) item13 = candidato;
    });
    resultado.textContent = '';
    if (!item || !item13) {
      erro.textContent = 'Selecione um cenário do piso.';
      return;
    }
    erro.textContent = '';
    var caixa = el('div', 'veredito-caderno',
      item.cenario + ': piso de ' + item.piso + ', diferença de ' +
      item.delta + ' por mês para 30,6 milhões de benefícios. ' +
      'Custo anual estimado de ' + item.custo_anual +
      ' em 12 pagamentos e ' + item13.custo_anual +
      ' em 13, com as premissas da seção 3.');
    resultado.appendChild(caixa);
  }
  select.addEventListener('change', mostrarCenario);
  mostrarCenario();

  document.getElementById('exportar-csv').addEventListener('click', function () {
    var linhas = ['grupo;regra;quantidade;valor_2026;valor_2027;delta'];
    dados.por_grupo.forEach(function (g) {
      linhas.push([g.grupo, g.regra,
        g.quantidade === null ? '' : g.quantidade,
        g.valor_2026, g.valor_2027, g.delta].join(';'));
    });
    baixar('minimo-2027-impacto-por-grupo.csv', linhas.join('\n'),
      'text/csv;charset=utf-8');
  });
  document.getElementById('exportar-json').addEventListener('click', function () {
    baixar('minimo-2027-metricas.json', JSON.stringify(dados, null, 2),
      'application/json;charset=utf-8');
  });
  document.getElementById('exportar-texto').addEventListener('click', function () {
    baixar('minimo-2027-resumo.txt',
      'Mínimo de 2027 em dados (parâmetros de ' +
      dados.fonte.coletado_em + ')\n' +
      'Piso: ' + dados.minimo_2026 + ' para ' + dados.minimo_2027 +
      ' (diferença de ' + dados.delta + ')\n' +
      'Benefícios no piso: 30,6 milhões\n' +
      'Custo anual estimado: ' + dados.custo_anual_12 +
      ' em 12 pagamentos, ' + dados.custo_anual_13 + ' em 13\n' +
      'Premissas explícitas na página e no repositório.\n',
      'text/plain;charset=utf-8');
  });
}

document.addEventListener('DOMContentLoaded', iniciar);
