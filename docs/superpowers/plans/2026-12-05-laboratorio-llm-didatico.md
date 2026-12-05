# Laboratório LLM Didático Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Criar e publicar um laboratório mínimo, gratuito e autocontido para ensinar os fundamentos de uso de LLMs.

**Architecture:** Um módulo Python puro separa construção de prompt, simulação de resposta e interface de linha de comando. Um teste `unittest` fixa o comportamento; documentação Markdown e um runbook HTML explicam e conduzem o aprendizado sem depender da execução de um modelo real.

**Tech Stack:** Python 3.10+, biblioteca padrão, HTML5 e CSS3.

**Spec:** `docs/superpowers/specs/2026-12-05-laboratorio-llm-didatico-design.md`

## Global Constraints

- Escrever todo o conteúdo textual em português do Brasil.
- Usar apenas Python 3.10+ e sua biblioteca padrão.
- Não incluir credenciais reais nem chamar APIs externas.
- Manter o HTML autocontido e utilizável como arquivo local.
- Inspecionar o remoto antes de publicar em `origin/main`.

## Review Focus

- Pergunta vazia deve ser rejeitada com mensagem compreensível.
- Espaços ao redor da pergunta não devem contaminar o prompt.
- A resposta precisa se identificar inequivocamente como simulação.
- Execução sem argumentos deve usar a pergunta didática padrão.
- O repositório não pode incluir `.env`, caches Python ou segredos.

---

### Task 1: Exemplo Python testado

**Files:**
- Create: `tests/test_exemplo_llm.py`
- Create: `src/__init__.py`
- Create: `src/exemplo_llm.py`

**Interfaces:**
- Consumes: texto de pergunta pela função ou linha de comando.
- Produces: `construir_prompt(pergunta: str) -> str`, `simular_resposta(prompt: str) -> str` e `main(argv: list[str] | None = None) -> int`.

- [ ] **Step 1: Escrever testes inicialmente falhos**

Cobrir prompt válido e normalizado, pergunta vazia, identificação da simulação e execução sem argumentos.

- [ ] **Step 2: Confirmar a falha**

Run: `python3 -m unittest discover -s tests -v`
Expected: FAIL por módulo ou funções ainda inexistentes.

- [ ] **Step 3: Implementar o menor módulo que satisfaça os testes**

O CLI deve imprimir as seções `PERGUNTA`, `PROMPT ENVIADO` e `RESPOSTA SIMULADA`, usando uma pergunta padrão quando necessário.

- [ ] **Step 4: Confirmar testes e execução manual**

Run: `python3 -m unittest discover -s tests -v`
Expected: todos os testes com `OK`.

Run: `python3 src/exemplo_llm.py "Explique o que é um prompt"`
Expected: saída com as três seções e aviso de simulação.

### Task 2: Ambiente e documentação didática

**Files:**
- Create: `README.md`
- Create: `requirements.txt`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `tutorial/runbook_llm.html`

**Interfaces:**
- Consumes: comandos e comportamento produzidos na Task 1.
- Produces: instruções de preparação, execução e estudo para uma pessoa iniciante.

- [ ] **Step 1: Criar os arquivos mínimos do ambiente**

Registrar ausência de dependências externas em `requirements.txt`, proteger `.env` e caches no `.gitignore` e fornecer somente um nome de variável fictícia em `.env.example`.

- [ ] **Step 2: Criar o README de início rápido**

Explicar pré-requisitos, estrutura, comandos de execução e teste, natureza simulada e caminho para abrir o tutorial.

- [ ] **Step 3: Criar o runbook HTML autocontido**

Incluir: definição de LLM; prompt, contexto, tokens e temperatura; limitações e privacidade; preparação; exemplo comentado; exercícios; plano de estudo; erros comuns; transição conceitual para API real.

- [ ] **Step 4: Verificar referências e marcação**

Run: `python3 -m unittest discover -s tests -v`
Expected: `OK`.

Run: `python3 -c "from pathlib import Path; p=Path('tutorial/runbook_llm.html'); s=p.read_text(); assert '<!DOCTYPE html>' in s and '</html>' in s and 'Plano de estudo' in s"`
Expected: exit code 0.

### Task 3: Git e publicação

**Files:**
- Include: todos os arquivos das Tasks 1 e 2 e documentos de design/plano.

**Interfaces:**
- Consumes: laboratório integralmente validado.
- Produces: commit inicial publicado em `https://github.com/slashbone/llm_lab.git`, branch `main`.

- [ ] **Step 1: Fazer a verificação final**

Executar testes, compilar o módulo, revisar `git diff --check` e procurar padrões comuns de segredo.

- [ ] **Step 2: Inicializar e configurar Git**

Usar branch `main` e remoto `origin` com a URL aprovada.

- [ ] **Step 3: Inspecionar o remoto antes de enviar**

Confirmar se há histórico remoto; se houver conteúdo inesperado, interromper antes de qualquer sobrescrita.

- [ ] **Step 4: Criar o commit inicial**

Run: `git commit -m "feat: cria laboratorio didatico de LLM"`
Expected: commit criado com apenas os arquivos planejados.

- [ ] **Step 5: Publicar e verificar**

Run: `git push -u origin main`
Expected: `main` rastreando `origin/main`; conferir os identificadores local e remoto.
