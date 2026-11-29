# Rápida conversión de voz en sistemas locales

Transcribe.cpp es una biblioteca de inferencia de voz a texto desarrollada en C++ que admite más de 16 familias de modelos. Utilizando la infraestructura ggml, esta herramienta permite que diferentes modelos de procesamiento de audio se ejecuten de manera eficiente en sistemas locales.

- ★ 2.215
- C++
- GitHub Trending · 2026-07-21

## Actualizaciones

- **29 de noviembre de 2026:** Estrellas 2,215 → 2,215, última versión v0.5.2 (29 de noviembre de 2026).
- **27 de noviembre de 2026:** Estrellas 2,211 → 2,215, última versión v0.5.1 (27 de noviembre de 2026).
- **26 de noviembre de 2026:** Estrellas 2,168 → 2,211, última versión v0.5.0 (26 de noviembre de 2026).
- **13 de noviembre de 2026:** Estrellas 2,076 → 2,168, última versión v0.4.2 (12 de noviembre de 2026).

## Qué aporta

- Soporte para 16 familias de modelos diferentes.
- Alto rendimiento en GPU y CPU
- Inferencia eficiente con formato GGUF

## Instalación

**Instalación de Linux compatible con Vulkan**

```
# Ubuntu/Debian
sudo apt install build-essential cmake libvulkan-dev glslc libopenblas-dev

cmake -B build -DTRANSCRIBE_VULKAN=ON
cmake --build build
```

## Si no programa

Pegue esto en su agente (Claude Code · Codex · Antigravity)

Quiero convertir un archivo de audio local a texto usando la herramienta Transcribe.cpp. ¿Sistemimderlenmiş olan transcribe-cli aracını e indirdiğim formato GGUF dosyasını kullanarak, formato WAV mono de 16 kHz ses dosyamı nasıl işleyebilirim? Explique la estructura de comandos requerida para este proceso y las rutas de archivos a las que debo prestar atención.

Repositorio: https://github.com/handy-computer/transcribe.cpp. Sigue las instrucciones oficiales del archivo README de este repositorio para la instalación y ejecución.

Antes de empezar, comprueba en qué sistema operativo estamos y si las herramientas necesarias (ej. Python, Node.js, Git, Docker) están instaladas. Instala las que falten paso a paso según este sistema.

Crea una carpeta nueva y vacía para trabajar. No toques ningún archivo fuera de esta carpeta y no borres nada. Antes de ejecutar cada comando, dime qué vas a hacer en una frase.

Dime qué debería ver en la pantalla al final de cada paso. Si ocurre un error, te pegaré el mensaje de error tal cual y lo solucionaremos juntos.

## Términos relacionados del glosario

- [Speech-to-Text](https://trescout.com/es/dictionary/speech-to-text/)
- [GGUF](https://trescout.com/es/dictionary/gguf/)
- [Inference](https://trescout.com/es/dictionary/inference/)
- [CPU](https://trescout.com/es/dictionary/cpu/)
- [GPU](https://trescout.com/es/dictionary/gpu/)
- [Artificial Intelligence](https://trescout.com/es/dictionary/artificial-intelligence/)

- **Para quién es:** Es para desarrolladores que desean ejecutar sistemas de reconocimiento de voz rápidos y centrados en la privacidad en su propio hardware.
- **Licencia:** MIT

## Enlaces

- [Repositorio en GitHub →](https://github.com/handy-computer/transcribe.cpp)
- [Leer en turco →](https://trescout.com/discover/transcribe-cpp/)

TreScout no desarrolló esta herramienta · la encontramos en las tendencias de GitHub y la presentamos. Esta página describe el repositorio tal como estaba el 2026-07-21: El número de estrellas y nuestro texto son de ese día, el repositorio puede haber cambiado desde entonces. Consulte el enlace del repositorio para ver el estado actual. El texto de presentación se preparó con IA a partir de la propia documentación del repositorio y esta página se **tradujo automáticamente** del original en turco · prevalece la versión turca.

---
Fuente: TreScout Descubrir · https://trescout.com/es/discover/transcribe-cpp/
