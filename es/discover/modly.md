# Crea modelos tridimensionales a partir de imágenes.

Modly es una aplicación de escritorio que crea modelos 3D a partir de imágenes y realiza todas las operaciones en la tarjeta gráfica local (GPU). Esta herramienta, que funciona sin necesidad de conexión a Internet, lleva el proceso de modelado apoyado en inteligencia artificial a los ordenadores personales.

- ★ 8.900
- TypeScript
- GitHub Trending · 2026-08-14

## Actualizaciones

- **5 de diciembre de 2026:** Estrellas 8,712 → 8,900, última versión v0.5.1 (5 de diciembre de 2026).
- **19 de noviembre de 2026:** Estrellas 7,930 → 8,712, última versión v0.5.0 (18 de noviembre de 2026).
- **5 de octubre de 2026:** Estrellas 7,347 → 7,930, última versión v0.4.3 (4 de octubre de 2026).
- **31 de agosto de 2026:** Estrellas 7,132 → 7,347, última versión v0.4.2 (28 de agosto de 2026).

## Qué aporta

- Convierte fotos a modelos 3D en la computadora local
- Funciona completamente sin conexión y no requiere conexión a Internet
- Ofrece una estructura flexible que se puede ampliar con modelos externos.

## Instalación

**Instalando dependencias**

```
npm install
```

**Preparando la infraestructura de Python**

```
cd api
python -m venv .venv
.venv\Scripts\activate     # Windows
source .venv/bin/activate  # Linux / macOS
pip install -r requirements.txt
```

## Ejecución

**Iniciando la aplicación**

```
# Windows
launch.bat

# Linux / macOS
./launch.sh
```

## Si no programa

Pegue esto en su agente (Claude Code · Codex · Antigravity)

Quiero convertir una imagen en un modelo 3D usando la aplicación Modly. Ayúdame a configurar el flujo 'Imagen -> Generar malla -> Agregar a escena' yendo a la pestaña 'Flujos de trabajo' en la aplicación. Luego permítanme comenzar la generación del modelo 3D seleccionando el flujo de trabajo relevante en la pestaña "Generar". Si recibo un error, ¿cómo puedo analizar el problema en la sección 'Configuración/Registros/Errores'?

Repositorio: https://github.com/lightningpixel/modly. Sigue las instrucciones oficiales del archivo README de este repositorio para la instalación y ejecución.

Antes de empezar, comprueba en qué sistema operativo estamos y si las herramientas necesarias (ej. Python, Node.js, Git, Docker) están instaladas. Instala las que falten paso a paso según este sistema.

Crea una carpeta nueva y vacía para trabajar. No toques ningún archivo fuera de esta carpeta y no borres nada. Antes de ejecutar cada comando, dime qué vas a hacer en una frase.

Dime qué debería ver en la pantalla al final de cada paso. Si ocurre un error, te pegaré el mensaje de error tal cual y lo solucionaremos juntos.

## Términos relacionados del glosario

- [Logs](https://trescout.com/es/dictionary/logs/)
- [Workflows](https://trescout.com/es/dictionary/workflows/)
- [Mesh](https://trescout.com/es/dictionary/mesh/)
- [GPU](https://trescout.com/es/dictionary/gpu/)
- [Artificial Intelligence](https://trescout.com/es/dictionary/artificial-intelligence/)

- **Para quién es:** Es para artistas y desarrolladores digitales que desean producir diseños tridimensionales sin comprometer la privacidad utilizando la potencia de la tarjeta gráfica de su propia computadora.

## Enlaces

- [Repositorio en GitHub →](https://github.com/lightningpixel/modly)
- [Leer en turco →](https://trescout.com/discover/modly/)

TreScout no desarrolló esta herramienta · la encontramos en las tendencias de GitHub y la presentamos. Esta página describe el repositorio tal como estaba el 2026-08-14: El número de estrellas y nuestro texto son de ese día, el repositorio puede haber cambiado desde entonces. Consulte el enlace del repositorio para ver el estado actual. El texto de presentación se preparó con IA a partir de la propia documentación del repositorio y esta página se **tradujo automáticamente** del original en turco · prevalece la versión turca.

---
Fuente: TreScout Descubrir · https://trescout.com/es/discover/modly/
