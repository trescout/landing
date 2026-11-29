# Schnelle Sprachkonvertierung auf lokalen Systemen

Transcribe.cpp ist eine in C++ entwickelte Sprache-zu-Text-Inferenzbibliothek, die mehr als 16 Modellfamilien unterstützt. Mithilfe der ggml-Infrastruktur ermöglicht dieses Tool die effiziente Ausführung verschiedener Audioverarbeitungsmodelle auf lokalen Systemen.

- ★ 2.215
- C++
- GitHub Trending · 2026-07-21

## Aktualisierungen

- **29. November 2026:** Sterne 2,215 → 2,215, neueste Version v0.5.2 (29. November 2026).
- **27. November 2026:** Sterne 2,211 → 2,215, neueste Version v0.5.1 (27. November 2026).
- **26. November 2026:** Sterne 2,168 → 2,211, neueste Version v0.5.0 (26. November 2026).
- **13. November 2026:** Sterne 2,076 → 2,168, neueste Version v0.4.2 (12. November 2026).

## Was es bringt

- Unterstützung für 16 verschiedene Modellfamilien
- Hohe Leistung auf GPU und CPU
- Effiziente Inferenz mit dem GGUF-Format

## Installation

**Vulkan unterstützte die Linux-Installation**

```
# Ubuntu/Debian
sudo apt install build-essential cmake libvulkan-dev glslc libopenblas-dev

cmake -B build -DTRANSCRIBE_VULKAN=ON
cmake --build build
```

## Wenn Sie nicht programmieren

Fügen Sie dies in Ihren Agenten ein (Claude Code · Codex · Antigravity)

Ich möchte eine lokale Audiodatei mit dem Tool Transcribe.cpp in Text konvertieren. Wie kann ich meine 16-kHz-Mono-Audiodatei im WAV-Format mit dem auf meinem System kompilierten Tool transcribe-cli und der heruntergeladenen Modelldatei im GGUF-Format verarbeiten? Bitte erläutern Sie die für diesen Vorgang erforderliche Befehlsstruktur und die Dateipfade, auf die ich achten sollte.

Repository: https://github.com/handy-computer/transcribe.cpp. Richte dich bei der Installation und Ausführung nach den offiziellen Anweisungen in der README-Datei dieses Repositorys.

Prüfe vor dem Start, unter welchem Betriebssystem wir arbeiten und ob die notwendigen Tools (z. B. Python, Node.js, Git, Docker) installiert sind. Installiere fehlende Tools schrittweise entsprechend diesem System.

Erstelle einen neuen, leeren Ordner für die Arbeit. Rühre keine Dateien außerhalb dieses Ordners an und lösche nichts. Sag mir vor jedem Befehl in einem Satz, was du tun wirst.

Sag mir, was ich am Ende jedes Schrittes auf dem Bildschirm sehen sollte. Wenn ein Fehler auftritt, füge ich die Fehlermeldung exakt so ein, wie sie ist, und wir beheben sie gemeinsam.

## Verwandte Begriffe aus dem Glossar

- [Speech-to-Text](https://trescout.com/de/dictionary/speech-to-text/)
- [GGUF](https://trescout.com/de/dictionary/gguf/)
- [Inference](https://trescout.com/de/dictionary/inference/)
- [CPU](https://trescout.com/de/dictionary/cpu/)
- [GPU](https://trescout.com/de/dictionary/gpu/)
- [Artificial Intelligence](https://trescout.com/de/dictionary/artificial-intelligence/)

- **Für wen es gedacht ist:** Es richtet sich an Entwickler, die datenschutzorientierte und schnelle Spracherkennungssysteme auf ihrer eigenen Hardware ausführen möchten.
- **Lizenz:** MIT

## Links

- [GitHub-Repository →](https://github.com/handy-computer/transcribe.cpp)
- [Auf Türkisch lesen →](https://trescout.com/discover/transcribe-cpp/)

TreScout hat dieses Werkzeug nicht entwickelt · wir haben es in den GitHub-Trends gefunden und stellen es vor. Diese Seite beschreibt das Repository so, wie es am 2026-07-21 war: Die Anzahl der Sterne und unser Text stammen von diesem Tag, das Repository kann sich seitdem geändert haben. Den aktuellen Stand finden Sie über den Link zum Repository. Der Präsentationstext wurde mit KI aus der eigenen Dokumentation des Repositories erstellt und diese Seite wurde **maschinell übersetzt** aus dem türkischen Original · maßgeblich ist die türkische Fassung.

---
Quelle: TreScout Entdecken · https://trescout.com/de/discover/transcribe-cpp/
