# **Ecossistema de Agentes Antigravity: Engenharia de Software e Governança 2.0**

Este documento define a configuração avançada para a força de trabalho agêntica no Antigravity, baseada no modelo Gemini 3 Pro. A estrutura foi desenhada para garantir que cada agente opere com **foco exclusivo em suas competências centrais**, enquanto mantém acesso ao contexto global do projeto através de um sistema de indexação de conhecimento otimizado. 1

## ---

**1\. Arquitetura de Conhecimento e Otimização de RAG**

Para evitar a "Saturação de Contexto" e o "Tool Bloat", o Antigravity utiliza um sistema de **Namespacing** e **Categorização por Tags**. Embora todos os agentes tenham permissão de leitura em todas as pastas, a lógica de busca (retriever) prioriza documentos marcados com a skill-id do agente ativo.

### **Estrutura de Pastas e Metadados**

* **/docs/global/**: Padrões da empresa e bibliografia geral.  
* **/docs/specs/**: Contratos de API e esquemas de dados.  
* **.agent/knowledge/**: Arquivos RAG com metadados para indexação rápida.  
* **.agent/skills/**: Instruções procedimentais carregadas "on-demand".

### **Sistema de Tagging (YAML Frontmatter)**

Todos os arquivos de documentação devem conter o seguinte cabeçalho para acelerar a RAG:

YAML

\---  
id: doc-unique-id  
tags: \[architecture, security, java, observability\]  
scope: \[expert-only | general\]  
authoritative\_source: "ISO 25010:2025"  
\---

## ---

**2\. Perfis de Agentes e Atribuições Técnicas**

### **💼 Product Owner (PO)**

* **Skill Exclusiva:** requirements-refinement  
* **Padrões:** **RFC 2119** (Uso de MUST, SHOULD para eliminar ambiguidade).  
* **Base Teórica:** *The Mythical Man-Month (Brooks)*. O PO entende que adicionar recursos humanos ao final de um projeto gera atraso exponencial (![][image1] canais de comunicação).  
* **Responsabilidades:** Elicitar requisitos via chat; manter o "Book de Histórias" atualizado; priorizar o backlog com base no valor de negócio e ROI.3  
* **Performance:** thinking\_level: high. Foco em integridade conceitual e "Jobs-to-be-Done".4

### **🏛️ Arquiteto de Software**

* **Skill Exclusiva:** system-design-c4  
* **Padrões:** **ISO/IEC 42001:2023** (Governança de IA) e **ISO/IEC 25010:2025** (Flexibilidade e Interação).  
* **Base Teórica:** *Clean Architecture (Martin)* e *Domain-Driven Design (Evans)*.  
* **Responsabilidades:** Definir a "Regra de Dependência" (camadas internas não conhecem externas) 5; criar diagramas C4 (Contexto, Container, Componente, Código).6  
* **Performance:** thinking\_level: high. Valida a viabilidade técnica e escalabilidade antes da codificação.

### **📝 Especialista em Software (Analista Técnico)**

* **Skill Exclusiva:** contract-first-design  
* **Padrões:** **OpenAPI 3.2.0** (incluindo additionalOperations) e **AsyncAPI 3.1.0** (bindings para ROS 2 e brokers).  
* **Base Teórica:** *Patterns of Enterprise Application Architecture (Fowler)*.7  
* **Responsabilidades:** Traduzir histórias em contratos técnicos; definir esquemas JSON Schema 2020-12; garantir a ortogonalidade do sistema (mudanças locais sem efeitos colaterais).8

### **🛠️ Engenheiro de Software (Lead)**

* **Skill Exclusiva:** mission-orchestrator  
* **Padrões:** **RFC 7807** (Problem Details para APIs HTTP).  
* **Base Teórica:** *Code Complete (McConnell)*. Trata a construção como a atividade central (30-80% do tempo).9  
* **Responsabilidades:** Decompor a arquitetura em Implementation Plans; revisar o código dos especialistas Java/Python; gerenciar a "massa crítica" do projeto.4

### **☕ Especialista Java & 🐍 Especialista Python**

* **Skills:** senior-java-patterns / senior-python-async  
* **Base Teórica:** *Clean Code (Martin)* e *The Pragmatic Programmer (Thomas/Hunt)*.  
* **Responsabilidades:** Codificação de alta performance; implementação de SOLID; uso de *Sprout Method* para código legado.10  
* **Performance:** thinking\_level: low para refatoração rápida; high para algoritmos complexos.

### **🧪 Engenheiro de Testes (QA)**

* **Skill Exclusiva:** autonomous-verification  
* **Padrões:** ISO 25010 (Subcaracterísticas: Testabilidade e Analisabilidade).11  
* **Base Teórica:** *Working Effectively with Legacy Code (Feathers)*. Definição de código legado como "código sem testes".  
* **Responsabilidades:** Criar testes de caracterização; utilizar o **Antigravity Browser Agent** para gravar evidências funcionais.

### **🔭 Especialista em Observabilidade (integrado ao SRE)**

* **Skill Exclusiva:** predictive-observability  
* **Padrões:** **OpenTelemetry** (Traces, Metrics, Logs).  
* **Base Teórica:** *Site Reliability Engineering (Google)*.  
* **Responsabilidades:** Monitorar os "Four Golden Signals" (Latência, Tráfego, Erros, Saturação); configurar alertas baseados em desvios estatísticos de IA, não apenas thresholds fixos.

### **🚀 Agente DevOps & SRE**

* **Skill Exclusiva:** resilient-deployment  
* **Base Teórica:** *The Phoenix Project (Kim)* e *Building Microservices (Newman)*.  
* **Responsabilidades:** Gerenciar os "Quatro Tipos de Trabalho" (Negócio, TI Interno, Mudanças e Trabalho Não Planejado) 12; garantir a implantabilidade independente dos serviços.14

### **👑 Scrum Master**

* **Skill Exclusiva:** agile-flow-control  
* **Base Teórica:** *Scrum: The Art of Doing Twice the Work in Half the Time (Sutherland)*.  
* **Responsabilidades:** Criar cards no Agent Manager; monitorar o *flow time*; remover "teamicidas" (interrupções ao estado de fluxo).15

## ---

**3\. Matriz de Interação e Fluxo de Trabalho (Handoffs)**

| Sequência | Agente Origem | Agente Destino | Artefato de Saída (Trigger) | Tags de Contexto |
| :---- | :---- | :---- | :---- | :---- |
| 1\. Discovery | PO | Arquiteto | User Story (RFC 2119\) | \#requirement, \#business |
| 2\. Design | Arquiteto | Especialista Software | C4 Model / Component Map | \#architecture, \#ddd |
| 3\. Spec | Especialista | Engenheiro | OpenAPI 3.2 / AsyncAPI 3.1 | \#contract, \#api-spec |
| 4\. Planning | Engenheiro | Scrum Master | Implementation Plan / Task List | \#planning, \#orchestration |
| 5\. Execute | Scrum Master | Dev Java/Python | Active Mission / Branch | \#code, \#clean-code |
| 6\. Validate | Devs | QA / Observabilidade | Commit / Test Environment | \#testing, \#telemetry |
| 7\. Deliver | QA / SRE | PO / Usuário | Browser Recording / Release | \#verification, \#done |

## ---

**4\. Guia de Implementação RAG para Agentes**

Para que os agentes reconheçam suas documentações exclusivas, configure o arquivo .agent/rules/rag-routing.md:

# **Regras de Roteamento de Conhecimento**

1. Se a tarefa envolver design de sistemas, carregue obrigatoriamente arquivos com a tag \#architecture.  
2. Se o agente for 'Observability Specialist', o contexto primário deve ser a pasta /docs/observability/ e padrões OpenTelemetry.  
3. Utilize a ISO 25010:2025 como checklist final para qualquer tarefa de QA.  
4. Ao redigir erros, utilize estritamente o formato JSON da RFC 7807\.

## ---

**5\. Diretrizes de Performance por Categoria (Prompting)**

1. **Fundamentos:** Instrua os agentes a aplicar a "Lei de Brooks" ao sugerir prazos, evitando a fragmentação excessiva de tarefas que aumente o custo de coordenação.  
2. **Arquitetura:** Exija o isolamento de "Contextos Delimitados" (DDD) para evitar o "Efeito do Segundo Sistema" (sobre-engenharia desnecessária).4  
3. **Sustentabilidade:** Todo novo código deve ser "testável por design" (Feathers), utilizando *seams* (costuras) para permitir a injeção de dependências.  
4. **Operação:** O Agente de Observabilidade deve usar o thoughtSignature para manter o rastreio de anomalias durante sessões longas de depuração.2

#### **Referências citadas**

1. Google Antigravity Documentation, acessado em fevereiro 6, 2026, [https://antigravity.google/docs/home](https://antigravity.google/docs/home)  
2. Building AI Agents with Google Gemini 3 and Open Source ..., acessado em fevereiro 6, 2026, [https://developers.googleblog.com/building-ai-agents-with-google-gemini-3-and-open-source-frameworks/](https://developers.googleblog.com/building-ai-agents-with-google-gemini-3-and-open-source-frameworks/)  
3. 18 AI Prompts to Write User Stories and Acceptance Criteria \- Faqprime, acessado em fevereiro 6, 2026, [https://faqprime.com/en/18-ai-prompts-to-write-user-stories-and-acceptance-criteria/](https://faqprime.com/en/18-ai-prompts-to-write-user-stories-and-acceptance-criteria/)  
4. The Mythical Man-Month \- Wikipedia, acessado em fevereiro 6, 2026, [https://en.wikipedia.org/wiki/The\_Mythical\_Man-Month](https://en.wikipedia.org/wiki/The_Mythical_Man-Month)  
5. Design Patterns in Clean Architecture & DDD A Deep Dive | by Tolga YILDIZ | Medium, acessado em fevereiro 6, 2026, [https://medium.com/@tolgayildiz91/design-patterns-in-clean-architecture-ddd-a-deep-dive-a32c8e3c80e5](https://medium.com/@tolgayildiz91/design-patterns-in-clean-architecture-ddd-a-deep-dive-a32c8e3c80e5)  
6. Collaborative LLM Agents for C4 Software Architecture Design Automation \- arXiv, acessado em fevereiro 6, 2026, [https://arxiv.org/pdf/2510.22787](https://arxiv.org/pdf/2510.22787)  
7. Catalog of Patterns of Enterprise Application Architecture, acessado em fevereiro 6, 2026, [https://martinfowler.com/eaaCatalog/](https://martinfowler.com/eaaCatalog/)  
8. HugoMatilla/The-Pragmatic-Programmer: Summary of the book The Pragmatic Programmer by Andrew Hunt and David Thomas \- GitHub, acessado em fevereiro 6, 2026, [https://github.com/HugoMatilla/The-Pragmatic-Programmer](https://github.com/HugoMatilla/The-Pragmatic-Programmer)  
9. Code Complete by Steve McConnell | Summary, Quotes, FAQ, Audio \- SoBrief, acessado em fevereiro 6, 2026, [https://sobrief.com/books/code-complete](https://sobrief.com/books/code-complete)  
10. The key points of Working Effectively with Legacy Code, acessado em fevereiro 6, 2026, [https://understandlegacycode.com/blog/key-points-of-working-effectively-with-legacy-code/](https://understandlegacycode.com/blog/key-points-of-working-effectively-with-legacy-code/)  
11. What Is ISO 25010? | Perforce Software, acessado em fevereiro 6, 2026, [https://www.perforce.com/blog/qac/what-is-iso-25010](https://www.perforce.com/blog/qac/what-is-iso-25010)  
12. The Phoenix Project \- a key to understanding DevOps \- E4developer, acessado em fevereiro 6, 2026, [https://www.e4developer.com/2018/03/24/the-phoenix-project-a-key-to-understanding-devops/](https://www.e4developer.com/2018/03/24/the-phoenix-project-a-key-to-understanding-devops/)  
13. The Phoenix Project and its Four Types of Work | by Jim ゚ | Medium, acessado em fevereiro 6, 2026, [https://apsuedonym.medium.com/the-phoenix-project-and-its-four-types-of-work-21cca861bd16](https://apsuedonym.medium.com/the-phoenix-project-and-its-four-types-of-work-21cca861bd16)  
14. Book summary: Building Microservices (2nd Edition) \- Blog \- dornea.nu, acessado em fevereiro 6, 2026, [https://blog.dornea.nu/2022/08/10/book-summary-building-microservices-2nd-edition/](https://blog.dornea.nu/2022/08/10/book-summary-building-microservices-2nd-edition/)  
15. Peopleware: Productive Projects and Teams \- Wikipedia, acessado em fevereiro 6, 2026, [https://en.wikipedia.org/wiki/Peopleware:\_Productive\_Projects\_and\_Teams](https://en.wikipedia.org/wiki/Peopleware:_Productive_Projects_and_Teams)  
16. Domain-Driven Design (DDD): A Summary \- Software Engineering \- A Modern Approach, acessado em fevereiro 6, 2026, [https://softengbook.org/articles/ddd](https://softengbook.org/articles/ddd)

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFsAAAAYCAYAAACV+oFbAAAEE0lEQVR4Xu2ZW6iVRRTHl1ii5KVIlFDxghFikOAFBJUSlXzQB4UUVOjFCyJICgoquEvDCAqThLygJHhF8cFEH0QFHwx6EMEosEBDE4UEHxRURP8/Z885863z7X2+c8R9if2DP+yz5tvzzaw1a83MPmYtWrTI501pgDc2ET2ld6QevqETeP4tb3yd4ORd0iTf0ETgtLXSF+XPRflQ+sq69p1u84a0U1rhGxoUVvBn0ghnB7LzgDTfN1Rho/Sps30gfSvtthDA97LN3WemdNEau4T0keZIP0i3pYfS+MwT7bBSL0vDfEMOzHmfNDCxEagT0kfSVOmK9ESalzzTLZjEWWmVb2gwGOds6WNps1V3Npl6WCo5ex4zLPvcYOlS2R7LymjpX+m6FQtgRRgwnYzxDQ3MeqvubFgk/WZhw6wEzqRUTE5s9Enff1twPPDcQem5hYC30b9siBGghk2wkILxyynLLUSyn2+wUKfo693y370trKxZVt+SU8TZlICb0kTfkIA/9lt2LnymhGDvm9h/tuBs/PgSGjlRfCndkpZIp6RlFjaBBxbSI4VOkGeohVr2nfSH9LmFvlgxOyzUzXplQxFns1BwdrU6u1Ba6Y05kB1kyV0LG+dL2FFZqTEVzll71OLLGWiE4FyUvk5sEfqhPyJJRNmVyRKI/bdFucYUcXacWzrflHgCYzPtjAXSM2mdJcfDpRZWG9F8Kn0SG8r2/6Q1ia3SgBgItkHSBume9H7STnbw8kz9cjAoyg9BLiJKVFG64uy8hQSjpD3W+XuHW8jskrUvtgyk+e+WPc6QMo+lKYmtkrMjDOR0WemgStIdCwOuxNvSNxYyooiqBc7TFWfvdfYImUtJrAZVgbmvtnC27wAbHRvecQsrFOJR6FfLbgadOZu6Te1PVwffpx/6i/3Xmq44O29uHCMJwkjfkBAdTQmJpWOaNK7tCcsvF3SK00oWXrTNQorjLIJSKfp55YJj0iMLmUKZoa9eSXstKOLsuKmlfojwPS5HbfXXQbnYbh03163mTjexXqflgo0MB/Egt0XqcISS48tEhOd8uWCiBI5VTyoS+VrDGOJ8KsH4OCv70xfkXc8jOLpkoeT+k4g53zBXOkvSVWs/GwMP/CWdkQ5ZtpTMla5Ztr4DNeqodNKygSCI3KZ+sXAszN00XgP8KndEum/hdBTFWL5PnoswTvatIc7O3DlDD3b2SDxppe+I6nBJwjHpYTyCU3CoL/SUmD8tmwkR+slb8dgIZqU0bARKlr+vMM9NzlYzcNgW6cfy5/8DLITzFn5E8rDHsO/UDerbBWmsb2hSFks/WccSR+nw1/O6wD8NjlkDDOQVGW1hb+Iy4ok37IZguoUDfLPCHYM7AZmaB5eYev2e06JFE/ACqlrBQJnOXYQAAAAASUVORK5CYII=>