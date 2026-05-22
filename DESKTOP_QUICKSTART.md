# 🚀 QUICK START - APLICACIÓN DE ESCRITORIO

**Tu sistema de cotización ahora es una aplicación descargable**

---

## ⚡ INICIAR EN 30 SEGUNDOS

### Windows
```bash
cd desktop_app
run.bat
```

### Linux / Mac
```bash
cd desktop_app
chmod +x run.sh
./run.sh
```

✅ **LISTO!** La aplicación se abre automáticamente.

---

## 🖥️ QUÉ VES

```
┌─────────────────────────────────────────────────────┐
│  Sistema de Cotización - Ventanas de Aluminio       │
├─────────────────────────────────────────────────────┤
│  FORMULARIO                │  RESULTADOS              │
│                            │                          │
│  CLIENTE                   │  📊 Costos               │
│  [Cliente]                 │  ├─ Aluminio: $500       │
│  [Email]                   │  ├─ Cristal: $750        │
│                            │  ├─ Herrajes: $100       │
│  MEDIDAS (mm)              │  ├─ Subtotal: $1,350     │
│  Largo: [2500]             │  ├─ Ganancia: $405       │
│  Alto:  [2000]             │  └─ TOTAL: $2,123        │
│                            │                          │
│  CONFIGURACIÓN             │  [Aluminio][Cristal]     │
│  Corredizas: [2]           │  [Opciones de Pago]      │
│  Intermedios: [0]          │                          │
│  Cerchados: [0]            │                          │
│                            │                          │
│  MATERIALES                │                          │
│  Color: [Blanco ▼]         │                          │
│  Cristal: [Claro 6mm ▼]    │                          │
│                            │                          │
│  SERVICIOS                 │                          │
│  ☐ Boquilla               │                          │
│  ☐ Retiro                 │                          │
│  ☐ Cascajo                │                          │
│                            │                          │
│  PAGO Y CANTIDAD           │                          │
│  Forma: [Efectivo ▼]       │                          │
│  Cantidad: [1]             │                          │
│  Margen: [30%]             │                          │
│                            │                          │
│  [📊 CALCULAR] [💾 GUARDAR]│                          │
└─────────────────────────────────────────────────────┘
```

---

## 📋 USO BÁSICO

### Paso 1: Rellenar Formulario
1. Medidas: Largo y Alto en milímetros
2. Hojas: Corredizas, fijas, intermedios, cerchados
3. Material: Elige color y tipo de cristal
4. Servicios: Marca si quieres boquilla, retiro o cascajo
5. Pago: Elige forma de pago (Efectivo, 3/6/9/12 cuotas)

### Paso 2: Calcular
1. Click: "📊 CALCULAR COTIZACIÓN"
2. Ver resultados en el panel derecho
3. Revisar desglose en los 4 tabs

### Paso 3: Descargar PDFs
1. Click: "💾 GUARDAR Y DESCARGAR"
2. Seleccionar carpeta
3. Dos PDFs se descargan:
   - `Cotizacion_COT-....pdf` (para cliente)
   - `Despiece_COT-....pdf` (desglose interno)

---

## ✅ VERIFICAR QUE FUNCIONE

**Test rápido (1 minuto):**

1. Abre la aplicación
2. No cambies nada (valores por defecto)
3. Click "CALCULAR"
4. Deberías ver:
   - Costos en la pestaña "Costos"
   - Perfiles en la pestaña "Aluminio"
   - Opciones de pago en "Opciones de Pago"

**Resultado esperado:**
```
Total aproximado: $2,000 - $2,500 USD
(Depende de los precios base)
```

---

## 🎯 CASOS DE USO

### Caso 1: Cotización simple
- Largo: 2500mm, Alto: 2000mm
- 2 hojas corredizas
- Blanco, Claro 6mm
- Efectivo
- Click CALCULAR → Ver total

### Caso 2: Con servicios
- Igual al anterior
- ✓ Marcar "Boquilla"
- Total aumenta en $50

### Caso 3: Con financiamiento
- Igual al Caso 1
- Cambiar a "6 cuotas"
- Total aumenta ~12%
- Ver cuota mensual

### Caso 4: Cantidad múltiple
- Igual al Caso 1
- Cantidad: 5 piezas
- Total se multiplica por 5

---

## 📄 DESCARGAR PDF

Después de calcular:

1. Click "💾 GUARDAR Y DESCARGAR"
2. Seleccionar carpeta (ej: Descargas)
3. Se generan automáticamente:

**PDF 1: Cotización (Cliente)**
- Datos del cliente
- Especificaciones
- Desglose de costos
- Opciones de pago
- Válida por 30 días

**PDF 2: Despiece (Interno)**
- Aluminio: ML por perfil
- Cristal: Área y precio
- Herrajes: Cantidades
- Servicios: Precios
- Totales por material

---

## 🔧 SOLUCIÓN DE PROBLEMAS

### Aplicación no abre

**Windows:**
```bash
cd desktop_app
python main.py
```
(Ver error en la consola)

**Linux/Mac:**
```bash
cd desktop_app
python3 main.py
```

### "No module named PySide6"

```bash
cd desktop_app
pip install -r requirements_desktop.txt
```

### PDFs no se generan

- Verificar carpeta seleccionada
- Asegurar permisos de escritura
- Revisar espacio en disco

---

## 💾 CREAR EJECUTABLE (.exe)

Si quieres compartir la app:

```bash
cd desktop_app
pip install pyinstaller
python build_exe.py
```

Esperar 2-3 minutos...

**Resultado:** `desktop_app/dist/CotizacionApp.exe` (150 MB)

**Ventajas:**
- No necesita Python instalado
- Usuario solo descarga y ejecuta
- Portable a otros equipos

---

## 📊 VALORES POR DEFECTO

```
Largo:           2500 mm
Alto:            2000 mm
Hojas Corredizas: 2
Hojas Fijas:     0
Intermedios:     0
Cerchados:       0
Color:           Blanco
Cristal:         Claro 6mm
Servicios:       Ninguno (todos unchecked)
Forma Pago:      Efectivo
Cantidad:        1
Margen:          30%
```

---

## 📱 DIFERENCIAS vs VERSIÓN WEB

| Feature | Web | Escritorio |
|---------|-----|-----------|
| Abrir | http://localhost:5173 | run.bat / main.py |
| Backend | FastAPI servidor | Embebido |
| Database | PostgreSQL/SQLite | En memoria |
| Velocidad | Depende conexión | Instantáneo |
| Offline | No | ✅ Sí |
| Interfaz | HTML/CSS (navegador) | Nativa (Windows) |

---

## 🎨 PERSONALIZACIONES

### Cambiar margen
- Default: 30%
- Puedes ajustar a cualquier valor en "Margen (%)"

### Cambiar cantidad
- Default: 1 pieza
- Multiplica el total por la cantidad

### Cambiar formas de pago
- Efectivo: x1.0 (sin factor)
- 3/6/9/12 cuotas: Factor MSI aplicado

---

## 🚀 PRÓXIMAS CARACTERÍSTICAS

- [ ] Historial de cotizaciones
- [ ] Soporte para 9 líneas de producto
- [ ] Base de datos SQLite
- [ ] Exportar a Excel
- [ ] Sincronización con servidor (opcional)

---

## 📞 AYUDA

### Documentación
- `desktop_app/README.md` - Documentación completa
- `DESKTOP_APP_GUIDE.md` - Guía de instalación
- `CONVERSION_SUMMARY.md` - Qué cambió

### Contacto
Ver archivo de contacto en la carpeta del proyecto

---

## ✨ ¡LISTO!

**Tu aplicación está lista para usar:**

1. ✅ Ejecutable en Windows/Mac/Linux
2. ✅ Descargable como .exe
3. ✅ Funciona sin internet
4. ✅ PDFs automáticos
5. ✅ Interfaz amigable

---

### 🎯 MÁS RÁPIDO AÚN

**En una línea (Windows):**
```
cd desktop_app && run.bat
```

**En una línea (Mac/Linux):**
```
cd desktop_app && chmod +x run.sh && ./run.sh
```

¡Que disfrutes! 🎉

---

**Versión:** 1.0.0  
**Actualizado:** 29 de abril de 2026
