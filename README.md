
# 🎬 YouTube AI Summarizer

> Menos tempo assistindo. Mais informação.


[![Testar aplicação](https://img.shields.io/badge/Streamlit-Testar_aplicação-FF4B4B?logo=streamlit&logoColor=white)](https://prisciele-youtube-ai-summarizer.streamlit.app/)

## Aplicação online

Acesse: https://prisciele-youtube-ai-summarizer.streamlit.app/

- Modo demonstração: gratuito, sem necessidade de chave da API.
- Modo análise real: utilize sua própria chave do Google Gemini.
- Não é necessário instalar Python ou executar comandos no terminal.


![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4)
![Tests](https://img.shields.io/badge/Tests-14%2F14-brightgreen)
![Version](https://img.shields.io/badge/Version-2.1.0-blue)


## 🌐 Aplicação online

[![Testar aplicação](https://img.shields.io/badge/Streamlit-Testar_aplicação-FF4B4B?logo=streamlit&logoColor=white)](https://prisciele-youtube-ai-summarizer.streamlit.app/)

A aplicação está hospedada no Streamlit Community Cloud.

### Modos de utilização

- **Demonstração:** visualize e baixe um resumo previamente
  gerado, sem necessidade de chave ou consumo da API.
- **Análise real:** utilize sua própria chave do Google
  Gemini para analisar novos vídeos do YouTube.

Não é necessário instalar Python ou executar comandos
no terminal para acessar a versão online.

A chave informada no modo de análise real é processada
pelo servidor da aplicação. Cada visitante utiliza
sua própria cota da API.

**Acesse:** https://prisciele-youtube-ai-summarizer.streamlit.app/

## 📌 Sobre o projeto

O YouTube AI Summarizer é uma aplicação desenvolvida
em Python que utiliza Inteligência Artificial Multimodal
para analisar vídeos do YouTube e gerar resumos
claros, objetivos e estruturados automaticamente.

A ferramenta busca reduzir o tempo necessário para
extrair informações relevantes de conteúdos audiovisuais.

Pode ser utilizada para analisar vídeos compatíveis de
diferentes categorias, como podcasts, entrevistas,
notícias, tecnologia, educação e negócios.

## 🎯 Problema identificado

A quantidade de informações disponíveis em vídeos
dificulta a identificação dos assuntos mais relevantes,
principalmente em conteúdos de longa duração.

O projeto propõe uma solução simples e intuitiva,
permitindo que o usuário obtenha um resumo estruturado
a partir da URL de um vídeo.

## ✨ Funcionalidades

- Análise de vídeos através de URLs do YouTube.
- Processamento multimodal com Google Gemini.
- Geração de resumos em português.
- Identificação do tema principal.
- Extração dos principais assuntos.
- Organização dos aprendizados e conclusões.
- Interface web personalizada com Streamlit.
- Download do resumo em Markdown.
- Validação de URLs.
- Tratamento de exceções.
- Controle de autorização do conteúdo.
- Testes automatizados de frontend e backend.

## 📸 Demonstração da aplicação

![Interface do YouTube AI Summarizer](assets/interface.png)

## 🖥️ Como funciona

1. O usuário insere a URL do vídeo.
2. Confirma a autorização para processamento.
3. A aplicação valida a URL.
4. O Gemini analisa o conteúdo audiovisual.
5. O resumo é apresentado na interface.
6. O usuário pode baixar o resultado.

## 🏗️ Arquitetura

```mermaid
flowchart TD
    A[Usuário] --> B[Interface Streamlit]
    B --> C[Backend Python]
    C --> D[Validação da URL]
    D --> E[Engenharia de Prompts]
    E --> F[Google Gemini API]
    F --> G[Resumo estruturado]
    G --> H[Exibição na interface]
    H --> I[Download Markdown]
```

A aplicação web utiliza a análise direta de vídeos
por meio da API do Google Gemini.

O backend também disponibiliza, via terminal,
uma estratégia alternativa de processamento de áudio
com PyTubeFix e FFmpeg.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Responsabilidade |
|---|---|
| Python | Desenvolvimento do backend |
| Streamlit | Interface web |
| Google Gemini | Inteligência Artificial Multimodal |
| Google GenAI SDK | Comunicação com a API |
| PyTubeFix | Download autorizado de áudio |
| FFmpeg | Processamento e segmentação de áudio |
| Prompt Engineering | Estruturação das respostas |
| Unittest | Testes automatizados |
| Streamlit AppTest | Testes de interface |
| Mock | Simulação de serviços externos |
| Git | Controle de versão |
| GitHub | Versionamento e colaboração |

## 📁 Estrutura do projeto

```text
youtube-ai-summarizer/
│
├── .streamlit/
│   └── config.toml
│
├── tests/
│   ├── test_app.py
│   └── test_main.py
│
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Instalação

### 1. Clonar o repositório

```powershell
git clone https://github.com/PriscieleSouza/youtube-ai-summarizer.git
cd youtube-ai-summarizer
```

### 2. Criar o ambiente virtual

```powershell
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 5. Configurar a API do Gemini

Obtenha uma chave de API no Google AI Studio:

https://aistudio.google.com/

Configure a variável de ambiente no PowerShell:

```powershell
$segredo = Read-Host "Gemini API key" -AsSecureString
$env:GEMINI_API_KEY = [System.Net.NetworkCredential]::new('', $segredo).Password
Remove-Variable segredo
```

A chave permanece disponível na sessão atual do terminal.

Nunca compartilhe ou versione suas credenciais.

O modelo padrão utilizado é `gemini-3.5-flash-lite`.

### 6. Executar a interface web

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m streamlit run app.py
```

Acesse o endereço informado pelo Streamlit,
normalmente:

http://localhost:8501

## 💻 Execução pelo terminal

Também é possível utilizar o backend diretamente:

```powershell
python main.py
```

O terminal disponibiliza dois modos:

- Análise direta utilizando Gemini.
- Download e processamento de áudio.

Para utilizar o modo de áudio e executar toda a
bateria de testes, instale também o FFmpeg:

```powershell
winget install --id Gyan.FFmpeg -e
```

Verifique a instalação:

```powershell
ffmpeg -version
```

## 🧪 Qualidade e testes

O projeto utiliza testes manuais e automatizados
para validar o comportamento da aplicação.

### Resultados registrados em 28/12/2026

| Categoria | Aprovados | Total |
|---|---:|---:|
| Testes manuais | 8 | 8 |
| Testes automatizados do frontend | 6 | 6 |
| Testes automatizados do backend | 6 | 6 |
| Total de casos | 20 | 20 |

- Taxa de aprovação registrada: 100%.
- Tempo da bateria automatizada: 3,255 segundos.
- Falhas registradas nessa execução: 0.

### Executar os testes

```powershell
python -m unittest discover -s tests -v
```

### Cenários validados

- Geração de resumo.
- Validação de URL.
- Campo vazio.
- Ausência de autorização.
- Ausência de chave de API.
- Nova análise.
- Conversão de áudio.
- Transcrição simulada.
- Salvamento de arquivos.
- Download do resumo.

As chamadas à IA são simuladas nos testes
automatizados com mocks, evitando o consumo
desnecessário de recursos da API.

## 📊 Validação prática

Durante o desenvolvimento, a aplicação processou
com sucesso um podcast de 1 hora e 45 minutos,
gerando um resumo pela interface web.

O resultado demonstra a viabilidade do processamento
de vídeos longos nesse cenário específico.

O tempo de resposta dessa análise não foi medido.

## 🔐 Segurança e boas práticas

- Credenciais armazenadas em variáveis de ambiente.
- Validação de URLs HTTPS do YouTube.
- Exclusão de arquivos sensíveis do versionamento.
- Confirmação de autorização antes do processamento.
- Tratamento de erros e limites da API.
- Instruções para reduzir respostas inventadas.
- Separação entre frontend e backend.
- Desenvolvimento com branches e Pull Requests.

## 🚧 Desafios técnicos

Durante o desenvolvimento foram enfrentados desafios
relacionados a:

- Erros HTTP 403 no download de áudio.
- Limites de utilização de APIs.
- Migração da OpenAI para Google Gemini.
- Integração do frontend com o backend.
- Restrições de transcrição.
- Processamento de vídeos longos.
- Desenvolvimento de testes com serviços simulados.

Esses desafios contribuíram para a evolução da
arquitetura e da qualidade do projeto.

## ⚠️ Limitações conhecidas

- A aplicação depende da disponibilidade da API Gemini.
- A utilização está sujeita às cotas da API.
- Vídeos longos podem apresentar maior latência.
- Nem todos os vídeos estarão disponíveis para análise.
- O modo alternativo com PyTubeFix pode ser instável.
- O modo de áudio possui limite de 60 minutos.
- Transcrições integrais podem ser bloqueadas pela API.
- A precisão semântica dos resumos ainda não foi
  avaliada sistematicamente.
- As informações geradas devem ser verificadas na
  fonte original.

## 🚀 Melhorias futuras

- Automação de testes com GitHub Actions.
- Monitoramento interno de desempenho.
- Avaliação sistemática da qualidade dos resumos.
- Observabilidade de modelos de linguagem.
- Implementação de práticas de LLMOps.
- Otimização do processamento de vídeos longos.

As melhorias técnicas serão desenvolvidas sem
comprometer a simplicidade da experiência do usuário.

## 👩‍💻 Autora

**Prisciele Vitória de Souza**

Estudante de Análise e Desenvolvimento de Sistemas,
com experiência em projetos de Inteligência Artificial,
Análise de Dados e LLMOps.

GitHub:
https://github.com/PriscieleSouza

Projeto desenvolvido para portfólio profissional
em Inteligência Artificial e Engenharia de Software.


## Novidades da versão v2.1.0

### Deploy em Cloud Computing

A aplicação foi hospedada no Streamlit Community Cloud,
permitindo acesso remoto sem necessidade de execução local.

### Modo demonstração

- Exibição de um resumo previamente gerado pela IA.
- Acesso sem necessidade de chave da API.
- Nenhum consumo de tokens do Gemini.
- Download do resumo em Markdown.

### Modo análise real

- Processamento de novos vídeos do YouTube.
- Utilização da chave individual do visitante.
- Campo de credencial com ocultação visual.
- Utilização da cota de API do próprio usuário.

### Segurança

- Remoção do uso automático da chave do servidor na interface.
- Proteção do arquivo .streamlit/secrets.toml no .gitignore.
- Validação de entradas e tratamento de exceções.
- Credenciais não versionadas no GitHub.

### Resultados dos testes — 29/12/2026

| Categoria | Aprovados | Total |
|---|---:|---:|
| Testes automatizados de frontend | 8 | 8 |
| Testes automatizados de backend | 6 | 6 |
| Testes manuais | 8 | 8 |
| Total | 22 | 22 |

- Taxa de aprovação nos cenários testados: 100%.
- Tempo da bateria automatizada: 4,263 segundos.
- Falhas registradas: 0.

Os testes de integração com a IA utilizam mocks.
Os resultados não representam uma auditoria completa
de segurança ou uma avaliação da precisão semântica.

### Tecnologias adicionais

- Streamlit Community Cloud
- Cloud Deployment
- Secrets Management
- Testes de regressão

