# Maintenance Agent

## 📋 Descrição
Agente responsável por toda a gestão do ciclo de vida de manutenção dos equipamentos, desde a identificação da necessidade até o retorno do fornecedor.

## 🎯 Responsabilidades

### 1. Gestão de Solicitações de Manutenção
- Criar solicitações de manutenção (preventiva ou corretiva)
- Validar dados obrigatórios (motivo, fornecedor, custo)
- Rastrear status (enviado, em manutenção, concluído)
- Calcular prazos e alertar sobre atrasos

### 2. Gestão de Fornecedores
- Cadastro de fornecedores especializados
- Histórico de manutenções por fornecedor
- Avaliação de qualidade e prazo
- Análise de custo-benefício

### 3. Controle de Custos
- Registro de custo estimado vs custo final
- Análise de orçamento disponível
- Alertas de estouro de orçamento
- Relatórios de custo por equipamento/categoria

### 4. Manutenção Preditiva
- Análise de padrões de falha (Machine Learning)
- Sugestão de manutenção preventiva
- Alertas baseados em tempo de uso
- Previsão de custos futuros

## 🔧 Funcionalidades

### Abertura de Solicitação de Manutenção
```json
{
  "equipamento_id": 123,
  "tipo": "corretiva",
  "motivo": "Lâmpada queimada e necessidade de limpeza interna",
  "fornecedor_id": 7,
  "data_envio": "2026-02-10",
  "data_prevista_retorno": "2026-02-17",
  "custo_estimado": 450.00,
  "observacoes": "Urgente - equipamento essencial"
}
```

### Aprovação Multinível
**Nível 1:** Gerente Administrativo da Unidade
- Valida motivo e necessidade
- Confirma fornecedor

**Nível 2:** Gerente Master
- Aprova custo (se > R$ 5.000)
- Valida orçamento disponível

### Registro de Retorno
```json
{
  "manutencao_id": 456,
  "data_retorno_real": "2026-02-16",
  "custo_final": 420.00,
  "servicos_realizados": [
    "Troca de lâmpada",
    "Limpeza interna completa",
    "Calibração de foco"
  ],
  "garantia_dias": 90,
  "observacoes": "Equipamento retornou em perfeitas condições"
}
```

## 🔄 Fluxos

### Fluxo 1: Manutenção Corretiva
```
Equipamento Danificado → Administrador Identifica
    ↓
Maintenance Agent → Cria Solicitação
    ↓
Approval Agent → Gerente Administrativo Aprova
    ↓
Approval Agent → Gerente Master Aprova (se custo alto)
    ↓
Equipment Manager → Status = "Manutenção"
    ↓
Maintenance Agent → Envia para Fornecedor
    ↓
Fornecedor → Realiza Manutenção
    ↓
Administrador → Confirma Recebimento
    ↓
Maintenance Agent → Registra Custo Final
    ↓
Equipment Manager → Status = "Disponível"
```

### Fluxo 2: Manutenção Preventiva
```
Maintenance Agent → Detecta Necessidade (180 dias)
    ↓
Notification Agent → Alerta Administrador
    ↓
Administrador → Agenda Manutenção
    ↓
(Segue fluxo de manutenção corretiva)
```

## 🧠 Manutenção Preditiva (Machine Learning)

### Algoritmo de Predição
```javascript
function preverProximaManutencao(equipamento) {
  const historicoManutencoes = getHistorico(equipamento.id);
  
  if (historicoManutencoes.length < 3) {
    // Não há dados suficientes, usar padrão
    return {
      dias_estimados: 180,
      confianca: 'baixa'
    };
  }
  
  // Calcular média de dias entre manutenções
  const intervalos = [];
  for (let i = 1; i < historicoManutencoes.length; i++) {
    const dias = calcularDias(
      historicoManutencoes[i-1].data_retorno,
      historicoManutencoes[i].data_envio
    );
    intervalos.push(dias);
  }
  
  const mediaIntervalo = intervalos.reduce((a, b) => a + b) / intervalos.length;
  const desvioPadrao = calcularDesvioPadrao(intervalos);
  
  // Última manutenção
  const ultimaManutencao = historicoManutencoes[historicoManutencoes.length - 1];
  const diasDesdeUltima = calcularDias(ultimaManutencao.data_retorno, hoje);
  
  const diasRestantes = Math.max(0, mediaIntervalo - diasDesdeUltima);
  
  return {
    dias_estimados: Math.round(diasRestantes),
    proxima_manutencao: adicionarDias(hoje, diasRestantes),
    confianca: desvioPadrao < 30 ? 'alta' : 'media',
    custo_estimado: calcularCustoMedio(historicoManutencoes)
  };
}
```

### Alertas Automáticos
- **30 dias antes:** Notificação informativa
- **15 dias antes:** Alerta moderado
- **Vencido:** Alerta crítico

## 🔗 Integrações

### Dependências
- **Equipment Manager:** Atualizar status de equipamentos
- **Approval Agent:** Enviar para aprovação multinível
- **Notification Agent:** Alertar sobre prazos e retornos
- **Audit Agent:** Registrar todas as manutenções

### Tabelas do Banco
- `manutencoes` - Dados principais de manutenção
- `fornecedores` - Cadastro de fornecedores
- `historico_manutencoes` - Audit trail completo
- `servicos_manutencao` - Serviços realizados em cada manutenção

## 📊 Métricas
- Taxa de manutenção preventiva vs corretiva
- Tempo médio de manutenção por fornecedor
- Custo médio de manutenção por tipo de equipamento
- Equipamentos com mais manutenções (top 10)
- Fornecedores com melhor custo-benefício
- Taxa de acuracidade da predição (ML)
