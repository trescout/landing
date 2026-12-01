# Servislerinizi gerçek zamanlı yönetin

**iii**, backend yığınınızdaki tüm servisleri (kuyruk, cron, HTTP, state, gözlemlenebilirlik, ajanlar, sandbox) **gerçek zamanlı oluşturma, genişletme ve izleme** yöntemidir. Normalde ayrı entegrasyon zorlukları çıkaran parçaları tek bir noktadan yönetilebilir kılar.

- ★ 18.978
- Rust
- Lisans: yok
- GitHub Trending · 28 May 2026

## Güncelleme

- **1 Aralık 2026:** Yıldız 18.953 → 18.978, son sürüm iii/v0.27.1 (1 Aralık 2026).
- **25 Kasım 2026:** Yıldız 18.932 → 18.953, son sürüm iii/v0.27.0 (25 Kasım 2026).
- **10 Kasım 2026:** Yıldız 18.926 → 18.932, son sürüm iii/v0.26.0 (9 Kasım 2026).
- **6 Kasım 2026:** Yıldız 18.855 → 18.926, son sürüm iii/v0.25.1 (5 Kasım 2026).

- **Kimin için:** Backend / altyapı geliştiren ekipler
- **Zorluk:** İleri · geliştirici aracı
- **Ne sunar:** Servis kompozisyonu + observability
- **Ücret:** Açık kaynak (lisans notuna bakın)
- **Lisans:** Belirtilmemiş · ayrıntı aşağıda

## Ne kazandırır?

- Kuyruk, cron, HTTP ve durum yönetimi **tek yerde**.
- Gerçek zamanlı izlenebilirlik imkanı.
- Ajan ve sandbox desteği.
- Entegrasyon süreçlerindeki karmaşayı azaltır.

## Nasıl başlanır?

Başlangıç yapmak ve dokümantasyona ulaşmak için iii.dev adresini ziyaret edebilirsiniz.

## Nasıl kurulur, nasıl kullanılır?

Kod bilmiyorsanız · yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

iii'yi denemek için önce 'iii project init myapp' ile bir proje oluştur, 'cd myapp' yapıp 'iii' komutuyla motoru başlat, ardından 'iii worker add queue' gibi komutlarla yetenekler ekleyerek hepsini aynı canlı sistemde birbirine bağla; SDK gerekirse 'npm install iii-sdk' kur.

Depo: https://github.com/iii-hq/iii. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

**Proje oluştur**

```
iii project init myapp
```

**Motoru başlat**

```
cd myapp
iii
```

**Worker (yetenek) ekle**

```
iii worker add queue
```

**Node.js SDK kur**

```
npm install iii-sdk
```

**Lisans:** ⚠️ Repo'da bir lisans belirtilmemiş; bu varsayılan olarak 'tüm hakları saklı' demektir. Denemek için bakabilirsiniz, ancak net bir lisans eklenene kadar **kod yeniden kullanımı ve ticari kullanım için yazarın açık izni gerekir.**

## Bağlantılar

- [GitHub deposu →](https://github.com/iii-hq/iii)
- [Ana sayfa →](https://iii.dev)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun keşif tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Observability](https://trescout.com/dictionary/observability/)
- [Backend](https://trescout.com/dictionary/backend/)
- [Sandbox](https://trescout.com/dictionary/sandbox/)
- [SDK](https://trescout.com/dictionary/sdk/)
- [Rust](https://trescout.com/dictionary/rust/)
- [Open Source](https://trescout.com/dictionary/open-source/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/iii/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
