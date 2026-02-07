# Request Flow Agent

## 📋 Descrição
Agente orquestrador de solicitações de equipamentos, gerenciando todo o fluxo desde a criação até a alocação final.

## 🎯 Responsabilidades

### 1. Processamento de Solicitações
- Receber e validar solicitações de usuários
- Verificar disponibilidade de equipamentos
- Calcular períodos de alocação
- Identificar equipamentos relevantes

### 2. Detecção de Conflitos
- **Conflitos Temporais:** Períodos sobrepostos
- **Conflitos de Unidade:** Múltiplas unidades solicitando mesmo equipamento
- **Agregação:** Agrupar solicitações conflitantes
- **Notificação:** Alertar administrador sobre conflitos

### 3. Priorização Inteligente
- Análise de criticidade da unidade
- Histórico de solicitações atendidas
- Data de solicitação (FIFO)
- Importância da atividade
- Sugestão de prioridade para administrador

### 4. Extensão de Prazo
- Processar solicitações de prorrogação
- Validar disponibilidade no novo período
- Encaminhar para aprovação hierárquica
- Atualizar prazos após aprovação

## 🔄 Fluxos

### Fluxo 1: Solicitação Sem Conflito
```
Usuário → Request Flow Agent → Validação de Disponibilidade
    ↓
[Disponível] → Identifica se é Relevante
    ↓
Se NÃO relevante → Alocação Direta
Se SIM relevante → Approval Agent
    ↓
Notificação ao Usuário
```

### Fluxo 2: Solicitação Com Conflito
```
Múltiplas Solicitações → Request Flow Agent
    ↓
Detecção de Conflito Temporal
    ↓
Agrupamento por Equipamento
    ↓
Análise de Prioridade
    ↓
Notificação ao Administrador
    ↓
Administrador Seleciona Prioridade
    ↓
Unidade Selecionada: Approval Agent
Outras Unidades: Notificação de Rejeição
```

### Fluxo 3: Extensão de Prazo
```
Usuário com Equipamento em Uso
    ↓
Solicita Extensão (nova data)
    ↓
Request Flow Agent → Valida Disponibilidade
    ↓
Se Disponível → Approval Agent
Se Conflito → Notifica conflito e sugere alternativas
    ↓
Após Aprovação → Atualiza Prazo
```

## 🔗 Integrações

### Dependências
- **Equipment Manager:** Validar disponibilidade
- **Approval Agent:** Enviar para aprovação quando necessário
- **Notification Agent:** Notificar usuários e administradores
- **Audit Agent:** Registrar todas as decisões

### Tabelas do Banco
- `solicitacoes` - Todas as solicitações
- `conflitos_solicitacao` - Registro de conflitos
- `extensoes_prazo` - Histórico de prorrogações

## 🧠 Algoritmo de Priorização

```javascript
function calcularPrioridade(solicitacao) {
  let score = 0;
  
  // Peso por ordem de chegada (FIFO)
  score += (hoje - solicitacao.data_criacao) * 10;
  
  // Peso por histórico da unidade
  const taxaAtendimento = getHistoricoUnidade(solicitacao.unidade_id);
  if (taxaAtendimento < 0.5) score += 50; // Priorizar unidades menos atendidas
  
  // Peso por criticidade da atividade
  if (solicitacao.criticidade === 'alta') score += 100;
  
  return score;
}
```

## 📊 Métricas
- Taxa de conflitos detectados
- Tempo médio de resolução de conflitos
- Quantidade de extensões por equipamento
- Taxa de aprovação de solicitações
