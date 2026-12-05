# Laboratório LLM Didático — Design

## Intenção

Criar, em uma raiz vazia, um laboratório mínimo para apresentar LLMs a iniciantes absolutos. O material deve funcionar sem conta, chave de API, internet ou custo e oferecer uma transição clara para o uso futuro de uma API real.

## Objetivos

- Disponibilizar um exemplo Python pequeno, legível e executável.
- Simular o fluxo essencial de uma LLM: pergunta, construção de prompt e resposta.
- Explicar conceitos básicos, segurança, limitações e próximos passos em um runbook HTML autônomo.
- Oferecer exercícios e um plano de estudo progressivo.
- Validar o comportamento do exemplo com testes da biblioteca padrão.
- Publicar o resultado em `https://github.com/slashbone/llm_lab.git`, na branch `main`.

## Fora do escopo

- Treinar ou executar um modelo de linguagem real localmente.
- Instalar frameworks de IA ou exigir hardware especial.
- Consumir APIs pagas ou manipular credenciais reais.
- Criar uma interface web dinâmica ou aplicação de produção.

## Restrições e cuidados

- Todo o conteúdo textual será escrito em português do Brasil.
- O exemplo deve funcionar com Python 3.10 ou superior e apenas a biblioteca padrão.
- `.env.example` documentará a futura variável `LLM_API_KEY`, sem conter segredo.
- O HTML será autocontido e poderá ser aberto diretamente no navegador.
- Antes do push, o remoto será inspecionado para evitar sobrescrever histórico existente.

## Abordagens consideradas

1. **Python com LLM simulada — escolhida.** Zero custo e configuração; concentra o aprendizado no fluxo conceitual e permite evolução posterior.
2. **Python com API real.** Mais fiel a um cenário profissional, mas adiciona autenticação, custo, rede e dependência de fornecedor cedo demais.
3. **HTML com JavaScript.** Mais visual, porém mistura frontend e segurança de credenciais com o objetivo introdutório.

## Estrutura proposta

```text
.
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── src/
│   └── exemplo_llm.py
├── tests/
│   └── test_exemplo_llm.py
├── tutorial/
│   └── runbook_llm.html
└── docs/superpowers/
    ├── specs/...
    └── plans/...
```

## Comportamento do exemplo

O script aceitará uma pergunta opcional pela linha de comando. Sem argumento, usará uma pergunta didática padrão. Uma função construirá o prompt e outra produzirá uma resposta local determinística, deixando explícito que se trata de simulação e não de uma LLM real. O programa mostrará pergunta, prompt e resposta em blocos separados.

## Critérios de conclusão

- O exemplo executa sem dependências externas.
- Os testes passam via `python3 -m unittest discover -s tests -v`.
- O HTML contém conceitos, instalação, execução, explicação, plano de estudo, exercícios, segurança e solução de problemas.
- Não há credenciais ou artefatos locais no commit.
- O commit inicial é enviado com sucesso para `origin/main`.
