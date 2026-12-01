# Yapay zekâ kodlama ajanları için çalışma alanı

PI-Desktop, yerel öncelikli (local-first) çalışma prensibiyle geliştirilen bir yapay zekâ kodlama ajanıdır. Elektron (masaüstü uygulama geliştirme çatısı) ve Rust (sistem programlama dili) tabanlı mimarisiyle, kullanıcıların kendi eklentilerini kurabildiği kişiselleştirilebilir bir yazılım geliştirme ortamı sunar.

- ★ 8.381
- TypeScript
- GitHub Trending · 2026-09-10

## Güncelleme

- **1 Aralık 2026:** Yıldız 8.094 → 8.381, son sürüm v0.24.0 (1 Aralık 2026).
- **20 Kasım 2026:** Yıldız 7.802 → 8.094, son sürüm v0.23.0 (19 Kasım 2026).
- **9 Kasım 2026:** Yıldız 7.230 → 7.802, son sürüm v0.22.0 (8 Kasım 2026).
- **25 Ekim 2026:** Yıldız 6.772 → 7.230, son sürüm v0.21.0 (24 Ekim 2026).

## Ne kazandırır?

- Farklı yapay zekâ modellerini tek arayüzden yönetin.
- Ajanın dosya düzenleme ve komut çalıştırma yetkilerini denetleyin.
- Eklentiler ve yetenekler ile geliştirme ortamını özelleştirin.

## Kurulum

**Kaynak koddan derleme**

```
git clone https://github.com/vastsa/PI-Desktop.git
cd PI-Desktop

pnpm install

cargo build -p host-core
pnpm build:js

pnpm dev
```

## Çalıştırma

**Geliştirme modunda başlatma**

```
pnpm dev
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

PI-Desktop üzerinde çalışıyorum. Yerel projelerimdeki kodları analiz etmen, dosyaları düzenlemen ve terminal komutlarını çalıştırman için sana yetki veriyorum. İşlemleri yaparken önce bir uygulama planı oluşturmanı, kritik değişikliklerde benden onay almanı ve tüm süreci şeffaf bir şekilde raporlamanı istiyorum. Kod yazarken mevcut proje yapısına sadık kal ve hata durumunda gerekli testleri yaparak ilerle.

Depo: https://github.com/vastsa/PI-Desktop. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Kodlama süreçlerinde yapay zekâ ajanlarını kendi yerel projeleri üzerinde, güvenlik ve kontrolü elden bırakmadan kullanmak isteyen yazılımcılar içindir.
- **Lisans:** LGPL-3.0

## Bağlantılar

- [GitHub deposu →](https://github.com/vastsa/PI-Desktop)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-09-10 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Local-first](https://trescout.com/dictionary/local-first/)
- [Terminal](https://trescout.com/dictionary/terminal/)
- [Rust](https://trescout.com/dictionary/rust/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/pi-desktop/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
