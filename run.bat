@echo off
setlocal
cls

echo ==================================================
echo  Iniciando Dashboard Comparativo de Retrospectivas
echo ==================================================
echo.

REM --- Verifica se o ambiente virtual existe. Se nao, executa o setup. ---
if not exist "venv\Scripts\activate.bat" (
    echo [AVISO] Ambiente virtual 'venv' nao encontrado.
    echo         Executando 'setup.bat' para configurar o ambiente...
    echo.
    call setup.bat
    
    REM Verifica se o setup.bat falhou
    if errorlevel 1 (
        echo.
        echo [ERRO] A configuracao inicial do setup falhou. Nao e possivel continuar.
        pause
        exit /b 1
    )
    echo.
)

echo [INFO] Ativando o ambiente virtual...
call "venv\Scripts\activate.bat"

echo [INFO] Verificando e instalando dependencias (se necessario)...
pip install -r requirements.txt

echo [INFO] Iniciando a aplicacao Streamlit...
echo.
echo Pressione CTRL+C no terminal para encerrar o dashboard.
echo.

streamlit run main.py

echo.
echo [INFO] Dashboard encerrado.
pause