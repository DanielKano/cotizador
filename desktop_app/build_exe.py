"""
Script para empaquetar la aplicación como ejecutable
Requiere: pip install pyinstaller

Uso:
    python build_exe.py
    
Resultado: dist/CotizacionApp  (Linux/macOS) o CotizacionApp.exe (Windows)
"""

import PyInstaller.__main__
import sys
from pathlib import Path

def build_exe():
    """Construye el ejecutable"""
    
    script_dir = Path(__file__).parent
    dist_dir = script_dir / "dist"
    build_dir = script_dir / "build"
    
    # Verificar si existe icono (opcional)
    icon_path = script_dir / "icon.ico"
    icon_arg = f"--icon={icon_path}" if icon_path.exists() else None
    
    # Opciones de PyInstaller
    options = [
        str(script_dir / "main.py"),
        "--onefile",          # Un solo archivo
        "--windowed",         # Sin consola (para GUI)
        "--name=CotizacionApp",
        f"--distpath={dist_dir}",
        f"--workpath={build_dir}",   # ← CORREGIDO: workpath, no buildpath
        f"--specpath={script_dir}",
        "--clean",            # Limpia archivos temporales previos
        "--noconfirm",        # Sobrescribe output sin preguntar
    ]
    
    # Agregar icono solo si existe
    if icon_arg:
        options.append(icon_arg)
    
    print("🔨 Compilando aplicación...")
    print(f"   Script: {script_dir / 'main.py'}")
    print(f"   Salida: {dist_dir / 'CotizacionApp'}")
    print("   (En Windows se generará .exe automáticamente)")
    
    # Ejecutar PyInstaller
    PyInstaller.__main__.run(options)
    
    # Determinar nombre final según plataforma
    exe_name = "CotizacionApp.exe" if sys.platform == "win32" else "CotizacionApp"
    exe_path = dist_dir / exe_name
    
    print("\n✅ Compilación completada!")
    print(f"\n📁 Ejecutable guardado en: {exe_path}")
    
    return exe_path

if __name__ == "__main__":
    try:
        exe_path = build_exe()
        print(f"\n✅ Éxito! La aplicación está lista en:\n   {exe_path}")
    except Exception as e:
        print(f"\n❌ Error durante la compilación:\n{e}")
        sys.exit(1)