"""Demonstra o fluxo de uma LLM sem chamar um modelo ou serviço externo."""

from __future__ import annotations

import sys
import unicodedata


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
    """Retorna uma resposta predefinida de acordo com o tema do prompt."""
    texto_normalizado = "".join(
        caractere
        for caractere in unicodedata.normalize("NFD", prompt.casefold())
        if unicodedata.category(caractere) != "Mn"
    )
    cabecalho = "[SIMULAÇÃO LOCAL] Esta resposta não foi gerada por uma LLM real.\n"

    if "inteligencia artificial" in texto_normalizado:
        return cabecalho + (
            "Inteligência artificial é uma área da computação que cria sistemas capazes "
            "de realizar tarefas associadas à inteligência humana. Por exemplo, máquinas "
            "podem reconhecer padrões em imagens, textos ou sons para apoiar uma decisão."
        )

    if "prompt" in texto_normalizado:
        return cabecalho + (
            "Um prompt é a instrução ou pergunta fornecida a um modelo. Um pedido claro, "
            "com contexto e formato desejado, ajuda a orientar melhor a resposta."
        )

    if "llm" in texto_normalizado or "modelo de linguagem" in texto_normalizado:
        return cabecalho + (
            "Uma LLM é um grande modelo de linguagem treinado com muitos textos para "
            "identificar padrões e produzir linguagem. Ela pode resumir textos, explicar "
            "conceitos e ajudar a redigir conteúdo, mas suas respostas precisam ser verificadas."
        )

    return cabecalho + (
        "Como esta é uma simulação simples, não tenho uma resposta predefinida para esse "
        "assunto. Tente perguntar sobre LLM, prompt ou inteligência artificial."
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
