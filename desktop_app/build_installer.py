"""
Script para crear instalador Windows (.msi) usando NSIS
Requiere: Descargar NSIS desde https://nsis.sourceforge.io/

Primero:
    1. Instalar NSIS
    2. Ejecutar: python build_exe.py (para generar el .exe)
    3. Ejecutar: build_installer.bat (este archivo con extensión .bat)
    
O ejecutar este script directamente:
    python build_installer.py

Resultado: dist/CotizacionApp_Installer.exe
"""

import os
import sys
import subprocess
from pathlib import Path

def create_nsis_script():
    """Crea el script NSIS para el instalador"""
    
    script_dir = Path(__file__).parent
    exe_path = script_dir / "dist" / "CotizacionApp.exe"
    
    if not exe_path.exists():
        print("❌ Error: No se encontró CotizacionApp.exe")
        print("   Primero ejecute: python build_exe.py")
        return None
    
    nsis_script = f"""
; Script NSIS para instalador de Cotización App
; Generado automáticamente

!include "MUI2.nsh"

; Configuración general
Name "Cotización Ventanas de Aluminio"
OutFile "{script_dir / 'dist' / 'CotizacionApp_Installer.exe'}"
InstallDir "$PROGRAMFILES\\CotizacionApp"
RequestExecutionLevel admin

; Variables
Var StartMenuFolder

; Configuración MUI2
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_STARTMENU Application $StartMenuFolder
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_LANGUAGE "Spanish"

; Instalación
Section "Instalar"
    SetOutPath "$INSTDIR"
    File "{exe_path}"
    
    ; Crear accesos directos
    !insertmacro MUI_STARTMENU_WRITE_BEGIN Application
        CreateDirectory "$SMPROGRAMS\\$StartMenuFolder"
        CreateShortcut "$SMPROGRAMS\\$StartMenuFolder\\Cotización.lnk" "$INSTDIR\\CotizacionApp.exe"
        CreateShortcut "$SMPROGRAMS\\$StartMenuFolder\\Desinstalar.lnk" "$INSTDIR\\uninstall.exe"
    !insertmacro MUI_STARTMENU_WRITE_END
    
    ; Crear archivo desinstalador
    WriteUninstaller "$INSTDIR\\uninstall.exe"
SectionEnd

; Desinstalación
Section "Uninstall"
    Delete "$INSTDIR\\CotizacionApp.exe"
    Delete "$INSTDIR\\uninstall.exe"
    RMDir "$INSTDIR"
    
    !insertmacro MUI_STARTMENU_GETFOLDER Application $StartMenuFolder
    Delete "$SMPROGRAMS\\$StartMenuFolder\\Cotización.lnk"
    Delete "$SMPROGRAMS\\$StartMenuFolder\\Desinstalar.lnk"
    RMDir "$SMPROGRAMS\\$StartMenuFolder"
SectionEnd
"""
    
    nsis_file = script_dir / "installer.nsi"
    with open(nsis_file, "w", encoding="utf-8") as f:
        f.write(nsis_script)
    
    return nsis_file

def build_installer():
    """Construye el instalador con NSIS"""
    
    script_dir = Path(__file__).parent
    
    # Crear script NSIS
    print("📝 Creando script NSIS...")
    nsis_file = create_nsis_script()
    
    if not nsis_file:
        return False
    
    # Buscar NSIS
    nsis_path = Path("C:\\Program Files (x86)\\NSIS\\makensis.exe")
    if not nsis_path.exists():
        nsis_path = Path("C:\\Program Files\\NSIS\\makensis.exe")
    
    if not nsis_path.exists():
        print("❌ Error: NSIS no encontrado")
        print("   Descargue NSIS desde: https://nsis.sourceforge.io/")
        print("   Instálelo en: C:\\Program Files\\NSIS\\")
        return False
    
    print(f"🔨 Compilando instalador con NSIS...")
    try:
        result = subprocess.run([str(nsis_path), str(nsis_file)], check=True)
        print("✅ Instalador creado exitosamente!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("   GENERADOR DE INSTALADOR - Cotización App")
    print("=" * 60)
    print()
    
    if build_installer():
        print("\n✅ Instalador guardado en: dist/CotizacionApp_Installer.exe")
    else:
        print("\n❌ Error al crear el instalador")
        sys.exit(1)
