# Fluxos Operacionais Completos

## 1. Fluxo de Solicitação de Equipamento

### 1.1 Solicitação Simples (Equipamento Não Relevante)

```mermaid
flowchart TD
    A[Usuário Solicita Equipamento] --> B{Equipment Manager<br/>Verifica Disponibilidade}
    B -->|Disponível| C{Request Flow Agent<br/>Equipamento Relevante?}
    B -->|Indisponível| D[Notifica Usuário<br/>Sugerindo Alternativas]
    
    C -->|NÃO| E[Equipment Manager<br/>Aloca Diretamente]
    C -->|SIM| F[Approval Agent<br/>Cria Aprovação Nível 1]
    
    E --> G[Notification Agent<br/>Confirma para Usuário]
    
    F --> H[Notifica Administrador]
    H --> I{Administrador<br/>Aprova?}
    I -->|SIM| E
    I -->|NÃO| J[Notifica Usuário<br/>com Motivo]
```

### Detalhamento de Etapas

**Etapa 1: Criação da Solicitação**
- **Input:** Equipamento ID, Data início, Data fim
- **Validações:**
  - Usuário autenticado
  - Datas válidas (fim > início, não passadas)
  - Período máximo respeitado (configurável por tipo)
- **Saída:** Solicitação criada com status "Pendente"

**Etapa 2: Verificação de Disponibilidade**
```sql
SELECT e.* 
FROM equipamentos e
WHERE e.id = :equipamento_id
  AND e.status IN ('Disponível', 'Aguardando Retorno')
  AND NOT EXISTS (
    SELECT 1 FROM solicitacoes s
    WHERE s.equipamento_id = e.id
      AND s.status = 'Aprovado'
      AND (
        (s.data_inicio BETWEEN :data_inicio AND :data_fim)
        OR (s.data_fim BETWEEN :data_inicio AND :data_fim)
        OR (s.data_inicio <= :data_inicio AND s.data_fim >= :data_fim)
      )
  )
```

**Etapa 3: Decisão de Aprovação**
```javascript
function requerAprovacao(equipamento, solicitacao) {
  // Equipamento marcado como relevante
  if (equipamento.relevante) return true;
  
  // Valor alto (> R$ 5.000)
  if (equipamento.valor_aquisicao > 5000) return true;
  
  // Período longo (> 30 dias)
  const dias = calcularDias(solicitacao.data_inicio, solicitacao.data_fim);
  if (dias > 30) return true;
  
  return false;
}
```

### 1.2 Solicitação com Conflito

```mermaid
flowchart TD
    A[Múltiplas Solicitações<br/>Mesmo Equipamento] --> B[Request Flow Agent<br/>Detecta Conflito]
    B --> C[Agrupa Solicitações<br/>por Equipamento]
    C --> D[Calcula Prioridade<br/>de Cada Solicitação]
    D --> E[Notifica Administrador<br/>Lista de Conflitos]
    E --> F{Administrador<br/>Seleciona Prioridade}
    F --> G[Solicitação Priorizada<br/>→ Approval Agent]
    F --> H[Outras Solicitações<br/>Status: Rejeitadas]
    G --> I[Fluxo Normal de Aprovação]
    H --> J[Notifica Unidades<br/>com Sugestões]
```

**Algoritmo de Priorização Automática:**
```javascript
function calcularPrioridadeConflito(solicitacoes) {
  return solicitacoes.map(sol => {
    let score = 0;
    
    // FIFO: quanto mais antiga, maior pontuação
    const diasAguardando = (hoje - sol.data_criacao) / (1000 * 60 * 60 * 24);
    score += diasAguardando * 10;
    
    // Histórico da unidade (menos atendimentos = mais prioridade)
    const taxaAtendimento = getHistoricoUnidade(sol.unidade_id);
    if (taxaAtendimento < 0.3) score += 100;
    else if (taxaAtendimento < 0.5) score += 50;
    
    // Criticidade da atividade
    if (sol.criticidade === 'alta') score += 150;
    else if (sol.criticidade === 'media') score += 75;
    
    // Duração solicitada (menor duração = mais prioridade)
    const dias = calcularDias(sol.data_inicio, sol.data_fim);
    score += Math.max(0, 50 - dias);
    
    return { ...sol, prioridade_score: score };
  }).sort((a, b) => b.prioridade_score - a.prioridade_score);
}
```

### 1.3 Solicitação de Equipamento Relevante (Dupla Aprovação)

```mermaid
sequenceDiagram
    participant U as Usuário
    participant REQ as Request Flow
    participant EQM as Equipment Manager
    participant APR as Approval Agent
    participant ADM as Administrador
    participant GM as Gerente Master
    participant NOT as Notification Agent
    
    U->>REQ: Solicita Equipamento
    REQ->>EQM: Verifica Disponibilidade
    EQM-->>REQ: Disponível + Relevante
    
    REQ->>APR: Cria Aprovação Nível 1
    APR->>NOT: Notifica Administrador
    NOT-->>ADM: SMS/Push
    
    ADM->>APR: Aprova Nível 1
    APR->>APR: Cria Aprovação Nível 2
    APR->>NOT: Notifica Gerente Master
    NOT-->>GM: SMS/Push
    
    GM->>APR: Aprova Nível 2
    APR->>EQM: Aloca Equipamento
    EQM->>EQM: Status = "Em Uso"
    EQM->>NOT: Confirma Alocação
    NOT-->>U: SMS/Push Confirmação
```

---

## 2. Fluxo de Extensão de Prazo

```mermaid
flowchart TD
    A[Equipamento em Uso<br/>Próximo ao Vencimento] --> B[Notification Agent<br/>Alerta 3 dias antes]
    B --> C{Usuário<br/>Solicita Extensão?}
    C -->|NÃO| D[Aguarda Vencimento<br/>Status: Aguardando Retorno]
    C -->|SIM| E[Request Flow Agent<br/>Valida Nova Data]
    
    E --> F{Disponível<br/>no Novo Período?}
    F -->|NÃO| G[Notifica Conflito<br/>Sugere Alternativas]
    F -->|SIM| H{Equipamento<br/>Relevante?}
    
    H -->|NÃO| I[Administrador Aprova]
    H -->|SIM| J[Administrador Aprova<br/>Nível 1]
    
    J --> K[Gerente Master Aprova<br/>Nível 2]
    
    I --> L[Equipment Manager<br/>Atualiza Prazo]
    K --> L
    L --> M[Notification Agent<br/>Confirma Extensão]
```

**Regras de Extensão:**
- Máximo de **3 extensões** por solicitação
- Cada extensão requer aprovação
- Extensão não pode ultrapassar **tempo_max_alocacao** do equipamento
- Se houver conflito, administrador pode negociar com outras unidades

---

## 3. Fluxo de Devolução de Equipamento

```mermaid
flowchart TD
    A[Usuário Devolve<br/>Fisicamente] --> B{Local de<br/>Devolução?}
    B -->|Unidade Central| C[Administrador<br/>Confirma Recebimento]
    B -->|Outra Unidade| D[Gerente Administrativo<br/>Confirma Recebimento]
    
    C --> E[Equipment Manager<br/>Verifica Estado]
    D --> E
    
    E --> F{Equipamento<br/>Danificado?}
    F -->|SIM| G[Maintenance Agent<br/>Abre Solicitação<br/>de Manutenção]
    F -->|NÃO| H[Equipment Manager<br/>Status = Disponível]
    
    G --> I[Fluxo de Manutenção]
    H --> J[Audit Agent<br/>Registra Movimentação]
    J --> K[Notification Agent<br/>Notifica Usuário]
```

**Verificação Física - Checklist:**
```json
{
  "equipamento_id": 123,
  "data_devolucao": "2026-02-10",
  "responsavel_conferencia": "admin@sistema.com",
  "checklist": {
    "estado_fisico": "bom|regular|ruim",
    "acessorios_completos": true,
    "limpeza": "ok|necessaria",
    "funcionamento": "ok|defeito",
    "observacoes": "Texto livre"
  }
}
```

---

## 4. Fluxo Completo de Manutenção

```mermaid
flowchart TD
    A[Identificação de<br/>Necessidade] --> B[Administrador<br/>Abre Solicitação]
    B --> C[Preenche Informações<br/>Motivo, Fornecedor, Custo]
    C --> D[Maintenance Agent<br/>Valida Dados]
    
    D --> E[Approval Agent<br/>Nível 1: Gerente Adm]
    E --> F{Aprovação<br/>Nível 1?}
    F -->|NÃO| G[Notifica Rejeição<br/>com Motivo]
    F -->|SIM| H[Approval Agent<br/>Nível 2: Gerente Master]
    
    H --> I{Aprovação<br/>Nível 2?}
    I -->|NÃO| G
    I -->|SIM| J[Equipment Manager<br/>Status = Manutenção]
    
    J --> K[Maintenance Agent<br/>Registra Envio]
    K --> L[Fornecedor<br/>Realiza Manutenção]
    L --> M[Administrador<br/>Confirma Retorno]
    
    M --> N[Maintenance Agent<br/>Registra Custo Final]
    N --> O[Equipment Manager<br/>Status = Disponível]
    O --> P[Audit Agent<br/>Histórico Completo]
```

**Dados de Manutenção:**
```javascript
{
  "id": 456,
  "equipamento_id": 123,
  "tipo": "preventiva|corretiva",
  "motivo": "Limpeza interna e calibração",
  "fornecedor_id": 7,
  "data_envio": "2026-02-05",
  "data_prevista_retorno": "2026-02-12",
  "data_retorno_real": "2026-02-11",
  "custo_estimado": 350.00,
  "custo_final": 320.00,
  "status": "enviado|em_manutencao|concluido",
  "observacoes": "Troca de lâmpada incluída"
}
```

---

## 5. Fluxo de Inativação de Unidade

```mermaid
flowchart TD
    A[Fim de Vigência ou<br/>Necessidade Operacional] --> B[Administrador<br/>Solicita Inativação]
    B --> C[Preenche Motivo e<br/>Plano de Realocação]
    C --> D[Approval Agent<br/>Valida Equipamentos]
    
    D --> E{Todos Equipamentos<br/>Realocados?}
    E -->|NÃO| F[Bloqueia Inativação<br/>Lista Pendências]
    E -->|SIM| G[Notifica Gerente Master]
    
    F --> H[Administrador<br/>Realoca Equipamentos]
    H --> E
    
    G --> I{Gerente Master<br/>Aprova?}
    I -->|NÃO| J[Notifica Rejeição<br/>Solicita Revisão]
    I -->|SIM| K[Equipment Manager<br/>Status = Inativo]
    
    K --> L[Audit Agent<br/>Registra Inativação]
    L --> M[Notification Agent<br/>Notifica Equipes]
```

---

## 6. Fluxo de Transferência de Responsável

```mermaid
flowchart TD
    A[Novo Gerente Administrativo<br/>Designado] --> B[Notification Agent<br/>Notifica Novo Gestor]
    B --> C[Envia Lista de<br/>Equipamentos da Unidade]
    C --> D[Novo Gestor<br/>Inicia Conferência]
    
    D --> E[Para Cada Equipamento]
    E --> F{Equipamento<br/>Encontrado?}
    F -->|SIM| G[Marca como<br/>Conferido e Aceito]
    F -->|NÃO| H[Registra<br/>Discrepância]
    
    G --> I{Todos<br/>Conferidos?}
    H --> J[Audit Agent<br/>Abre Ocorrência]
    
    I -->|NÃO| E
    I -->|SIM| K{Há<br/>Discrepâncias?}
    
    K -->|SIM| L[Resolve Discrepâncias<br/>com Gestor Anterior]
    K -->|NÃO| M[Novo Gestor<br/>Confirma Aceite Final]
    
    L --> M
    M --> N[Equipment Manager<br/>Atualiza Responsável]
    N --> O[Audit Agent<br/>Histórico de Transição]
```

**Registro de Conferência:**
```javascript
{
  "unidade_id": 5,
  "responsavel_anterior": "joao@empresa.com",
  "responsavel_novo": "maria@empresa.com",
  "data_transferencia": "2026-02-10",
  "equipamentos_esperados": 45,
  "equipamentos_conferidos": 45,
  "discrepancias": [
    {
      "equipamento_id": 789,
      "status": "faltando",
      "acao": "Ocorrência de extravio aberta"
    }
  ],
  "aceite_final": true,
  "data_aceite": "2026-02-10T16:30:00Z"
}
```

---

## 7. Notificações Automáticas

### Gatilhos de Notificação

| Evento | Destinatários | Canal | Urgência |
|--------|---------------|-------|----------|
| Solicitação Aprovada | Solicitante | Push + SMS | Normal |
| Solicitação Rejeitada | Solicitante | Push + SMS | Normal |
| Aprovação Pendente | Aprovador | Push + Email | Alta |
| 3 dias para Vencimento | Usuário com equipamento | Push | Normal |
| Vencimento Ultrapassado | Usuário + Administrador | SMS + Push | Alta |
| Equipamento em Manutenção | Administrador | Email | Baixa |
| Retorno de Manutenção | Administrador | Push | Normal |
| Transferência de Unidade | Novo Responsável | Email + SMS | Alta |
| Conflito de Solicitação | Administrador | Push + Email | Alta |

---

## 8. Auditoria Contínua

Todos os fluxos são auditados automaticamente pelo **Audit Agent**:

```javascript
// Exemplo de log de auditoria
{
  "timestamp": "2026-02-06T14:30:00Z",
  "evento": "solicitacao_aprovada",
  "usuario_acao": "admin@sistema.com",
  "entidade_tipo": "solicitacao",
  "entidade_id": 123,
  "dados_antes": { ... },
  "dados_depois": { ... },
  "ip_origem": "192.168.1.100",
  "user_agent": "Mozilla/5.0...",
  "metadata": {
    "aprovador_nivel_1": "admin@sistema.com",
    "aprovador_nivel_2": "master@sistema.com",
    "tempo_total_aprovacao_minutos": 45
  }
}
```
