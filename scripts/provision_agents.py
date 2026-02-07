#!/usr/bin/env python3
"""
Script de Provisionamento de Agentes Antigravity

Extrai informações dos agentes do GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md
e gera automaticamente a estrutura .agent/skills/ com SKILL.md e config.json

Uso:
    python scripts/provision_agents.py
    python scripts/provision_agents.py --guide caminho/para/guia.md
"""

import os
import re
import json
import argparse
from pathlib import Path
from typing import List, Dict, Tuple


def normalizar_nome_agente(nome: str) -> str:
    """
    Normaliza nome do agente para nome de diretório.
    
    Exemplos:
        "Product Owner (PO)" -> "product-owner"
        "Desenvolvedor Java" -> "desenvolvedor-java"
        "UI/UX Designer" -> "ui-ux-designer"
    """
    # Remove emojis e caracteres especiais
    nome = re.sub(r'[🎯📐⚙️☕🐍🧪🎨🔧🔒📊👔🏗️]', '', nome)
    
    # Remove conteúdo entre parênteses
    nome = re.sub(r'\([^)]*\)', '', nome)
    
    # Normaliza caracteres acentuados
    replacements = {
        'á': 'a', 'à': 'a', 'â': 'a', 'ã': 'a',
        'é': 'e', 'ê': 'e',
        'í': 'i',
        'ó': 'o', 'ô': 'o', 'õ': 'o',
        'ú': 'u', 'ü': 'u',
        'ç': 'c',
        '/': '-'
    }
    
    for old, new in replacements.items():
        nome = nome.replace(old, new)
    
    # Remove espaços extras e converte para minúsculas
    nome = nome.strip().lower()
    
    # Substitui espaços por hífens
    nome = re.sub(r'\s+', '-', nome)
    
    # Remove hífens duplicados
    nome = re.sub(r'-+', '-', nome)
    
    return nome


def extrair_agentes(guide_path: str) -> List[Dict[str, str]]:
    """
    Extrai informações dos agentes do guia.
    
    Returns:
        Lista de dicionários com: name, mission, responsibilities, skills, config
    """
    with open(guide_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    agents = []
    
    # Padrão para capturar agentes no formato:
    # #### 👔 Product Owner (PO)
    # **Missão:** Guardião do Contexto
    # **Responsabilidades:**
    # - Item 1
    # **Skills:**
    # - Skill 1
    # **Configuração:**
    # ```json
    # { ... }
    # ```
    
    agent_pattern = re.compile(
        r'####\s+(?:[🎯📐⚙️☕🐍🧪🎨🔧🔒📊👔🏗️]\s+)?(.+?)\n'  # Nome
        r'\*\*Missão:\*\*\s+(.+?)\n'  # Missão
        r'\n\*\*Responsabilidades:\*\*\n'  # Início responsabilidades
        r'((?:-.+?\n)+)'  # Lista de responsabilidades
        r'\n\*\*Skills:\*\*\n'  # Início skills
        r'((?:-.+?\n)+)'  # Lista de skills
        r'\n\*\*Configuração:\*\*\n'  # Início config
        r'```json\n'
        r'(.*?)\n'  # Config JSON
        r'```',
        re.DOTALL
    )
    
    matches = agent_pattern.findall(content)
    
    for name, mission, resp, skills, config in matches:
        agents.append({
            'name': name.strip(),
            'mission': mission.strip(),
            'responsibilities': resp.strip(),
            'skills': skills.strip(),
            'config': config.strip()
        })
    
    return agents


def gerar_skill_md(agent: Dict[str, str]) -> str:
    """Gera conteúdo do arquivo SKILL.md"""
    
    return f"""# 🧠 Skill: {agent['name']}

**Missão:** {agent['mission']}

---

## 📋 Responsabilidades

{agent['responsibilities']}

---

## 🛠️ Skills Técnicas

{agent['skills']}

---

## 🎯 Diretrizes de Atuação

### Consultas Obrigatórias

Sempre consulte antes de atuar:
1. `.rag/docs/RAG_STANDARDS_2026.md` - Padrões técnicos
2. `.rag/docs/ARCHITECTURE_LOG.md` - Decisões arquiteturais
3. `.rag/docs/RAG_BIBLIOGRAPHY_CORE.md` - Referências bibliográficas

### Padrões de Qualidade

- **Code Style:** Seguir PEP 8 (Python) / Google Java Style (Java) / ESLint (JS/TS)
- **Documentação:** Google Docstrings obrigatórios
- **Testes:** Cobertura mínima 80%
- **Segurança:** Validar com @SecOps antes de deploy

### Colaboração

- Registre decisões importantes no `ARCHITECTURE_LOG.md`
- Use @contract-validator para validar APIs
- Comunique-se via artefatos (task.md, implementation_plan.md)

---

**Lembre-se:** Qualidade > Velocidade. Sempre valide, documente e teste.
"""


def provision_agents(guide_path: str, output_dir: str = ".agent/skills") -> None:
    """
    Provisiona agentes extraindo do guia e gerando estrutura .agent/skills/
    
    Args:
        guide_path: Caminho para GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md
        output_dir: Diretório de saída (padrão: .agent/skills)
    """
    
    print("=" * 60)
    print("  🤖 Provisionamento de Agentes Antigravity")
    print("=" * 60)
    print()
    
    # Verifica se o guia existe
    if not os.path.exists(guide_path):
        print(f"❌ Erro: Arquivo não encontrado: {guide_path}")
        return
    
    print(f"📖 Lendo guia: {guide_path}")
    
    # Extrai agentes
    agents = extrair_agentes(guide_path)
    
    if not agents:
        print("⚠️  Nenhum agente encontrado no guia.")
        print("    Verifique se o formato do documento está correto.")
        return
    
    print(f"✓ {len(agents)} agentes encontrados\n")
    
    # Cria diretório base
    os.makedirs(output_dir, exist_ok=True)
    
    # Provisiona cada agente
    success_count = 0
    
    for agent in agents:
        nome_dir = normalizar_nome_agente(agent['name'])
        agent_dir = os.path.join(output_dir, nome_dir)
        
        print(f"📁 Provisionando: {agent['name']}")
        print(f"   → {agent_dir}/")
        
        # Cria diretório do agente
        os.makedirs(agent_dir, exist_ok=True)
        
        # 1. Gera SKILL.md
        skill_content = gerar_skill_md(agent)
        skill_path = os.path.join(agent_dir, "SKILL.md")
        
        with open(skill_path, 'w', encoding='utf-8') as f:
            f.write(skill_content)
        
        print(f"   ✓ SKILL.md criado")
        
        # 2. Gera config.json
        try:
            config_dict = json.loads(agent['config'])
            config_path = os.path.join(agent_dir, "config.json")
            
            with open(config_path, 'w', encoding='utf-8') as f:
                json.dump(config_dict, f, indent=2, ensure_ascii=False)
            
            print(f"   ✓ config.json criado")
            success_count += 1
        
        except json.JSONDecodeError as e:
            print(f"   ⚠️  Erro ao processar JSON: {e}")
            print(f"   → Verifique o formato do config no guia")
        
        print()
    
    # Relatório final
    print("=" * 60)
    print(f"✅ Provisionamento concluído!")
    print(f"   {success_count}/{len(agents)} agentes configurados com sucesso")
    print()
    print(f"📂 Estrutura criada em: {output_dir}/")
    print()
    print("🚀 Próximos passos:")
    print("   1. Revisar os arquivos SKILL.md gerados")
    print("   2. Ajustar config.json se necessário")
    print("   3. Reiniciar o Antigravity para aplicar configurações")
    print("=" * 60)


def main():
    """Função principal do script"""
    
    parser = argparse.ArgumentParser(
        description='Provisiona agentes Antigravity a partir do guia'
    )
    
    parser.add_argument(
        '--guide',
        default=os.path.join(os.getcwd(), 'GUIA_COMPLETO_AGENTES_ANTIGRAVITY v2.md'),
        help='Caminho para o guia (padrão: GUIA_COMPLETO_AGENTES_ANTIGRAVITY v2.md na raiz)'
    )
    
    parser.add_argument(
        '--output',
        default='.agent/skills',
        help='Diretório de saída (padrão: .agent/skills)'
    )
    
    parser.add_argument(
        '--test',
        action='store_true',
        help='Apenas testa extração sem criar arquivos'
    )
    
    args = parser.parse_args()
    
    if args.test:
        print("🧪 Modo de teste - apenas extração\n")
        agents = extrair_agentes(args.guide)
        
        for i, agent in enumerate(agents, 1):
            print(f"{i}. {agent['name']}")
            print(f"   Missão: {agent['mission'][:50]}...")
            print(f"   Dir: {normalizar_nome_agente(agent['name'])}")
            print()
        
        print(f"Total: {len(agents)} agentes")
    else:
        provision_agents(args.guide, args.output)


if __name__ == "__main__":
    main()
