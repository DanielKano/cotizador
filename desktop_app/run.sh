#!/bin/bash
# Script para ejecutar la aplicación de escritorio en Linux/Mac
# Uso: chmod +x run.sh && ./run.sh

cd "$(dirname "$0")"

# Verificar si existe el entorno virtual
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
fi

# Activar entorno virtual
source venv/bin/activate

# Instalar dependencias
echo "📦 Instalando dependencias..."
pip install -r requirements_desktop.txt > /dev/null 2>&1

# Ejecutar la aplicación
echo "🚀 Iniciando Cotización App..."
python main.py
