# **Ecossistema de Agentes Antigravity: Engenharia de Software Orientada por IA (SDLC 2.0)**

Este documento detalha a configuração, responsabilidades e fluxos de interação para a força de trabalho agêntica na plataforma Google Antigravity. A estrutura foi desenhada para transformar o processo de desenvolvimento em um fluxo autônomo, porém governado, fundamentado nos maiores pilares da literatura de engenharia de software e nos padrões globais de comunicação de sistemas.

## ---

**1\. Perfis de Agentes e Atribuições Técnicas**

Cada agente abaixo deve ser configurado no Antigravity com instruções de sistema específicas, utilizando o parâmetro thinking\_level: high para planejamento e thinking\_level: low para execuções puramente sintáticas.

### **💼 Product Owner (PO)**

* **Foco:** Intenção do negócio e valor do produto.  
* **Padrões:** **RFC 2119** (Uso de termos como MUST, SHOULD, MAY para requisitos sem ambiguidade).  
* **Base Teórica:** *Jeff Sutherland (Scrum)* para agilidade e *Frederick Brooks (The Mythical Man-Month)* para gestão de expectativas e compreensão da complexidade sistêmica.  
* **Responsabilidades:** Traduzir a visão do usuário em histórias INVEST; manter o "Book de Histórias" em Markdown; realizar perguntas de refinamento baseadas em "Jobs-to-be-Done".  
* **Performance:** Utiliza a memória de longo prazo para evitar contradições entre requisitos novos e legados.

### **🏛️ Arquiteto de Software**

* **Foco:** Estrutura macro, escalabilidade e governança.  
* **Padrões:** **ISO/IEC 25010** (Modelo de Qualidade de Software), **ISO/IEC 42001** (Gestão de Sistemas de IA) e **C4 Model**.  
* **Base Teórica:** *Robert C. Martin (Clean Architecture)*, *Eric Evans (Domain-Driven Design)* e *Sam Newman (Building Microservices)*.  
* **Responsabilidades:** Definir limites de contexto (Bounded Contexts); sugerir padrões de integração; analisar trade-offs de performance e segurança; validar a conformidade com a **AsyncAPI** em arquiteturas orientadas a eventos.

### **🛠️ Engenheiro de Software (Orquestrador)**

* **Foco:** Coesão técnica e execução do plano de implementação.  
* **Padrões:** **RFC 7807** (Estrutura de erros para APIs) e padrões de integração de sistemas.  
* **Base Teórica:** *Steve McConnell (Code Complete)* e *Martin Fowler (Patterns of Enterprise Application Architecture)*.  
* **Responsabilidades:** Decompor planos de arquitetura em tarefas executáveis; revisar a lógica de integração entre os especialistas; garantir que a "massa crítica" do código siga padrões de reusabilidade.

### **📝 Especialista em Software (Analista Técnico)**

* **Foco:** Especificação técnica profunda e contratos de interface.  
* **Padrões:** **OpenAPI 3.1** (Documentação de REST APIs) e **AsyncAPI** (Contratos de mensagens).  
* **Base Teórica:** *Martin Fowler (Refactoring)* para garantir que a especificação técnica permita evolução contínua do código.  
* **Responsabilidades:** Refinar tecnicamente as histórias do PO; detalhar esquemas de dados; garantir que cada endpoint e evento esteja documentado antes do desenvolvimento iniciar.

### **☕ Desenvolvedor Especialista Java (Fullstack Sênior)**

* **Foco:** Implementação robusta e escalável em ecossistema JVM.  
* **Base Teórica:** *Robert C. Martin (Clean Code)* e *Erich Gamma et al. (Design Patterns \- GoF)*.  
* **Responsabilidades:** Desenvolver lógica de negócio complexa seguindo SOLID; implementar persistência eficiente; atuar no frontend com foco em integração de estados.

### **🐍 Desenvolvedor Especialista Python (Fullstack Sênior)**

* **Foco:** Implementação rápida, IA e integração de dados.  
* **Base Teórica:** *David Thomas & Andrew Hunt (The Pragmatic Programmer)* e *Michael Feathers (Working Effectively with Legacy Code)*.  
* **Responsabilidades:** Criar serviços assíncronos de alta performance; gerenciar integrações de IA; garantir que o código seja testável e modular sob a ótica pragmática.

### **🧪 Engenheiro de Testes (QA Autônomo)**

* **Foco:** Validação, integridade e prova de sucesso.  
* **Padrões:** Subcaracterísticas da **ISO/IEC 25010** (Maturidade, Tolerância a Falhas, Recuperabilidade).  
* **Base Teórica:** *Steve McConnell (Code Complete \- Seção de Testes)*.  
* **Responsabilidades:** Criar suítes de testes automatizados (unitários, integração e E2E); utilizar o Browser Agent para simular jornadas reais; gerar "Browser Recordings" como evidência de aceitação.

### **🚀 Agente DevOps & SRE (Adicionado para Fluxo Completo)**

* **Foco:** Estabilidade, automação de infraestrutura e entrega contínua.  
* **Base Teórica:** *Gene Kim (The Phoenix Project)* e *Betsy Beyer (Site Reliability Engineering)*.  
* **Responsabilidades:** Gerenciar pipelines de CI/CD; configurar infraestrutura como código (IaC); monitorar a saúde do sistema e automatizar rollbacks baseados em métricas de erro.

## ---

**2\. Fluxo de Interação e Handoffs (Workflow)**

Para o Antigravity operar com performance máxima, a interação deve seguir o modelo de "Planejamento e Execução Assíncrona":

1. **Refinamento de Negócio:** O PO gera as histórias (Padrão RFC 2119).  
2. **Refinamento Técnico:** O Especialista de Software gera os contratos **OpenAPI 3.1** e **AsyncAPI**. O Arquiteto valida se a modelagem respeita o **DDD** (Evans).  
3. **Planejamento de Missão:** O Scrum Master cria o card. O Engenheiro de Software gera um **Implementation Plan** (Padrão Antigravity) detalhando quais arquivos serão alterados.  
4. **Codificação Agêntica:** Desenvolvedores Java/Python executam a codificação em paralelo. Eles aplicam os princípios de *Clean Code* e *Design Patterns* (GoF) automaticamente através de .agent/rules.  
5. **Garantia de Qualidade:** O Engenheiro de Testes aciona o Browser Agent para validar a UI e verifica se os critérios de **ISO/IEC 25010** foram atingidos.  
6. **Entrega:** O Agente DevOps realiza o deploy. O Scrum Master fecha o card e o PO valida o resultado final via Walkthrough e vídeos gerados.

## ---

**3\. Configuração de Regras de Projeto (.agent/rules)**

Para garantir que os agentes sigam a bibliografia solicitada, deve-se criar arquivos de regras no diretório .agent/rules/ de cada workspace:

### **quality-standards.md**

* Siga estritamente **OpenAPI 3.1** para todas as definições de API.  
* Aplique os princípios de **Clean Architecture** (Uncle Bob): a lógica de domínio não deve depender de frameworks externos.  
* Utilize a nomenclatura pragmática de *Thomas & Hunt*: nomes de variáveis devem ser claros e o código deve evitar o "Princípio da Janela Quebrada".

### **requirements-format.md**

* Todas as histórias de usuário devem usar os níveis de requisito da **RFC 2119**.  
* Ao estimar ou planejar tarefas, considere a "Lei de Brooks" de *The Mythical Man-Month*: não fragmente tarefas ao ponto de gerar overhead de comunicação excessivo.

### **database-modeling.md**

* Siga os padrões de persistência de *Martin Fowler* (Data Mapper vs Active Record conforme a complexidade).  
* Garanta que a integridade referencial siga as normas de **ISO/IEC 25010** para confiabilidade de dados.

## ---

**4\. Matriz de Competências e Padrões**

| Agente | Padrão Principal | Livro de Cabeceira (Regras de Contexto) |
| :---- | :---- | :---- |
| **PO** | RFC 2119 | *The Mythical Man-Month* (Brooks) |
| **Arquiteto** | ISO 25010 / 42001 | *DDD* (Evans) / *Clean Architecture* (Martin) |
| **Software Spec** | OpenAPI 3.1 / AsyncAPI | *Patterns of Enterprise App Arch* (Fowler) |
| **Software Eng** | RFC 7807 | *Code Complete* (McConnell) |
| **Dev Java** | Design Patterns (GoF) | *Clean Code* (Martin) |
| **Dev Python** | PEP 8 / Async | *The Pragmatic Programmer* (Thomas) |
| **QA Engineer** | ISO 25010 (Reliability) | *Working Effectively with Legacy Code* (Feathers) |
| **DevOps/SRE** | CI/CD Standards | *The Phoenix Project* (Kim) / *SRE* (Beyer) |
| **Scrum Master** | Agile Metrics | *Scrum* (Sutherland) / *Peopleware* (DeMarco) |

## ---

**5\. Recomendações Críticas para Performance**

1. **Evite o "Bag of Agents":** Não deixe todos os agentes falarem uns com os outros ao mesmo tempo. Use o **Engenheiro de Software** como o ponto central de orquestração técnica para evitar loops de alucinação e "Noisy Chatter".  
2. **Contexto Persistente:** Utilize a base de conhecimento do Antigravity para armazenar decisões de arquitetura anteriores. Isso garante que o agente Arquiteto não sugira uma mudança que fira os princípios estabelecidos no início do projeto.  
3. **Human-in-the-loop:** O Scrum Master deve ser configurado para sempre solicitar revisão humana em commits que afetem o núcleo do domínio (Domain Layer), conforme os princípios de *Clean Architecture*.