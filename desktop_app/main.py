"""
Punto de entrada para la aplicación de escritorio
Ejecutar con: python main.py
"""

import sys
from pathlib import Path

# Agregar directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon, QPalette
from main_window import QuotationApp
from ui_styles import MAIN_STYLESHEET, DARK_STYLESHEET


def is_system_dark_theme(app: QApplication) -> bool:
    palette = app.palette()
    window_color = palette.color(QPalette.Window)
    return window_color.lightness() < 128


def main():
    """Función principal de la aplicación"""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # Configurar apariencia
    app.setApplicationName("Cotización Ventanas de Aluminio")
    app.setApplicationVersion("1.0.0")
    
    stylesheet = DARK_STYLESHEET if is_system_dark_theme(app) else MAIN_STYLESHEET
    
    # Crear y mostrar ventana principal
    window = QuotationApp(stylesheet)
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
