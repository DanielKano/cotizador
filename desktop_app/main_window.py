"""
Interfaz gráfica principal - Aplicación de escritorio para cotizaciones
Desarrollada con PySide6
"""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout,
    QLabel, QLineEdit, QDoubleSpinBox, QSpinBox, QComboBox, QCheckBox,
    QPushButton, QGroupBox, QTabWidget, QTableWidget, QTableWidgetItem,
    QMessageBox, QFileDialog, QScrollArea, QFrame
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QIcon, QFont
from datetime import datetime
from pathlib import Path
import os

from calculator_logic import Nacional2Calculator, MOCK_PAYMENT_COMMISSIONS
from pdf_generator import PDFGenerator
from ui_styles import MAIN_STYLESHEET, DARK_STYLESHEET

class QuotationApp(QMainWindow):
    """Aplicación principal de cotizaciones"""
    
    def __init__(self, stylesheet: str = MAIN_STYLESHEET):
        super().__init__()
        self.setWindowTitle("Sistema de Cotización - tanas de Aluminio")
        self.setGeometry(100, 100, 1400, 900)
        self.stylesheet = stylesheet
        self.current_theme = "Oscuro" if stylesheet == DARK_STYLESHEET else "Claro"
        self.setStyleSheet(self.stylesheet)
        
        self.calculator = Nacional2Calculator()
        self.current_calculation = None
        self.quote_number = self._generate_quote_number()
        
        self._setup_ui()
    
    def _generate_quote_number(self) -> str:
        """Genera número de cotización único"""
        now = datetime.now()
        return f"COT-{now.strftime('%Y%m%d%H%M%S')}"
    
    def _setup_ui(self):
        """Configura la interfaz de usuario"""
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        main_layout = QHBoxLayout()
        main_widget.setLayout(main_layout)
        
        # Panel izquierdo - Formulario
        left_panel = self._create_form_panel()
        main_layout.addWidget(left_panel, 1)
        
        # Panel derecho - Resultados
        right_panel = self._create_results_panel()
        main_layout.addWidget(right_panel, 1)
    
    def _create_form_panel(self) -> QWidget:
        """Crea el panel del formulario (izquierda) con diseño mejorado y más amigable"""
        panel = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(12)  # Espaciado entre grupos

        # Scroll para formularios largos
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)  # Sin borde para integración visual
        form_content = QWidget()
        form_layout = QVBoxLayout(form_content)
        form_layout.setSpacing(15)

        # ========== SECCIÓN CLIENTE ==========
        customer_group = QGroupBox("👤 CLIENTE (Opcional)")
        customer_layout = QFormLayout()
        customer_layout.setSpacing(8)
        customer_layout.setLabelAlignment(Qt.AlignRight)

        self.customer_name_input = QLineEdit()
        self.customer_name_input.setPlaceholderText("Ej: Juan Pérez")
        customer_layout.addRow("Nombre:", self.customer_name_input)

        self.customer_email_input = QLineEdit()
        self.customer_email_input.setPlaceholderText("cliente@ejemplo.com")
        customer_layout.addRow("Email:", self.customer_email_input)

        customer_group.setLayout(customer_layout)
        form_layout.addWidget(customer_group)

        # ========== SECCIÓN MEDIDAS ==========
        measures_group = QGroupBox("📏 MEDIDAS (milímetros)")
        measures_layout = QFormLayout()
        measures_layout.setSpacing(8)

        self.largo_input = QDoubleSpinBox()
        self.largo_input.setRange(100, 5000)
        self.largo_input.setValue(2500)
        self.largo_input.setSingleStep(100)
        self.largo_input.setSuffix(" mm")
        self.largo_input.setAccelerated(False)
        self.largo_input.setToolTip("Largo horizontal de la ventana (mínimo 100 mm)\nUsa las flechas o escribe directamente")
        measures_layout.addRow("Largo:", self.largo_input)

        self.alto_input = QDoubleSpinBox()
        self.alto_input.setRange(100, 5000)
        self.alto_input.setValue(2000)
        self.alto_input.setSingleStep(100)
        self.alto_input.setSuffix(" mm")
        self.alto_input.setAccelerated(False)
        self.alto_input.setToolTip("Alto vertical de la ventana (mínimo 100 mm)\nUsa las flechas o escribe directamente")
        measures_layout.addRow("Alto:", self.alto_input)

        measures_group.setLayout(measures_layout)
        form_layout.addWidget(measures_group)

        # ========== SECCIÓN HOJAS ==========
        leaves_group = QGroupBox("🚪 CONFIGURACIÓN DE HOJAS")
        leaves_layout = QFormLayout()
        leaves_layout.setSpacing(8)

        self.hojas_corredizas_input = QSpinBox()
        self.hojas_corredizas_input.setRange(0, 10)
        self.hojas_corredizas_input.setValue(2)
        self.hojas_corredizas_input.setAccelerated(False)
        self.hojas_corredizas_input.setToolTip("Hojas que se deslizan horizontalmente")
        leaves_layout.addRow("Corredizas:", self.hojas_corredizas_input)

        self.hojas_fijas_input = QSpinBox()
        self.hojas_fijas_input.setRange(0, 10)
        self.hojas_fijas_input.setValue(0)
        self.hojas_fijas_input.setAccelerated(False)
        self.hojas_fijas_input.setToolTip("Hojas fijas sin apertura")
        leaves_layout.addRow("Fijas:", self.hojas_fijas_input)

        self.intermedios_input = QSpinBox()
        self.intermedios_input.setRange(0, 20)
        self.intermedios_input.setValue(0)
        self.intermedios_input.setAccelerated(False)
        self.intermedios_input.setToolTip("Perfiles verticales intermedios")
        leaves_layout.addRow("Intermedios:", self.intermedios_input)

        self.cerchados_input = QSpinBox()
        self.cerchados_input.setRange(0, 20)
        self.cerchados_input.setValue(0)
        self.cerchados_input.setAccelerated(False)
        self.cerchados_input.setToolTip("Perfiles horizontales de refuerzo")
        leaves_layout.addRow("Cerchados:", self.cerchados_input)

        leaves_group.setLayout(leaves_layout)
        form_layout.addWidget(leaves_group)

        # ========== SECCIÓN MATERIALES ==========
        materials_group = QGroupBox("🎨 MATERIALES")
        materials_layout = QFormLayout()
        materials_layout.setSpacing(8)

        self.color_combo = QComboBox()
        self.color_combo.addItems(["Blanco", "Negro", "Natural Mate", "Nogal Brillante", "Duro E"])
        self.color_combo.setToolTip("Acabado del aluminio")
        materials_layout.addRow("Color:", self.color_combo)

        self.glass_type_combo = QComboBox()
        self.glass_type_combo.addItems(["Claro 6mm", "Claro 4mm", "Filtrasol"])
        self.glass_type_combo.setToolTip("Tipo y espesor del vidrio")
        materials_layout.addRow("Cristal:", self.glass_type_combo)

        materials_group.setLayout(materials_layout)
        form_layout.addWidget(materials_group)

        # ========== SECCIÓN SERVICIOS ==========
        services_group = QGroupBox("🛠️ SERVICIOS ADICIONALES (Opcional)")
        services_layout = QVBoxLayout()
        services_layout.setSpacing(6)

        self.service_boquilla = QCheckBox("Boquilla — $50.00")
        self.service_boquilla.setToolTip("Colocación de boquilla perimetral")
        self.service_retiro = QCheckBox("Retiro — $100.00")
        self.service_retiro.setToolTip("Desmontaje y retiro de ventana existente")
        self.service_cascajo = QCheckBox("Cascajo — $75.00")
        self.service_cascajo.setToolTip("Retiro de escombros")

        services_layout.addWidget(self.service_boquilla)
        services_layout.addWidget(self.service_retiro)
        services_layout.addWidget(self.service_cascajo)
        services_group.setLayout(services_layout)
        form_layout.addWidget(services_group)

        # ========== SECCIÓN PAGO Y CANTIDAD ==========
        payment_group = QGroupBox("💰 PAGO Y CANTIDAD")
        payment_layout = QFormLayout()
        payment_layout.setSpacing(8)

        self.payment_combo = QComboBox()
        self.payment_combo.addItems(["E (Efectivo)", "1 pago", "3 cuotas", "6 cuotas", "9 cuotas", "12 cuotas"])
        self.payment_combo.setToolTip("Efectivo no incluye recargo. Las cuotas tienen factor MSI")
        payment_layout.addRow("Forma de pago:", self.payment_combo)

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Claro", "Oscuro"])
        self.theme_combo.setCurrentText(self.current_theme)
        self.theme_combo.setToolTip("Selecciona el tema de la aplicación")
        self.theme_combo.currentTextChanged.connect(self.on_theme_changed)
        payment_layout.addRow("Tema:", self.theme_combo)

        self.cantidad_input = QSpinBox()
        self.cantidad_input.setRange(1, 100)
        self.cantidad_input.setValue(1)
        self.cantidad_input.setAccelerated(False)
        self.cantidad_input.setToolTip("Número de ventanas idénticas")
        payment_layout.addRow("Cantidad:", self.cantidad_input)

        self.margin_input = QDoubleSpinBox()
        self.margin_input.setRange(0, 200)
        self.margin_input.setValue(30)
        self.margin_input.setSingleStep(5)
        self.margin_input.setSuffix(" %")
        self.margin_input.setAccelerated(False)
        self.margin_input.setToolTip("Margen de ganancia sobre el costo directo (0-200%)")
        payment_layout.addRow("Margen:", self.margin_input)

        payment_group.setLayout(payment_layout)
        form_layout.addWidget(payment_group)

        # ========== BOTONES DE ACCIÓN ==========
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)

        self.btn_calculate = QPushButton("📊 CALCULAR COTIZACIÓN")
        self.btn_calculate.clicked.connect(self.on_calculate)
        self.btn_calculate.setMinimumHeight(45)
        self.btn_calculate.setFont(QFont("Arial", 11, QFont.Bold))
        self.btn_calculate.setToolTip("Calcula el costo total según los parámetros ingresados")

        self.btn_save = QPushButton("💾 GUARDAR Y DESCARGAR")
        self.btn_save.setObjectName("buttonSave")
        self.btn_save.clicked.connect(self.on_save_and_download)
        self.btn_save.setMinimumHeight(45)
        self.btn_save.setFont(QFont("Arial", 11, QFont.Bold))
        self.btn_save.setEnabled(False)
        self.btn_save.setToolTip("Guarda la cotización y genera los PDFs")

        buttons_layout.addWidget(self.btn_calculate)
        buttons_layout.addWidget(self.btn_save)
        form_layout.addLayout(buttons_layout)

        # Espaciador final para evitar que los botones queden pegados al borde
        form_layout.addStretch()

        scroll.setWidget(form_content)
        layout.addWidget(scroll)
        panel.setLayout(layout)

        return panel
    
    def _create_results_panel(self) -> QWidget:
        """Crea el panel de resultados (derecha)"""
        panel = QWidget()
        layout = QVBoxLayout()
        
        # Título de resultados
        title = QLabel("RESULTADOS DE CÁLCULO")
        title_font = QFont("Arial", 14, QFont.Bold)
        title.setFont(title_font)
        layout.addWidget(title)
        
        # Tabs para diferentes vistas
        self.results_tabs = QTabWidget()
        
        # Tab 1: Desglose de costos
        self.costs_table = QTableWidget()
        self.costs_table.setColumnCount(2)
        self.costs_table.setHorizontalHeaderLabels(["Concepto", "Monto"])
        self.results_tabs.addTab(self.costs_table, "Costos")
        
        # Tab 2: Aluminio
        self.aluminum_table = QTableWidget()
        self.aluminum_table.setColumnCount(4)
        self.aluminum_table.setHorizontalHeaderLabels(["Perfil", "ML", "$/ML", "Total"])
        self.results_tabs.addTab(self.aluminum_table, "Aluminio")
        
        # Tab 3: Cristal y Herrajes
        self.materials_table = QTableWidget()
        self.materials_table.setColumnCount(3)
        self.materials_table.setHorizontalHeaderLabels(["Descripción", "Cantidad", "Monto"])
        self.results_tabs.addTab(self.materials_table, "Cristal/Herrajes")
        
        # Tab 4: Opciones de pago
        self.payment_options_table = QTableWidget()
        self.payment_options_table.setColumnCount(2)
        self.payment_options_table.setHorizontalHeaderLabels(["Plan", "Cuota/Total"])
        self.results_tabs.addTab(self.payment_options_table, "Opciones de Pago")
        
        layout.addWidget(self.results_tabs)
        panel.setLayout(layout)
        return panel
    
    def on_calculate(self):
        """Ejecuta el cálculo de cotización"""
        # Recopilar datos del formulario
        data = {
            "largo": self.largo_input.value(),
            "alto": self.alto_input.value(),
            "hojas_corredizas": self.hojas_corredizas_input.value(),
            "hojas_fijas": self.hojas_fijas_input.value(),
            "intermedios": self.intermedios_input.value(),
            "cerchados": self.cerchados_input.value(),
            "color": self.color_combo.currentText(),
            "glass_type": self.glass_type_combo.currentText(),
            "servicios": {
                "boquilla": self.service_boquilla.isChecked(),
                "retiro": self.service_retiro.isChecked(),
                "cascajo": self.service_cascajo.isChecked()
            },
            "forma_pago": self.payment_combo.currentText().split()[0],  # Tomar solo la letra
            "cantidad": self.cantidad_input.value(),
            "margin": 1 + (self.margin_input.value() / 100)
        }
        
        # Calcular
        result = self.calculator.calculate_full_quotation(data)
        
        if "error" in result:
            QMessageBox.critical(self, "Error de Cálculo", result["error"])
            return
        
        self.current_calculation = result
        
        # Mostrar resultados
        self._display_results(result)
        
        # Habilitar botón de guardar
        self.btn_save.setEnabled(True)
        
        QMessageBox.information(self, "Éxito", "Cotización calculada correctamente")
    
    def on_theme_changed(self, theme: str):
        """Aplica tema claro u oscuro en tiempo real"""
        self.current_theme = theme
        self.stylesheet = DARK_STYLESHEET if theme == "Oscuro" else MAIN_STYLESHEET
        self.setStyleSheet(self.stylesheet)

    def _display_results(self, result: dict):
        """Muestra los resultados en las tablas"""
        totals = result["totals"]
        costs = result["costs_breakdown"]
        
        # Tab 1: Costos
        self.costs_table.setRowCount(0)
        cost_items = [
            ("Aluminio", totals["aluminum_total"]),
            ("Cristal", totals["crystal_total"]),
            ("Herrajes", totals["hardware_total"]),
            ("Servicios", totals["services_total"]),
            ("Subtotal", totals["subtotal"]),
            (f"Ganancia ({totals['margin_percentage']:.1f}%)", totals["margin_amount"]),
            ("Subtotal con Ganancia", totals["subtotal_with_margin"]),
            (f"MSI Factor (x{totals['msi_factor']})", totals["subtotal_with_msi"]),
            (f"IVA ({totals['iva_percentage']:.1f}%)", totals["iva_amount"]),
            ("TOTAL FINAL", totals["total_amount"]),
        ]
        
        for i, (concept, amount) in enumerate(cost_items):
            self.costs_table.insertRow(i)
            self.costs_table.setItem(i, 0, QTableWidgetItem(concept))
            amount_item = QTableWidgetItem(f"$ {amount:.2f}")
            amount_item.setTextAlignment(Qt.AlignRight)
            self.costs_table.setItem(i, 1, amount_item)
        
        self.costs_table.resizeColumnsToContents()
        
        # Tab 2: Aluminio
        self.aluminum_table.setRowCount(0)
        aluminum = costs["aluminum"]
        for i, (key, profile) in enumerate(aluminum.items()):
            self.aluminum_table.insertRow(i)
            self.aluminum_table.setItem(i, 0, QTableWidgetItem(profile["description"]))
            self.aluminum_table.setItem(i, 1, QTableWidgetItem(f"{profile['ml']:.2f}"))
            self.aluminum_table.setItem(i, 2, QTableWidgetItem(f"$ {profile['price_per_m']:.2f}"))
            self.aluminum_table.setItem(i, 3, QTableWidgetItem(f"$ {profile['total']:.2f}"))
        
        self.aluminum_table.resizeColumnsToContents()
        
        # Tab 3: Cristal y Herrajes
        self.materials_table.setRowCount(0)
        row = 0
        
        # Cristal
        self.materials_table.insertRow(row)
        self.materials_table.setItem(row, 0, QTableWidgetItem(f"Cristal: {costs['crystal']['type']}"))
        self.materials_table.setItem(row, 1, QTableWidgetItem(f"{costs['crystal']['area_m2']:.4f} m²"))
        self.materials_table.setItem(row, 2, QTableWidgetItem(f"$ {costs['crystal']['total']:.2f}"))
        row += 1
        
        # Herrajes
        for hardware in costs["hardware"]:
            self.materials_table.insertRow(row)
            self.materials_table.setItem(row, 0, QTableWidgetItem(hardware["description"]))
            self.materials_table.setItem(row, 1, QTableWidgetItem(str(hardware["qty"])))
            self.materials_table.setItem(row, 2, QTableWidgetItem(f"$ {hardware['total']:.2f}"))
            row += 1
        
        # Servicios
        for service in costs["services"]:
            self.materials_table.insertRow(row)
            self.materials_table.setItem(row, 0, QTableWidgetItem(service["description"]))
            self.materials_table.setItem(row, 1, QTableWidgetItem("-"))
            self.materials_table.setItem(row, 2, QTableWidgetItem(f"$ {service['price']:.2f}"))
            row += 1
        
        self.materials_table.resizeColumnsToContents()
        
        # Tab 4: Opciones de pago
        self.payment_options_table.setRowCount(0)
        months = totals["months"]
        monthly = totals["monthly_payment"]
        total = totals["total_amount"]
        
        payment_options = [
            ("Efectivo (Total)", f"$ {total:.2f}"),
            ("1 Pago", f"$ {total:.2f}"),
        ]
        
        for i in range(3, months + 1):
            payment_options.append((f"{i} Cuotas", f"$ {monthly:.2f} c/u"))
        
        for i, (plan, amount) in enumerate(payment_options):
            self.payment_options_table.insertRow(i)
            self.payment_options_table.setItem(i, 0, QTableWidgetItem(plan))
            self.payment_options_table.setItem(i, 1, QTableWidgetItem(amount))
        
        self.payment_options_table.resizeColumnsToContents()
    
    def on_save_and_download(self):
        """Guarda la cotización y descarga los PDFs"""
        if self.current_calculation is None:
            QMessageBox.warning(self, "Advertencia", "Primero debe calcular una cotización")
            return
        
        # Seleccionar carpeta de destino
        folder = QFileDialog.getExistingDirectory(
            self, 
            "Seleccione carpeta para guardar PDFs",
            str(Path.home() / "Downloads")
        )
        
        if not folder:
            return
        
        try:
            # Generar PDFs
            quote_number = self.quote_number
            
            pdf_gen = PDFGenerator()
            quotation_pdf = pdf_gen.generate_quotation_pdf(
                quote_number,
                self.current_calculation,
                self.customer_name_input.text(),
                self.customer_email_input.text()
            )
            
            bom_pdf = pdf_gen.generate_bom_pdf(
                quote_number,
                self.current_calculation
            )
            
            # Guardar archivos
            today = datetime.now().strftime("%Y%m%d")
            quotation_filename = f"Cotizacion_{quote_number}_{today}.pdf"
            bom_filename = f"Despiece_{quote_number}_{today}.pdf"
            
            quotation_path = pdf_gen.save_pdf(quotation_pdf, quotation_filename, folder)
            bom_path = pdf_gen.save_pdf(bom_pdf, bom_filename, folder)
            
            QMessageBox.information(
                self,
                "Éxito",
                f"PDFs generados correctamente:\n\n"
                f"Cotización: {quotation_filename}\n"
                f"Despiece: {bom_filename}\n\n"
                f"Guardados en:\n{folder}"
            )
            
            # Generar nuevo número de cotización
            self.quote_number = self._generate_quote_number()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar PDFs:\n{str(e)}")
