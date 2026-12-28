
# YouTube AI Summarizer

## Sobre o projeto

Aplicação desenvolvida em Python que utiliza Inteligência
Artificial Generativa para analisar vídeos do YouTube e
produzir resumos estruturados automaticamente.

O projeto surgiu com o objetivo de facilitar o aprendizado,
a pesquisa e a extração de informações relevantes de vídeos.

## Funcionalidades

- Análise de vídeos a partir de uma URL.
- Integração com a API do Google Gemini.
- Geração de resumos estruturados em português.
- Extração dos principais assuntos e aprendizados.
- Processamento de áudio com FFmpeg.
- Download de áudio com PyTubeFix.
- Transcrição opcional, sujeita às restrições da API.
- Exportação de resultados em Markdown e TXT.
- Validação de URLs e tratamento de exceções.
- Testes automatizados.

## Tecnologias utilizadas

- Python
- Google Gemini API
- Google GenAI SDK
- PyTubeFix
- FFmpeg
- Unittest
- Git e GitHub

## Arquitetura

O sistema possui dois modos de processamento:

1. Análise direta da URL utilizando Gemini.
2. Download, processamento e transcrição do áudio.

## Instalação

Crie um ambiente virtual:

    python -m venv .venv

Ative o ambiente no Windows:

    .\.venv\Scripts\Activate.ps1

Instale as dependências:

    python -m pip install -r requirements.txt

Instale o FFmpeg:

    winget install --id Gyan.FFmpeg -e

Configure a variável de ambiente GEMINI_API_KEY
com sua chave do Google AI Studio.

Nunca compartilhe ou versione sua chave de API.

## Como executar

    python main.py

Informe a URL de um vídeo autorizado e selecione
o modo de processamento.

Os resultados são armazenados na pasta outputs.

## Testes automatizados

    python -m unittest discover -s tests -v

Resultado registrado no desenvolvimento:
6 de 6 testes automatizados aprovados.

As chamadas à inteligência artificial são simuladas
nos testes unitários para evitar consumo de cota.

## Desafios técnicos

Durante o desenvolvimento, foram enfrentados:

- Erro HTTP 403 no download de áudio.
- Erro 429 por falta de créditos da OpenAI.
- Migração da OpenAI para Google Gemini.
- Adaptação dos testes unitários e Mocks.
- Tratamento de bloqueios de transcrição da API.

Esses desafios motivaram a criação de uma arquitetura
com duas estratégias de processamento.

## Limitações

- O download pelo PyTubeFix pode apresentar instabilidade.
- A API do Gemini possui limites de utilização.
- A transcrição integral pode ser bloqueada.
- A qualidade dos resumos ainda requer avaliação sistemática.

## Próximas melhorias

- Interface gráfica com Streamlit.
- Métricas de latência e consumo de tokens.
- Avaliação da qualidade das respostas.
- Monitoramento de alucinações.
- Automação de testes com GitHub Actions.
- Implementação de práticas de LLMOps.

## Autora

Prisciele Vitória de Souza

Projeto de portfólio em Inteligência Artificial,
Engenharia de Software e IA Generativa.