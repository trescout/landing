# Hızlı ve hafif yapay zekâ tarayıcısı

Lightpanda, yapay zekâ ve otomasyon süreçleri için özel olarak geliştirilmiş, Zig diliyle yazılmış bir başsız tarayıcı (headless browser). Geleneksel tarayıcılara kıyasla daha az kaynak tüketerek veri kazıma ve web otomasyonu işlemlerini hızlandırmayı amaçlıyor.

- ★ 42.886
- Zig
- GitHub Trending · 2026-09-08

## Güncelleme

- **4 Aralık 2026:** Yıldız 42.653 → 42.886, son sürüm 1.0.7 (4 Aralık 2026).
- **27 Kasım 2026:** Yıldız 42.281 → 42.653, son sürüm 1.0.6 (27 Kasım 2026).
- **21 Kasım 2026:** Yıldız 42.026 → 42.281, son sürüm 1.0.5 (20 Kasım 2026).
- **14 Kasım 2026:** Yıldız 41.426 → 42.026, son sürüm 1.0.4 (13 Kasım 2026).

## Ne kazandırır?

- Geleneksel tarayıcılara göre 16 kata kadar daha az bellek tüketimi sağlar.
- Web sayfalarını 9 kata kadar daha hızlı işleyerek veri kazıma süreçlerini hızlandırır.
- Doğrudan tarayıcı içinde çalışan yapay zekâ ajan desteği sunar.

## Kurulum

**Homebrew ile macOS kurulumu**

```
brew install lightpanda-io/browser/lightpanda
```

**Docker ile konteyner kurulumu**

```
docker run -d --name lightpanda -p 127.0.0.1:9222:9222 lightpanda/browser:nightly
```

## Çalıştırma

**Web sayfasını metin olarak alma**

```
./lightpanda fetch --obey-robots --dump html --log-format pretty  --log-level info https://demo-browser.lightpanda.io/campfire-commerce/
```

**CDP sunucusunu başlatma**

```
./lightpanda serve --obey-robots --log-format pretty  --log-level info --host 127.0.0.1 --port 9222
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

Sen bir web otomasyon uzmanısın. Lightpanda başsız tarayıcıyı kullanarak belirtilen web sitesindeki verileri en verimli şekilde çekmeni istiyorum. Bellek kullanımını optimize et, robots.txt kurallarına uy ve elde ettiğin veriyi yapılandırılmış bir formatta sun. İşlemi gerçekleştirirken hata payını düşürmek için gerekli bekleme sürelerini (wait-selector veya wait-ms) dinamik olarak ayarla.

Depo: https://github.com/lightpanda-io/browser. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Hızlı veri kazıma ve web otomasyonu süreçlerinde kaynak tasarrufu yapmak isteyen yazılımcılar ve yapay zekâ ajanı geliştirenler için uygundur.
- **Lisans:** AGPL-3.0

## Bağlantılar

- [GitHub deposu →](https://github.com/lightpanda-io/browser)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-09-08 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Headless Browser](https://trescout.com/dictionary/headless-browser/)
- [Web Scraping](https://trescout.com/dictionary/web-scraping/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/browser/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
