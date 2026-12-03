# Proyecto Yagami PC

Edición de escritorio basada en la aplicación Android original, conservando Kivy,
los 7 niveles, las 21 misiones, las evaluaciones, las estadísticas y el tema oscuro
negro/rojo.

## Requisitos
- Windows 10 u 11
- Python 3.10 o posterior (durante la ejecución desde código)

## Ejecutar desde Python
1. Instala Python y marca la opción **Add Python to PATH**.
2. Descomprime esta carpeta.
3. Haz doble clic en `run_windows.bat`.

También puedes abrir una terminal en esta carpeta y ejecutar:
```bash
py -m pip install -r requirements.txt
py main.py
```

## Crear el ejecutable de Windows
1. Ejecuta `build_windows.bat`.
2. Espera a que PyInstaller termine.
3. El programa quedará en `dist/ProyectoYagami/ProyectoYagami.exe`.
4. Conserva toda la carpeta `dist/ProyectoYagami`, no copies únicamente el EXE.

## Progreso
El progreso se guarda en la carpeta de datos de usuario que administra Kivy.
No se borra al cerrar la aplicación.

## Nota
Esta edición está preparada para escritorio con ratón y teclado. El proyecto Android
original y su configuración Buildozer se conservan.

## Compilación automática con GitHub Actions
1. Sube esta carpeta a tu repositorio de GitHub.
2. Abre la pestaña **Actions**.
3. Selecciona **Build Proyecto Yagami for Windows**.
4. Pulsa **Run workflow** (o espera a que se ejecute al subir cambios).
5. Cuando termine, abre la ejecución y descarga el artefacto `ProyectoYagami-Windows`.
6. Extrae el ZIP y ejecuta `ProyectoYagami.exe`.

GitHub compila el programa en un runner de Windows, por lo que no necesitas
tener Windows instalado en el equipo desde el que inicias el flujo.
