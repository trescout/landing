# Plataforma de atención al cliente de código abierto

Chatwoot es una plataforma de código abierto que ofrece chat en vivo, soporte por correo electrónico y gestión de escritorio omnicanal. Desarrollada como una alternativa a software comerciales como Intercom y Zendesk, esta herramienta permite gestionar las interacciones con los clientes desde un único centro.

- ★ 40.937
- GitHub Trending · 2026-06-12

**Nota de TreScout:** Recopila mensajes de clientes en una sola pantalla: chat del sitio, correo electrónico, WhatsApp. Los servicios ya preparados que hacen el mismo trabajo cobran una tarifa mensual por persona, pero como se ejecuta en su propio servidor, no existe tal tarifa, a cambio, el servidor y el mantenimiento se convierten en su trabajo. Su instalación no es monolítica, requiere varias utilidades y tiene dificultades con los paquetes de servidor más baratos.

## Actualizaciones

- **3 de diciembre de 2026:** Estrellas 40,715 → 40,937, última versión v4.20.3 (2 de diciembre de 2026).
- **28 de noviembre de 2026:** Estrellas 40,225 → 40,715, última versión v4.20.2 (28 de noviembre de 2026).
- **20 de noviembre de 2026:** Estrellas 40,118 → 40,225, última versión v4.20.1 (20 de noviembre de 2026).
- **18 de noviembre de 2026:** Estrellas 38,153 → 40,118, última versión v4.20.0 (18 de noviembre de 2026).

## Qué aporta

- Combina todos los canales de clientes en una única bandeja de entrada.
- Responde automáticamente preguntas rutinarias con un asistente respaldado por inteligencia artificial.
- Le brinda control total sobre los datos de sus clientes al alojarlos en su propio servidor.

## Instalación

**Descargar archivo de entorno**

```
wget -O .env https://raw.githubusercontent.com/chatwoot/chatwoot/develop/.env.example
```

**Descargar archivo Docker Compose**

```
wget -O docker-compose.yaml https://raw.githubusercontent.com/chatwoot/chatwoot/develop/docker-compose.production.yaml
```

**Preparar base de datos**

```
docker compose run --rm rails bundle exec rails db:chatwoot_prepare
```

## Ejecución

**Iniciar servicios**

```
docker compose up -d
```

## Si no programa

Pegue esto en su agente (Claude Code · Codex · Antigravity)

Responda preguntas haciéndose pasar por un representante de atención al cliente. Como asistente del Capitán AI en Chatwoot, resuelve automáticamente las preguntas más frecuentes y dirige los problemas complejos a los compañeros de equipo relevantes. Mejore la experiencia de atención al cliente brindando siempre información cortés, rápida y precisa.

Repositorio: https://github.com/chatwoot/chatwoot. Sigue las instrucciones oficiales del archivo README de este repositorio para la instalación y ejecución.

Antes de empezar, comprueba en qué sistema operativo estamos y si las herramientas necesarias (ej. Python, Node.js, Git, Docker) están instaladas. Instala las que falten paso a paso según este sistema.

Crea una carpeta nueva y vacía para trabajar. No toques ningún archivo fuera de esta carpeta y no borres nada. Antes de ejecutar cada comando, dime qué vas a hacer en una frase.

Dime qué debería ver en la pantalla al final de cada paso. Si ocurre un error, te pegaré el mensaje de error tal cual y lo solucionaremos juntos.

## Términos relacionados del glosario

- [Omni-channel Desk](https://trescout.com/es/dictionary/omni-channel-desk/)
- [Omni-channel](https://trescout.com/es/dictionary/omni-channel/)
- [Deployment](https://trescout.com/es/dictionary/deployment/)
- [Self-hosted](https://trescout.com/es/dictionary/self-hosted/)
- [Artificial Intelligence](https://trescout.com/es/dictionary/artificial-intelligence/)

- **Para quién es:** Es adecuado para empresas que desean gestionar las interacciones con los clientes desde un único centro y automatizar los procesos de soporte.

## Enlaces

- [Repositorio en GitHub →](https://github.com/chatwoot/chatwoot)
- [Leer en turco →](https://trescout.com/discover/chatwoot/)

TreScout no desarrolló esta herramienta · la encontramos en las tendencias de GitHub y la presentamos. Esta página describe el repositorio tal como estaba el 2026-06-12: El número de estrellas y nuestro texto son de ese día, el repositorio puede haber cambiado desde entonces. Consulte el enlace del repositorio para ver el estado actual. El texto de presentación se preparó con IA a partir de la propia documentación del repositorio y esta página se **tradujo automáticamente** del original en turco · prevalece la versión turca.

---
Fuente: TreScout Descubrir · https://trescout.com/es/discover/chatwoot/
