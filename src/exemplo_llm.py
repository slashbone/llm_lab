"""Demonstra o fluxo de uma LLM sem chamar um modelo ou serviço externo."""

from __future__ import annotations

import sys


PERGUNTA_PADRAO = "O que é uma LLM?"


def construir_prompt(pergunta: str) -> str:
    """Cria uma instrução didática a partir de uma pergunta."""
    pergunta_limpa = pergunta.strip()
    if not pergunta_limpa:
        raise ValueError("A pergunta não pode estar vazia.")

    return (
        "Responda de forma simples e didática, em português do Brasil.\n"
        f"Pergunta: {pergunta_limpa}"
    )


def simular_resposta(prompt: str) -> str:
    """Retorna uma resposta fixa para demonstrar o fluxo sem uma LLM real."""
    del prompt  # O parâmetro representa o ponto em que uma API receberia o prompt.
    return (
        "[SIMULAÇÃO LOCAL] Esta resposta não foi gerada por uma LLM real.\n"
        "Uma LLM é um modelo treinado com muitos textos para reconhecer padrões "
        "e produzir linguagem. Ela prevê quais palavras provavelmente vêm a seguir."
    )


def main(argv: list[str] | None = None) -> int:
    """Executa a demonstração pela linha de comando."""
    argumentos = sys.argv[1:] if argv is None else argv
    pergunta = " ".join(argumentos).strip() or PERGUNTA_PADRAO
    prompt = construir_prompt(pergunta)
    resposta = simular_resposta(prompt)

    print("=== PERGUNTA ===")
    print(pergunta)
    print("\n=== PROMPT ENVIADO ===")
    print(prompt)
    print("\n=== RESPOSTA SIMULADA ===")
    print(resposta)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
