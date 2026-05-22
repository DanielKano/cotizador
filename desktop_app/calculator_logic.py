"""
Lógica del calculador Nacional 2" - Migrada del backend
Compatible con la aplicación de escritorio PySide6
"""

from typing import Dict, List, Tuple, Any
from decimal import Decimal

# Mapeo de colores a columnas en base de datos
COLOR_MAPPING = {
    "Blanco": "price_blanco",
    "Negro": "price_negro",
    "Natural Mate": "price_natural",
    "Nogal Brillante": "price_madera",
    "Duro E": "price_duro_e"
}

# Perfiles de aluminio Nacional 2" (EN MILÍMETROS)
NACIONAL_2_PROFILES = {
    "contramarco": {
        "description": "Contramarco",
        "calculation": lambda l, h, hojas, **kw: (l + h) * 2
    },
    "traslape_horiz": {
        "description": "Traslape Horizontal",
        "calculation": lambda l, h, hojas, **kw: l * hojas
    },
    "traslape_vert": {
        "description": "Traslape Vertical",
        "calculation": lambda l, h, hojas, **kw: h * hojas
    },
    "zocalo": {
        "description": "Zócalo",
        "calculation": lambda l, h, **kw: l
    },
    "tapeta_horiz": {
        "description": "Tapeta Horizontal",
        "calculation": lambda l, h, **kw: l * 2
    },
    "tapeta_vert": {
        "description": "Tapeta Vertical",
        "calculation": lambda l, h, **kw: h * 2
    },
    "carril_superior": {
        "description": "Carril Superior",
        "calculation": lambda l, h, **kw: l
    },
    "carril_inferior": {
        "description": "Carril Inferior",
        "calculation": lambda l, h, **kw: l
    },
    "jamba_izq": {
        "description": "Jamba Izquierda",
        "calculation": lambda l, h, **kw: h
    },
    "jamba_der": {
        "description": "Jamba Derecha",
        "calculation": lambda l, h, **kw: h
    },
    "dintel": {
        "description": "Dintel",
        "calculation": lambda l, h, **kw: l
    },
    "antepecho": {
        "description": "Antepecho",
        "calculation": lambda l, h, **kw: l
    },
    "intermedios": {
        "description": "Intermedios",
        "calculation": lambda l, h, intermedios, **kw: intermedios * l if intermedios > 0 else 0
    },
    "cerchados": {
        "description": "Cerchados",
        "calculation": lambda l, h, cerchados, **kw: (cerchados * l) * 1.2  # 20% waste
    }
}

# Precios mock por perfil (MXN por metro)
MOCK_PROFILE_PRICES = {
    "contramarco": {"price_blanco": 45.00, "price_negro": 48.00, "price_natural": 42.00, "price_madera": 52.00, "price_duro_e": 55.00},
    "traslape_horiz": {"price_blanco": 35.00, "price_negro": 37.00, "price_natural": 33.00, "price_madera": 40.00, "price_duro_e": 42.00},
    "traslape_vert": {"price_blanco": 35.00, "price_negro": 37.00, "price_natural": 33.00, "price_madera": 40.00, "price_duro_e": 42.00},
    "zocalo": {"price_blanco": 28.00, "price_negro": 30.00, "price_natural": 26.00, "price_madera": 32.00, "price_duro_e": 34.00},
    "tapeta_horiz": {"price_blanco": 32.00, "price_negro": 34.00, "price_natural": 30.00, "price_madera": 36.00, "price_duro_e": 38.00},
    "tapeta_vert": {"price_blanco": 32.00, "price_negro": 34.00, "price_natural": 30.00, "price_madera": 36.00, "price_duro_e": 38.00},
    "carril_superior": {"price_blanco": 38.00, "price_negro": 40.00, "price_natural": 36.00, "price_madera": 42.00, "price_duro_e": 44.00},
    "carril_inferior": {"price_blanco": 38.00, "price_negro": 40.00, "price_natural": 36.00, "price_madera": 42.00, "price_duro_e": 44.00},
    "jamba_izq": {"price_blanco": 42.00, "price_negro": 44.00, "price_natural": 40.00, "price_madera": 46.00, "price_duro_e": 48.00},
    "jamba_der": {"price_blanco": 42.00, "price_negro": 44.00, "price_natural": 40.00, "price_madera": 46.00, "price_duro_e": 48.00},
    "dintel": {"price_blanco": 45.00, "price_negro": 48.00, "price_natural": 42.00, "price_madera": 52.00, "price_duro_e": 55.00},
    "antepecho": {"price_blanco": 38.00, "price_negro": 40.00, "price_natural": 36.00, "price_madera": 42.00, "price_duro_e": 44.00},
    "intermedios": {"price_blanco": 32.00, "price_negro": 34.00, "price_natural": 30.00, "price_madera": 36.00, "price_duro_e": 38.00},
    "cerchados": {"price_blanco": 28.00, "price_negro": 30.00, "price_natural": 26.00, "price_madera": 32.00, "price_duro_e": 34.00}
}

# Precios de cristal por tipo (MXN por m²)
MOCK_GLASS_PRICES = {
    "Claro 6mm": {"price": 85.00, "factor": 2.5},
    "Claro 4mm": {"price": 65.00, "factor": 2.5},
    "Filtrasol": {"price": 120.00, "factor": 2.5}
}

# Herrajes mock (MXN por unidad)
MOCK_HARDWARE_ITEMS = {
    "bisagras": {"price": 15.00, "qty": 2},
    "manija": {"price": 8.00, "qty": 1},
    "cerradura": {"price": 12.00, "qty": 1}
}

# Servicios disponibles (MXN)
MOCK_SERVICES = {
    "boquilla": {"description": "Boquilla", "price": 50.00},
    "retiro": {"description": "Retiro", "price": 100.00},
    "cascajo": {"description": "Cascajo", "price": 75.00}
}

# Factores de comisión por forma de pago (MSI)
MOCK_PAYMENT_COMMISSIONS = {
    "E": 1.0,      # Efectivo
    "1": 1.0,      # 1 pago
    "3": 1.08,     # 3 cuotas
    "6": 1.12,     # 6 cuotas
    "9": 1.15,     # 9 cuotas
    "12": 1.18     # 12 cuotas
}

class Nacional2Calculator:
    """Calculador de cotizaciones para Nacional 2" de aluminio"""
    
    def __init__(self):
        self.iva_rate = 0.21  # IVA 21%
        self.default_margin = 1.3  # Margen 30%
    
    def validate_input(self, data: Dict[str, Any]) -> Tuple[bool, str]:
        """Valida que los datos de entrada sean correctos"""
        required = ["largo", "alto", "color", "glass_type", "forma_pago"]
        for field in required:
            if field not in data or data[field] is None:
                return False, f"Campo requerido: {field}"
        
        # Validar que largo y alto sean positivos
        try:
            largo = float(data["largo"])
            alto = float(data["alto"])
            if largo <= 0 or alto <= 0:
                return False, "Largo y Alto deben ser mayores a 0"
        except (ValueError, TypeError):
            return False, "Largo y Alto deben ser números"
        
        # Validar color
        if data["color"] not in COLOR_MAPPING:
            return False, f"Color inválido: {data['color']}"
        
        # Validar glass type
        if data["glass_type"] not in MOCK_GLASS_PRICES:
            return False, f"Tipo de cristal inválido: {data['glass_type']}"
        
        # Validar forma de pago
        if data["forma_pago"] not in MOCK_PAYMENT_COMMISSIONS:
            return False, f"Forma de pago inválida: {data['forma_pago']}"
        
        return True, "OK"
    
    def calculate_ml_values(self, largo: float, alto: float, 
                           hojas_corredizas: int, hojas_fijas: int,
                           intermedios: int, cerchados: int) -> Dict[str, float]:
        """Calcula metros lineales para cada perfil"""
        ml_values = {}
        
        params = {
            "l": largo,
            "h": alto,
            "hojas": hojas_corredizas,
            "intermedios": intermedios,
            "cerchados": cerchados
        }
        
        for profile_key, profile in NACIONAL_2_PROFILES.items():
            try:
                ml_values[profile_key] = profile["calculation"](**params)
            except Exception:
                ml_values[profile_key] = 0
        
        return ml_values
    
    def calculate_aluminum_cost(self, ml_values: Dict[str, float], 
                               color: str) -> Tuple[float, Dict[str, float]]:
        """Calcula costo total de aluminio y desglose"""
        color_key = COLOR_MAPPING.get(color, "price_blanco")
        total_cost = 0
        breakdown = {}
        
        for profile_key, ml in ml_values.items():
            if ml > 0:
                prices = MOCK_PROFILE_PRICES.get(profile_key, {})
                price_per_m = prices.get(color_key, 0)
                # Convertir de milímetros a metros (ml está en mm, precio está en MXN/metro)
                profile_cost = (ml / 1000) * price_per_m
                total_cost += profile_cost
                
                breakdown[profile_key] = {
                    "description": NACIONAL_2_PROFILES[profile_key]["description"],
                    "ml": round(ml / 1000, 2),  # Mostrar en metros
                    "price_per_m": price_per_m,
                    "total": round(profile_cost, 2)
                }
        
        return total_cost, breakdown
    
    def calculate_crystal_cost(self, largo: float, alto: float, 
                              glass_type: str) -> Tuple[float, Dict]:
        """Calcula costo de cristal"""
        area = (largo * alto) / 1000000  # Convertir mm² a m²
        glass_info = MOCK_GLASS_PRICES.get(glass_type, {})
        price_per_sqm = glass_info.get("price", 0)
        factor = glass_info.get("factor", 1)
        
        total_cost = area * price_per_sqm * factor
        
        return total_cost, {
            "type": glass_type,
            "area_m2": round(area, 4),
            "price_per_m2": price_per_sqm,
            "factor": factor,
            "total": round(total_cost, 2)
        }
    
    def calculate_hardware_cost(self, hojas_corredizas: int) -> Tuple[float, List[Dict]]:
        """Calcula costo de herrajes"""
        total_cost = 0
        breakdown = []
        
        for hardware_type, info in MOCK_HARDWARE_ITEMS.items():
            qty = info["qty"] * hojas_corredizas
            price_per_unit = info["price"]
            item_cost = qty * price_per_unit
            total_cost += item_cost
            
            breakdown.append({
                "description": hardware_type.upper(),
                "qty": qty,
                "price_per_unit": price_per_unit,
                "total": round(item_cost, 2)
            })
        
        return total_cost, breakdown
    
    def calculate_services_cost(self, services: Dict[str, bool]) -> Tuple[float, List[Dict]]:
        """Calcula costo de servicios"""
        total_cost = 0
        breakdown = []
        
        for service_key, is_selected in services.items():
            if is_selected and service_key in MOCK_SERVICES:
                service_info = MOCK_SERVICES[service_key]
                price = service_info["price"]
                total_cost += price
                breakdown.append({
                    "description": service_info["description"],
                    "price": price
                })
        
        return total_cost, breakdown
    
    def calculate_full_quotation(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Calcula cotización completa"""
        # Validar entrada
        is_valid, message = self.validate_input(data)
        if not is_valid:
            return {"error": message}
        
        # Extraer datos
        largo = float(data["largo"])
        alto = float(data["alto"])
        hojas_corredizas = int(data.get("hojas_corredizas", 2))
        hojas_fijas = int(data.get("hojas_fijas", 0))
        intermedios = int(data.get("intermedios", 0))
        cerchados = int(data.get("cerchados", 0))
        color = data["color"]
        glass_type = data["glass_type"]
        services = data.get("servicios", {})
        forma_pago = data["forma_pago"]
        cantidad = int(data.get("cantidad", 1))
        margin_percent = float(data.get("margin", self.default_margin))
        
        # Calcular componentes
        ml_values = self.calculate_ml_values(largo, alto, hojas_corredizas, 
                                            hojas_fijas, intermedios, cerchados)
        
        aluminum_cost, aluminum_breakdown = self.calculate_aluminum_cost(ml_values, color)
        crystal_cost, crystal_breakdown = self.calculate_crystal_cost(largo, alto, glass_type)
        hardware_cost, hardware_breakdown = self.calculate_hardware_cost(hojas_corredizas)
        services_cost, services_breakdown = self.calculate_services_cost(services)
        
        # Totales
        subtotal = (aluminum_cost + crystal_cost + hardware_cost + services_cost) * cantidad
        margin_amount = subtotal * (margin_percent - 1)
        subtotal_with_margin = subtotal + margin_amount
        
        # Aplicar MSI factor
        msi_factor = MOCK_PAYMENT_COMMISSIONS.get(forma_pago, 1.0)
        subtotal_with_msi = subtotal_with_margin * msi_factor
        
        # IVA
        iva_amount = subtotal_with_msi * self.iva_rate
        total_amount = subtotal_with_msi + iva_amount
        
        # Pago mensual
        months_map = {"E": 1, "1": 1, "3": 3, "6": 6, "9": 9, "12": 12}
        months = months_map.get(forma_pago, 1)
        monthly_payment = total_amount / months if months > 1 else total_amount
        
        return {
            "inputs": {
                "largo": largo,
                "alto": alto,
                "hojas_corredizas": hojas_corredizas,
                "hojas_fijas": hojas_fijas,
                "intermedios": intermedios,
                "cerchados": cerchados,
                "color": color,
                "glass_type": glass_type,
                "forma_pago": forma_pago,
                "cantidad": cantidad
            },
            "costs_breakdown": {
                "aluminum": aluminum_breakdown,
                "crystal": crystal_breakdown,
                "hardware": hardware_breakdown,
                "services": services_breakdown
            },
            "totals": {
                "aluminum_total": round(aluminum_cost, 2),
                "crystal_total": round(crystal_cost, 2),
                "hardware_total": round(hardware_cost, 2),
                "services_total": round(services_cost, 2),
                "subtotal": round(subtotal, 2),
                "margin_percentage": (margin_percent - 1) * 100,
                "margin_amount": round(margin_amount, 2),
                "subtotal_with_margin": round(subtotal_with_margin, 2),
                "msi_factor": msi_factor,
                "subtotal_with_msi": round(subtotal_with_msi, 2),
                "iva_percentage": self.iva_rate * 100,
                "iva_amount": round(iva_amount, 2),
                "total_amount": round(total_amount, 2),
                "monthly_payment": round(monthly_payment, 2),
                "months": months
            }
        }
