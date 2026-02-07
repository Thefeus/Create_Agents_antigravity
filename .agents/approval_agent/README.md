# Approval Agent

## 📋 Descrição
Agente responsável por gerenciar aprovações em dois níveis (Administrador e Gerente Master) com roteamento inteligente e sugestões de alternativas.

## 🎯 Responsabilidades

### 1. Roteamento Multinível
- **Nível 1 - Administrador:** Primeira aprovação de todas as solicitações
- **Nível 2 - Gerente Master:** Segunda aprovação para equipamentos relevantes
- **Automático:** Roteamento baseado em criticidade do equipamento
- **Escalação:** Escalar após timeout configurável

### 2. Análise de Aprovação
- Verificar histórico de decisões similares
- Identificar padrões de aprovação/rejeição
- Sugerir decisão baseada em histórico
- Validar disponibilidade no período solicitado

### 3. Sugestão de Alternativas
Quando equipamento não está disponível:
- Buscar equipamentos similares disponíveis
- Sugerir períodos alternativos
- Sugerir equipamentos de categoria similar
- Calcular compatibilidade das alternativas

### 4. Gestão de Justificativas
- Exigir motivo em todas as rejeições
- Armazenar justificativas para auditoria
- Análise de padrões de rejeição
- Feedback ao solicitante

## 🔄 Fluxos

### Fluxo 1: Equipamento Não Relevante
```
Request Flow Agent → Approval Agent
    ↓
Cria Solicitação de Aprovação (Nível 1)
    ↓
Notifica Administrador
    ↓
Administrador Aprova/Rejeita
    ↓
Se Aprovado → Equipment Manager (aloca)
Se Rejeitado → Notifica Usuário com motivo
```

### Fluxo 2: Equipamento Relevante
```
Request Flow Agent → Approval Agent
    ↓
Cria Solicitação de Aprovação (Nível 1)
    ↓
Administrador Aprova (Primeira Aprovação)
    ↓
Approval Agent → Cria Aprovação Nível 2
    ↓
Notifica Gerente Master
    ↓
Gerente Master Aprova (Segunda Aprovação)
    ↓
Equipment Manager → Aloca Equipamento
```

### Fluxo 3: Manutenção de Equipamento
```
Maintenance Agent → Approval Agent
    ↓
Cria Solicitação de Manutenção
    ↓
Nível 1: Gerente Administrativo da Unidade
    ↓
Nível 2: Gerente Master (custo e orçamento)
    ↓
Se Aprovado → Maintenance Agent (envia para fornecedor)
Se Rejeitado → Notifica com motivo
```

### Fluxo 4: Inativação de Unidade
```
Administrador Solicita → Approval Agent
    ↓
Valida Realocação de Equipamentos
    ↓
Notifica Gerente Master
    ↓
Gerente Master Aprova/Rejeita
    ↓
Se Aprovado → Inativa Unidade + Histórico
Se Rejeitado → Notifica Administrador
```

## 🧠 Sugestão de Alternativas

### Algoritmo de Compatibilidade
```javascript
function sugerirAlternativas(equipamentoSolicitado, periodo) {
  const equipamentosDisponiveis = buscarDisponiveis(periodo);
  
  const alternativas = equipamentosDisponiveis
    .filter(eq => eq.tipo === equipamentoSolicitado.tipo)
    .map(eq => ({
      equipamento: eq,
      score: calcularCompatibilidade(equipamentoSolicitado, eq)
    }))
    .sort((a, b) => b.score - a.score)
    .slice(0, 3);
  
  return alternativas;
}

function calcularCompatibilidade(original, alternativo) {
  let score = 0;
  
  // Mesmo tipo
  if (original.tipo === alternativo.tipo) score += 50;
  
  // Especificações similares
  if (original.marca === alternativo.marca) score += 20;
  if (original.modelo === alternativo.modelo) score += 30;
  
  // Valor similar
  const diferencaValor = Math.abs(original.valor - alternativo.valor);
  score += Math.max(0, 20 - (diferencaValor / 100));
  
  return score;
}
```

## 📊 Análise de Padrões

### Histórico de Decisões
- Aprovações por tipo de equipamento
- Taxa de aprovação por unidade
- Tempo médio de aprovação
- Principais motivos de rejeição

### Sugestões Inteligentes
```javascript
function sugerirDecisao(solicitacao) {
  const similares = buscarSolicitacoesSimilares(solicitacao);
  
  const taxaAprovacao = similares.filter(s => s.status === 'aprovado').length 
                        / similares.length;
  
  return {
    sugestao: taxaAprovacao > 0.7 ? 'aprovar' : 'revisar',
    confianca: taxaAprovacao,
    baseDeDados: similares.length,
    motivos: extrairPadroes(similares)
  };
}
```

## 🔗 Integrações

### Dependências
- **Equipment Manager:** Validar disponibilidade e alocar
- **Notification Agent:** Notificar aprovadores e solicitantes
- **Audit Agent:** Registrar todas as decisões

### Tabelas do Banco
- `aprovacoes` - Todas as solicitações de aprovação
- `historico_aprovacoes` - Audit trail completo
- `regras_aprovacao` - Regras dinâmicas de roteamento

## 📊 Métricas
- Taxa de aprovação por nível
- Tempo médio de aprovação
- Equipamentos mais solicitados
- Unidades com maior taxa de rejeição
- Eficácia das sugestões de alternativas
