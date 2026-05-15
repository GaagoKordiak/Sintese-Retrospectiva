import os
import pandas as pd
import streamlit as st
import google.generativeai as genai
import plotly.express as px
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Configuração da API do Gemini
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    st.error("A chave GEMINI_API_KEY não foi encontrada no arquivo .env")
    st.stop()

genai.configure(api_key=API_KEY)

# Configuração da página Streamlit
st.set_page_config(page_title="Dashboard Retrospectiva", layout="wide")

# Rótulos descritivos para as notas de 1 a 5
LABEL_MAP = {
    1: 'Péssimo',
    2: 'Ruim',
    3: 'Neutro',
    4: 'Bom',
    5: 'Excelente'
}

# Mapeamento de cores fixo associado aos rótulos textuais
COLOR_MAP = {
    'Péssimo': '#d32f2f',
    'Ruim': '#f57c00',
    'Neutro': '#fbc02d',
    'Bom': '#8bc34a',
    'Excelente': '#388e3c'
}

def gerar_sintese_texto(dados_texto, turma):
    model = genai.GenerativeModel("gemini-2.5-flash")
    prompt = f"""
    Você é um Agile Coach experiente. Abaixo estão as respostas descritivas da retrospectiva 
    da turma {turma}.
    
    Faça uma síntese, um apanhado que mostre de forma resumida e em tópicos (bullet points) 
    os principais pontos que foram levantados pelos alunos.
    
    IMPORTANTE: Retorne APENAS a síntese estruturada em categorias. 
    NÃO inclua saudações (como "Olá, turma!"), introduções justificando o seu papel, 
    nem mensagens de conclusão ou "Próximos Passos" no final. Vá direto ao ponto.
    
    Aqui estão os dados:
    {dados_texto}
    """
    resposta = model.generate_content(prompt)
    return resposta.text

def processar_turma(nome_arquivo, coluna_st):
    caminho = os.path.join("arquivos", nome_arquivo)
    if not os.path.exists(caminho):
        coluna_st.warning(f"Arquivo '{nome_arquivo}' não encontrado na pasta 'arquivos'.")
        return
        
    try:
        if caminho.endswith(".csv"):
            df = pd.read_csv(caminho)
        else:
            df = pd.read_excel(caminho)
    except Exception as e:
        coluna_st.error(f"Erro ao ler {nome_arquivo}: {e}")
        return

    coluna_st.header(f"Turma: {nome_arquivo.replace('.xlsx', '').replace('.csv', '').capitalize()}")

    # Remove as colunas que não interessam para a análise
    colunas_indesejadas = [
        "ID", "ID Desafio", "Titulo Desafio", "Categoria", "ID Usuário", 
        "Nome Usuário", "Email Usuário", "Status", "Pontos", " Pontos", 
        "Criado em", "Data Concluído", "[Usuário] De qual turma você faz parte?"
    ]
    df = df.drop(columns=colunas_indesejadas, errors='ignore')

    # Separa automaticamente colunas de texto e colunas numéricas
    colunas_numericas = df.select_dtypes(include='number').columns
    colunas_texto = df.select_dtypes(exclude='number').columns

    # Gráficos de Pizza para as colunas numéricas
    if len(colunas_numericas) > 0:
        coluna_st.subheader("Avaliações Quantitativas (1 a 5)")
        for col in colunas_numericas:
            # Pega as contagens ignorando valores vazios e assegura que sejam números inteiros
            contagem = df[col].dropna().astype(int).value_counts().reset_index()
            contagem.columns = ['Nota', 'Quantidade']
            
            # Substitui os números pelos rótulos em texto
            contagem['Nota'] = contagem['Nota'].map(LABEL_MAP).fillna(contagem['Nota'])

            fig = px.pie(
                contagem, 
                values='Quantidade', 
                names='Nota', 
                title=f"Métrica: {col}",
                color='Nota',
                color_discrete_map=COLOR_MAP
            )
            coluna_st.plotly_chart(fig, use_container_width=True)

    # Síntese via Gemini para as colunas de texto
    if len(colunas_texto) > 0:
        coluna_st.subheader("Síntese Qualitativa (Gemini 2.5 Flash)")
        dados_texto = df[colunas_texto].to_string(index=False)
        
        with coluna_st.spinner("Gerando síntese com IA..."):
            try:
                sintese = gerar_sintese_texto(dados_texto, nome_arquivo)
                coluna_st.markdown(sintese)
            except Exception as e:
                coluna_st.error(f"Erro ao gerar síntese: {e}")

def main():
    st.title("📊 Dashboard Comparativo de Retrospectivas")
    
    pasta_arquivos = "arquivos"
        
    # Verifica se a pasta existe
    if not os.path.exists(pasta_arquivos):
        st.warning(f"A pasta '{pasta_arquivos}' não foi encontrada. Crie a pasta e adicione seus arquivos de dados.")
        return
        
    # Lista todos os arquivos válidos (.xlsx ou .csv) dentro da pasta
    arquivos_encontrados = [f for f in os.listdir(pasta_arquivos) if f.endswith(('.xlsx', '.csv'))]
    
    if not arquivos_encontrados:
        st.info("Nenhum arquivo de dados (.xlsx ou .csv) encontrado na pasta 'arquivos'.")
        return
        
    # Extrai nomes mais amigáveis para as abas (removendo a extensão do arquivo)
    nomes_abas = [f.replace('.xlsx', '').replace('.csv', '').capitalize() for f in arquivos_encontrados]
    
    # Cria as abas dinamicamente para melhor aproveitamento do espaço horizontal
    abas = st.tabs(nomes_abas)
    
    # Processa cada arquivo em sua respectiva aba
    for arquivo, aba in zip(arquivos_encontrados, abas):
        with aba:
            processar_turma(arquivo, aba)

if __name__ == "__main__":
    main()
