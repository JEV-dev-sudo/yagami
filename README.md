# Proyecto Yagami (Python + Kivy)

Aplicación educativa de entrenamiento mental con tema oscuro rojo/negro.

## Incluye
- Portada personalizada (`assets/cover.png`)
- 7 niveles progresivos
- 21 misiones prácticas
- Evaluaciones de 3 preguntas por nivel
- Desbloqueo de niveles al aprobar
- Guardado local del progreso en el dispositivo

## Ejecutar en PC
1. Instala Python 3.10 o superior.
2. Crea un entorno virtual (recomendado).
3. Ejecuta: `pip install -r requirements.txt`
4. Ejecuta: `python main.py`

## Crear APK para Android
La forma recomendada es compilar en Linux (Ubuntu) o WSL2:
1. Instala Buildozer y dependencias Android según la guía oficial de Buildozer.
2. En esta carpeta ejecuta: `buildozer android debug`
3. La APK se genera en `bin/`.

Comando habitual de instalación de Buildozer en un entorno Linux:
`pip install buildozer`

La primera compilación descarga Android SDK/NDK y puede tardar bastante. Para publicar en Google Play se requiere una compilación release firmada.

## Nota
Este paquete contiene el código fuente y la configuración para generar la APK. No contiene una APK ya compilada.

## Compilar desde Android usando GitHub Actions
El teléfono solo sirve para iniciar y descargar la compilación; el APK se construye en un servidor Linux.

1. Crea un repositorio nuevo en GitHub desde el navegador.
2. Sube el contenido de esta carpeta al repositorio (incluye `.github/workflows/android.yml` y `assets/cover.png`).
3. Abre la pestaña **Actions** del repositorio y permite los flujos de trabajo si GitHub lo solicita.
4. Selecciona **Build Proyecto Yagami APK** y pulsa **Run workflow**.
5. Cuando termine correctamente, abre la ejecución y descarga el artefacto **Proyecto-Yagami-APK**.
6. Extrae el ZIP del artefacto y encontrarás el archivo `.apk`.

Si la compilación falla, abre el registro de la tarea roja y comparte el mensaje de error para poder corregirlo.
