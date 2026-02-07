# Índice da Base de Conhecimento RAG

## 📚 Documentação Central

1. **[00_visao_geral.md](./00_visao_geral.md)** - Visão geral do sistema, objetivos e módulos
2. **[01_arquitetura.md](./01_arquitetura.md)** - Arquitetura técnica, componentes e stack
3. **[03_fluxos.md](./03_fluxos.md)** - Fluxos operacionais completos

## 🤖 Agentes Especializados

### Diretório: `../.agents/`

| Agente | Diretório | Descrição |
|--------|-----------|-----------|
| Equipment Manager | `equipment_manager/` | Gestão de equipamentos e histórico |
| Request Flow Agent | `request_flow_agent/` | Orquestração de solicitações |
| Approval Agent | `approval_agent/` | Aprovações multinível |
| Maintenance Agent | `maintenance_agent/` | Gestão de manutenção |
| Notification Agent | `notification_agent/` | Notificações multicanal |
| Reporting Agent | `reporting_agent/` | Relatórios e analytics |
| Audit Agent | `audit_agent/` | Compliance e LGPD |
| Auth Agent | `auth_agent/` | Autenticação segura |

Cada agente possui:
- `config.json` - Configurações e capacidades
- `README.md` - Documentação detalhada

## 📋 Especificações Técnicas

### Diretório: `./specs/`

- API spec, database schema, permissions matrix, validation rules (a serem criados)

## 📊 Diagramas

### Diretório: `./diagrams/`

- Diagramas de arquitetura, ERD, fluxos (a serem criados)

## 🔒 Políticas

### Diretório: `./ policies/`

- LGPD, retenção de dados, segurança (a serem criados)

## 💡 Exemplos

### Diretório: `./examples/`

- Exemplos de requisições, relatórios, templates (a serem criados)

---

**Status:** Base RAG em construção  
**Última Atualização:** 2026-02-06
