# Laboratório didático de LLM

Um ambiente mínimo para aprender o fluxo básico de uso de um *Large Language Model* (LLM) sem conta, internet, chave de API ou custo.

> **Importante:** o exemplo usa respostas simuladas e predefinidas para alguns temas. Ele não executa nem consulta uma LLM real.

## Pré-requisito

- Python 3.10 ou superior.

Confira sua versão:

```bash
python3 --version
```

## Primeiro uso

Na raiz do projeto, execute:

```bash
python3 src/exemplo_llm.py
```

Ou envie sua própria pergunta:

```bash
python3 src/exemplo_llm.py "Explique o que é um prompt"
```

O programa mostra três etapas: a pergunta original, o prompt montado e uma resposta simulada. A simulação reconhece LLM, prompt e inteligência artificial; outros assuntos recebem uma explicação sobre esse limite. Em uma aplicação real, a função `simular_resposta` seria substituída por uma chamada a um modelo ou API.

## Testes

```bash
python3 -m unittest discover -s tests -v
```

## Tutorial completo

Abra [`tutorial/runbook_llm.html`](tutorial/runbook_llm.html) diretamente no navegador. O arquivo é autocontido e não precisa de servidor web.

## Estrutura

```text
.
├── src/exemplo_llm.py         # Exemplo executável
├── tests/test_exemplo_llm.py  # Testes automatizados
├── tutorial/runbook_llm.html  # Tutorial e plano de estudo
├── .env.example               # Modelo sem credenciais reais
└── requirements.txt           # Declara a ausência de dependências
```

## Segurança

Nunca envie chaves de API para o Git. Quando experimentar uma API real, copie `.env.example` para `.env`, substitua o valor localmente e confirme que `.env` continua ignorado pelo Git.
