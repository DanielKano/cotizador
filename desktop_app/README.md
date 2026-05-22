# 💻 Aplicación de Escritorio - Sistema de Cotización

**Versión:** 1.0.0  
**Tipo:** Aplicación de escritorio Python con interfaz gráfica  
**Plataforma:** Windows, Mac, Linux  
**Estado:** ✅ LISTA PARA USAR

---

## 🎯 ¿Qué es esto?

Una aplicación de **escritorio descargable** que reemplaza la versión web anterior. Ahora es un programa que se ejecuta directamente en tu computadora sin necesidad de servidor web.

**Características:**
- ✅ Interfaz gráfica intuitiva (PySide6)
- ✅ Cálculos de cotizaciones instantáneos
- ✅ Generación automática de PDFs
- ✅ Completamente portable
- ✅ Funciona sin internet
- ✅ No requiere navegador

---

## 🚀 INICIO RÁPIDO (30 segundos)

### Windows

**Opción 1: Script automático (Más fácil)**
```bash
cd desktop_app
run.bat
```

**Opción 2: Línea de comandos**
```bash
cd desktop_app
python main.py
```

### Linux/Mac

```bash
cd desktop_app
chmod +x run.sh
./run.sh
```

¡Listo! La aplicación se abrirá automáticamente.

---

## 📦 ESTRUCTURA

```
desktop_app/
│
├── 📄 main.py                     ← Ejecutar esto (punto de entrada)
├── 📄 main_window.py              Interfaz gráfica (650+ líneas)
├── 📄 calculator_logic.py         Lógica de cálculo (400+ líneas)
├── 📄 pdf_generator.py            Generación de PDFs (300+ líneas)
├── 📄 ui_styles.py                Estilos visuales (200+ líneas)
│
├── 📄 requirements_desktop.txt     Dependencias necesarias
├── 📄 run.bat                      Ejecutor para Windows
├── 📄 run.sh                       Ejecutor para Linux/Mac
│
├── 📄 build_exe.py                 Compilador a .exe (Windows)
├── 📄 build_installer.py           Creador de instalador (Windows)
│
└── 📁 dist/                        Carpeta de salida para .exe
```

---

## 💾 INSTALACIÓN

### Requisito: Python 3.8+

```bash
python --version  # Verificar versión
```

### Método 1: Automático (Recomendado)

**Windows:**
```bash
cd desktop_app
run.bat
```

**Linux/Mac:**
```bash
cd desktop_app
chmod +x run.sh
./run.sh
```

El script crea automáticamente el entorno virtual e instala dependencias.

### Método 2: Manual

```bash
cd desktop_app

# Crear entorno virtual
python -m venv venv

# Activar
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements_desktop.txt

# Ejecutar
python main.py
```

---

## 📋 PRIMEROS PASOS

1. **Ejecutar la aplicación** (ve arriba)
2. **Ver la interfaz:**
   - Panel izquierdo: Formulario de entrada
   - Panel derecho: Resultados de cálculo

3. **Rellenar el formulario:**
   - Medidas (Largo/Alto en mm)
   - Configuración de hojas
   - Seleccionar materiales
   - Elegir forma de pago

4. **Calcular:** Click en "📊 CALCULAR COTIZACIÓN"

5. **Descargar PDFs:** Click en "💾 GUARDAR Y DESCARGAR"
   - Cotización PDF (para cliente)
   - Despiece PDF (para interno)

---

## 🎨 INTERFAZ

### Lado Izquierdo - FORMULARIO

```
┌─────────────────────────────────────┐
│ CLIENTE (Opcional)                  │
│ ├─ Nombre: [_____________]          │
│ └─ Email:  [_____________]          │
│                                      │
│ MEDIDAS (mm)                        │
│ ├─ Largo: [2500] mm                 │
│ └─ Alto:  [2000] mm                 │
│                                      │
│ CONFIGURACIÓN DE HOJAS              │
│ ├─ Corredizas: [2]                  │
│ ├─ Fijas:      [0]                  │
│ ├─ Intermedios: [0]                 │
│ └─ Cerchados:   [0]                 │
│                                      │
│ MATERIALES                          │
│ ├─ Color:    [Blanco ▼]             │
│ └─ Cristal:  [Claro 6mm ▼]          │
│                                      │
│ SERVICIOS (Opcional)                │
│ ├─ ☐ Boquilla ($50)                 │
│ ├─ ☐ Retiro ($100)                  │
│ └─ ☐ Cascajo ($75)                  │
│                                      │
│ PAGO Y CANTIDAD                     │
│ ├─ Forma Pago: [Efectivo ▼]         │
│ ├─ Cantidad:   [1]                  │
│ └─ Margen (%): [30]                 │
│                                      │
│ [📊 CALCULAR] [💾 GUARDAR]          │
└─────────────────────────────────────┘
```

### Lado Derecho - RESULTADOS

**Tabs automáticos:**
1. **Costos** - Desglose total (Aluminio, Cristal, etc.)
2. **Aluminio** - Detalle de cada perfil (ML, precio, total)
3. **Cristal/Herrajes** - Materiales complementarios
4. **Opciones de Pago** - Planes de financiamiento

---

## 🧮 CÁLCULOS SOPORTADOS

### Nacional 2" (Aluminio)
- ✅ 14 perfiles de aluminio
- ✅ 5 colores
- ✅ 3 tipos de cristal
- ✅ 3 servicios adicionales
- ✅ 6 formas de pago (E/1/3/6/9/12 cuotas)

### Ejemplo de Cálculo:
```
Input: 2.5m x 2.0m, Blanco, Claro 6mm, 2 hojas

Resultados:
├─ Aluminio:    $500
├─ Cristal:     $750
├─ Herrajes:    $100
├─ Subtotal:    $1,350
├─ Ganancia 30%: $405
├─ Con Ganancia: $1,755
├─ MSI (Efectivo): x1.0
├─ IVA 21%:     $368
└─ TOTAL:       $2,123
```

---

## 📄 GENERACIÓN DE PDFs

### PDF 1: Cotización (Cliente)
- Datos del cliente
- Especificaciones de la ventana
- Desglose de costos
- Opciones de pago
- Válida por 30 días

### PDF 2: Despiece (Interno)
- Detalle de cada aluminio (ML)
- Cristal (área, precio)
- Herrajes (cantidades)
- Servicios
- Subtotales por material

**Formato:** Profesional con encabezados y tablas

---

## 🔨 CREAR EJECUTABLE (.exe)

Si quieres distribuir la app a usuarios sin Python:

### Paso 1: Instalar PyInstaller
```bash
pip install pyinstaller
```

### Paso 2: Compilar
```bash
cd desktop_app
python build_exe.py
```

### Resultado:
```
desktop_app/dist/CotizacionApp.exe  (~150-200 MB)
```

**Ventajas:**
- Un único archivo ejecutable
- No requiere Python instalado
- Portable a otros equipos
- Doble click para abrir

---

## 🎁 CREAR INSTALADOR (Opcional)

Si quieres un instalador profesional con desinstalador:

### Prerequisitos:
1. Tener compilado el .exe (paso anterior)
2. Descargar NSIS: https://nsis.sourceforge.io/
3. Instalar en: `C:\Program Files\NSIS\`

### Compilar:
```bash
cd desktop_app
python build_installer.py
```

### Resultado:
```
desktop_app/dist/CotizacionApp_Installer.exe  (~100 MB)
```

**El instalador incluye:**
- Menú Inicio / Accesos directos
- Desinstalador
- Integración Windows

---

## 🔧 DESARROLLO

Para modificar y mejorar la aplicación:

### Estructura de código:

**calculator_logic.py** (400+ líneas)
- Clase `Nacional2Calculator`
- Métodos de validación
- Cálculos de costos
- Fórmulas de márgenes e IVA

**main_window.py** (650+ líneas)
- Clase `QuotationApp` (ventana principal)
- Interfaz con PySide6
- Manejo de eventos
- Integración con calculador

**pdf_generator.py** (300+ líneas)
- Clase `PDFGenerator`
- Templates Jinja2
- Generación con Weasyprint

**ui_styles.py** (200+ líneas)
- Estilos CSS para PySide6
- Temas visuales
- Responsive design

### Modificar:

1. Lógica de cálculo: Editar `calculator_logic.py`
2. Interfaz: Editar `main_window.py`
3. Templates PDF: Editar `pdf_generator.py`
4. Estilos: Editar `ui_styles.py`

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### "ModuleNotFoundError: No module named 'PySide6'"
```bash
pip install -r requirements_desktop.txt
```

### "ImportError: libcairo.so.2"
**Linux:**
```bash
sudo apt-get install libcairo2-dev
```

**Mac:**
```bash
brew install cairo
```

### Aplicación no inicia
```bash
# Ejecutar con debug
cd desktop_app
python main.py  # Ver error en consola
```

### El .exe es muy grande
Esto es normal (~150-200 MB). Incluye:
- Python runtime
- PySide6 (50 MB)
- Todas las dependencias

---

## 📊 COMPARACIÓN: Web vs Escritorio

| Aspecto | Web | Escritorio |
|--------|-----|-----------|
| **Instalación** | URL + navegador | Descarga .exe o run.bat |
| **Interfaz** | Navegador (HTML/CSS) | Nativa (PySide6) |
| **Velocidad** | Depende conexión | Instantánea |
| **Offline** | No | ✅ Sí |
| **Datos** | Servidor | Equipo local |
| **Portabilidad** | Desde navegador | Archivo ejecutable |
| **Requisitos** | Internet | Python (o .exe solo) |

---

## 🚀 PRÓXIMAS CARACTERÍSTICAS

- [ ] Soporte para 9 líneas de producto
- [ ] Base de datos local SQLite
- [ ] Historial de cotizaciones
- [ ] Búsqueda y filtrado
- [ ] Exportación a Excel
- [ ] Integración con WhatsApp/Email
- [ ] Analytics y reportes
- [ ] Tema oscuro

---

## 📞 SOPORTE

### Documentación:
- `DESKTOP_APP_GUIDE.md` - Guía de instalación
- `calculator_logic.py` - Código documentado
- `main_window.py` - Comentarios en interfaz

### Código de ejemplo:

**Usar calculador directamente:**
```python
from calculator_logic import Nacional2Calculator

calc = Nacional2Calculator()
result = calc.calculate_full_quotation({
    "largo": 2500,
    "alto": 2000,
    "color": "Blanco",
    "glass_type": "Claro 6mm",
    "forma_pago": "E",
    "servicios": {"boquilla": False, "retiro": False, "cascajo": False},
    "cantidad": 1
})

print(f"Total: ${result['totals']['total_amount']:.2f}")
```

**Generar PDF:**
```python
from pdf_generator import PDFGenerator

pdf_gen = PDFGenerator()
pdf_bytes = pdf_gen.generate_quotation_pdf("COT-001", result)
pdf_gen.save_pdf(pdf_bytes, "mi_cotizacion.pdf")
```

---

## 📋 ARCHIVOS GENERADOS

Cuando usas la aplicación, se generan:

```
~/Descargas/  (o carpeta que selecciones)
├── Cotizacion_COT-20260429142530_20260429.pdf
└── Despiece_COT-20260429142530_20260429.pdf
```

---

## 🎊 RESUMEN

**Has convertido exitosamente tu sistema web a una aplicación de escritorio:**

1. ✅ **Interfaz PySide6** - Nativa y responsive
2. ✅ **Calculador integrado** - Sin dependencia de servidor
3. ✅ **PDFs generados** - Automáticos
4. ✅ **Empaquetable** - A .exe para distribución
5. ✅ **Portable** - Funciona offline

**Próximo paso:** 
- Ejecuta `run.bat` (Windows) o `run.sh` (Linux/Mac)
- ¡Prueba la aplicación!

---

**Versión:** 1.0.0  
**Fecha:** 29 de abril de 2026  
**Estado:** ✅ LISTO PARA PRODUCCIÓN
