"""
Generador de PDFs para cotizaciones y despieces
Adaptado del backend FastAPI para uso en aplicación de escritorio
"""

from datetime import datetime
from pathlib import Path
from typing import Dict, Any
import os
from jinja2 import Template
from weasyprint import HTML, CSS
import io

# Template para cotización (cliente)
QUOTATION_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <style>
        * { margin: 0; padding: 0; }
        body { font-family: Arial, sans-serif; color: #333; }
        .header { 
            background-color: #003d99; 
            color: white; 
            padding: 20px;
            text-align: center;
        }
        .header h1 { font-size: 24px; margin: 5px 0; }
        .header p { font-size: 12px; }
        .content { padding: 20px; }
        .section { margin-bottom: 20px; }
        .section-title { 
            background-color: #f0f0f0; 
            padding: 10px; 
            font-weight: bold;
            border-left: 4px solid #003d99;
        }
        table { width: 100%; border-collapse: collapse; margin-top: 10px; }
        th, td { padding: 8px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background-color: #f8f8f8; font-weight: bold; }
        .total-row { font-weight: bold; background-color: #f8f8f8; }
        .number { text-align: right; }
        .footer { 
            text-align: center; 
            padding: 20px; 
            font-size: 11px; 
            color: #666; 
            border-top: 1px solid #ddd;
            margin-top: 20px;
        }
        .quote-number { font-size: 14px; font-weight: bold; }
        .validity { color: #999; font-size: 11px; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="header">
        <h1>COTIZACIÓN</h1>
        <p>Sistema de Cotización - Ventanas de Aluminio</p>
    </div>
    
    <div class="content">
        <div class="quote-number">
            Cotización: {{ quote_number }}<br>
            Fecha: {{ date }}<br>
            <span class="validity">Válida por 30 días</span>
        </div>
        
        {% if customer_name %}
        <div class="section">
            <div class="section-title">CLIENTE</div>
            <p><strong>{{ customer_name }}</strong></p>
            {% if customer_email %}<p>{{ customer_email }}</p>{% endif %}
        </div>
        {% endif %}
        
        <div class="section">
            <div class="section-title">ESPECIFICACIONES</div>
            <table>
                <tr>
                    <th>Descripción</th>
                    <th class="number">Cantidad</th>
                    <th class="number">Precio Unitario</th>
                    <th class="number">Total</th>
                </tr>
                <tr>
                    <td>
                        Ventana Nacional 2"<br>
                        <small>
                            Medidas: {{ largo }}mm x {{ alto }}mm<br>
                            Color: {{ color }}<br>
                            Cristal: {{ glass_type }}<br>
                            Hojas Corredizas: {{ hojas_corredizas }} | Intermedios: {{ intermedios }} | Cerchados: {{ cerchados }}
                        </small>
                    </td>
                    <td class="number">{{ cantidad }}</td>
                    <td class="number">$ {{ price_unitario|round(2) }}</td>
                    <td class="number">$ {{ total_unitario|round(2) }}</td>
                </tr>
            </table>
        </div>
        
        <div class="section">
            <div class="section-title">DESGLOSE DE COSTOS</div>
            <table>
                <tr>
                    <th>Concepto</th>
                    <th class="number">Monto</th>
                </tr>
                <tr>
                    <td>Aluminio</td>
                    <td class="number">$ {{ aluminum_total|round(2) }}</td>
                </tr>
                <tr>
                    <td>Cristal</td>
                    <td class="number">$ {{ crystal_total|round(2) }}</td>
                </tr>
                <tr>
                    <td>Herrajes</td>
                    <td class="number">$ {{ hardware_total|round(2) }}</td>
                </tr>
                {% if services_total > 0 %}
                <tr>
                    <td>Servicios</td>
                    <td class="number">$ {{ services_total|round(2) }}</td>
                </tr>
                {% endif %}
                <tr class="total-row">
                    <td>Subtotal</td>
                    <td class="number">$ {{ subtotal|round(2) }}</td>
                </tr>
                <tr>
                    <td>Ganancia ({{ margin_percentage|round(1) }}%)</td>
                    <td class="number">$ {{ margin_amount|round(2) }}</td>
                </tr>
                <tr class="total-row">
                    <td>Subtotal con Ganancia</td>
                    <td class="number">$ {{ subtotal_with_margin|round(2) }}</td>
                </tr>
                <tr>
                    <td>Factor MSI ({{ forma_pago }}): x{{ msi_factor }}</td>
                    <td class="number">$ {{ subtotal_with_msi|round(2) }}</td>
                </tr>
                <tr>
                    <td>IVA ({{ iva_percentage|round(1) }}%)</td>
                    <td class="number">$ {{ iva_amount|round(2) }}</td>
                </tr>
                <tr class="total-row" style="font-size: 14px;">
                    <td>TOTAL</td>
                    <td class="number">$ {{ total_amount|round(2) }}</td>
                </tr>
            </table>
        </div>
        
        {% if months > 1 %}
        <div class="section">
            <div class="section-title">OPCIONES DE PAGO</div>
            <table>
                <tr>
                    <th>Plan</th>
                    <th class="number">Cuota</th>
                </tr>
                <tr>
                    <td>Efectivo</td>
                    <td class="number">$ {{ total_amount|round(2) }}</td>
                </tr>
                {% for i in range(1, months + 1) %}
                <tr>
                    <td>{{ months }} cuotas (cuota {{ i }})</td>
                    <td class="number">$ {{ monthly_payment|round(2) }}</td>
                </tr>
                {% endfor %}
            </table>
        </div>
        {% endif %}
    </div>
    
    <div class="footer">
        <p>© {{ year }} - Sistema de Cotización Automático</p>
        <p>Este documento es válido por 30 días a partir de la fecha de emisión.</p>
    </div>
</body>
</html>
"""

# Template para despiece de materiales (BOM)
BOM_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <style>
        * { margin: 0; padding: 0; }
        body { font-family: Arial, sans-serif; color: #333; }
        .header { 
            background-color: #cc0000; 
            color: white; 
            padding: 20px;
            text-align: center;
        }
        .header h1 { font-size: 24px; margin: 5px 0; }
        .header p { font-size: 12px; }
        .content { padding: 20px; }
        .section { margin-bottom: 20px; }
        .section-title { 
            background-color: #f0f0f0; 
            padding: 10px; 
            font-weight: bold;
            border-left: 4px solid #cc0000;
        }
        table { width: 100%; border-collapse: collapse; margin-top: 10px; }
        th, td { padding: 8px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background-color: #f8f8f8; font-weight: bold; }
        .total-row { font-weight: bold; background-color: #f8f8f8; }
        .number { text-align: right; }
        .quote-info { font-size: 12px; margin-bottom: 20px; }
    </style>
</head>
<body>
    <div class="header">
        <h1>DESPIECE DE MATERIALES</h1>
        <p>Bill of Materials - Ventanas de Aluminio</p>
    </div>
    
    <div class="content">
        <div class="quote-info">
            Cotización: {{ quote_number }}<br>
            Fecha: {{ date }}
        </div>
        
        <div class="section">
            <div class="section-title">ALUMINIO - PERFILES</div>
            <table>
                <tr>
                    <th>Descripción</th>
                    <th class="number">ML</th>
                    <th class="number">Precio/ML</th>
                    <th class="number">Total</th>
                </tr>
                {% for profile_key, profile in aluminum.items() %}
                <tr>
                    <td>{{ profile.description }}</td>
                    <td class="number">{{ profile.ml|round(2) }}</td>
                    <td class="number">$ {{ profile.price_per_m|round(2) }}</td>
                    <td class="number">$ {{ profile.total|round(2) }}</td>
                </tr>
                {% endfor %}
                <tr class="total-row">
                    <td>SUBTOTAL ALUMINIO</td>
                    <td class="number"></td>
                    <td class="number"></td>
                    <td class="number">$ {{ aluminum_total|round(2) }}</td>
                </tr>
            </table>
        </div>
        
        <div class="section">
            <div class="section-title">CRISTAL</div>
            <table>
                <tr>
                    <th>Tipo</th>
                    <th class="number">Área (m²)</th>
                    <th class="number">Precio/m²</th>
                    <th class="number">Factor</th>
                    <th class="number">Total</th>
                </tr>
                <tr>
                    <td>{{ crystal.type }}</td>
                    <td class="number">{{ crystal.area_m2|round(4) }}</td>
                    <td class="number">$ {{ crystal.price_per_m2|round(2) }}</td>
                    <td class="number">x{{ crystal.factor }}</td>
                    <td class="number">$ {{ crystal.total|round(2) }}</td>
                </tr>
                <tr class="total-row">
                    <td colspan="4">SUBTOTAL CRISTAL</td>
                    <td class="number">$ {{ crystal_total|round(2) }}</td>
                </tr>
            </table>
        </div>
        
        <div class="section">
            <div class="section-title">HERRAJES</div>
            <table>
                <tr>
                    <th>Descripción</th>
                    <th class="number">Cantidad</th>
                    <th class="number">Precio/Unit</th>
                    <th class="number">Total</th>
                </tr>
                {% for item in hardware %}
                <tr>
                    <td>{{ item.description }}</td>
                    <td class="number">{{ item.qty }}</td>
                    <td class="number">$ {{ item.price_per_unit|round(2) }}</td>
                    <td class="number">$ {{ item.total|round(2) }}</td>
                </tr>
                {% endfor %}
                <tr class="total-row">
                    <td colspan="2">SUBTOTAL HERRAJES</td>
                    <td class="number"></td>
                    <td class="number">$ {{ hardware_total|round(2) }}</td>
                </tr>
            </table>
        </div>
        
        {% if services %}
        <div class="section">
            <div class="section-title">SERVICIOS</div>
            <table>
                <tr>
                    <th>Descripción</th>
                    <th class="number">Precio</th>
                </tr>
                {% for item in services %}
                <tr>
                    <td>{{ item.description }}</td>
                    <td class="number">$ {{ item.price|round(2) }}</td>
                </tr>
                {% endfor %}
                <tr class="total-row">
                    <td>SUBTOTAL SERVICIOS</td>
                    <td class="number">$ {{ services_total|round(2) }}</td>
                </tr>
            </table>
        </div>
        {% endif %}
        
        <div class="section">
            <div class="section-title">TOTALES</div>
            <table>
                <tr>
                    <th>Concepto</th>
                    <th class="number">Monto</th>
                </tr>
                <tr>
                    <td>Aluminio</td>
                    <td class="number">$ {{ aluminum_total|round(2) }}</td>
                </tr>
                <tr>
                    <td>Cristal</td>
                    <td class="number">$ {{ crystal_total|round(2) }}</td>
                </tr>
                <tr>
                    <td>Herrajes</td>
                    <td class="number">$ {{ hardware_total|round(2) }}</td>
                </tr>
                {% if services_total > 0 %}
                <tr>
                    <td>Servicios</td>
                    <td class="number">$ {{ services_total|round(2) }}</td>
                </tr>
                {% endif %}
                <tr class="total-row">
                    <td>Subtotal Materiales</td>
                    <td class="number">$ {{ subtotal|round(2) }}</td>
                </tr>
                <tr>
                    <td>Ganancia ({{ margin_percentage|round(1) }}%)</td>
                    <td class="number">$ {{ margin_amount|round(2) }}</td>
                </tr>
                <tr class="total-row" style="font-size: 14px;">
                    <td>TOTAL CON GANANCIA</td>
                    <td class="number">$ {{ subtotal_with_margin|round(2) }}</td>
                </tr>
            </table>
        </div>
    </div>
</body>
</html>
"""

class PDFGenerator:
    """Genera PDFs de cotizaciones y despieces"""
    
    @staticmethod
    def generate_quotation_pdf(quote_number: str, calculation_result: Dict[str, Any], 
                              customer_name: str = "", customer_email: str = "") -> bytes:
        """Genera PDF de cotización para cliente"""
        
        # Preparar datos para el template
        data = calculation_result["inputs"]
        totals = calculation_result["totals"]
        costs = calculation_result["costs_breakdown"]
        
        template_data = {
            "quote_number": quote_number,
            "date": datetime.now().strftime("%d/%m/%Y"),
            "year": datetime.now().year,
            "customer_name": customer_name,
            "customer_email": customer_email,
            "largo": data["largo"],
            "alto": data["alto"],
            "color": data["color"],
            "glass_type": data["glass_type"],
            "hojas_corredizas": data["hojas_corredizas"],
            "intermedios": data["intermedios"],
            "cerchados": data["cerchados"],
            "cantidad": data["cantidad"],
            "forma_pago": data["forma_pago"],
            "price_unitario": totals["total_amount"] / data["cantidad"],
            "total_unitario": totals["total_amount"],
            "aluminum_total": totals["aluminum_total"],
            "crystal_total": totals["crystal_total"],
            "hardware_total": totals["hardware_total"],
            "services_total": totals["services_total"],
            "subtotal": totals["subtotal"],
            "margin_percentage": totals["margin_percentage"],
            "margin_amount": totals["margin_amount"],
            "subtotal_with_margin": totals["subtotal_with_margin"],
            "msi_factor": totals["msi_factor"],
            "subtotal_with_msi": totals["subtotal_with_msi"],
            "iva_percentage": totals["iva_percentage"],
            "iva_amount": totals["iva_amount"],
            "total_amount": totals["total_amount"],
            "monthly_payment": totals["monthly_payment"],
            "months": totals["months"]
        }
        
        template = Template(QUOTATION_TEMPLATE)
        html_content = template.render(**template_data)
        
        # Generar PDF
        pdf_bytes = HTML(string=html_content).write_pdf()
        return pdf_bytes
    
    @staticmethod
    def generate_bom_pdf(quote_number: str, calculation_result: Dict[str, Any]) -> bytes:
        """Genera PDF de despiece de materiales"""
        
        totals = calculation_result["totals"]
        costs = calculation_result["costs_breakdown"]
        data = calculation_result["inputs"]
        
        # Preparar desglose de aluminio
        aluminum_dict = {}
        for profile_key, profile in costs["aluminum"].items():
            aluminum_dict[profile_key] = profile
        
        template_data = {
            "quote_number": quote_number,
            "date": datetime.now().strftime("%d/%m/%Y"),
            "aluminum": aluminum_dict,
            "crystal": costs["crystal"],
            "hardware": costs["hardware"],
            "services": costs["services"],
            "aluminum_total": totals["aluminum_total"],
            "crystal_total": totals["crystal_total"],
            "hardware_total": totals["hardware_total"],
            "services_total": totals["services_total"],
            "subtotal": totals["subtotal"],
            "margin_percentage": totals["margin_percentage"],
            "margin_amount": totals["margin_amount"],
            "subtotal_with_margin": totals["subtotal_with_margin"]
        }
        
        template = Template(BOM_TEMPLATE)
        html_content = template.render(**template_data)
        
        # Generar PDF
        pdf_bytes = HTML(string=html_content).write_pdf()
        return pdf_bytes
    
    @staticmethod
    def save_pdf(pdf_bytes: bytes, filename: str, directory: str = ".") -> str:
        """Guarda PDF a disco y retorna la ruta"""
        path = Path(directory) / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, "wb") as f:
            f.write(pdf_bytes)
        
        return str(path)
