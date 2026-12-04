# Recopile datos de redes sociales automáticamente

MediaCrawler recopila automáticamente publicaciones y comentarios de usuarios en plataformas de redes sociales populares chinas a través del web scraping. Esta herramienta basada en Python ofrece una infraestructura integral de rastreo de datos para procesos de análisis de contenido y recopilación de datos.

- ★ 72.186
- Python
- GitHub Trending · 2026-06-26

## Actualizaciones

- **4 de diciembre de 2026:** Estrellas 69,437 → 72,186, repositorio archivado, desarrollo detenido.
- **1 de noviembre de 2026:** Estrellas 65,953 → 69,437.
- **29 de septiembre de 2026:** Estrellas 62,789 → 65,953.
- **18 de agosto de 2026:** Estrellas 59,631 → 62,789.

## Qué aporta

- Extrayendo publicaciones y comentarios de plataformas populares
- Inicio de sesión sencillo con automatización del navegador
- Admite grabación en múltiples formatos de datos

## Instalación

**Instalando dependencias**

```
# 进入项目目录
cd MediaCrawler

# 使用 uv sync 命令来保证 python 版本和相关依赖包的一致性
uv sync
```

**Instalación del controlador del escáner**

```
# 仅在标准 Playwright 模式下需要安装浏览器驱动
uv run playwright install
```

## Ejecución

**Iniciar extracción de datos**

```
# 在 config/base_config.py 查看配置项目功能，写的有中文注释

# 从配置文件中读取关键词搜索相关的帖子并爬取帖子信息与评论
uv run main.py --platform xhs --lt qrcode --type search

# 从配置文件中读取指定的帖子ID列表获取指定帖子的信息与评论信息
uv run main.py --platform xhs --lt qrcode --type detail

# 打开对应APP扫二维码登录

# 其他平台爬虫使用示例，执行下面的命令查看
uv run main.py --help
```

## Si no programa

Pegue esto en su agente (Claude Code · Codex · Antigravity)

Quiero extraer datos de una plataforma de redes sociales específica utilizando la herramienta MediaCrawler. Permítame verificar la configuración en el archivo config/base_config.py y explicarle paso a paso cómo debo configurar el comando uv run main.py para recopilar información de publicaciones y comentarios mediante una búsqueda de palabras clave para la plataforma xhs.

Repositorio: https://github.com/NanmiCoder/MediaCrawler. Sigue las instrucciones oficiales del archivo README de este repositorio para la instalación y ejecución.

Antes de empezar, comprueba en qué sistema operativo estamos y si las herramientas necesarias (ej. Python, Node.js, Git, Docker) están instaladas. Instala las que falten paso a paso según este sistema.

Crea una carpeta nueva y vacía para trabajar. No toques ningún archivo fuera de esta carpeta y no borres nada. Antes de ejecutar cada comando, dime qué vas a hacer en una frase.

Dime qué debería ver en la pantalla al final de cada paso. Si ocurre un error, te pegaré el mensaje de error tal cual y lo solucionaremos juntos.

## Términos relacionados del glosario

- [Scraping](https://trescout.com/es/dictionary/scraping/)
- [Web Scraping](https://trescout.com/es/dictionary/web-scraping/)
- [Artificial Intelligence](https://trescout.com/es/dictionary/artificial-intelligence/)

- **Para quién es:** Es adecuado para investigadores y analistas de datos que desean recopilar datos de plataformas de redes sociales.

## Enlaces

- [Repositorio en GitHub →](https://github.com/NanmiCoder/MediaCrawler)
- [Leer en turco →](https://trescout.com/discover/mediacrawler/)

TreScout no desarrolló esta herramienta · la encontramos en las tendencias de GitHub y la presentamos. Esta página describe el repositorio tal como estaba el 2026-06-26: El número de estrellas y nuestro texto son de ese día, el repositorio puede haber cambiado desde entonces. Consulte el enlace del repositorio para ver el estado actual. El texto de presentación se preparó con IA a partir de la propia documentación del repositorio y esta página se **tradujo automáticamente** del original en turco · prevalece la versión turca.

---
Fuente: TreScout Descubrir · https://trescout.com/es/discover/mediacrawler/
