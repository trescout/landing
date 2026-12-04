# Sammeln Sie Social-Media-Daten automatisch

MediaCrawler sammelt durch Web Scraping automatisch Beiträge und Benutzerkommentare auf beliebten chinesischen Social-Media-Plattformen. Dieses Python-basierte Tool bietet eine umfassende Daten-Crawling-Infrastruktur für Inhaltsanalyse- und Datenerfassungsprozesse.

- ★ 72.186
- Python
- GitHub Trending · 2026-06-26

## Aktualisierungen

- **4. Dezember 2026:** Sterne 69,437 → 72,186, Repository archiviert, Entwicklung eingestellt.
- **1. November 2026:** Sterne 65,953 → 69,437.
- **29. September 2026:** Sterne 62,789 → 65,953.
- **18. August 2026:** Sterne 59,631 → 62,789.

## Was es bringt

- Abrufen von Beiträgen und Kommentaren von beliebten Plattformen
- Einfache Anmeldung mit Browser-Automatisierung
- Unterstützt die Aufzeichnung in mehreren Datenformaten

## Installation

**Abhängigkeiten installieren**

```
# 进入项目目录
cd MediaCrawler

# 使用 uv sync 命令来保证 python 版本和相关依赖包的一致性
uv sync
```

**Installation des Scannertreibers**

```
# 仅在标准 Playwright 模式下需要安装浏览器驱动
uv run playwright install
```

## Ausführung

**Starten Sie die Datenextraktion**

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

## Wenn Sie nicht programmieren

Fügen Sie dies in Ihren Agenten ein (Claude Code · Codex · Antigravity)

Ich möchte mit dem MediaCrawler-Tool Daten von einer bestimmten Social-Media-Plattform abrufen. Bitte lassen Sie mich die Einstellungen in der Datei config/base_config.py überprüfen und Schritt für Schritt erklären, wie ich den Befehl uv run main.py konfigurieren sollte, um Beitrags- und Kommentarinformationen durch eine Stichwortsuche für die xhs-Plattform zu sammeln.

Repository: https://github.com/NanmiCoder/MediaCrawler. Richte dich bei der Installation und Ausführung nach den offiziellen Anweisungen in der README-Datei dieses Repositorys.

Prüfe vor dem Start, unter welchem Betriebssystem wir arbeiten und ob die notwendigen Tools (z. B. Python, Node.js, Git, Docker) installiert sind. Installiere fehlende Tools schrittweise entsprechend diesem System.

Erstelle einen neuen, leeren Ordner für die Arbeit. Rühre keine Dateien außerhalb dieses Ordners an und lösche nichts. Sag mir vor jedem Befehl in einem Satz, was du tun wirst.

Sag mir, was ich am Ende jedes Schrittes auf dem Bildschirm sehen sollte. Wenn ein Fehler auftritt, füge ich die Fehlermeldung exakt so ein, wie sie ist, und wir beheben sie gemeinsam.

## Verwandte Begriffe aus dem Glossar

- [Scraping](https://trescout.com/de/dictionary/scraping/)
- [Web Scraping](https://trescout.com/de/dictionary/web-scraping/)
- [Artificial Intelligence](https://trescout.com/de/dictionary/artificial-intelligence/)

- **Für wen es gedacht ist:** Es eignet sich für Forscher und Datenanalysten, die Daten von Social-Media-Plattformen sammeln möchten.

## Links

- [GitHub-Repository →](https://github.com/NanmiCoder/MediaCrawler)
- [Auf Türkisch lesen →](https://trescout.com/discover/mediacrawler/)

TreScout hat dieses Werkzeug nicht entwickelt · wir haben es in den GitHub-Trends gefunden und stellen es vor. Diese Seite beschreibt das Repository so, wie es am 2026-06-26 war: Die Anzahl der Sterne und unser Text stammen von diesem Tag, das Repository kann sich seitdem geändert haben. Den aktuellen Stand finden Sie über den Link zum Repository. Der Präsentationstext wurde mit KI aus der eigenen Dokumentation des Repositories erstellt und diese Seite wurde **maschinell übersetzt** aus dem türkischen Original · maßgeblich ist die türkische Fassung.

---
Quelle: TreScout Entdecken · https://trescout.com/de/discover/mediacrawler/
