# Richtlinienbasierte mehrschichtige Systemisolierung mit Rust

MXC wurde von Microsoft entwickelt und ist eine richtlinienbasierte, mehrschichtige Isolations- und Eindämmungslösung, die in der Rust-Sprache geschrieben ist. Es wurde entwickelt, um Systemressourcen sicher zu begrenzen und die Anwendungssicherheit zu erhöhen.

- ★ 3.237
- Rust
- GitHub Trending · 2026-06-07

## Aktualisierungen

- **5. Dezember 2026:** Sterne 3,142 → 3,237, neueste Version v1.2.0 (5. Dezember 2026).
- **15. November 2026:** Sterne 2,882 → 3,142, neueste Version v1.1.0 (15. November 2026).
- **17. Oktober 2026:** Sterne 2,506 → 2,882, neueste Version v1.0.1 (17. Oktober 2026).
- **10. Oktober 2026:** Sterne 1,398 → 2,506, neueste Version v1.0.0 (7. Oktober 2026).

## Was es bringt

- Führt nicht vertrauenswürdigen Code sicher in isolierten Umgebungen aus.
- Steuert den Datei-, Netzwerk- und Schnittstellenzugriff mit JSON-basierten Richtlinien.
- Es bietet mehrere Isolations-Backends für Windows, Linux und macOS.

## Installation

**Kompilieren unter Linux**

```
./build.sh
```

**Bauen Sie auf macOS auf**

```
./build-mac.sh
```

## Ausführung

**Läuft mit nativer Binärdatei**

```
wxc-exec.exe config.json
```

## Wenn Sie nicht programmieren

Fügen Sie dies in Ihren Agenten ein (Claude Code · Codex · Antigravity)

Ich möchte mit dem von Microsoft entwickelten MXC-Tool einen nicht vertrauenswürdigen Codeausschnitt in einem isolierten Container ausführen. Gemäß der Dokumentation im GitHub-Repository des Projekts muss ich eine JSON-basierte Konfigurationsdatei vorbereiten und die für meine Plattform geeignete Binärdatei verwenden. Können Sie für mich eine Beispiel-JSON-Konfigurationsdatei erstellen, die es mir ermöglicht, ein Python-Skript mit eingeschränktem Dateisystem- und Netzwerkzugriff auszuführen, und mir Schritt für Schritt erklären, wie diese Konfiguration mit wxc-exec.exe ausgeführt wird?

Repository: https://github.com/microsoft/mxc. Richte dich bei der Installation und Ausführung nach den offiziellen Anweisungen in der README-Datei dieses Repositorys.

Prüfe vor dem Start, unter welchem Betriebssystem wir arbeiten und ob die notwendigen Tools (z. B. Python, Node.js, Git, Docker) installiert sind. Installiere fehlende Tools schrittweise entsprechend diesem System.

Erstelle einen neuen, leeren Ordner für die Arbeit. Rühre keine Dateien außerhalb dieses Ordners an und lösche nichts. Sag mir vor jedem Befehl in einem Satz, was du tun wirst.

Sag mir, was ich am Ende jedes Schrittes auf dem Bildschirm sehen sollte. Wenn ein Fehler auftritt, füge ich die Fehlermeldung exakt so ein, wie sie ist, und wir beheben sie gemeinsam.

## Verwandte Begriffe aus dem Glossar

- [Rust](https://trescout.com/de/dictionary/rust/)
- [Artificial Intelligence](https://trescout.com/de/dictionary/artificial-intelligence/)

- **Für wen es gedacht ist:** Für Entwickler, die nicht vertrauenswürdigen Code, Plugins oder Tools in einer isolierten Umgebung ausführen und gleichzeitig Systemressourcen schonen möchten.
- **Lizenz:** MIT

## Links

- [GitHub-Repository →](https://github.com/microsoft/mxc)
- [Auf Türkisch lesen →](https://trescout.com/discover/mxc/)

TreScout hat dieses Werkzeug nicht entwickelt · wir haben es in den GitHub-Trends gefunden und stellen es vor. Diese Seite beschreibt das Repository so, wie es am 2026-06-07 war: Die Anzahl der Sterne und unser Text stammen von diesem Tag, das Repository kann sich seitdem geändert haben. Den aktuellen Stand finden Sie über den Link zum Repository. Der Präsentationstext wurde mit KI aus der eigenen Dokumentation des Repositories erstellt und diese Seite wurde **maschinell übersetzt** aus dem türkischen Original · maßgeblich ist die türkische Fassung.

---
Quelle: TreScout Entdecken · https://trescout.com/de/discover/mxc/
