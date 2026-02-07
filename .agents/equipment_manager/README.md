# Equipment Manager Agent

## 📋 Descrição
Agente responsável por toda a gestão do ciclo de vida dos equipamentos, desde o cadastro até a baixa patrimonial.

## 🎯 Responsabilidades

### 1. CRUD de Equipamentos
- Criar novos equipamentos com validação completa
- Atualizar informações de equipamentos existentes
- Consultar equipamentos por diversos filtros
- Inativar equipamentos (soft delete)

### 2. Validações
- **Número de Série:** Garantir unicidade no sistema
- **Valor de Aquisição:** Validar valores positivos
- **Data de Aquisição:** Validar datas não futuras
- **Localização:** Validar unidade existente e ativa

### 3. Cálculos Automáticos
- **Depreciação Linear:** Calcular valor atual baseado em vida útil
- **Valor Residual:** Estimar valor de revenda
- **Custo de Manutenção Acumulado:** Somatório de manutenções

### 4. Alertas Inteligentes
- **Manutenção Preventiva:** Alertar com base em tempo de uso
- **Equipamentos Parados:** Identificar equipamentos sem movimentação
- **Equipamentos de Alto Risco:** Monitorar equipamentos críticos

## 🔧 Funcionalidades

### Cadastro de Equipamento
```json
{
  "tipo": "Projetor",
  "numero_serie": "PROJ-2024-001",
  "marca": "Epson",
  "modelo": "PowerLite X49",
  "data_aquisicao": "2024-01-15",
  "valor_aquisicao": 3500.00,
  "localizacao_id": 1,
  "relevante": true,
  "tempo_max_alocacao": 30
}
```

### Histórico Automático
Todas as ações são registradas:
- Data e hora da ação
- Usuário responsável
- Tipo de ação (criação, atualização, movimentação)
- Dados antes e depois (para auditoria)

## 🔗 Integrações

### Dependências
- **Audit Agent:** Registra todas as operações
- **Notification Agent:** Envia alertas de manutenção

### Tabelas do Banco
- `equipamentos` - Dados principais
- `historico_equipamentos` - Auditoria completa
- `tipos_equipamento` - Tipos customizáveis

## 📊 Métricas
- Total de equipamentos por status
- Valor total do patrimônio
- Taxa de utilização média
- Equipamentos críticos (relevantes)
