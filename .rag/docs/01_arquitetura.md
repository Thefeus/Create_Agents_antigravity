# Arquitetura Técnica do Sistema

## Visão Geral Arquitetural

O sistema utiliza uma **arquitetura de microsserviços** com agentes inteligentes especializados, comunicação via API REST e base de dados relacional PostgreSQL.

```mermaid
graph TB
    subgraph "Frontend Layer"
        WEB[React Web App]
        MOBILE[React Native App]
    end
    
    subgraph "API Gateway"
        GW[Express.js API Gateway]
    end
    
    subgraph "Intelligent Agents Layer"
        EQM[Equipment Manager]
        REQ[Request Flow Agent]
        APR[Approval Agent]
        MNT[Maintenance Agent]
        NOT[Notification Agent]
        REP[Reporting Agent]
        AUD[Audit Agent]
        AUTH[Auth Agent]
    end
    
    subgraph "Data Layer"
        PG[(PostgreSQL)]
        REDIS[(Redis Cache)]
        S3[(S3 Storage)]
    end
    
    subgraph "External Services"
        SMS[SMS Gateway]
        FACE[Facial Recognition API]
        EMAIL[Email Service]
    end
    
    WEB --> GW
    MOBILE --> GW
    GW --> EQM
    GW --> REQ
    GW --> APR
    GW --> MNT
    GW --> AUTH
    
    EQM --> PG
    REQ --> PG
    APR --> PG
    MNT --> PG
    
    NOT --> SMS
    NOT --> EMAIL
    AUTH --> SMS
    AUTH --> FACE
    
    EQM --> REDIS
    REP --> REDIS
    
    AUD --> PG
    REP --> S3
```

## Componentes Principais

### 1. Frontend Layer

#### Web Application (React 19+)
- **Propósito:** Interface administrativa completa
- **Usuários:** Gerente Master, Administradores, Gerentes Administrativos
- **Funcionalidades:**
  - Dashboard com métricas em tempo real
  - Gestão de equipamentos e unidades
  - Aprovação de solicitações
  - Geração de relatórios
  - Configuração de permissões

#### Mobile Application (React Native)
- **Propósito:** Solicitação e consulta mobile
- **Usuários:** Todos os níveis
- **Funcionalidades:**
  - Solicitação de equipamentos
  - Consulta de inventário
  - Notificações push
  - Autenticação biométrica (Fase 2)
  - QR Code para identificação de equipamentos

### 2. API Gateway (Express.js)

**Responsabilidades:**
- Roteamento de requisições
- Autenticação e autorização
- Rate limiting e proteção DDoS
- Logging de requisições
- Transformação de dados

**Endpoints Principais:**
```
/api/v1/auth/*          - Autenticação
/api/v1/equipment/*     - Gestão de equipamentos
/api/v1/requests/*      - Solicitações
/api/v1/approvals/*     - Aprovações
/api/v1/maintenance/*   - Manutenção
/api/v1/reports/*       - Relatórios
/api/v1/units/*         - Unidades
/api/v1/users/*         - Usuários
```

### 3. Agents Layer

Cada agente é um **módulo independente** com responsabilidade única:

| Agente | Porta | Banco | Cache |
|--------|-------|-------|-------|
| Equipment Manager | 3001 | ✓ | ✓ |
| Request Flow | 3002 | ✓ | - |
| Approval | 3003 | ✓ | - |
| Maintenance | 3004 | ✓ | - |
| Notification | 3005 | - | ✓ |
| Reporting | 3006 | ✓ | ✓ |
| Audit | 3007 | ✓ | - |
| Auth | 3008 | ✓ | ✓ |

### 4. Data Layer

#### PostgreSQL 15+
**Schema Principal:**
- 25+ tabelas relacionadas
- Índices otimizados
- Triggers para auditoria automática
- Views materializadas para relatórios
- Particionamento para histórico

**Principais Tabelas:**
```
usuarios
unidades
equipamentos
solicitacoes
aprovacoes
manutencoes
notificacoes
logs_auditoria
sessoes
permissoes
```

#### Redis
**Uso de Cache:**
- Sessões de usuários (TTL: 2h)
- Dados de equipamentos frequentemente acessados
- Resultados de relatórios (TTL: 30min)
- Rate limiting counters
- Filas de notificações

#### S3/Blob Storage
**Armazenamento de Arquivos:**
- Fotos de equipamentos
- Documentos de manutenção
- Relatórios gerados (PDF/Excel)
- Dados biométricos faciais criptografados
- Backups de auditoria

## Comunicação Entre Agentes

### Padrão de Comunicação: Message Broker

```mermaid
sequenceDiagram
    participant U as Usuário
    participant REQ as Request Flow
    participant EQM as Equipment Manager
    participant APR as Approval Agent
    participant NOT as Notification Agent
    
    U->>REQ: Solicita Equipamento
    REQ->>EQM: Verifica Disponibilidade
    EQM-->>REQ: Disponível + Relevante
    REQ->>APR: Cria Solicitação de Aprovação
    APR->>NOT: Notifica Administrador
    NOT-->>Admin: SMS/Push
    Admin->>APR: Aprova
    APR->>NOT: Notifica Gerente Master
    NOT-->>Master: SMS/Push
    Master->>APR: Aprova Final
    APR->>EQM: Aloca Equipamento
    EQM->>NOT: Confirma Alocação
    NOT-->>U: Confirmação via SMS/Push
```

## Segurança Arquitetural

### 1. Network Security
- **WAF (Web Application Firewall):** Proteção contra OWASP Top 10
- **DDoS Protection:** Cloudflare ou AWS Shield
- **VPN:** Acesso administrativo via VPN
- **SSL/TLS 1.3:** Toda comunicação criptografada

### 2. Application Security
- **JWT Tokens:** Autenticação stateless
- **Password Hashing:** bcrypt (salt rounds: 12)
- **Input Validation:** Joi/Zod em todas as entradas
- **SQL Injection Protection:** Prepared statements
- **XSS Protection:** Sanitização de inputs

### 3. Data Security
- **Encryption at Rest:** AES-256
- **Encryption in Transit:** TLS 1.3
- **Database Encryption:** Transparent Data Encryption (TDE)
- **Backup Encryption:** AES-256
- **Key Management:** AWS KMS ou Azure Key Vault

## Escalabilidade

### Horizontal Scaling
- **API Gateway:** Auto-scaling (2-10 instâncias)
- **Agents:** Independentemente escaláveis
- **Load Balancer:** Nginx ou AWS ALB
- **Database:** Read replicas (1 master, 2+ replicas)

### Vertical Scaling
- **Database:** Up to 64GB RAM, 16 vCPU
- **Redis:** Up to 32GB RAM
- **API Gateway:** Up to 8GB RAM, 4 vCPU

### Caching Strategy
```
L1: Browser Cache (5min)
L2: CDN Cache (1h)
L3: Redis Cache (30min)
L4: Database Query Cache
```

## Monitoramento e Observabilidade

### Metrics
- **Prometheus:** Coleta de métricas
- **Grafana:** Visualização de dashboards
- **Métricas-chave:**
  - Latência de API (p50, p95, p99)
  - Taxa de erro
  - Throughput (req/s)
  - Disponibilidade de equipamentos

### Logs
- **ELK Stack:** Elasticsearch, Logstash, Kibana
- **Structured Logging:** JSON format
- **Log Levels:** DEBUG, INFO, WARN, ERROR
- **Retention:** 90 dias online, 7 anos arquivado

### Tracing
- **Jaeger/Zipkin:** Distributed tracing
- **Rastreamento de requests** através de todos os agentes
- **Performance profiling**

## Disaster Recovery

### Backup Strategy
- **Database:** Backup diário completo + incrementais de 6h
- **Files:** Replicação cross-region
- **Retention:** 30 dias online, 1 ano arquivado

### Recovery
- **RTO (Recovery Time Objective):** < 1 hora
- **RPO (Recovery Point Objective):** < 6 horas
- **Failover:** Automático para região secundária
