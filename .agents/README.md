# Guia de Agentes Inteligentes

## 🎯 Visão Geral

Este projeto utiliza uma arquitetura de **8 agentes especializados** que trabalham de forma coordenada para gerenciar todo o sistema de inventário.

## 📂 Estrutura de Agentes

```
.agents/
├── equipment_manager/      # Gestão de equipamentos
├── request_flow_agent/     # Orquestração de solicitações
├── approval_agent/         # Aprovações multinível
├── maintenance_agent/      # Gestão de manutenção
├── notification_agent/     # Notificações multicanal
├── reporting_agent/        # Relatórios e analytics
├── audit_agent/            # Compliance e LGPD
└── auth_agent/             # Autenticação segura
```

## 🔄 Como os Agentes Interagem

### Exemplo: Fluxo de Solicitação Completo

```
User → API Gateway
    ↓
Request Flow Agent (valida e detecta conflitos)
    ↓
Equipment Manager (verifica disponibilidade)
    ↓
Approval Agent (roteamento inteligente)
    ↓
Notification Agent (notifica aprovadores)
    ↓
(Após aprovação)
    ↓
Equipment Manager (aloca equipamento)
    ↓
Audit Agent (registra operação)
    ↓
Notification Agent (confirma ao usuário)
```

## 🛠️ Configuração dos Agentes

Cada agente possui um arquivo `config.json` com:

- **agent_name**: Nome do agente
- **capabilities**: Capacidades específicas
- **dependencies**: Outros agentes necessários
- **database_tables**: Tabelas do banco utilizadas
- **permissions_required**: Permissões necessárias
- **config**: Configurações específicas

### Exemplo de Configuração

```json
{
  "agent_name": "Equipment Manager",
  "agent_id": "equipment_manager",
  "version": "1.0.0",
  "capabilities": [
    "equipment_crud",
    "serial_validation",
    "depreciation_calculation"
  ],
  "dependencies": [
    "audit_agent",
    "notification_agent"
  ],
  "config": {
    "depreciation_method": "linear",
    "depreciation_years": 5
  }
}
```

## 📚 Documentação de Cada Agente

Cada agente possui um `README.md` detalhando:

1. **Descrição** e responsabilidades
2. **Funcionalidades** principais
3. **Fluxos de trabalho**
4. **Integrações** com outros agentes
5. **Tabelas do banco** utilizadas
6. **Métricas** coletadas

## 🚀 Próximas Etapas

1. Implementar lógica de cada agente (Node.js/TypeScript)
2. Criar testes unitários para cada agente
3. Implementar comunicação inter-agentes
4. Integrar com base de dados PostgreSQL
5. Deploy com Docker/Kubernetes

---

Para mais informações, consulte a [Base de Conhecimento RAG](../.rag/README.md).
