# Yapay zekâ ajanları için örnek sunucular

Model Context Protocol (MCP) sunucuları, üretken yapay zekâ modellerinin harici veri kaynaklarına ve araçlara standart bir arayüz üzerinden erişmesini sağlıyor. Bu protokol, farklı yapay zekâ uygulamalarının veri tabanları veya yazılım araçlarıyla güvenli ve tutarlı bir şekilde bağlantı kurmasına olanak tanıyor.

- ★ 92.551
- TypeScript
- GitHub Trending · 2026-10-01

## Güncelleme

- **5 Aralık 2026:** Yıldız 92.299 → 92.551, son sürüm v2.7.0 (5 Aralık 2026).
- **27 Kasım 2026:** Yıldız 92.089 → 92.299, son sürüm v2.6.0 (27 Kasım 2026).
- **18 Kasım 2026:** Yıldız 91.916 → 92.089, son sürüm v2.5.0 (18 Kasım 2026).
- **11 Kasım 2026:** Yıldız 91.800 → 91.916, son sürüm v2.4.0 (11 Kasım 2026).

## Ne kazandırır?

- Büyük dil modellerinizin (LLM) yerel dosyalara, veri depolarına ve kalıcı hafızaya güvenle erişmesini sağlarsınız.
- Referans sunucu örneklerini inceleyerek yapay zekâ uygulamalarınızı harici veri kaynaklarıyla buluşturabilirsiniz.
- Farklı yazılım geliştirme kitleri (SDK) kullanarak kendi sunucularınızı geliştirmek için hazır şablonlara ulaşırsınız.

## Kurulum

**Git sunucusunu yükleme ve başlatma**

```
# With uvx
uvx mcp-server-git

# With pip
pip install mcp-server-git
python -m mcp_server_git
```

## Çalıştırma

**Hafıza sunucusunu çalıştırma**

```
npx -y @modelcontextprotocol/server-memory
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

Model Bağlam Protokolü (MCP) referans sunucularını kullanarak yapay zekâ modelimi dış veri kaynaklarına bağlamak istiyorum. Öncelikle npx -y @modelcontextprotocol/server-memory komutuyla bellek sunucusunu başlatmamda ve masaüstü istemcisi konfigürasyonunu yapılandırmamda bana rehberlik edin. Ayrıca uvx mcp-server-git komutunu kullanarak kod depolarına erişim sağlama adımlarını açıklayın.

Depo: https://github.com/modelcontextprotocol/servers. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Yapay zekâ modellerini yerel dosyalar, hafıza ve kod depoları gibi dış araçlarla güvenli bir şekilde entegre etmek isteyen geliştiriciler içindir.

## Bağlantılar

- [GitHub deposu →](https://github.com/modelcontextprotocol/servers)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-10-01 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [SDK](https://trescout.com/dictionary/sdk/)
- [Context](https://trescout.com/dictionary/context/)
- [MCP](https://trescout.com/dictionary/mcp/)
- [LLM](https://trescout.com/dictionary/llm/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/servers/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
