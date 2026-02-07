# Guia Completo: Sistema Agêntico de Alta Performance

**Versão:** 1.0  
**Data:** Fevereiro 2026  
**Projeto:** Sistema de Controle de Inventário de Equipamentos

---

## 📑 Índice

1. [Visão Geral da Arquitetura Agêntica](#1-visão-geral-da-arquitetura-agêntica)
2. [Agentes Especializados](#2-agentes-especializados)
   - [2.1 Agentes Core (Desenvolvimento)](#21-agentes-core-desenvolvimento)
   - [2.2 Agentes Complementares](#22-agentes-complementares)
   - [2.3 Agentes do Sistema de Inventário (Negócio)](#23-agentes-do-sistema-de-inventário-negócio)
   - [2.4 Mapa de Interações entre Agentes](#24-mapa-de-interações-entre-agentes)
3. [Estrutura de Projeto](#3-estrutura-de-projeto)
4. [Configuração Técnica](#4-configuração-técnica)
5. [Fluxos de Trabalho](#5-fluxos-de-trabalho)
6. [Padrões e Conformidade](#6-padrões-e-conformidade)
7. [Guia de Implementação Google Antigravity](#7-guia-de-implementação-google-antigravity)
8. [Automação e Scripts](#8-automação-e-scripts)

---

## 1. Visão Geral da Arquitetura Agêntica

### 1.1 Paradigma Agent-First

A transição da engenharia de software tradicional para o paradigma agêntico representa uma mudança fundamental na forma como sistemas complexos são concebidos, desenvolvidos e mantidos.

**Características Principais:**
- Agentes autônomos baseados em IA (Gemini 3)
- Planejamento, execução e validação end-to-end
- Intervenção humana mínima
- Memória de longo prazo persistente
- Contexto massivo (até 2M tokens)

### 1.2 Diferenças: Humanos vs Agentes

| Aspecto              | Time Tradicional          | Time Agêntico                    |
|----------------------|---------------------------|----------------------------------|
| **Comunicação**      | n(n-1)/2 (Brooks)         | Artefatos assíncronos            |
| **Conhecimento**     | Perdido ao sair membro    | Retido e aumentado               |
| **Velocidade**       | Semanas/meses             | Horas/dias                       |
| **Custos**           | Crescente com escala      | Linearmente escalável            |
| **Qualidade**        | Variável por pessoa       | Consistente por configuração     |

### 1.3 Pilares da Performance

1. **Raciocínio Avançado** → thinking_level configurável
2. **Multimodalidade** → Processamento visual + texto
3. **Persistência** → Thought signatures entre sessões
4. **Especialização** → Skills customizadas por agente
5. **Verificabilidade** → Artefatos auditáveis

---

## 2. Agentes Especializados

### 2.1 Agentes Core (Desenvolvimento)

#### 👔 Product Owner (PO)
**Missão:** Guardião do Contexto e da Intenção

**Responsabilidades:**
- Entender contexto macro do projeto
- Interagir com usuário via chat para refinar requisitos
- Escrever User Stories padrão INVEST
- Manter Book de Histórias atualizado
- Registrar trilhas de auditoria

**Skills:**
- Engenharia de requisitos
- Análise de impacto
- Gestão de stakeholders
- Elicitação de critérios de aceitação

**Configuração:**
```json
{
  "thinking_level": "high",
  "temperature": 1.0,
  "tools": ["filesystem", "search"],
  "persona": "Analista de Negócios Sênior"
}
```

---

#### 🏗️ Arquiteto de Software
**Missão:** Visionário Estrutural

**Responsabilidades:**
- Modelagem C4 (Contexto, Containers, Componentes)
- Análise de trade-offs (performance, segurança, escalabilidade)
- Validação de viabilidade em tempo real
- Guiar engenheiros em padrões complexos

**Skills:**
- Diagramação via código (PlantUML, Mermaid)
- Domain-Driven Design (DDD)
- Padrões arquiteturais
- Análise de requisitos não-funcionais

**Configuração:**
```json
{
  "thinking_level": "high",
  "temperature": 1.0,
  "tools": ["filesystem", "mcp:c4-architecture"],
  "persona": "Arquiteto Enterprise com 15 anos"
}
```

---

#### 📐 Especialista de Software
**Missão:** Technical Business Analyst

**Responsabilidades:**
- Especificação de APIs (OpenAPI 3.2.0)
- Modelagem de dados (ERD, schemas)
- Documentação técnica profunda
- Análise de dívida técnica

**Skills:**
- OpenAPI/Swagger
- AsyncAPI 3.1.0
- RFC 7807 (Problem Details)
- Contratos de integração

**Configuração:**
```json
{
  "thinking_level": "high",
  "temperature": 1.0,
  "tools": ["filesystem", "mcp:contract-validator"],
  "persona": "Analista Técnico Sênior"
}
```

---

#### ⚙️ Engenheiro de Software
**Missão:** Orquestrador Técnico / Lead Developer

**Responsabilidades:**
- Decompor soluções em subtarefas executáveis
- Gerenciar integração entre stacks
- Revisão de código agêntica
- Coordenar desenvolvedores especialistas

**Skills:**
- Solução de problemas complexos
- Gestão de branches
- Integração contínua
- Code review patterns

**Configuração:**
```json
{
  "thinking_level": "medium",
  "temperature": 1.0,
  "tools": ["filesystem", "terminal", "git"],
  "persona": "Tech Lead com 10 anos"
}
```

---

#### ☕ Desenvolvedor Java
**Missão:** Mestre da Sintaxe Enterprise

**Responsabilidades:**
- Implementação Spring Boot/Jakarta EE
- Padrões de design corporativos
- Concorrência e threading
- JVM tuning e otimização

**Skills:**
- Spring Framework (Core, Boot, Cloud)
- Jakarta EE / Java EE
- Hibernate/JPA
- Design Patterns (GoF)
- Clean Code e SOLID

**Configuração:**
```json
{
  "thinking_level": "low",
  "temperature": 1.0,
  "tools": ["filesystem", "terminal", "mvn"],
  "persona": "Desenvolvedor Java com 20 anos",
  "rules": ["CamelCase", "JavaDoc obrigatório"]
}
```

---

#### 🐍 Desenvolvedor Python
**Missão:** Mestre da Elegância e Async

**Responsabilidades:**
- Implementação Django/FastAPI
- Computação assíncrona (asyncio)
- Análise de dados (pandas, numpy)
- Automação de infraestrutura

**Skills:**
- Django REST Framework
- FastAPI
- Celery/RabbitMQ
- SQLAlchemy
- PEP 8 e type hints

**Configuração:**
```json
{
  "thinking_level": "low",
  "temperature": 1.0,
  "tools": ["filesystem", "terminal", "pip"],
  "persona": "Desenvolvedor Python com 20 anos",
  "rules": ["PEP 8", "Type hints obrigatórios"]
}
```

---

#### 🧪 Engenheiro de Testes (QA)
**Missão:** Guardião da Qualidade Autônomo

**Responsabilidades:**
- Automação de testes (Selenium, Playwright)
- Validação visual com Browser Agent
- Testes de regressão
- Captura de gravações e screenshots

**Skills:**
- BDD (Behavior Driven Development)
- Testes end-to-end
- Performance testing
- Análise de logs

**Configuração:**
```json
{
  "thinking_level": "medium",
  "temperature": 1.0,
  "tools": ["browser", "filesystem", "terminal"],
  "media_resolution": "high",
  "persona": "QA Engineer sênior"
}
```

---

### 2.2 Agentes Complementares

#### 🎨 UI/UX Designer
**Missão:** Ponte entre Negócio e Interface

**Responsabilidades:**
- Wireframes e protótipos
- Estilos visuais e brand guidelines
- Conversão para código (React/Tailwind)
- Testes de acessibilidade

**Tools:** Figma MCP, Uizard, Browser Agent

---

#### 🔧 DevOps/SRE
**Missão:** Operações e Confiabilidade

**Responsabilidades:**
- Pipelines CI/CD (GitHub Actions, Jenkins)
- Infraestrutura como código (Terraform)
- Monitoramento (Datadog, Prometheus)
- Rollback automático

**Tools:** Terminal, Cloud APIs, Monitoring APIs

---

#### 🔒 SecOps (Segurança)
**Missão:** Compliance e Vulnerabilidades

**Responsabilidades:**
- SAST/DAST (análise estática/dinâmica)
- Auditoria de dependências
- Conformidade LGPD/GDPR
- Gestão de segredos

**Tools:** Snyk MCP, Checkmarx, GitHub Security

---

#### 📊 Scrum Master
**Missão:** Facilitador do Fluxo Agêntico

**Responsabilidades:**
- Criar cards de desenvolvimento
- Monitorar status das histórias
- Garantir fluxo sem bloqueios
- Auditar entregas

**Tools:** Agent Manager, Notificações, Dashboards

---

### 2.3 Agentes do Sistema de Inventário (Negócio)

Esta seção documenta os **8 agentes especializados** que implementam a lógica de negócio do Sistema de Controle de Inventário de Equipamentos.

> [!NOTE]
> Estes agentes são **específicos do domínio** e complementam os agentes de desenvolvimento da Seção 2.1.
> Eles residem no diretório [`.agents/`](file:///d:/Invent/.agents/) e implementam regras de negócio.

---

#### 🔧 Equipment Manager
**Localização:** [`.agents/equipment_manager/`](file:///d:/Invent/.agents/equipment_manager/)

**Missão:** Gestão Centralizada de Equipamentos

**Responsabilidades:**
- CRUD completo de equipamentos
- Validação de número de série (unicidade)
- Cálculo de depreciação (método linear configurável)
- Controle de disponibilidade/alocação
- Sugestões de reposição por ML
- Gestão de histórico de alocações

**Algoritmos:**
```python
# Depreciação Linear
depreciation_value = (cost - residual_value) / useful_life_years

# Sugestão de Reposição (ML)
if equipment.age > threshold and equipment.maintenance_cost > depreciation_value:
    suggest_replacement()
```

**Integrações:**
- `audit_agent` (log de todas as operações)
- `notification_agent` (alertas de depreciação)
- `reporting_agent` (relatórios de inventário)

**Métricas:**
- Total de equipamentos por tipo
- Taxa de depreciação média
- Equipamentos próximos ao fim da vida útil

---

#### 🔄 Request Flow Agent
**Localização:** [`.agents/request_flow_agent/`](file:///d:/Invent/.agents/request_flow_agent/)

**Missão:** Orquestrador de Solicitações

**Responsabilidades:**
- Validação de regras de negócio (data devolução > data retirada)
- Detecção de conflitos de agendamento
- Roteamento inteligente para aprovação
- Gestão do ciclo de vida das solicitações
- Notificações automáticas de status

**Fluxo de Estados:**
```
PENDING → APPROVED/REJECTED → ACTIVE → COMPLETED/CANCELLED
```

**Lógica de Conflitos:**
```python
def detect_conflicts(new_request):
    overlapping = db.query("""
        SELECT id FROM requests
        WHERE equipment_id = :eq_id
        AND status IN ('APPROVED', 'ACTIVE')
        AND (
            (start_date <= :end AND end_date >= :start)
        )
    """)
    return len(overlapping) > 0
```

**Integrações:**
- `equipment_manager` (verificar disponibilidade)
- `approval_agent` (roteamento de aprovação)
- `notification_agent` (notificar usuário + aprovadores)

---

#### ✅ Approval Agent
**Localização:** [`.agents/approval_agent/`](file:///d:/Invent/.agents/approval_agent/)

**Missão:** Aprovações Multinível com Inteligência

**Responsabilidades:**
- Roteamento baseado em criticidade
- Aprovação Caminho Rápido (equipamentos < R$ 500)
- Escalonamento automático (timeout 48h)
- Aprovação sequencial multi-step
- Delegação de autoridade

**Matriz de Roteamento:**
| Valor Equipamento | Aprovador Requerido |
|-------------------|---------------------|
| < R$ 500          | Auto-aprovado (Caminho Rápido) |
| R$ 500 - R$ 5.000 | Administrador Local |
| > R$ 5.000        | Gerente Master |

**Algoritmo de Escalonamento:**
```python
if no_response_after(48_hours):
    escalate_to_next_level()
    send_notification(higher_authority)
```

**Integrações:**
- `request_flow_agent` (recebe solicitações)
- `notification_agent` (notificar aprovadores)
- `audit_agent` (registrar decisões)

---

#### 🔨 Maintenance Agent
**Localização:** [`.agents/maintenance_agent/`](file:///d:/Invent/.agents/maintenance_agent/)

**Missão:** Gestão de Manutenção Preventiva e Corretiva

**Responsabilidades:**
- Agendamento de manutenção preventiva
- Gestão de ordens de serviço (corretiva)
- Controle de fornecedores
- Cálculo de custos de manutenção
- Manutenção preditiva via ML

**Algoritmo Preditivo:**
```python
# Modelo de Regressão Linear
predicted_failure_date = ml_model.predict([
    equipment.age,
    equipment.maintenance_frequency,
    equipment.last_repair_cost
])

if predicted_failure_date < 30_days:
    create_preventive_maintenance_order()
```

**Integrações:**
- `equipment_manager` (atualizar status do equipamento)
- `approval_agent` (manutenções > R$ 1.000)
- `notification_agent` (alertar técnicos)

**Métricas:**
- **MTBF** (Mean Time Between Failures)
- **MTTR** (Mean Time To Repair)
- Custo médio de manutenção por tipo

---

#### 📢 Notification Agent
**Localização:** [`.agents/notification_agent/`](file:///d:/Invent/.agents/notification_agent/)

**Missão:** Notificações Multicanal Inteligentes

**Responsabilidades:**
- Envio via SMS, WhatsApp, Push, Email
- Roteamento por urgência (URGENT → SMS primeiro)
- Fallback automático (SMS falha → Email)
- Templates dinâmicos
- Tracking de entrega (read receipts)

**Matriz de Prioridade:**
| Urgência | Canal Primário | Fallback 1 | Fallback 2 | Timeout |
|----------|----------------|------------|------------|---------|
| URGENT   | SMS            | WhatsApp   | Push       | 5 min   |
| HIGH     | WhatsApp       | Push       | Email      | 15 min  |
| MEDIUM   | Email          | Push       | -          | 1 hora  |
| LOW      | Email          | -          | -          | 24h     |

**Algoritmo de Fallback:**
```python
async def send_with_fallback(user, message, urgency):
    channels = PRIORITY_MATRIX[urgency]
    
    for channel in channels:
        try:
            result = await channel.send(user, message)
            if result.delivered:
                return result
        except ChannelException:
            continue
    
    log_failed_delivery(user, message)
```

**Integrações:**
- Todos os agentes (fonte de notificações)
- Provedores externos (Twilio, SendGrid, Firebase)

---

#### 📊 Reporting Agent
**Localização:** [`.agents/reporting_agent/`](file:///d:/Invent/.agents/reporting_agent/)

**Missão:** Analytics e Business Intelligence

**Responsabilidades:**
- Geração de 8 tipos de relatórios
- Análise preditiva (demanda, subutilização)
- Exportação PDF/Excel/CSV
- Cache inteligente (15min)
- Relatórios agendados (cron)

**Tipos de Relatórios:**
1. **Inventário Geral** - Todos os equipamentos
2. **Por Unidade** - Equipamentos por localidade
3. **Depreciação** - Projeções de desvalorização
4. **Disponibilidade** - Taxa de ocupação
5. **Manutenção** - Histórico e custos
6. **Solicitações** - Status e métricas
7. **Auditoria** - Compliance LGPD
8. **Predições** - Sugestões de reposição

**Análise Preditiva:**
```python
# Identificar equipamentos subutilizados
underutilized = df[
    (df['allocation_rate'] < 0.3) &
    (df['value'] > 1000)
]

# Sugerir redistribuição
suggest_redistribution(underutilized)
```

**Integrações:**
- `equipment_manager` (dados de inventário)
- `maintenance_agent` (custos de manutenção)
- `audit_agent` (logs de compliance)

**Cache:**
- Relatórios pesados: TTL 15 minutos
- Relatórios dinâmicos: sem cache

---

#### 🔒 Audit Agent
**Localização:** [`.agents/audit_agent/`](file:///d:/Invent/.agents/audit_agent/)

**Missão:** Compliance e Rastreabilidade Total

**Responsabilidades:**
- Logging imutável (blockchain-like)
- Detecção de anomalias (4 padrões)
- Conformidade LGPD completa
- Cadeia de custódia de equipamentos
- Integridade de dados (hash SHA-256)

**Padrões de Anomalia:**
1. **Velocidade Anormal** - Muitas operações por usuário/minuto
2. **Horário Suspeito** - Operações fora do horário comercial
3. **Acesso Remoto** - Login de IPs não confiáveis
4. **Modificações em Massa** - Deleção/atualização em lote

**Algoritmo de Detecção:**
```python
def detect_anomalies(user_id, action):
    # Velocidade
    recent_actions = count_actions(user_id, last_5_minutes)
    if recent_actions > 20:
        flag_anomaly("VELOCITY", user_id)
    
    # Horário
    if not is_business_hours():
        flag_anomaly("TIMING", user_id)
```

**Integridade de Dados:**
```python
# Cada log tem hash do log anterior
log_entry.hash = sha256(
    log_entry.previous_hash +
    log_entry.data +
    log_entry.timestamp
)
```

**Conformidade LGPD:**
- Anonimização de dados pessoais
- Direito ao esquecimento (soft delete)
- Portabilidade (export JSON)

---

#### 🔐 Auth Agent
**Localização:** [`.agents/auth_agent/`](file:///d:/Invent/.agents/auth_agent/)

**Missão:** Autenticação Segura e Progressiva

**Responsabilidades:**
- **Fase 1:** Autenticação SMS (código 6 dígitos, 10min)
- **Fase 2:** Reconhecimento Facial (TensorFlow.js)
- Gestão de tokens JWT (24h) + Refresh (7 dias)
- Rate limiting (3 tentativas / 15min)
- Detecção de intrusão

**Fluxo de Autenticação (Fase 1):**
```
1. User → POST /auth/request-sms (phone number)
2. Auth Agent → Gera código 6 dígitos
3. Auth Agent → SMS Provider → User
4. User → POST /auth/verify-sms (code)
5. Auth Agent → Valida código (10min expiry)
6. Auth Agent → Retorna JWT + Refresh Token
```

**Criptografia:**
```python
# Armazenamento de códigos SMS
encrypted_code = aes256_encrypt(code, SECRET_KEY)

# Biometria (Fase 2)
facial_template = aes256_encrypt(
    extract_facial_features(image),
    SECRET_KEY
)
```

**Rate Limiting:**
```python
attempts = get_attempts(phone_number, last_15_min)
if attempts >= 3:
    block_for(15 minutes)
    send_alert_to_admin()
```

**Detecção de Intrusão:**
- Login simultâneo de IPs diferentes
- Tentativas de força bruta
- Uso de tokens expirados

---

### 2.4 Mapa de Interações entre Agentes

```mermaid
graph TB
    RF[Request Flow Agent] --> EM[Equipment Manager]
    RF --> AA[Approval Agent]
    RF --> NA[Notification Agent]
    
    EM --> AuA[Audit Agent]
    EM --> RA[Reporting Agent]
    
    AA --> NA
    AA --> AuA
    
    MA[Maintenance Agent] --> EM
    MA --> AA
    MA --> NA
    
    AuthA[Auth Agent] --> AuA
    
    RA --> EM
    RA --> MA
    RA --> AuA
    
    NA -.envio.-> SMS[SMS Provider]
    NA -.envio.-> WA[WhatsApp]
    NA -.envio.-> Email[Email Provider]
```

---

## 3. Estrutura de Projeto

### 3.1 Estrutura para Sistema de Inventário

```
d:\Invent\
├── .agents/                    # ✓ Agentes de negócio (já criado)
│   ├── equipment_manager/
│   ├── request_flow_agent/
│   ├── approval_agent/
│   ├── maintenance_agent/
│   ├── notification_agent/
│   ├── reporting_agent/
│   ├── audit_agent/
│   ├── auth_agent/
│   └── README.md
│
├── .rag/                       # ✓ Base de conhecimento (já criado)
│   ├── docs/
│   ├── specs/
│   ├── diagrams/
│   ├── policies/
│   └── examples/
│
├── backend/                    # Backend Node.js (a criar)
│   ├── src/
│   │   ├── agents/            # Implementação dos agentes
│   │   ├── models/            # Modelos de dados
│   │   ├── routes/            # Rotas da API
│   │   ├── middleware/        # Middleware
│   │   └── utils/             # Utilitários
│   ├── tests/
│   ├── package.json
│   └── tsconfig.json
│
├── frontend/                   # React Web (a criar)
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   └── utils/
│   ├── public/
│   └── package.json
│
├── mobile/                     # React Native (a criar)
│   ├── src/
│   ├── android/
│   └── package.json
│
├── database/                   # Scripts SQL (a criar)
│   ├── migrations/
│   ├── seeds/
│   └── schema.sql
│
├── docs/                       # Documentação geral
│   ├── api/
│   ├── user_guides/
│   └── technical/
│
├── .docs/                      # ✓ Docs Antigravity (existente)
│
├── .skills/                    # ✓ Skills dos agentes (existente)
│
├── scripts/                    # Scripts de automação
│   ├── setup.ps1
│   ├── create-structure.ps1
│   └── validate-config.ps1
│
├── doc.md                      # ✓ Especificação original
├── GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md  # Este documento
└── README.md                   # README principal do projeto
```

---

## 4. Configuração Técnica

### 4.1 Parâmetros de Performance (Gemini 3)

#### Thinking Level
```javascript
{
  "high": {
    "uso": "Planejamento, arquitetura, análise",
    "agentes": ["PO", "Arquiteto", "Especialista", "SRE"],
    "latência": "Alta (~5-10s)",
    "custo": "Alto",
    "qualidade": "Máxima"
  },
  "medium": {
    "uso": "Desenvolvimento padrão, integração",
    "agentes": ["Engenheiro", "QA"],
    "latência": "Média (~2-5s)",
    "custo": "Médio",
    "qualidade": "Alta"
  },
  "low": {
    "uso": "Codificação rápida, refatoração",
    "agentes": ["Dev Java", "Dev Python"],
    "latência": "Baixa (~1-2s)",
    "custo": "Baixo",
    "qualidade": "Boa"
  }
}
```

#### Temperatura
**Recomendação:** Manter em **1.0** sempre
- Abaixo de 1.0 → comportamento repetitivo (looping)
- Degrada motor de raciocínio avançado

#### Media Resolution
```javascript
{
  "high": ["QA Engineer", "UI/UX Designer"],
  "medium": ["Especialista Software (PDFs)"],
  "low": ["Demais agentes"]
}
```

#### Thought Signatures
**Mandatório:** Capturar e reenviar em chamadas subsequentes
- Mantém "fio de pensamento" em tarefas multi-step
- Garante consistência em sessões longas

### 4.2 Janela de Contexto
- **Gemini 3:** Até 2 milhões de tokens
- **Uso:** Injetar toda documentação + codebase
- **Benefício:** Decisões contextualizadas

---

## 5. Fluxos de Trabalho

### 5.1 Protocolo de Refinamento (Discovery & Planning)

```mermaid
sequenceDiagram
    participant U as Usuário
    participant PO as Product Owner
    participant ESP as Especialista
    participant ARQ as Arquiteto
    participant SM as Scrum Master
    
    U->>PO: Necessidade de negócio
    PO->>PO: Gera história inicial (INVEST)
    PO->>ESP: Submete para análise técnica
    PO->>ARQ: Solicita validação arquitetural
    
    ARQ->>ARQ: Cria diagrama C4
    ARQ-->>PO: Artefato: Diagrama
    
    ESP->>ESP: Define contratos de API
    ESP-->>PO: Artefato: OpenAPI spec
    
    PO->>PO: Refina história com detalhes
    PO->>SM: História refinada
    SM->>SM: Cria card no Agent Manager
```

### 5.2 Ciclo de Implementação e Verificação

```mermaid
flowchart TD
    A[Card Ativado] --> B[Engenheiro: Divide Tarefas]
    B --> C[Dev Java: Branch feature/java]
    B --> D[Dev Python: Branch feature/python]
    B --> E[Designer: Componentes UI]
    
    C --> F[Commit]
    D --> F
    E --> F
    
    F --> G[QA: Notificado]
    G --> H[Sobe Ambiente Temp]
    H --> I[Browser Agent: Testes]
    I --> J[Gera Relatório + Vídeo]
    
    F --> K[SecOps: Scan]
    K --> L{Vulnerabilidades?}
    L -->|Sim| M[Bloqueia + Alerta]
    L -->|Não| N[Aprova Segurança]
```

### 5.3 Fluxo de Aprovação e Deploy

```mermaid
flowchart TD
    A[Testes Passam] --> B[Eng: Code Review]
    B --> C{Aprovado?}
    C -->|Não| D[Feedback aos Devs]
    C -->|Sim| E[PO: Aceitação Final]
    
    E --> F{Walkthrough OK?}
    F -->|Não| D
    F -->|Sim| G[DevOps: Pipeline Deploy]
    
    G --> H[Deploy Staging]
    H --> I[Testes de Smoke]
    I --> J{Smoke OK?}
    J -->|Não| K[Rollback Automático]
    J -->|Sim| L[Deploy Produção]
    
    L --> M[Scrum Master: Encerra Card]
    M --> N[Atualiza Book de Histórias]
```

---

## 6. Padrões e Conformidade

### 6.1 Normas ISO/RFC Obrigatórias

#### OpenAPI 3.2.0
```yaml
openapi: 3.2.0
info:
  title: API Inventário
  version: 1.0.0
paths:
  /equipamentos:
    get:
      operationId: listarEquipamentos
      responses:
        '200':
          description: Lista de equipamentos
          content:
            application/json:
              schema:
                type: array
        '500':
          description: Erro interno
          content:
            application/problem+json:  # RFC 7807
              schema:
                $ref: '#/components/schemas/Problem'
components:
  schemas:
    Problem:
      type: object
      required: [type, title]
      properties:
        type: {type: string}
        title: {type: string}
        status: {type: integer}
        detail: {type: string}
```

#### AsyncAPI 3.1.0
```yaml
asyncapi: 3.1.0
info:
  title: Eventos Inventário
  version: 1.0.0
channels:
  equipamento/alocado:
    address: equipamento.alocado
    messages:
      EquipamentoAlocado:
        payload:
          type: object
          properties:
            equipamento_id: {type: integer}
            usuario_id: {type: integer}
operations:
  sendEquipamentoAlocado:
    action: send
    channel:
      $ref: '#/channels/equipamento~1alocado'
```

#### RFC 7807 (Problem Details)
```json
{
  "type": "https://api.inventario.com/errors/validation",
  "title": "Dados Inv álidos",
  "status": 400,
  "detail": "Número de série já existe",
  "instance": "/equipamentos/123",
  "invalid-params": [
    {
      "name": "numero_serie",
      "reason": "Duplicado no sistema"
    }
  ]
}
```

#### ISO/IEC 25010:2025
Fórmula de Disponibilidade:
```
Disponibilidade = (MTBF / (MTBF + MTTR)) × 100%

Onde:
- MTBF = Mean Time Between Failures
- MTTR = Mean Time To Repair

Meta: ≥ 99.9% (SLA)
```

### 6.2 Bibliografia Core

#### Brooks (Mythical Man-Month)
**Lei da Comunicação:**
```
Canais de Comunicação = n(n-1)/2

Onde n = número de pessoas no time
```
**Corolário:** Nunca adicione pessoas a projetos atrasados

#### McConnell (Code Complete)
**Distribuição de Tempo:**
- Construção: 30-80% do tempo total
- **PPP (Pseudocode Programming Process):**
  1. Escrever pseudocódigo
  2. Revisar pseudocódigo
  3. Traduzir para código
  4. Revisar código

#### Martin (Clean Architecture)
**Regra de Dependência:**
```
Domain (Core)
    ↑
Use Cases
    ↑
Controllers/Presenters
    ↑
Framework & Drivers
```
Dependências sempre apontam para dentro (Domain)

### 6.3 Padrões de Desenvolvimento

#### Code Style
**Obrigatório:**
- **Python:** PEP 8 (uso de linters como `black`, `flake8`)
- **Java:** Google Java Style Guide
- **JavaScript/TypeScript:** ESLint + Prettier
- **Indentação:** 2 espaços (JS/TS), 4 espaços (Python/Java)

#### Documentação de Código
**Padrão Google Docstrings:**

```python
def calcular_disponibilidade(mtbf: float, mttr: float) -> float:
    """
    Calcula a disponibilidade do sistema segundo ISO/IEC 25010:2025.
    
    Args:
        mtbf: Mean Time Between Failures (em horas)
        mttr: Mean Time To Repair (em horas)
    
    Returns:
        Disponibilidade em porcentagem (0-100)
    
    Raises:
        ValueError: Se MTBF ou MTTR forem negativos
    
    Example:
        >>> calcular_disponibilidade(8760, 1)
        99.988%
    """
    if mtbf < 0 or mttr < 0:
        raise ValueError("MTBF e MTTR devem ser positivos")
    
    return (mtbf / (mtbf + mttr)) * 100
```

```java
/**
 * Gerencia o fluxo de aprovações multinível.
 * 
 * <p>Esta classe implementa o padrão Chain of Responsibility para
 * rotear solicitações entre Administradores e Gerentes Master conforme
 * a criticidade do equipamento.
 * 
 * @author @ApprovalAgent
 * @version 1.0.0
 * @see EquipmentManager
 */
public class ApprovalService {
    /**
     * Processa uma solicitação de aprovação.
     * 
     * @param solicitacao Dados da solicitação
     * @return Resultado da aprovação
     * @throws ApprovalException Se houver erro no processamento
     */
    public ApprovalResult processar(Solicitacao solicitacao) {
        // ...
    }
}
```

#### Tratamento de Erros (RFC 7807)
**Obrigatório em todas as APIs:**

```typescript
// Express.js
app.use((err, req, res, next) => {
  const problem = {
    type: `https://api.inventario.com/errors/${err.code}`,
    title: err.title || 'Erro Interno',
    status: err.status || 500,
    detail: err.message,
    instance: req.path,
    timestamp: new Date().toISOString()
  };
  
  res.status(problem.status)
     .type('application/problem+json')
     .json(problem);
});
```

```python
# FastAPI
from fastapi import HTTPException
from fastapi.responses import JSONResponse

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "type": f"https://api.inventario.com/errors/{exc.status_code}",
            "title": exc.detail,
            "status": exc.status_code,
            "instance": str(request.url),
            "timestamp": datetime.utcnow().isoformat()
        },
        media_type="application/problem+json"
    )
```

#### Tipagem Forte
**Python - Type Hints Obrigatórios:**

```python
from typing import List, Optional, Dict
from dataclasses import dataclass

@dataclass
class Equipamento:
    id: int
    numero_serie: str
    tipo: str
    valor: float
    unidade_id: Optional[int] = None
    
def buscar_equipamentos(
    unidade_id: int,
    filtros: Optional[Dict[str, str]] = None
) -> List[Equipamento]:
    """Busca equipamentos com type safety."""
    pass
```

**Java - Tipagem Estendida:**

```java
import java.util.Optional;
import java.util.List;

public class EquipmentRepository {
    public Optional<Equipment> findById(Long id) {
        // Retorna Optional em vez de null
    }
    
    public List<Equipment> findByUnit(Long unitId) {
        // Nunca retorna null, sempre lista vazia
        return Optional.ofNullable(query(unitId))
                       .orElse(Collections.emptyList());
    }
}
```

### 6.4 Qualidade e Testes

#### Cobertura Mínima
**Métricas Obrigatórias:**
- **Testes Unitários:** ≥ 80%
- **Testes de Integração:** ≥ 70%
- **Testes E2E:** Principais fluxos de negócio

**Ferramentas:**
- **Python:** pytest + pytest-cov
- **Java:** JUnit 5 + JaCoCo
- **JavaScript:** Jest + Istanbul

```json
// package.json
{
  "scripts": {
    "test": "jest --coverage",
    "test:watch": "jest --watch",
    "test:ci": "jest --coverage --ci"
  },
  "jest": {
    "coverageThreshold": {
      "global": {
        "branches": 80,
        "functions": 80,
        "lines": 80,
        "statements": 80
      }
    }
  }
}
```

#### QA Gate (Definition of Done)

**Checklist Obrigatório:**
- [ ] Código revisado por @EngineeringSenior
- [ ] Testes unitários com ≥ 80% cobertura
- [ ] Testes de integração passando
- [ ] @QA-Autonomous validou funcionalidade
- [ ] Browser Agent gerou vídeo de sucesso
- [ ] Sem vulnerabilidades críticas (SecOps scan)
- [ ] Documentação atualizada
- [ ] ADR criado (se mudança arquitetural)

**Exemplo de Fluxo:**

```mermaid
flowchart LR
    A[Dev: Código] --> B{Cobertura ≥ 80%?}
    B -->|Não| A
    B -->|Sim| C[QA: Testa]
    C --> D{Funciona?}
    D -->|Não| A
    D -->|Sim| E[Browser Agent: Grava]
    E --> F[SecOps: Scan]
    F --> G{Vulnerabilidades?}
    G -->|Sim| A
    G -->|Não| H[✅ DONE]
```

### 6.5 Architecture Decision Records (ADR)

#### Propósito
Todo mudança arquitetural significativa deve ser documentada em `.agent/knowledge/ARCHITECTURE_LOG.md` ou `.rag/docs/ARCHITECTURE_LOG.md` seguindo o template:

**Critérios para ADR:**
- Mudança de banco de dados
- Novo padrão arquitetural
- Adoção de nova tecnologia core
- Alteração em contratos de API
- Mudança em estratégia de autenticação
- Refatoração de módulo crítico

#### Template ADR

```markdown
## [ADR-XXX] Título da Decisão
**Data:** YYYY-MM-DD  
**Agente Responsável:** @NomeDoAgente  
**Status:** 🟡 Proposto | 🟢 Decidido | 🔴 Rejeitado | ⚪ Obsoleto

### Contexto
Descreva o problema ou necessidade que motivou a decisão.

### Decisão
Descreva a solução escolhida e as alternativas consideradas.

### Consequências

**Positivas:**
- Benefício 1
- Benefício 2

**Negativas:**
- Trade-off 1
- Trade-off 2

**Dependências:**
- Sistema/Módulo afetado 1
- Sistema/Módulo afetado 2

### Implementação
- [ ] Tarefa 1
- [ ] Tarefa 2
```

#### Exemplo Real

```markdown
## [ADR-001] Padronização de APIs 2026
**Data:** 2026-02-06  
**Agente Responsável:** @Arquiteto  
**Status:** 🟢 Decidido

### Contexto
Necessidade de conformidade com ISO 2025/2026 e suporte a streaming nativo para notificações em tempo real.

### Decisão
- Adotar **OpenAPI 3.2.0** para todas as APIs REST
- Adotar **AsyncAPI 3.1.0** para eventos assíncronos
- Usar **RFC 7807** (application/problem+json) para erros
- Implementar `application/json-seq` para streaming

**Alternativas Consideradas:**
1. ❌ OpenAPI 3.1.0 (não suporta json-seq nativo)
2. ❌ gRPC (complexidade para frontend web)

### Consequências

**Positivas:**
- Conformidade com padrões 2026
- Streaming nativo sem workarounds
- Validação automática via contract_validator.py

**Negativas:**
- Ferramentas antigas podem não suportar 3.2
- Necessidade de atualizar geradores de código

**Dependências:**
- Backend: Atualizar express-openapi-validator
- Frontend: Atualizar axios para suporte a streaming
- DevOps: CI/CD precisa validar contratos

### Implementação
- [x] Criar contract_validator.py
- [x] Atualizar backend/package.json
- [ ] Migrar APIs existentes
- [ ] Documentar no Swagger UI
```

---

## 7. Guia de Implementação Google Antigravity

> [!IMPORTANT]
> **Seção Independente - Não Modificar Automaticamente**
> 
> Esta seção documenta a configuração do Google Antigravity.
> A estrutura deve ser criada manualmente pelo usuário.

### 7.1 Estrutura de Pastas Antigravity

```
seu-projeto/
├── .agent/                     # Configuração Antigravity
│   ├── knowledge/             # Base RAG
│   │   ├── RAG_STANDARDS_2026.md
│   │   ├── RAG_BIBLIOGRAPHY_CORE.md
│   │   └── RAG_PROJECT_CONTEXT.md
│   │
│   ├── rules/                 # Regras comportamentais globais
│   │   ├── code_style.md
│   │   ├── security_rules.md
│   │   └── review_checklist.md
│   │
│   ├── skills/                # Especialidades por agente
│   │   ├── business-po/
│   │   │   └── SKILL.md
│   │   ├── architecture-c4/
│   │   │   └── SKILL.md
│   │   ├── software-spec/
│   │   │   └── SKILL.md
│   │   ├── engineering-lead/
│   │   │   └── SKILL.md
│   │   ├── dev-java/
│   │   │   └── SKILL.md
│   │   ├── dev-python/
│   │   │   └── SKILL.md
│   │   ├── qa-autonomous/
│   │   │   └── SKILL.md
│   │   ├── ui-ux-designer/
│   │   │   └── SKILL.md
│   │   ├── observability-sre/
│   │   │   └── SKILL.md
│   │   ├── security-ops/
│   │   │   └── SKILL.md
│   │   └── agile-master/
│   │       └── SKILL.md
│   │
│   ├── workflows/             # Comandos de orquestração
│   │   ├── start-mission.md
│   │   ├── deploy-pipeline.md
│   │   └── emergency-rollback.md
│   │
│   └── mcp_config.json        # Conectores MCP
│
└── scripts/
    ├── contract_validator.py  # Validador OpenAPI/AsyncAPI
    └── quality_metrics.py     # Métricas ISO 25010
```

### 7.2 Arquivo: mcp_config.json

```json
{
  "mcpServers": {
    "google-knowledge": {
      "url": "https://developerknowledge.googleapis.com/mcp",
      "headers": {
        "X-Goog-Api-Key": "${env:GOOGLE_API_KEY}"
      },
      "description": "Base de conhecimento Google Developer"
    },
    "contract-validator": {
      "command": "python",
      "args": ["scripts/contract_validator.py"],
      "description": "Validação OpenAPI 3.2 e AsyncAPI 3.1"
    },
    "github-mcp": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${env:GITHUB_TOKEN}"
      },
      "description": "Integração com GitHub"
    },
    "c4-architecture": {
      "command": "npx",
      "args": ["-y", "@mcp/c4-model"],
      "description": "Geração de diagramas C4"
    }
  }
}
```

### 7.3 Workflow: start-mission.md

```markdown
# Workflow: /start-mission

**Descrição:** Execução sequencial do SDLC Agêntico

**Uso:**
\```
/start-mission Criar endpoint de checkout seguindo Clean Architecture
\```

## Etapas:

1. **@ProductOwner**: Gera a história (RFC 2119)
2. **@SoftwareAnalyst**: Desenha OpenAPI 3.2 e valida via contract-validator
3. **@Arquiteto**: Valida DDD e Regra de Dependência
4. **@EngineeringLead**: Decompõe em subtarefas no IMPLEMENTATION_PLAN.md
5. **@DevJava** e **@DevPython**: Implementam seguindo Clean Code
6. **@UI_UX**: Cria componentes visuais
7. **@Observability**: Configura Golden Signals via OpenTelemetry
8. **@QA**: Executa Browser Agent e grava vídeo de sucesso
9. **@SecOps**: Scan de vulnerabilidades
10. **@DevOps**: Deploy automático via pipeline
11. **@ScrumMaster**: Encerra card e atualiza Book de Histórias
```

### 7.4 Script: contract_validator.py

```python
#!/usr/bin/env python3
"""
Validador de Contratos OpenAPI 3.2 e AsyncAPI 3.1
Conformidade com RFC 7807 e ISO/IEC 25010:2025
"""

import sys
import json
import yaml
from typing import Dict, List, Tuple

def validate_openapi(content: str) -> Tuple[bool, List[str]]:
    """Valida especificação OpenAPI 3.2.0"""
    errors = []
    try:
        spec = yaml.safe_load(content)
        
        # Verifica versão
        if not spec.get('openapi', '').startswith('3.2'):
            errors.append("Versão OpenAPI deve ser 3.2.x para conformidade 2026")
        
        # Verifica RFC 7807
        has_problem_json = False
        for path_item in spec.get('paths', {}).values():
            for operation in path_item.values():
                if isinstance(operation, dict):
                    responses = operation.get('responses', {})
                    for response in responses.values():
                        content = response.get('content', {})
                        if 'application/problem+json' in content:
                            has_problem_json = True
                            break
        
        if not has_problem_json:
            errors.append("RFC 7807 não detectada - use application/problem+json para erros")
        
        return len(errors) == 0, errors
    
    except Exception as e:
        return False, [f"Erro ao parsear YAML: {str(e)}"]

def validate_asyncapi(content: str) -> Tuple[bool, List[str]]:
    """Valida especificação AsyncAPI 3.1.0"""
    errors = []
    try:
        spec = yaml.safe_load(content)
        
        # Verifica versão
        if not spec.get('asyncapi', '').startswith('3.1'):
            errors.append("Versão AsyncAPI deve ser 3.1.x para conformidade 2026")
        
        # Verifica operações explícitas
        if 'operations' not in spec:
            errors.append("AsyncAPI 3.1 requer seção 'operations' explícita")
        
        return len(errors) == 0, errors
    
    except Exception as e:
        return False, [f"Erro ao parsear YAML: {str(e)}"]

def main():
    """MCP Server - lê JSON do stdin e responde no stdout"""
    for line in sys.stdin:
        try:
            msg = json.loads(line)
            
            if msg.get("method") == "validate":
                params = msg.get("params", {})
                content = params.get("content", "")
                schema_type = params.get("type", "openapi")
                
                if schema_type == "openapi":
                    is_valid, errors = validate_openapi(content)
                elif schema_type == "asyncapi":
                    is_valid, errors = validate_asyncapi(content)
                else:
                    is_valid = False
                    errors = [f"Tipo desconhecido: {schema_type}"]
                
                result = {
                    "valid": is_valid,
                    "errors": errors,
                    "schema_type": schema_type
                }
                
                print(json.dumps({"result": result}), flush=True)
        
        except Exception as e:
            error_response = {
                "error": {
                    "code": -32603,
                    "message": f"Internal error: {str(e)}"
                }
            }
            print(json.dumps(error_response), flush=True)

if __name__ == "__main__":
    main()
```

---

## 8. Automação e Scripts

### 8.1 Script de Criação de Estrutura

**Arquivo:** `scripts/create-structure.ps1`

```powershell
# Script de Criação de Estrutura do Projeto
# Uso: .\scripts\create-structure.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Criação de Estrutura do Projeto" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verifica se está na raiz do projeto
if (-not (Test-Path "doc.md")) {
    Write-Host "❌ Erro: Execute este script na raiz do projeto" -ForegroundColor Red
    exit 1
}

Write-Host "📁 Criando estrutura de diretórios..." -ForegroundColor Yellow

# Backend
New-Item -ItemType Directory -Path "backend/src/agents" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/models" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/routes" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/middleware" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/utils" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/tests" -Force | Out-Null

# Frontend
New-Item -ItemType Directory -Path "frontend/src/components" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/src/pages" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/src/hooks" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/src/utils" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/public" -Force | Out-Null

# Mobile
New-Item -ItemType Directory -Path "mobile/src" -Force | Out-Null
New-Item -ItemType Directory -Path "mobile/android" -Force | Out-Null

# Database
New-Item -ItemType Directory -Path "database/migrations" -Force | Out-Null
New-Item -ItemType Directory -Path "database/seeds" -Force | Out-Null

# Docs
New-Item -ItemType Directory -Path "docs/api" -Force | Out-Null
New-Item -ItemType Directory -Path "docs/user_guides" -Force | Out-Null
New-Item -ItemType Directory -Path "docs/technical" -Force | Out-Null

# Scripts
New-Item -ItemType Directory -Path "scripts" -Force | Out-Null

Write-Host "✓ Estrutura de diretórios criada" -ForegroundColor Green

# Criação de arquivos de configuração

Write-Host "📄 Criando arquivos de configuração..." -ForegroundColor Yellow

# Backend package.json
$backendPackageJson = @"
{
  "name": "inventario-backend",
  "version": "1.0.0",
  "description": "Backend do Sistema de Inventário",
  "main": "src/index.js",
  "scripts": {
    "dev": "nodemon src/index.js",
    "start": "node src/index.js",
    "test": "jest"
  },
  "dependencies": {
    "express": "^4.18.2",
    "pg": "^8.11.3",
    "redis": "^4.6.11",
    "jsonwebtoken": "^9.0.2",
    "bcrypt": "^5.1.1"
  },
  "devDependencies": {
    "nodemon": "^3.0.2",
    "jest": "^29.7.0"
  }
}
"@

$backendPackageJson | Out-File -FilePath "backend/package.json" -Encoding UTF8

# Frontend package.json
$frontendPackageJson = @"
{
  "name": "inventario-frontend",
  "version": "1.0.0",
  "description": "Frontend do Sistema de Inventário",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
    "react-router-dom": "^6.21.0",
    "axios": "^1.6.3"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.1",
    "vite": "^5.0.11",
    "tailwindcss": "^3.4.0"
  }
}
"@

$frontendPackageJson | Out-File -FilePath "frontend/package.json" -Encoding UTF8

# README principal
$readmeContent = @"
# Sistema de Controle de Inventário de Equipamentos

Sistema completo de gestão centralizada e distribuída de equipamentos com autenticação segura.

## Estrutura do Projeto

- **backend/** - API Node.js + Express
- **frontend/** - React Web App
- **mobile/** - React Native Android
- **database/** - Scripts SQL PostgreSQL
- **.agents/** - Agentes de negócio
- **.rag/** - Base de conhecimento RAG
- **docs/** - Documentação

## Getting Started

### Backend
\`\`\`bash
cd backend
npm install
npm run dev
\`\`\`

### Frontend
\`\`\`bash
cd frontend
npm install
npm run dev
\`\`\`

## Documentação

- [Especificação Completa](doc.md)
- [Guia de Agentes](GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md)
- [Documentação de Agentes](.agents/README.md)
- [Base RAG](.rag/README.md)
"@

$readmeContent | Out-File -FilePath "README.md" -Encoding UTF8

Write-Host "✓ Arquivos de configuração criados" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ✅ Estrutura criada com sucesso!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Próximos passos:" -ForegroundColor Yellow
Write-Host "1. cd backend && npm install" -ForegroundColor White
Write-Host "2. cd frontend && npm install" -ForegroundColor White
Write-Host "3. Configurar variáveis de ambiente" -ForegroundColor White
Write-Host "4. Executar migrations do banco" -ForegroundColor White
```

### 8.2 Script de Setup Completo

**Arquivo:** `scripts/setup.ps1`

```powershell
# Setup Completo do Projeto
# Uso: .\scripts\setup.ps1

param(
    [switch]$SkipNpm = $false
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Completo do Projeto" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Passo 1: Criar estrutura
Write-Host "🔧 Passo 1: Criando estrutura..." -ForegroundColor Yellow
& .\scripts\create-structure.ps1

# Passo 2: Instalar dependências
if (-not $SkipNpm) {
    Write-Host ""
    Write-Host "📦 Passo 2: Instalando dependências..." -ForegroundColor Yellow
    
    Write-Host "  → Backend..." -ForegroundColor Cyan
    Set-Location backend
    npm install
    Set-Location ..
    
    Write-Host "  → Frontend..." -ForegroundColor Cyan
    Set-Location frontend
    npm install
    Set-Location ..
    
    Write-Host "✓ Dependências instaladas" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "⏭️  Passo 2: Instalação de dependências pulada (--SkipNpm)" -ForegroundColor Yellow
}

# Passo 3: Validar configuração
Write-Host ""
Write-Host "🔍 Passo 3: Validando configuração..." -ForegroundColor Yellow

$validation = @{
    "Backend package.json" = Test-Path "backend/package.json"
    "Frontend package.json" = Test-Path "frontend/package.json"
    "README.md" = Test-Path "README.md"
    ".agents/" = Test-Path ".agents"
    ".rag/" = Test-Path ".rag"
}

$allValid = $true
foreach ($item in $validation.GetEnumerator()) {
    if ($item.Value) {
        Write-Host "  ✓ $($item.Key)" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $($item.Key)" -ForegroundColor Red
        $allValid = $false
    }
}

Write-Host ""
if ($allValid) {
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "  ✅ Setup concluído com sucesso!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
} else {
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "  ⚠️  Setup com problemas" -ForegroundColor Yellow
    Write-Host "========================================" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Comandos úteis:" -ForegroundColor Yellow
Write-Host "  npm run dev    # Rodar backend em dev" -ForegroundColor White
Write-Host "  npm run dev    # Rodar frontend em dev" -ForegroundColor White
Write-Host "  tree /F /A .agents  # Visualizar estrutura de agentes" -ForegroundColor White
```

---

## Apêndice A: Checklist de Implementação

- [ ] Criar estrutura de pastas do projeto
- [ ] Configurar backend (Node.js + Express)
- [ ] Configurar frontend (React + Tailwind)
- [ ] Configurar mobile (React Native)
- [ ] Criar schema do banco PostgreSQL
- [ ] Implementar agentes de negócio
- [ ] Criar documentação RAG completa
- [ ] Configurar pipelines CI/CD
- [ ] Implementar testes automatizados
- [ ] Configurar monitoramento (Prometheus/Grafana)
- [ ] Realizar testes de carga
- [ ] Documentação de usuário final
- [ ] Treinamento de equipe

## Apêndice B: Glossário

- **SDLC:** Software Development Life Cycle
- **RAG:** Retrieval-Augmented Generation
- **MCP:** Model Context Protocol
- **C4:** Context, Containers, Components, Code
- **DDD:** Domain-Driven Design
- **INVEST:** Independent, Negotiable, Valuable, Estimable, Small, Testable
- **SAST:** Static Application Security Testing
- **DAST:** Dynamic Application Security Testing
- **SRE:** Site Reliability Engineering

---

**Versão do Documento:** 1.0  
**Última Atualização:** 2026-02-06  
**Mantenedores:** Time de Desenvolvimento
