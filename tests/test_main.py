
import tempfile
import unittest
import wave
import shutil
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

from main import (
    validar_url,
    preparar_audio,
    transcrever_audio,
    gerar_resumo,
    salvar_resultados
)


class TestPipeline(unittest.TestCase):

    def test_url(self):
        url, video_id = validar_url(
            'https://youtu.be/abcdefghijk?t=10'
        )
        self.assertEqual(video_id, 'abcdefghijk')
        self.assertEqual(
            url,
            'https://www.youtube.com/watch?v=abcdefghijk'
        )

    def test_url_invalida(self):
        urls = (
            'https://example.com/watch?v=abcdefghijk',
            'https://youtube.com/playlist?list=123',
            'http://youtu.be/abcdefghijk'
        )

        for url in urls:
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    validar_url(url)

    def test_transcricao_mock(self):
        with tempfile.TemporaryDirectory() as tmp:
            arquivo = Path(tmp) / 'trecho.mp3'
            arquivo.write_bytes(b'audio simulado')

            client = Mock()

            client.models.generate_content.return_value = (
                SimpleNamespace(text='Texto de teste.')
            )

            self.assertEqual(
                transcrever_audio(client, [arquivo]),
                'Texto de teste.'
            )

            client.models.generate_content.assert_called_once()

            partes = (
                client.models.generate_content
                .call_args.kwargs['contents'][0]['parts']
            )

            self.assertEqual(
                partes[1]['inline_data']['data'],
                b'audio simulado'
            )

            self.assertEqual(
                partes[1]['inline_data']['mime_type'],
                'audio/mp3'
            )

    def test_resumo_mock(self):
        client = Mock()

        client.models.generate_content.return_value = (
            SimpleNamespace(text='Resumo de teste.')
        )

        self.assertEqual(
            gerar_resumo(client, 'Transcrição de teste.'),
            'Resumo de teste.'
        )

        self.assertEqual(
            client.models.generate_content
            .call_args.kwargs['contents'],
            'Transcrição de teste.'
        )

        self.assertIn(
            'system_instruction',
            client.models.generate_content
            .call_args.kwargs['config']
        )

    def test_salvar(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = salvar_resultados(
                Path(tmp),
                'abcdefghijk',
                'Título',
                'https://youtu.be/abcdefghijk',
                'Transcrição',
                'Resumo'
            )

            self.assertEqual(
                (pasta / 'transcricao.txt').read_text(
                    encoding='utf-8'
                ),
                'Transcrição'
            )

            self.assertIn(
                'Resumo',
                (pasta / 'resumo.md').read_text(
                    encoding='utf-8'
                )
            )

    @unittest.skipUnless(
        shutil.which('ffmpeg'),
        'FFmpeg não instalado'
    )
    def test_conversao_real(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            origem = pasta / 'entrada.wav'

            with wave.open(str(origem), 'wb') as arquivo:
                arquivo.setnchannels(1)
                arquivo.setsampwidth(2)
                arquivo.setframerate(16000)
                arquivo.writeframes(b'\x00\x00' * 16000)

            trechos = preparar_audio(origem, pasta)

            self.assertEqual(len(trechos), 1)
            self.assertGreater(trechos[0].stat().st_size, 0)


if __name__ == '__main__':
    unittest.main()
