"""
Punto de entrada para la aplicación de escritorio
Ejecutar con: python main.py
"""

import sys
from pathlib import Path

# Agregar directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from main_window import QuotationApp

def main():
    """Función principal de la aplicación"""
    app = QApplication(sys.argv)
    
    # Configurar apariencia
    app.setApplicationName("Cotización Ventanas de Aluminio")
    app.setApplicationVersion("1.0.0")
    
    # Crear y mostrar ventana principal
    window = QuotationApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
