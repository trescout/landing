# Yapay zekâ ajanları için uygulama çerçevesi

BuilderIO tarafından geliştirilen agent-native, yapay zekâ ajanları için yerel uygulamalar (agent-native applications) oluşturmaya odaklanan bir TypeScript çerçevesidir (framework). Geliştiricilerin ajan tabanlı iş akışlarını doğrudan uygulama mimarisine entegre etmelerini sağlar.

- ★ 7.819
- TypeScript
- GitHub Trending · 2026-06-20

## Güncelleme

- **2 Aralık 2026:** Yıldız 7.817 → 7.819, son sürüm @agent-native/agentkit@0.237.0 (2 Aralık 2026).
- **1 Aralık 2026:** Yıldız 7.799 → 7.817, son sürüm @agent-native/recap-cli@0.5.112 (30 Kasım 2026).
- **27 Kasım 2026:** Yıldız 7.792 → 7.799, son sürüm @agent-native/otel@0.1.46 (26 Kasım 2026).
- **26 Kasım 2026:** Yıldız 7.779 → 7.792, son sürüm @agent-native/core@0.234.0 (25 Kasım 2026).

## Ne kazandırır?

- Ajan ve kullanıcı arayüzünü tek veritabanında senkronize eder
- SQL veritabanları ve Nitro destekli barındırma ile tam uyumludur
- Kodunuzu bir kez tanımlayıp CLI, API ve arayüzde kullanmanızı sağlar

## Kurulum

**Proje oluşturma**

```
npx @agent-native/core@latest create my-platform
cd my-platform
pnpm install
pnpm dev
```

**Hazır yetenek ekleme**

```
npx @agent-native/core@latest skills add visual-plan
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

Agent-Native çerçevesini kullanarak uygulamam için bir aksiyon tanımlamak istiyorum. defineAction fonksiyonunu kullanarak, gelen veriyi veritabanına işleyecek ve hem kullanıcı arayüzü hem de yapay zekâ ajanı tarafından erişilebilir olacak bir yapı kurmama yardımcı ol.

Depo: https://github.com/BuilderIO/agent-native. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Yapay zekâ ajanlarını sohbet penceresinin dışına çıkarıp doğrudan uygulama mimarisine entegre etmek isteyen geliştiriciler içindir.

## Bağlantılar

- [GitHub deposu →](https://github.com/BuilderIO/agent-native)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-06-20 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Agent-native Applications](https://trescout.com/dictionary/agent-native-applications/)
- [Agent-native](https://trescout.com/dictionary/agent-native/)
- [Framework](https://trescout.com/dictionary/framework/)
- [CLI](https://trescout.com/dictionary/cli/)
- [API](https://trescout.com/dictionary/api/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/agent-native/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
