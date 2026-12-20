#!/usr/bin/env python3
"""Rapor üretimini korurken raporları landing'in public yüzeyinden çıkarır.

Bu script yalnız yayın checkout'unda çalışır. Private arşiv kopyası alınmadan
çalıştırılmamalıdır. Tekrar çalıştırılabilir ve sözlük/keşif içeriklerine dokunmaz.
"""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
REPORT_DIRS = [ROOT / "reports"] + [ROOT / lang / "reports" for lang in ("en", "fr", "pt", "es", "de")]

REPORT_LINK = re.compile(r'\s*<a\b[^>]*href=["\'][^"\']*(?:/reports(?:/|%2F)|trescout-(?:rapor|report)-)[^"\']*["\'][^>]*>.*?</a>', re.I | re.S)
REPORT_LIST_ITEM = re.compile(r'\s*<li\b[^>]*>\s*<a\b[^>]*href=["\'][^"\']*/reports[^"\']*["\'][^>]*>.*?</a>\s*</li>', re.I | re.S)
SITEMAP_URL = re.compile(r'\s*<url>\s*<loc>https://trescout\.com/(?:[^<]*?/)?reports/.*?</url>\s*', re.I | re.S)

HOME_COPY = {
    "index.html": "GitHub, Hacker News ve Hugging Face'teki açık kaynak gelişmelerini sözlük ve keşif sayfalarında anlaşılır biçimde derliyoruz.",
    "en/index.html": "We curate open-source developments from GitHub, Hacker News and Hugging Face in clear Dictionary and Discover pages.",
    "fr/index.html": "Nous présentons les évolutions open source de GitHub, Hacker News et Hugging Face dans les pages Glossaire et Découvrir.",
    "pt/index.html": "Reunimos novidades de código aberto do GitHub, Hacker News e Hugging Face nas páginas Glossário e Descobrir.",
    "es/index.html": "Reunimos novedades de código abierto de GitHub, Hacker News y Hugging Face en las páginas Diccionario y Descubrir.",
    "de/index.html": "Wir ordnen Open-Source-Entwicklungen von GitHub, Hacker News und Hugging Face auf den Seiten Wörterbuch und Entdecken ein.",
}

HOME_BODY = {
    "index.html": ("Keşif", "Açık kaynak projelerini tanıyor, güvenilir kaynak bağlantılarıyla keşfe sunuyoruz.", "Sözlük", "Teknoloji terimlerini kısa ve anlaşılır açıklamalarla inceleyin."),
    "en/index.html": ("Discover", "Explore open-source projects with links to their primary sources.", "Dictionary", "Browse technology terms with short, clear explanations."),
    "fr/index.html": ("Découvrir", "Explorez des projets open source avec des liens vers leurs sources principales.", "Glossaire", "Consultez des termes techniques avec des explications courtes et claires."),
    "pt/index.html": ("Descobrir", "Explore projetos de código aberto com links para suas fontes principais.", "Glossário", "Consulte termos de tecnologia com explicações curtas e claras."),
    "es/index.html": ("Descubrir", "Explora proyectos de código abierto con enlaces a sus fuentes principales.", "Diccionario", "Consulta términos tecnológicos con explicaciones breves y claras."),
    "de/index.html": ("Entdecken", "Entdecke Open-Source-Projekte mit Links zu ihren ursprünglichen Quellen.", "Wörterbuch", "Schlage technische Begriffe mit kurzen, klaren Erklärungen nach."),
}


def strip_report_links(html: str) -> str:
    html = REPORT_LIST_ITEM.sub("", html)
    return REPORT_LINK.sub("", html)


def clean_home(path: Path, html: str) -> str:
    key = path.relative_to(ROOT).as_posix()
    discover, discover_copy, dictionary, dictionary_copy = HOME_BODY.get(key, HOME_BODY["index.html"])
    body = (
        '<div class="container ana-govde"><div class="ana-icerik">'
        f'<section class="ana-kesif" id="kesif"><h2>{discover}</h2><p>{discover_copy}</p><p><a class="ana-git" href="/{"" if key == "index.html" else key.split("/")[0] + "/"}discover/">{discover}</a></p></section>'
        f'<section class="ana-kesif"><h2>{dictionary}</h2><p>{dictionary_copy}</p><p><a class="ana-git" href="/{"" if key == "index.html" else key.split("/")[0] + "/"}dictionary/">{dictionary}</a></p></section>'
        '</div></div>'
    )
    html = re.sub(r'<div class="container ana-govde">.*?</main>', body + '\n</main>', html, count=1, flags=re.S)
    return re.sub(r'<p class="ana-giris">.*?</p>', f'<p class="ana-giris">{HOME_COPY.get(key, HOME_COPY["index.html"])}</p>', html, count=1, flags=re.S)


def main() -> None:
    for directory in REPORT_DIRS:
        if directory.exists():
            shutil.rmtree(directory)

    index = ROOT / "assets" / "reports" / "index.json"
    if index.exists():
        index.unlink()

    for path in ROOT.rglob("*.html"):
        if any(part in {".git", "node_modules"} for part in path.parts):
            continue
        html = path.read_text(encoding="utf-8")
        original = html
        html = strip_report_links(html)
        if path.name == "index.html" and path.parent in {ROOT, *(ROOT / lang for lang in ("en", "fr", "pt", "es", "de"))}:
            html = clean_home(path, html)
        if html != original:
            path.write_text(html, encoding="utf-8")

    sitemap = ROOT / "sitemap.xml"
    if sitemap.exists():
        sitemap.write_text(SITEMAP_URL.sub("\n", sitemap.read_text(encoding="utf-8")), encoding="utf-8")

    for name in ("llms.txt", "llms-full.txt"):
        path = ROOT / name
        if path.exists():
            lines = [line for line in path.read_text(encoding="utf-8").splitlines(True) if "/reports" not in line and "rapor" not in line.lower()]
            path.write_text("".join(lines), encoding="utf-8")

    robots = ROOT / "robots.txt"
    if robots.exists():
        text = robots.read_text(encoding="utf-8")
        if "Disallow: /reports/" not in text:
            text = text.rstrip() + "\nDisallow: /reports/\nDisallow: /en/reports/\nDisallow: /fr/reports/\nDisallow: /pt/reports/\nDisallow: /es/reports/\nDisallow: /de/reports/\n"
            robots.write_text(text, encoding="utf-8")

    print("✓ public rapor yüzeyi kapatıldı: rapor dosyaları, bağlantılar, sitemap ve ana sayfa trend bloğu temizlendi")


if __name__ == "__main__":
    main()
