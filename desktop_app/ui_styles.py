"""
Estilos CSS para la aplicación de escritorio
"""

MAIN_STYLESHEET = """
QMainWindow {
    background-color: #f5f5f5;
}

QLabel {
    color: #333333;
}

QLineEdit, QDoubleSpinBox, QSpinBox, QComboBox {
    background-color: white;
    border: 1px solid #cccccc;
    border-radius: 4px;
    padding: 6px;
    font-size: 11px;
}

QLineEdit:focus, QDoubleSpinBox:focus, QSpinBox:focus, QComboBox:focus {
    border: 2px solid #007bff;
    background-color: #fafafa;
}

QCheckBox {
    spacing: 5px;
    font-size: 11px;
}

QPushButton {
    background-color: #007bff;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px 16px;
    font-weight: bold;
    font-size: 11px;
}

QPushButton:hover {
    background-color: #0056b3;
}

QPushButton:pressed {
    background-color: #004085;
}

QPushButton#buttonSave {
    background-color: #28a745;
}

QPushButton#buttonSave:hover {
    background-color: #218838;
}

QGroupBox {
    border: 1px solid #dddddd;
    border-radius: 4px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 3px 0 3px;
}

QTabWidget::pane {
    border: 1px solid #cccccc;
}

QTabBar::tab {
    background-color: #e9ecef;
    color: #333333;
    padding: 6px 12px;
    border: 1px solid #cccccc;
}

QTabBar::tab:selected {
    background-color: #007bff;
    color: white;
}

QTableWidget {
    border: 1px solid #cccccc;
    background-color: white;
    gridline-color: #eeeeee;
}

QTableWidget::item {
    padding: 4px;
}

QHeaderView::section {
    background-color: #f8f9fa;
    padding: 4px;
    border: 1px solid #cccccc;
    font-weight: bold;
}

QTextEdit {
    background-color: white;
    border: 1px solid #cccccc;
    border-radius: 4px;
    padding: 6px;
}

QScrollBar:vertical {
    background-color: #f5f5f5;
    width: 12px;
    border: 1px solid #cccccc;
}

QScrollBar::handle:vertical {
    background-color: #cccccc;
    border-radius: 6px;
}

QScrollBar::handle:vertical:hover {
    background-color: #999999;
}
"""

DARK_STYLESHEET = """
QMainWindow {
    background-color: #121212;
}

QLabel {
    color: #f0f0f0;
}

QLineEdit, QDoubleSpinBox, QSpinBox, QComboBox {
    background-color: #1e1e1e;
    color: #f0f0f0;
    border: 1px solid #444444;
    border-radius: 4px;
    padding: 6px;
    font-size: 11px;
}

QLineEdit:focus, QDoubleSpinBox:focus, QSpinBox:focus, QComboBox:focus {
    border: 2px solid #4d90fe;
    background-color: #292929;
}

QCheckBox {
    spacing: 5px;
    font-size: 11px;
    color: #f0f0f0;
}

QPushButton {
    background-color: #2a65c7;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px 16px;
    font-weight: bold;
    font-size: 11px;
}

QPushButton:hover {
    background-color: #3b81e0;
}

QPushButton:pressed {
    background-color: #1f4f9a;
}

QPushButton#buttonSave {
    background-color: #28a745;
}

QPushButton#buttonSave:hover {
    background-color: #218838;
}

QGroupBox {
    border: 1px solid #303030;
    border-radius: 4px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: bold;
    color: #f0f0f0;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 3px 0 3px;
}

QTabWidget::pane {
    border: 1px solid #303030;
}

QTabBar::tab {
    background-color: #1f1f1f;
    color: #e0e0e0;
    padding: 6px 12px;
    border: 1px solid #303030;
}

QTabBar::tab:selected {
    background-color: #2c70ff;
    color: white;
}

QTableWidget {
    border: 1px solid #303030;
    background-color: #181818;
    color: #e0e0e0;
    gridline-color: #333333;
}

QTableWidget::item {
    padding: 4px;
}

QHeaderView::section {
    background-color: #202020;
    padding: 4px;
    border: 1px solid #303030;
    font-weight: bold;
    color: #e0e0e0;
}

QTextEdit {
    background-color: #1e1e1e;
    border: 1px solid #303030;
    border-radius: 4px;
    padding: 6px;
    color: #e0e0e0;
}

QScrollBar:vertical {
    background-color: #181818;
    width: 12px;
    border: 1px solid #303030;
}

QScrollBar::handle:vertical {
    background-color: #444444;
    border-radius: 6px;
}

QScrollBar::handle:vertical:hover {
    background-color: #5c5c5c;
}
"""

ERROR_STYLE = """
QLineEdit {
    background-color: #ffe6e6;
    border: 2px solid #ff6b6b;
}
"""

SUCCESS_STYLE = """
background-color: #d4edda;
border: 1px solid #c3e6cb;
color: #155724;
padding: 10px;
border-radius: 4px;
"""

WARNING_STYLE = """
background-color: #fff3cd;
border: 1px solid #ffeaa7;
color: #856404;
padding: 10px;
border-radius: 4px;
"""
