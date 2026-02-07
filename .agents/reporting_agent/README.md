# Reporting Agent

## 📋 Descrição
Agente responsável por geração inteligente de relatórios, análises preditivas, reconhecimento de padrões e otimização de inventário.

## 🎯 Responsabilidades

### 1. Geração de Relatórios
- **8 tipos de relatórios** pré-configurados
- Filtros avançados e agrupamentos dinâmicos
- Exportação em múltiplos formatos (PDF, Excel, CSV)
- Agendamento automático de relatórios recorrentes

### 2. Análise Preditiva
- Previsão de demanda de equipamentos
- Identificação de equipamentos subutilizados
- Sugestão de redistribuição entre unidades
- Predição de custos futuros

### 3. Reconhecimento de Padrões
- Equipamentos mais solicitados por período
- Unidades com maior taxa de aprovação
- Padrões de manutenção por tipo de equipamento
- Análise de sazonalidade

### 4. Otimização de Inventário
- Sugestão de aquisição baseada em demanda
- Identificação de equipamentos ociosos
- Análise de custo-benefício por equipamento
- ROI de aquisições recentes

## 📊 Os 8 Tipos de Relatórios

### 1. Relatório de Unidades
**Objetivo:** Visão consolidada de todas as unidades

**Dados Incluídos:**
- Nome, tipo, endereço
- Responsável atual
- Status (ativo, paralisado, inativo)
- Data de vigência (início/fim)
- Quantidade de equipamentos
- Valor total do patrimônio

**Filtros:**
- Status
- Tipo de unidade
- Vigência ativa/expirada

**Agrupamento:**
- Por tipo de unidade
- Por status
- Por região geográfica

**Exportação:**
```javascript
{
  "titulo": "Relatório de Unidades",
  "data_geracao": "2026-02-10T15:00:00Z",
  "filtros_aplicados": { "status": "ativo" },
  "total_unidades": 15,
  "dados": [
    {
      "id": 1,
      "nome": "Unidade Central SP",
      "tipo": "Central",
      "status": "Ativo",
      "responsavel": "João Silva",
      "equipamentos": 120,
      "valor_total": "R$ 850.000,00"
    }
  ]
}
```

### 2. Relatório de Equipamentos
**Objetivo:** Inventário completo com status e localização

**Dados Incluídos:**
- Tipo, marca, modelo, série
- Valor de aquisição e depreciado
- Status atual
- Localização (unidade)
- Última movimentação

**Filtros:**
- Unidade
- Status
- Tipo de equipamento
- Relevante (sim/não)
- Faixa de valor

**Agrupamento:**
- Por unidade
- Por status
- Por tipo
- Por relevância

### 3. Relatório de Manutenção
**Objetivo:** Equipamentos em manutenção com fornecedores e prazos

**Dados Incluídos:**
- Equipamento
- Tipo de manutenção
- Fornecedor
- Data de envio
- Data prevista/real de retorno
- Custo estimado/final

**Filtros:**
- Período (data envio)
- Fornecedor
- Status (enviado, em manutenção, concluído)
- Tipo (preventiva/corretiva)

**Análises:**
- Custo médio por tipo de equipamento
- Fornecedores com melhor prazo
- Taxa de manutenção preventiva vs corretiva

### 4. Relatório de Movimentações
**Objetivo:** Histórico completo de todas as movimentações

**Dados Incluídos:**
- Equipamento
- Tipo de movimentação (solicitação, devolução, transferência)
- Data
- Unidade origem/destino
- Responsável
- Observações

**Filtros:**
- Período
- Equipamento específico
- Unidade
- Tipo de movimentação

**Análises:**
- Equipamentos mais movimentados
- Taxa de rotatividade por equipamento
- Tempo médio de alocação

### 5. Relatório de Solicitações
**Objetivo:** Todas as solicitações com status detalhado

**Dados Incluídos:**
- Solicitante
- Equipamento
- Data de solicitação
- Período solicitado
- Status (pendente, aprovado, rejeitado)
- Motivo de rejeição (se aplicável)

**Filtros:**
- Status
- Usuário
- Unidade
- Período de solicitação

**Métricas:**
- Taxa de aprovação geral
- Tempo médio de aprovação
- Principais motivos de rejeição

### 6. Relatório de Aprovações
**Objetivo:** Todas as aprovações/rejeições com responsáveis

**Dados Incluídos:**
- Tipo de aprovação (solicitação, manutenção, inativação)
- Aprovador Nível 1
- Aprovador Nível 2 (se aplicável)
- Decisão
- Motivo (se rejeitado)
- Tempo de aprovação

**Filtros:**
- Tipo de aprovação
- Período
- Aprovador
- Decisão (aprovado/rejeitado)

**Análises:**
- Taxa de aprovação por aprovador
- Tempo médio por nível
- Principais motivos de rejeição

### 7. Relatório de Auditoria
**Objetivo:** Rastreamento completo de alterações no sistema

**Dados Incluídos:**
- Timestamp
- Usuário
- Ação realizada
- Entidade afetada
- Dados antes/depois
- IP de origem

**Filtros:**
- Usuário
- Ação (criar, atualizar, deletar)
- Entidade (equipamento, unidade, etc)
- Período

**Compliance:**
- Relatório exigido para LGPD
- Exportação com assinatura digital
- Hash SHA-256 de integridade

### 8. Relatório de Transferências
**Objetivo:** Histórico de transferências de responsáveis

**Dados Incluídos:**
- Unidade
- Responsável anterior
- Responsável novo
- Data da transferência
- Equipamentos transferidos
- Discrepâncias encontradas
- Status da conferência

**Filtros:**
- Unidade
- Período
- Responsável

**Análises:**
- Taxa de discrepâncias por transferência
- Tempo médio de conferência
- Unidades com mais transferências

## 🔧 Funcionalidades Avançadas

### Cache Inteligente
```javascript
const cacheConfig = {
  enabled: true,
  ttl_minutes: 30,
  invalidar_on_update: true
};

async function gerarRelatorio(tipo, filtros) {
  const cacheKey = `relatorio:${tipo}:${JSON.stringify(filtros)}`;
  
  // Verifica cache
  const cached = await redis.get(cacheKey);
  if (cached) {
    return JSON.parse(cached);
  }
  
  // Gera relatório
  const dados = await queryDatabase(tipo, filtros);
  const relatorio = formatarRelatorio(dados);
  
  // Armazena em cache
  await redis.setex(cacheKey, cacheConfig.ttl_minutes * 60, JSON.stringify(relatorio));
  
  return relatorio;
}
```

### Exportação Multi-formato

#### PDF (usando PDFKit)
```javascript
async function exportarPDF(relatorio) {
  const doc = new PDFDocument();
  
  // Header
  doc.fontSize(20).text(relatorio.titulo);
  doc.fontSize(10).text(`Gerado em: ${relatorio.data_geracao}`);
  
  // Tabela de dados
  relatorio.dados.forEach(row => {
    doc.text(`${row.nome} - ${row.status}`);
  });
  
  // Gráficos (Chart.js to image)
  if (relatorio.graficos) {
    doc.image(relatorio.graficos.pie_chart);
  }
  
  return doc;
}
```

#### Excel (usando ExcelJS)
```javascript
async function exportarExcel(relatorio) {
  const workbook = new ExcelJS.Workbook();
  const sheet = workbook.addWorksheet(relatorio.titulo);
  
  // Headers
  sheet.columns = [
    { header: 'ID', key: 'id', width: 10 },
    { header: 'Nome', key: 'nome', width: 30 },
    { header: 'Status', key: 'status', width: 15 }
  ];
  
  // Dados
  relatorio.dados.forEach(row => {
    sheet.addRow(row);
  });
  
  // Estilo
  sheet.getRow(1).font = { bold: true };
  
  return workbook;
}
```

### Relatórios Agendados
```javascript
const agendamentos = [
  {
    id: 1,
    tipo: "equipamentos",
    filtros: { status: "disponivel" },
    formato: "pdf",
    frequencia: "semanal",
    dia_semana: 1, // Segunda-feira
    horario: "09:00",
    destinatarios: ["admin@sistema.com"],
    ativo: true
  }
];

// Scheduler (cron job)
cron.schedule('0 9 * * 1', async () => {
  const agendamentosAtivos = agendamentos.filter(a => a.ativo);
  
  for (const agend of agendamentosAtivos) {
    const relatorio = await gerarRelatorio(agend.tipo, agend.filtros);
    const arquivo = await exportar(relatorio, agend.formato);
    
    await NotificationAgent.enviarEmail({
      destinatarios: agend.destinatarios,
      assunto: `Relatório Automático: ${relatorio.titulo}`,
      anexo: arquivo
    });
  }
});
```

## 🧠 Análises Preditivas

### Previsão de Demanda
```javascript
function preverDemanda(equipamento_tipo, meses_futuros = 3) {
  const historico = getSolicitacoesPorMes(equipamento_tipo, 12);
  
  // Média móvel simples
  const media = historico.reduce((a, b) => a + b.total, 0) / historico.length;
  
  // Detecção de tendência (linear regression)
  const tendencia = calcularTendencia(historico);
  
  // Sazonalidade (se detectada)
  const sazonalidade = detectarSazonalidade(historico);
  
  const previsoes = [];
  for (let i = 1; i <= meses_futuros; i++) {
    const previsao = media + (tendencia * i) + (sazonalidade[i % 12] || 0);
    previsoes.push(Math.round(previsao));
  }
  
  return {
    tipo: equipamento_tipo,
    demanda_atual: media,
    previsoes: previsoes,
    tendencia: tendencia > 0 ? 'crescente' : 'decrescente',
    confianca: calcularConfianca(historico)
  };
}
```

### Equipamentos Subutilizados
```javascript
function identificarSubutilizados(threshold_dias = 90) {
  const equipamentos = getAllEquipamentos();
  const subutilizados = [];
  
  for (const eq of equipamentos) {
    const ultimaMovimentacao = getUltimaMovimentacao(eq.id);
    const diasParado = calcularDias(ultimaMovimentacao.data, hoje);
    
    if (diasParado > threshold_dias) {
      const custoParado = (eq.valor_depreciado / 365) * diasParado;
      
      subutilizados.push({
        equipamento: eq,
        dias_parado: diasParado,
        custo_oportunidade: custoParado,
        sugestao: sugerirAcao(eq, diasParado)
      });
    }
  }
  
  return subutilizados.sort((a, b) => b.custo_oportunidade - a.custo_oportunidade);
}

function sugerirAcao(equipamento, dias_parado) {
  if (dias_parado > 365) return 'Considerar baixa patrimonial';
  if (dias_parado > 180) return 'Transferir para unidade com maior demanda';
  return 'Monitorar por mais 90 dias';
}
```

## 🔗 Integrações

### Dependências
- **Equipment Manager:** Dados de equipamentos
- **Audit Agent:** Dados de auditoria

### Tabelas do Banco
- `relatorios_gerados` - Histórico de relatórios
- `metricas_sistema` - Métricas agregadas (pré-calculadas)

## 📊 Métricas
- Relatórios gerados por tipo (top 10)
- Tempo médio de geração por relatório
- Formatos mais exportados
- Relatórios agendados ativos
- Taxa de cache hit
- Tamanho médio de relatório (MB)
