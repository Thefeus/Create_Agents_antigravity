# 🏛 Architecture Decision Records (ADR)

**Projeto:** Sistema de Controle de Inventário de Equipamentos  
**Versão:** 1.0  
**Última Atualização:** 2026-02-06

---

## 📋 Índice de Decisões

| ID | Data | Decisão | Agente Responsável | Status |
|----|------|---------|-------------------|--------|
| 001 | 06/02/2026 | Padronização de APIs 2026 | @Arquiteto | 🟢 Decidido |
| 002 | 06/02/2026 | Stack Tecnológico Backend | @Arquiteto | 🟢 Decidido |
| 003 | 06/02/2026 | Autenticação Progressiva (SMS → Facial) | @AuthAgent | 🟢 Decidido |

---

## [ADR-001] Padronização de APIs 2026
**Data:** 2026-02-06  
**Agente Responsável:** @Arquiteto  
**Status:** 🟢 Decidido

### Contexto
Necessidade de conformidade com ISO/IEC 25010:2025 e suporte a streaming nativo para notificações em tempo real do sistema de inventário.

### Decisão
- Adotar **OpenAPI 3.2.0** para todas as APIs REST
- Adotar **AsyncAPI 3.1.0** para eventos assíncronos (WebSocket, RabbitMQ)
- Usar **RFC 7807** (`application/problem+json`) para padronização de erros
- Implementar `application/json-seq` para streaming de relatórios

**Alternativas Consideradas:**
1. ❌ OpenAPI 3.1.0 - Não suporta json-seq nativo
2. ❌ gRPC - Complexidade adicional para frontend web
3. ❌ GraphQL - Curva de aprendizado e tooling inconsistente

### Consequências

**Positivas:**
- ✅ Conformidade total com padrões 2026
- ✅ Streaming nativo sem workarounds (ex: Server-Sent Events improvisados)
- ✅ Validação automática via `contract_validator.py`
- ✅ Documentação auto-gerada via Swagger UI

**Negativas:**
- ⚠️ Ferramentas legacy podem não suportar OpenAPI 3.2
- ⚠️ Necessidade de atualizar geradores de código Swagger
- ⚠️ Menor número de exemplos na comunidade (versão recente)

**Dependências:**
- Backend: Atualizar `express-openapi-validator` para versão compatível
- Frontend: Axios precisa suportar streaming (`application/json-seq`)
- DevOps: Pipeline CI/CD deve validar contratos automaticamente
- Docs: Migrar Swagger UI para versão 5.x+

### Implementação
- [x] Criar `contract_validator.py` com validação OpenAPI 3.2
- [x] Atualizar `backend/package.json` com dependências corretas
- [ ] Migrar APIs existentes para novo formato
- [ ] Documentar endpoints no Swagger UI
- [ ] Treinar equipe nos novos padrões

---

## [ADR-002] Stack Tecnológico Backend
**Data:** 2026-02-06  
**Agente Responsável:** @Arquiteto  
**Status:** 🟢 Decidido

### Contexto
Definição da stack tecnológica para suportar 9 meses de desenvolvimento com 3 fases (MVP, Avançado, Biometria).

### Decisão
**Backend:**
- **Runtime:** Node.js 20+ (LTS)
- **Framework:** Express.js 4.x
- **ORM:** Prisma 5.x
- **Banco:** PostgreSQL 15+
- **Cache:** Redis 7+
- **Queue:** BullMQ (Redis-based)
- **Validação:** Zod + express-validator

**Motivo:**
- Node.js: Melhor para I/O intensivo (notificações, SSE)
- Express: Maturidade e ecossistema rico
- Prisma: Type-safe ORM com migrations robustas
- PostgreSQL: JSONB para dados semi-estruturados (histórico)
- Redis: Cache + fila processamento assíncrono

**Alternativas Consideradas:**
1. ❌ NestJS - Overhead desnecessário para escopo do projeto
2. ❌ Django (Python) - Menor performance em I/O assíncrono
3. ❌ Spring Boot (Java) - Maior complexidade de deploy

### Consequências

**Positivas:**
- ✅ Time-to-market rápido (ecossistema npm)
- ✅ Type safety com TypeScript
- ✅ Escalabilidade horizontal via Redis
- ✅ Performance excelente para APIs REST

**Negativas:**
- ⚠️ Callback hell se não usar async/await corretamente
- ⚠️ Memory leaks se streams não forem fechados
- ⚠️ Tipagem runtime limitada (vs Java)

**Dependências:**
- Infra: Provisionar PostgreSQL 15+ e Redis 7+
- DevOps: Dockerfiles otimizados para Node.js
- Monitoramento: Integrar APM (New Relic ou Datadog)

### Implementação
- [x] Criar estrutura backend/
- [x] Configurar package.json
- [ ] Configurar Prisma schema
- [ ] Implementar middleware de autenticação
- [ ] Setup Redis para cache

---

## [ADR-003] Autenticação Progressiva (SMS → Facial)
**Data:** 2026-02-06  
**Agente Responsável:** @AuthAgent  
**Status:** 🟢 Decidido

### Contexto
Sistema crítico com 4 níveis hierárquicos de acesso. Necessidade de autenticação segura e conformidade LGPD.

### Decisão
**Fase 1 (Meses 1-3):**
- SMS com código 6 dígitos (10min validade)
- Token JWT (24h validade, refresh token 7 dias)
- Rate limiting: 3 tentativas/15min

**Fase 2 (Meses 4-6):**
- Implementar reconhecimento facial (TensorFlow.js + FaceAPI)
- Fallback automático para SMS se facial falhar
- Criptografia AES-256 para dados biométricos

**Fase 3 (Meses 7-9):**
- Otimização de modelo facial
- Suporte offline (PWA com biometria local)

**Alternativas Consideradas:**
1. ❌ Apenas senha - Inseguro para equipamentos de alto valor
2. ❌ Biometria desde Fase 1 - Risco de atraso no MVP
3. ❌ OAuth2 Google - Dependência externa crítica

### Consequências

**Positivas:**
- ✅ Risco mitigado (MVP sem biometria)
- ✅ Conformidade LGPD (dados biométricos só Fase 2+)
- ✅ UX progressiva (não força facial logo de início)

**Negativas:**
- ⚠️ Custo SMS (estimado R$ 0,10/autenticação)
- ⚠️ Complexidade de migração Fase 1 → Fase 2
- ⚠️ Necessidade de dispositivos com câmera

**Dependências:**
- Backend: Integrar Twilio/Vonage para SMS
- Frontend: Implementar camera stream (getUserMedia API)
- Compliance: Termo de consentimento LGPD para biometria
- Infra: Storage seguro para templates faciais

### Implementação
**Fase 1:**
- [x] Criar tabela `tokens_sms`
- [x] Implementar geração de código 6 dígitos
- [ ] Integrar provedor SMS
- [ ] Rate limiting middleware

**Fase 2:**
- [ ] Pesquisar modelos FaceAPI
- [ ] POC reconhecimento facial
- [ ] Criptografia AES-256 para templates

---

## 📝 Como Criar um Novo ADR

1. Copie o template abaixo
2. Incremente o ID (próximo: ADR-004)
3. Preencha todos os campos
4. Adicione à tabela de índice
5. Notifique @Scrum Master para revisão

**Template:**

```markdown
## [ADR-XXX] Título da Decisão
**Data:** YYYY-MM-DD  
**Agente Responsável:** @Agente  
**Status:** 🟡 Proposto | 🟢 Decidido | 🔴 Rejeitado | ⚪ Obsoleto

### Contexto
problema ou necessidade>

### Decisão
<solução escolhida>

**Alternativas Consideradas:**
1. Alternativa 1 e motivo de rejeição
2. Alternativa 2 e motivo de rejeição

### Consequências

**Positivas:**
- Benefício 1
- Benefício 2

**Negativas:**
- Trade-off 1
- Trade-off 2

**Dependências:**
- Sistema afetado 1
- Sistema afetado 2

### Implementação
- [ ] Tarefa 1
- [ ] Tarefa 2
```

---

**Mantenedores:** @Arquiteto, @EngineeringSenior, @ScrumMaster  
**Última Revisão:** 2026-02-06
