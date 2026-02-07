# Notification Agent

## 📋 Descrição
Agente responsável por gerenciar notificações multicanal com roteamento inteligente, fallback automático e tracking de entrega.

## 🎯 Responsabilidades

### 1. Entrega Multicanal
- **SMS:** Notificações urgentes e autenticação
- **WhatsApp:** Notificações importantes + confirmações
- **Push:** Notificações em tempo real no app
- **Email:** Notificações detalhadas e relatórios

### 2. Roteamento Inteligente
- Escolha automática do canal baseado em urgência
- Preferências do usuário respeitadas
- Horário comercial vs não-comercial
- Disponibilidade de cada canal

### 3. Fallback Automático
- Se SMS falhar → tenta WhatsApp
- Se Push falhar → envia Email
- Retry automático com delay configurável
- Máximo de 3 tentativas por canal

### 4. Tracking de Entrega
- Status: pendente, enviado, entregue, lido, falhado
- Tempo de entrega registrado
- Taxa de abertura (email e push)
- Histórico completo de entregas

## 🔧 Funcionalidades

### Estrutura de Notificação
```json
{
  "id": "notif_123456",
  "tipo": "solicitacao_aprovada",
  "destinatario_id": 789,
  "canais": ["push", "sms"],
  "urgencia": "alta",
  "titulo": "Solicitação Aprovada",
  "mensagem": "Seu equipamento Projetor Epson foi aprovado. Retirar até 15/02.",
  "dados_adicionais": {
    "equipamento_id": 123,
    "solicitacao_id": 456,
    "data_limite": "2026-02-15"
  },
  "agendamento": null,
  "created_at": "2026-02-10T14:30:00Z"
}
```

### Tipos de Notificação

| Tipo | Canais Padrão | Urgência | Template |
|------|---------------|----------|----------|
| `solicitacao_aprovada` | Push + SMS | Alta | `templates/solicitacao_aprovada.html` |
| `solicitacao_rejeitada` | Push + Email | Normal | `templates/solicitacao_rejeitada.html` |
| `aprovacao_pendente` | Push + Email | Alta | `templates/aprovacao_pendente.html` |
| `equipamento_vencendo` | Push | Normal | `templates/vencimento_proximo.html` |
| `equipamento_vencido` | SMS + Push | Crítica | `templates/vencimento_ultrapassado.html` |
| `manutencao_concluida` | Push | Baixa | `templates/manutencao_retorno.html` |
| `transferencia_unidade` | Email + SMS | Alta | `templates/transferencia.html` |
| `conflito_solicitacao` | Email + Push | Alta | `templates/conflito.html` |

### Templates Dinâmicos
```javascript
// Template SMS (160 caracteres)
const templateSMS = {
  solicitacao_aprovada: "✓ Aprovado: {{equipamento}} até {{data}}. Retirar em {{unidade}}."
};

// Template WhatsApp (enriquecido)
const templateWhatsApp = {
  solicitacao_aprovada: `
🎉 *Solicitação Aprovada!*

Equipamento: {{equipamento}}
Período: {{data_inicio}} até {{data_fim}}
Local de Retirada: {{unidade}}

Apresente este código: {{codigo_retirada}}

[Ver Detalhes]({{link_app}})
  `
};

// Template Email (HTML completo)
const templateEmail = `
<!DOCTYPE html>
<html>
  <head>...</head>
  <body>
    <h1>Solicitação Aprovada</h1>
    <p>Olá {{nome_usuario}},</p>
    <p>Sua solicitação do equipamento <strong>{{equipamento}}</strong> foi aprovada!</p>
    ...
  </body>
</html>
`;
```

## 🔄 Fluxos

### Fluxo 1: Envio Simples
```
Evento Trigger → Notification Agent
    ↓
Identifica Tipo de Notificação
    ↓
Seleciona Canais (por urgência)
    ↓
Renderiza Templates com Dados
    ↓
Envia em Paralelo (todos os canais)
    ↓
Registra Status de Cada Canal
    ↓
Audit Agent (log de envio)
```

### Fluxo 2: Com Fallback
```
Envio SMS → Falha
    ↓
Aguarda 5 minutos (retry_delay)
    ↓
Tenta Novamente (tentativa 2)
    ↓
Falha Novamente
    ↓
Fallback para WhatsApp
    ↓
WhatsApp Entregue com Sucesso
    ↓
Atualiza Status: "entregue_via_fallback"
```

### Fluxo 3: Notificação Agendada
```
Criação de Notificação com agendamento
    ↓
Notification Agent → Armazena no Redis
    ↓
Scheduler (job diário) → Verifica pendentes
    ↓
Horário Atingido → Trigger de Envio
    ↓
(Segue fluxo de envio normal)
```

## 🧠 Roteamento Inteligente

### Algoritmo de Seleção de Canal
```javascript
function selecionarCanais(notificacao, usuario) {
  const canais = [];
  const { urgencia, tipo } = notificacao;
  const { preferencias, horario_atual } = usuario;
  
  // Urgência Crítica: SMS obrigatório
  if (urgencia === 'critica') {
    canais.push('sms');
  }
  
  // Urgência Alta: SMS ou WhatsApp
  if (urgencia === 'alta') {
    if (usuario.whatsapp_ativo) {
      canais.push('whatsapp');
    } else {
      canais.push('sms');
    }
  }
  
  // Push sempre incluído (se app instalado)
  if (usuario.app_instalado) {
    canais.push('push');
  }
  
  // Email para notificações detalhadas
  if (['aprovacao_pendente', 'transferencia_unidade'].includes(tipo)) {
    canais.push('email');
  }
  
  // Respeita preferências do usuário
  return canais.filter(c => !preferencias.canais_bloqueados.includes(c));
}
```

### Horário Inteligente
```javascript
function respeitarHorarioComercial(notificacao) {
  const hora = new Date().getHours();
  const { urgencia } = notificacao;
  
  // Urgência crítica: envia a qualquer hora
  if (urgencia === 'critica') return true;
  
  // Horário comercial: 8h-18h
  if (hora >= 8 && hora < 18) return true;
  
  // Fora do horário: agenda para próximo dia útil às 9h
  const proximoDiaUtil = calcularProximoDiaUtil();
  proximoDiaUtil.setHours(9, 0, 0, 0);
  
  notificacao.agendamento = proximoDiaUtil;
  return false;
}
```

## 📊 Configuração de Batch

### Envio em Lote
Para evitar sobrecarga de APIs externas:

```javascript
const batchConfig = {
  enabled: true,
  batch_size: 100,
  batch_interval_seconds: 60,
  prioriza_urgentes: true
};

// Exemplo de processamento
async function processarBatch() {
  const pendentes = await getNnotificacoesPendentes(100);
  
  // Separa por urgência
  const criticas = pendentes.filter(n => n.urgencia === 'critica');
  const normais = pendentes.filter(n => n.urgencia !== 'critica');
  
  // Processa críticas primeiro
  await Promise.all(criticas.map(n => enviar(n)));
  
  // Processa normais em batch
  await enviarBatch(normais);
}
```

## 🔗 Integrações Externas

### APIs de Terceiros
- **Twilio:** SMS
- **WhatsApp Business API:** WhatsApp
- **Firebase Cloud Messaging:** Push notifications
- **SendGrid:** Email transacional

### Configuração de Credenciais
```json
{
  "sms_provider": "twilio",
  "sms_credentials": {
    "account_sid": "env:TWILIO_ACCOUNT_SID",
    "auth_token": "env:TWILIO_AUTH_TOKEN",
    "from_number": "+5511999999999"
  },
  "whatsapp_provider": "twilio",
  "whatsapp_credentials": {
    "from_number": "whatsapp:+5511888888888"
  },
  "push_provider": "fcm",
  "push_credentials": {
    "server_key": "env:FCM_SERVER_KEY"
  },
  "email_provider": "sendgrid",
  "email_credentials": {
    "api_key": "env:SENDGRID_API_KEY",
    "from_email": "noreply@sistema.com"
  }
}
```

## 🔗 Dependências

### Integrações Internas
- **Audit Agent:** Registrar todos os envios

### Tabelas do Banco
- `notificacoes` - Todas as notificações criadas
- `templates_notificacao` - Templates customizáveis
- `historico_envios` - Log de entregas por canal
- `preferencias_usuario` - Preferências de notificação

## 📊 Métricas
- Taxa de entrega por canal (SMS, WhatsApp, Push, Email)
- Tempo médio de entrega
- Taxa de abertura (email e push)
- Taxa de fallback (quantas precisaram de retry)
- Custo por canal (SMS é pago)
- Notificações por tipo (top 10)
- Usuários com preferências bloqueadas
