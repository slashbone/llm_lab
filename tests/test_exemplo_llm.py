import io
import unittest
from contextlib import redirect_stdout

from src.exemplo_llm import construir_prompt, main, simular_resposta


class ConstruirPromptTest(unittest.TestCase):
    def test_constroi_prompt_e_remove_espacos_externos(self):
        prompt = construir_prompt("  O que é uma LLM?  ")

        self.assertEqual(
            prompt,
            "Responda de forma simples e didática, em português do Brasil.\n"
            "Pergunta: O que é uma LLM?",
        )

    def test_rejeita_pergunta_vazia(self):
        with self.assertRaisesRegex(ValueError, "pergunta não pode estar vazia"):
            construir_prompt("   ")


class SimularRespostaTest(unittest.TestCase):
    def test_identifica_resposta_como_simulacao(self):
        resposta = simular_resposta("Pergunta: O que é uma LLM?")

        self.assertIn("SIMULAÇÃO LOCAL", resposta)
        self.assertIn("não foi gerada por uma LLM real", resposta)

    def test_responde_sobre_llm(self):
        resposta = simular_resposta("Pergunta: Para que serve uma LLM?")

        self.assertIn("modelo de linguagem", resposta)
        self.assertIn("resumir textos", resposta)

    def test_responde_sobre_prompt_sem_confundir_com_llm(self):
        resposta = simular_resposta("Pergunta: O que é um prompt?")

        self.assertIn("instrução", resposta)
        self.assertIn("pedido claro", resposta)
        self.assertNotIn("prevê quais palavras", resposta)

    def test_responde_sobre_inteligencia_artificial_independente_de_maiusculas(self):
        resposta = simular_resposta("Pergunta: O que é INTELIGÊNCIA ARTIFICIAL?")

        self.assertIn("máquinas", resposta)
        self.assertIn("reconhecer padrões", resposta)

    def test_pergunta_desconhecida_explica_limite_da_simulacao(self):
        resposta = simular_resposta("Pergunta: bla")

        self.assertIn("não tenho uma resposta predefinida", resposta)
        self.assertIn("LLM, prompt ou inteligência artificial", resposta)


class MainTest(unittest.TestCase):
    def test_sem_argumentos_usa_pergunta_padrao_e_exibe_secoes(self):
        saida = io.StringIO()

        with redirect_stdout(saida):
            codigo = main([])

        texto = saida.getvalue()
        self.assertEqual(codigo, 0)
        self.assertIn("PERGUNTA", texto)
        self.assertIn("O que é uma LLM?", texto)
        self.assertIn("PROMPT ENVIADO", texto)
        self.assertIn("RESPOSTA SIMULADA", texto)


if __name__ == "__main__":
    unittest.main()
