@echo off
chcp 65001 >nul
echo ==========================================
echo   SETUP - Frota SENAI (Windows)
echo ==========================================
echo.

REM Verifica se o manage.py existe
if not exist "manage.py" (
    echo [ERRO] manage.py nao encontrado!
    echo Execute este arquivo na pasta do projeto.
    pause
    exit /b 1
)

echo [1/6] Criando ambiente virtual...
python -m venv venv

echo [2/6] Ativando ambiente virtual...
call venv\Scripts\activate.bat

echo [3/6] Atualizando pip...
python -m pip install --upgrade pip

echo [4/6] Instalando dependencias...
pip install -r requirements.txt

echo [5/6] Criando diretorios de midia...
if not exist "media\vistorias" mkdir media\vistorias
if not exist "media\veiculos" mkdir media\veiculos
if not exist "staticfiles" mkdir staticfiles

echo [6/6] Rodando migrations...
python manage.py makemigrations
python manage.py migrate

echo.
echo ==========================================
echo   Setup concluido com sucesso!
echo ==========================================
echo.
echo Proximos passos:
echo   1. Crie o arquivo .env (veja .env.example)
echo   2. Crie o superusuario: python manage.py createsuperuser
echo   3. Rode o servidor: python manage.py runserver
echo.
pause
