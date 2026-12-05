# Güvenli veri ve anahtar yönetimi

Infisical, parolalar, sertifikalar, erişim izinleri ve yapay zekâ ajanları için güvenlik altyapısı sağlayan açık kaynaklı (open source) bir platformdur. Ekiplerin hassas verilerini ve sistem erişimlerini merkezi olarak yönetmelerine olanak tanır.

- ★ 31.652
- TypeScript
- GitHub Trending · 2026-12-04

## Güncelleme

- **5 Aralık 2026:** Yıldız 31.242 → 31.652, son sürüm v0.167.23 (4 Aralık 2026).
- **4 Aralık 2026:** Yıldız 31.226 → 31.242, son sürüm v0.167.22 (4 Aralık 2026).

## Ne kazandırır?

- Parola ve sertifikaları merkezi olarak yönetir
- Kod içindeki sızıntıları tarayarak engeller
- Yapay zekâ ajanları için güvenli erişim sağlar

## Kurulum

**Docker ile yerel kurulum**

```
git clone https://github.com/Infisical/infisical && cd "$(basename $_ .git)" && cp .env.example .env && docker compose -f docker-compose.prod.yml up
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

Infisical platformunu kullanarak parolalarımı, sertifikalarımı ve yapay zekâ ajanlarımın erişim izinlerini merkezi bir yapıda yönetmek istiyorum. Kurulumu gerçekleştirmek için şu komutu kullan: git clone https://github.com/Infisical/infisical && cd "$(basename $_ .git)" && cp .env.example .env && docker compose -f docker-compose.prod.yml up. Bu işlem sonrasında hassas verilerimi güvenli bir şekilde nasıl yapılandıracağımı ve sızıntı tarama özelliklerini nasıl aktif edeceğimi adım adım açıkla.

Depo: https://github.com/Infisical/infisical. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Bir API anahtarı gerekirse onu sohbete yazmamı isteme. .env dosyasına nasıl ekleyeceğimi göster ve bu dosyanın Git'e gönderilmediğinden emin ol.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Hassas verilerini ve sistem erişimlerini güvenli bir şekilde yönetmek isteyen tüm yazılım ekipleri için uygundur.

## Bağlantılar

- [GitHub deposu →](https://github.com/Infisical/infisical)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-12-04 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Clone](https://trescout.com/dictionary/clone/)
- [Open Source](https://trescout.com/dictionary/open-source/)
- [API](https://trescout.com/dictionary/api/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/infisical/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
