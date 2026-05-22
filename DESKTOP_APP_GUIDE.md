# Guía Rápida - Aplicación de Escritorio

## Instalación y Ejecución

### Opción 1: Ejecutar como aplicación (Recomendado para usuarios)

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

### Opción 2: Crear ejecutable .exe (Windows)

```bash
cd desktop_app

# Instalar PyInstaller
pip install pyinstaller

# Compilar ejecutable
python build_exe.py
```

Resultado: `desktop_app/dist/CotizacionApp.exe`

### Opción 3: Crear instalador .msi (Windows avanzado)

```bash
cd desktop_app

# Instalar herramientas
pip install pyinstaller

# Generar ejecutable (si no existe)
python build_exe.py

# Descargar NSIS desde: https://nsis.sourceforge.io/
# Instalar en: C:\Program Files\NSIS\

# Crear instalador
python build_installer.py
```

Resultado: `desktop_app/dist/CotizacionApp_Installer.exe`

## Estructura de la Aplicación

```
desktop_app/
├── main.py                    # Punto de entrada
├── main_window.py             # Interfaz principal (PySide6)
├── calculator_logic.py        # Lógica del calculador
├── pdf_generator.py           # Generación de PDFs
├── ui_styles.py               # Estilos CSS
├── requirements_desktop.txt   # Dependencias Python
├── run.bat                    # Script para Windows
├── run.sh                     # Script para Linux/Mac
├── build_exe.py               # Compilador a .exe
└── build_installer.py         # Generador de instalador .msi
```

## Funcionalidades

✅ Formulario completo para cotizaciones  
✅ Cálculo en tiempo real  
✅ Generación de PDFs (Cotización + Despiece)  
✅ Base de datos integrada (opcional)  
✅ Interfaz nativa con PySide6  
✅ Portable y descargable  

## Requisitos

- Python 3.8+
- PySide6
- Weasyprint
- Jinja2

(Todos incluidos en requirements_desktop.txt)

## Desarrollo

Para desarrollar y debuggear la aplicación:

```bash
cd desktop_app
python -m venv venv
source venv/bin/activate  # o venv\Scripts\activate en Windows
pip install -r requirements_desktop.txt
python main.py
```

## Distribución

### Para usuarios finales:

**Opción A: Ejecutable único**
- Distribu ir: `CotizacionApp.exe` (sin instalación)
- Tamaño: ~150-200 MB
- Ventaja: Plug and play

**Opción B: Instalador**
- Distribuir: `CotizacionApp_Installer.exe`
- Tamaño: ~100 MB
- Ventaja: Integración con Windows (accesos directos, desinstalador)

### Pasos para crear paquete de distribución:

1. Compilar: `python build_exe.py`
2. Crear instalador: `python build_installer.py`
3. Empaquetar en ZIP:
   ```bash
   zip -r CotizacionApp_v1.0.zip dist/CotizacionApp.exe
   ```

## Solución de problemas

### "ModuleNotFoundError: No module named 'PySide6'"
```bash
pip install -r requirements_desktop.txt
```

### "Weasyprint requires Cairo"
- Windows: Descargar GTK+ desde https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
- Linux: `sudo apt-get install libcairo2-dev`
- Mac: `brew install cairo`

### El ejecutable es muy grande
Esto es normal con PyInstaller + PySide6. Se puede reducir usando:
- `--onedir` en lugar de `--onefile`
- UPX para compresión (requiere instalación adicional)

## Versión web vs Escritorio

| Característica | Web | Escritorio |
|---|---|---|
| Instalación | No necesaria | Requiere .exe/installer |
| Portabilidad | URL + navegador | Archivo ejecutable |
| Tamaño | KB (servidor) | MB (aplicación) |
| Interfaz | Web (navegador) | Nativa (Windows/Mac/Linux) |
| Datos locales | Servidor | Equipo local |
| Offline | No | Sí |

---

Última actualización: 29 de abril de 2026
