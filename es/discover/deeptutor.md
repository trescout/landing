# Formación personalizada apoyada en inteligencia artificial

DeepTutor es un sistema de tutoría privada basado en el aprendizaje permanente que ofrece procesos educativos personalizados utilizando los datos de los estudiantes. El proyecto tiene como objetivo optimizar la experiencia de aprendizaje con métodos de tutoría individualizados respaldados por inteligencia artificial.

- ★ 64.233
- Python
- GitHub Trending · 2026-07-16

## Actualizaciones

- **29 de noviembre de 2026:** Estrellas 61,163 → 64,233, última versión v1.7.4 (20 de noviembre de 2026).
- **21 de noviembre de 2026:** Estrellas 59,553 → 61,163, última versión v1.7.4 (20 de noviembre de 2026).
- **16 de noviembre de 2026:** Estrellas 58,993 → 59,553, última versión v1.7.3 (15 de noviembre de 2026).
- **14 de noviembre de 2026:** Estrellas 56,036 → 58,993, última versión v1.7.2 (6 de noviembre de 2026).

## Qué aporta

- Sistema de lecciones privadas enfocadas al aprendizaje permanente
- Interacción con agentes de inteligencia artificial personalizados
- Base de conocimientos avanzada y soporte RAG

## Instalación

**Instalación rápida**

```
mkdir -p my-deeptutor && cd my-deeptutor
pip install -U deeptutor
deeptutor init     # prompts for ports + LLM provider + optional embedding
deeptutor start    # starts backend + frontend; keep the terminal open
```

**Ejecutando con Docker**

```
docker run --rm --name deeptutor \
  -p 127.0.0.1:3782:3782 \
  -v deeptutor-data:/app/data \
  ghcr.io/hkuds/deeptutor:latest
```

## Ejecución

**Inicialización del sistema**

```
deeptutor start    # starts backend + frontend; keep the terminal open
```

## Si no programa

Pegue esto en su agente (Claude Code · Codex · Antigravity)

¿Cómo puedo personalizar mi proceso de aprendizaje utilizando el sistema DeepTutor? Explique los pasos básicos que debo seguir para crear mis propios socios de IA y optimizar mi experiencia de aprendizaje permanente integrando mis materiales de capacitación personalizados en este sistema.

Repositorio: https://github.com/HKUDS/DeepTutor. Sigue las instrucciones oficiales del archivo README de este repositorio para la instalación y ejecución.

Antes de empezar, comprueba en qué sistema operativo estamos y si las herramientas necesarias (ej. Python, Node.js, Git, Docker) están instaladas. Instala las que falten paso a paso según este sistema.

Crea una carpeta nueva y vacía para trabajar. No toques ningún archivo fuera de esta carpeta y no borres nada. Antes de ejecutar cada comando, dime qué vas a hacer en una frase.

Dime qué debería ver en la pantalla al final de cada paso. Si ocurre un error, te pegaré el mensaje de error tal cual y lo solucionaremos juntos.

## Términos relacionados del glosario

- [Lifelong Learning](https://trescout.com/es/dictionary/lifelong-learning/)
- [Personalized Tutoring](https://trescout.com/es/dictionary/personalized-tutoring/)
- [Tutoring](https://trescout.com/es/dictionary/tutoring/)
- [RAG](https://trescout.com/es/dictionary/rag/)
- [Artificial Intelligence](https://trescout.com/es/dictionary/artificial-intelligence/)

- **Para quién es:** Es adecuado para estudiantes e instructores que desean crear su propio asistente educativo privado y establecer un entorno de aprendizaje personalizado.
- **Licencia:** Apache-2.0

## Enlaces

- [Repositorio en GitHub →](https://github.com/HKUDS/DeepTutor)
- [Leer en turco →](https://trescout.com/discover/deeptutor/)

TreScout no desarrolló esta herramienta · la encontramos en las tendencias de GitHub y la presentamos. Esta página describe el repositorio tal como estaba el 2026-07-16: El número de estrellas y nuestro texto son de ese día, el repositorio puede haber cambiado desde entonces. Consulte el enlace del repositorio para ver el estado actual. El texto de presentación se preparó con IA a partir de la propia documentación del repositorio y esta página se **tradujo automáticamente** del original en turco · prevalece la versión turca.

---
Fuente: TreScout Descubrir · https://trescout.com/es/discover/deeptutor/
