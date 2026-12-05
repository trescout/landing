# Yapay zekâ ajanları için orkestrasyon aracı

Google tarafından geliştirilen Ax, yapay zekâ ajanları için açık kaynaklı bir orkestrasyon çalışma zamanı (runtime). Go diliyle yazılan bu altyapı, karmaşık agentik iş akışlarının yönetilmesini ve yürütülmesini kolaylaştırıyor.

- ★ 15.095
- GitHub Trending · 2026-09-23

## Güncelleme

- **5 Aralık 2026:** Yıldız 14.093 → 15.095, son sürüm v0.3.1 (25 Eylül 2026).
- **26 Ekim 2026:** Yıldız 13.086 → 14.093, son sürüm v0.3.1 (25 Eylül 2026).
- **5 Ekim 2026:** Yıldız 12.083 → 13.086, son sürüm v0.3.1 (25 Eylül 2026).
- **27 Eylül 2026:** Yıldız 11.703 → 12.083, son sürüm v0.3.1 (25 Eylül 2026).

## Ne kazandırır?

- Milyarlarca özerk yapay zekâ iş yükünü yönetmenizi sağlar.
- Güvenli ve izole edilmiş sandBox ortamında ajan çalıştırmanıza olanak tanır.
- YAML dosyalarıyla hızlı ve bildirimsel yapılandırma sunar.

## Kurulum

**CLI aracını kurma**

```
go install github.com/google/ax/cmd/ax@latest
```

**Kontrol düzlemini dağıtma**

```
make deploy AX_IMAGE_REPO=<your-registry>
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

Google tarafından geliştirilen ve yapay zekâ ajanları için orkestrasyon sağlayan AX aracını kurmak istiyorum. İlk olarak `go install github.com/google/ax/cmd/ax@latest` komutunu çalıştırarak komut satırı aracını yükleyin. Ardından `make deploy AX_IMAGE_REPO=\<your-registry>` komutunu kullanarak kontrol düzlemini dağıtın.

Depo: https://github.com/google/ax. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Karmaşık agentik iş akışlarını ölçeklenebilir bir şekilde yönetmek isteyen geliştiriciler içindir.
- **Lisans:** Apache-2.0

## Bağlantılar

- [GitHub deposu →](https://github.com/google/ax)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-09-23 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Sandbox](https://trescout.com/dictionary/sandbox/)
- [Runtime](https://trescout.com/dictionary/runtime/)
- [CLI](https://trescout.com/dictionary/cli/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/ax/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
