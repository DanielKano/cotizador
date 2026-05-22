@echo off
REM Script para ejecutar la aplicación de escritorio en Windows
REM Uso: ejecutar run.bat

cd /d "%~dp0"

REM Verificar si existe el entorno virtual
if not exist "venv" (
    echo Creando entorno virtual...
    python -m venv venv
)

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Instalar dependencias
echo Instalando dependencias...
pip install -r requirements_desktop.txt > nul 2>&1

REM Ejecutar la aplicación
echo Iniciando Cotización App...
python main.py
