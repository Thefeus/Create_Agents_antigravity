# 🤖 Provisionamento Automático de Agentes

## 📋 Visão Geral

Este documento explica como usar o `provision_agents.py` para automatizar a criação da estrutura `.agent/skills/` com base no `GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md`.

---

## 🎯 O Que o Script Faz

O `provision_agents.py` automatiza o **"Passo 3: Injeção das Habilidades"** do guia Antigravity:

1. **Escaneia** o GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md
2. **Extrai** informações dos 11 agentes (nome, missão, responsabilidades, skills, configuração)
3. **Gera** automaticamente:
   - Diretórios `.agent/skills/[agente-nome]/`
   - Arquivo `SKILL.md` (instruções do agente)
   - Arquivo `config.json` (parâmetros Gemini 3)

---

## 🚀 Como Usar

### Pré-requisitos

- Python 3.7+
- Arquivo `GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md` na raiz do projeto

### Uso Básico

```powershell
# Executar com configurações padrão
python scripts/provision_agents.py
```

### Opções Avançadas

```powershell
# Especificar guia customizado
python scripts/provision_agents.py --guide caminho/para/guia.md

# Especificar diretório de saída customizado
python scripts/provision_agents.py --output .meus_agentes/skills

# Modo de teste (apenas extrai sem criar arquivos)
python scripts/provision_agents.py --test
```

---

## 📂 Estrutura Gerada

Após executar o script, a seguinte estrutura será criada:

```
.agent/
└── skills/
    ├── product-owner/
    │   ├── SKILL.md
    │   └── config.json
    ├── arquiteto-de-software/
    │   ├── SKILL.md
    │   └── config.json
    ├── especialista-de-software/
    │   ├── SKILL.md
    │   └── config.json
    ├── engenheiro-de-software/
    │   ├── SKILL.md
    │   └── config.json
    ├── desenvolvedor-java/
    │   ├── SKILL.md
    │   └── config.json
    ├── desenvolvedor-python/
    │   ├── SKILL.md
    │   └── config.json
    ├── engenheiro-de-testes-qa/
    │   ├── SKILL.md
    │   └── config.json
    ├── ui-ux-designer/
    │   ├── SKILL.md
    │   └── config.json
    ├── devops-sre/
    │   ├── SKILL.md
    │   └── config.json
    ├── secops/
    │   ├── SKILL.md
    │   └── config.json
    └── scrum-master/
        ├── SKILL.md
        └── config.json
```

---

## 📄 Arquivos Gerados

### SKILL.md

Contém as instruções do sistema para o agente:

```markdown
# 🧠 Skill: Product Owner

**Missão:** Guardião do Contexto e da Intenção

---

## 📋 Responsabilidades
- Entender contexto macro do projeto
- Interagir com usuário via chat
- Escrever User Stories padrão INVEST
...

## 🛠️ Skills Técnicas
- Engenharia de requisitos
- Análise de impacto
...

## 🎯 Diretrizes de Atuação
...
```

### config.json

Parâmetros de configuração do Gemini 3:

```json
{
  "thinking_level": "high",
  "temperature": 1.0,
  "tools": ["filesystem", "search"],
  "persona": "Analista de Negócios Sênior"
}
```

---

## 🔧 Personalização

### Modificar Extração

Se o formato do guia mudar, ajuste o regex em `extrair_agentes()`:

```python
agent_pattern = re.compile(
    r'####\s+(?:[🎯📐⚙️]\s+)?(.+?)\n'  # Nome
    r'\*\*Missão:\*\*\s+(.+?)\n'       # Missão
    # ... resto do padrão
)
```

### Adicionar Conteúdo ao SKILL.md

Modifique a função `gerar_skill_md()`:

```python
def gerar_skill_md(agent: Dict[str, str]) -> str:
    return f"""# 🧠 Skill: {agent['name']}
    
**Missão:** {agent['mission']}

## Seu conteúdo customizado aqui
...
"""
```

---

## 🧪 Testando Antes de Provisionar

Sempre teste a extração antes de criar arquivos:

```powershell
python scripts/provision_agents.py --test
```

**Saída esperada:**
```
🧪 Modo de teste - apenas extração

1. Product Owner (PO)
   Missão: Guardião do Contexto e da Intenção...
   Dir: product-owner

2. Arquiteto de Software
   Missão: Visionário Estrutural...
   Dir: arquiteto-de-software

...

Total: 11 agentes
```

---

## ⚠️ Troubleshooting

### Problema: "Nenhum agente encontrado"

**Causa:** Formato do guia diferente do esperado

**Solução:**
1. Verifique se o guia tem seções com `#### Nome do Agente`
2. Verifique se tem `**Missão:**`, `**Responsabilidades:**`, etc.
3. Execute com `--test` para debugar extração

### Problema: "Erro ao processar JSON"

**Causa:** JSON do config.json inválido no guia

**Solução:**
1. Localize o agente com erro (mostrado no output)
2. Verifique a seção `**Configuração:**` no guia
3. Valide o JSON em um validador online

### Problema: "Arquivo não encontrado"

**Causa:** Caminho do guia incorreto

**Solução:**
```powershell
# Especifique o caminho completo
python scripts/provision_agents.py --guide "d:\Invent\GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md"
```

---

## 🔄 Workflow Completo

### 1. Provisionar Agentes
```powershell
python scripts/provision_agents.py
```

### 2. Revisar Arquivos Gerados
```powershell
# Verificar estrutura
tree .agent/skills /f

# Ver exemplo de SKILL.md
cat .agent/skills/product-owner/SKILL.md
```

### 3. Ajustar Manualmente (Opcional)
- Edite SKILL.md para adicionar contexto específico do projeto
- Ajuste config.json se necessário (ex: adicionar tools específicos)

### 4. Reiniciar Antigravity
- Feche e reabra o Antigravity
- As novas configurações serão aplicadas automaticamente

---

## 📚 Referências

- [GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md](file:///d:/Invent/GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md) - Fonte dos agentes
- [Seção 7: Guia Google Antigravity](file:///d:/Invent/GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md#7-guia-de-implementação-google-antigravity) - Estrutura manual

---

## ✅ Checklist de Verificação

Após provisionar, verifique:

- [ ] Todos os 11 agentes foram criados
- [ ] Cada agente tem SKILL.md e config.json
- [ ] Arquivos JSON são válidos (sem erros de sintaxe)
- [ ] SKILL.md contém missão, responsabilidades e skills
- [ ] Diretórios estão nomeados corretamente (sem espaços, minúsculas)

---

**Pronto!** Seus agentes estão provisionados e prontos para uso no Antigravity! 🎉
