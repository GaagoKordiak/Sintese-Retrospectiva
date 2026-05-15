@echo off
echo Configurando o ambiente virtual para o Dashboard de Retrospectivas...

REM Verifica se o Python esta disponivel no PATH
python --version >nul 2>&1
if errorlevel 1 (
    echo [AVISO] Python nao encontrado no sistema.
    echo Iniciando download e instalacao automatica do Python 3.11...
    echo.
    
    REM Baixa o instalador do Python usando curl
    curl -L -o python_installer.exe https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe
    
    if not exist python_installer.exe (
        echo [ERRO] Falha ao baixar o instalador do Python. Por favor, instale manualmente.
        pause
        exit /b 1
    )

    echo Instalando Python silenciosamente ^(isso pode levar alguns minutos^)...
    start /wait python_installer.exe /quiet InstallAllUsers=0 PrependPath=1 Include_pip=1
    
    echo Limpando o arquivo de instalacao...
    del python_installer.exe

    REM Atualiza a variavel PATH apenas na sessao atual para continuar o script sem precisar reiniciar o terminal
    set "PATH=%LOCALAPPDATA%\Programs\Python\Python311;%LOCALAPPDATA%\Programs\Python\Python311\Scripts;%PATH%"
    
    echo [INFO] Python instalado com sucesso!
    echo.
)

echo Criando ambiente virtual na pasta 'venv'...
python -m venv venv

echo Ativando o ambiente e instalando dependencias do requirements.txt...
call venv\Scripts\activate.bat && pip install -r requirements.txt

echo.
echo --- INSTALACAO CONCLUIDA ---
echo.
echo Para iniciar a aplicacao, execute o arquivo 'run.bat'.