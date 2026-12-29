
import os
import unittest

from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"

URL_VALIDA = "https://www.youtube.com/watch?v=si3m95C3r5U"

RESUMO_TESTE = "Este é um resumo simulado para testes."


class TestInterface(unittest.TestCase):

    def setUp(self):

        cliente = patch("google.genai.Client")

        self.cliente_mock = cliente.start()
        self.addCleanup(cliente.stop)

        analise = patch(
            "main.analisar_video_direto",
            return_value=RESUMO_TESTE
        )

        self.analise_mock = analise.start()
        self.addCleanup(analise.stop)

        self.app = AppTest.from_file(
            str(APP_PATH),
            default_timeout=15
        ).run()

        self.assertEqual(len(self.app.exception), 0)

    def enviar_formulario(
        self,
        url,
        autorizado=True,
        chave="chave-ficticia"
    ):

        if self.app.radio[0].value != "Análise real":
            self.app.radio[0].set_value(
                "Análise real"
            ).run()

        self.app.text_input[0].set_value(chave)

        self.app.text_input[1].set_value(url)

        self.app.checkbox[0].set_value(autorizado)

        self.app.button[0].click().run()

        self.assertEqual(len(self.app.exception), 0)

    # TESTE 1: CAMPO VAZIO

    def test_campo_vazio(self):

        self.enviar_formulario("")

        self.assertEqual(
            self.app.warning[0].value,
            "Informe a URL do vídeo."
        )

        self.analise_mock.assert_not_called()

    # TESTE 2: URL INVÁLIDA

    def test_url_invalida(self):

        self.enviar_formulario(
            "https://www.google.com"
        )

        self.assertEqual(
            self.app.error[0].value,
            "Informe uma URL válida do YouTube."
        )

        self.analise_mock.assert_not_called()

    # TESTE 3: SEM AUTORIZAÇÃO

    def test_sem_autorizacao(self):

        self.enviar_formulario(
            URL_VALIDA,
            autorizado=False
        )

        self.assertEqual(
            self.app.warning[0].value,
            "Confirme a autorização."
        )

        self.analise_mock.assert_not_called()

    # TESTE 4: SEM CHAVE INDIVIDUAL

    def test_sem_chave_api(self):

        with patch.dict(
            os.environ,
            {"GEMINI_API_KEY": "chave-servidor-ficticia"}
        ):
            self.enviar_formulario(
                URL_VALIDA,
                chave=""
            )

        self.assertEqual(
            self.app.error[0].value,
            "Informe sua chave da API Gemini."
        )

        self.cliente_mock.assert_not_called()
        self.analise_mock.assert_not_called()

    # TESTE 5: GERAÇÃO DE RESUMO

    def test_gerar_resumo(self):

        self.enviar_formulario(URL_VALIDA)

        self.assertEqual(
            self.app.success[0].value,
            "Resumo gerado com sucesso!"
        )

        self.assertEqual(
            self.app.session_state["resultado"]["resumo"],
            RESUMO_TESTE
        )

        self.cliente_mock.assert_called_once_with(
            api_key="chave-ficticia",
            vertexai=False
        )

        self.analise_mock.assert_called_once()

    # TESTE 6: NOVA ANÁLISE

    def test_nova_analise(self):

        self.enviar_formulario(URL_VALIDA)

        self.analise_mock.return_value = (
            "Resumo da segunda análise."
        )

        self.enviar_formulario(
            "https://www.youtube.com/watch?v=abcdefghijk"
        )

        self.assertEqual(
            self.app.session_state["resultado"]["resumo"],
            "Resumo da segunda análise."
        )

        self.assertEqual(
            self.analise_mock.call_count,
            2
        )

    # TESTE 7: DEMONSTRAÇÃO SEM API

    def test_demonstracao_sem_api(self):

        self.assertEqual(
            self.app.radio[0].value,
            "Demonstração"
        )

        self.assertTrue(
            any(
                "match case" in elemento.value
                for elemento in self.app.markdown
            )
        )

        self.assertEqual(len(self.app.text_input), 0)

        self.cliente_mock.assert_not_called()
        self.analise_mock.assert_not_called()

    # TESTE 8: RETORNO AO MODO DEMONSTRAÇÃO

    def test_retorno_demonstracao(self):

        self.enviar_formulario(URL_VALIDA)

        self.app.radio[0].set_value(
            "Demonstração"
        ).run()

        self.assertEqual(len(self.app.exception), 0)

        self.assertEqual(len(self.app.text_input), 0)

        self.cliente_mock.assert_called_once()
        self.analise_mock.assert_called_once()


if __name__ == "__main__":
    unittest.main()
