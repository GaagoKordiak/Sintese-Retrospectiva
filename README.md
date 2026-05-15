# 📊 Dashboard Comparativo de Retrospectivas

Este projeto é um dashboard construído com Streamlit que visualiza e compara dados de retrospectivas de equipes. Ele gera gráficos de pizza para avaliações quantitativas e utiliza a API do Google Gemini para criar uma síntese inteligente dos feedbacks qualitativos.

## ✨ Funcionalidades

- **Visualização Lado a Lado**: Compara os dados de duas turmas (ex: manhã e tarde) em colunas separadas.
- **Gráficos Dinâmicos**: Gera gráficos de pizza para cada métrica de avaliação numérica (1 a 5), com um esquema de cores intuitivo (vermelho para péssimo, verde para excelente).
- **Síntese com IA**: Processa todas as respostas de texto e usa o modelo `gemini-2.5-flash` para criar um resumo estruturado e coeso dos pontos levantados.
- **Suporte a Múltiplos Formatos**: Lê dados de arquivos `.xlsx` ou `.csv`.

## 📂 Estrutura do Projeto

```
Sintese Retrospectiva/
├── arquivos/
│   ├── manha.xlsx
│   └── tarde.xlsx
├── venv/
├── .env
├── .env.example
├── main.py
├── README.md
├── requirements.txt
└── setup.bat
```

- **`arquivos/`**: Pasta onde você deve colocar os arquivos de dados (`.xlsx` ou `.csv`).
- **`main.py`**: O código principal da aplicação Streamlit.
- **`requirements.txt`**: Lista de todas as bibliotecas Python necessárias.
- **`setup.bat`**: Script para configurar o ambiente e instalar as dependências no Windows.
- **`.env`**: Arquivo (que você deve criar) para armazenar sua chave de API do Gemini.
- **`.env.example`**: Arquivo de exemplo para o `.env`.

## 🚀 Como Configurar e Rodar o Projeto

Siga os passos abaixo para colocar o dashboard no ar.

### 1. Pré-requisitos

- **Windows**: Não é necessário ter o Python pré-instalado. O script `run.bat` fará o download e a instalação automática do Python 3.11 caso ele não seja encontrado no sistema.
- **Linux / macOS**: Python 3.9+ instalado e adicionado ao PATH do sistema.

### 2. Configuração da API (Obrigatório)

1. Renomeie o arquivo `.env.example` para `.env`.
2. Abra o arquivo `.env` e substitua `"SUA_CHAVE_DE_API_AQUI"` pela sua chave da API do Google Gemini.

### 3. Execução no Windows (Forma Automática)

A forma mais simples de rodar no Windows é utilizando o script. Pelo PowerShell, na pasta do projeto, execute:
```powershell
.\run.bat
```
*Nota: Na primeira execução, o script criará automaticamente o ambiente virtual (`venv`) e instalará as dependências listadas no `requirements.txt`.*

### 4. Execução Manual (Windows)

Caso prefira rodar o projeto passo a passo manualmente no Windows, execute os comandos abaixo no terminal:

1. Crie o ambiente virtual:
   ```powershell
   python -m venv venv
   ```
2. Ative o ambiente virtual:
   ```powershell
   .\venv\Scripts\activate
   ```
3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
4. Rode a aplicação:
   ```powershell
   streamlit run main.py
   ```

### 5. Execução Manual (Linux / macOS)

Para sistemas baseados em Unix, abra o terminal na pasta do projeto e execute os seguintes comandos:

1. Crie o ambiente virtual: `python3 -m venv venv`
2. Ative o ambiente virtual: `source venv/bin/activate`
3. Instale as dependências: `pip install -r requirements.txt`
4. Rode a aplicação: `streamlit run main.py`

O dashboard será aberto automaticamente no seu navegador.

## ⚖️ Direitos Autorais e Uso

Este repositório é público apenas para fins de demonstração e portfólio. Nenhuma licença de uso livre (como MIT ou GPL) foi concedida. 

**Todos os direitos são reservados.** O código-fonte deste projeto não pode ser copiado, distribuído, modificado ou utilizado para fins comerciais ou pessoais sem a autorização expressa do autor.