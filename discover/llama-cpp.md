# Yapay zekâ modellerini bilgisayarınızda çalıştırın

Llama.cpp, büyük dil modellerinin (large language models) standart donanımlar üzerinde verimli bir şekilde çalıştırılmasını sağlayan C ve C++ tabanlı bir çıkarım (inference) kütüphanesidir. Yazılım, düşük bellek kullanımı ve yüksek performans odaklı yapısıyla yerel cihazlarda yapay zekâ modellerinin çalıştırılmasını kolaylaştırır.

- ★ 137.286
- C++
- GitHub Trending · 2026-06-08

**TreScout notu:** Dil modellerini kendi bilgisayarınızda, sunucu kiralamadan çalıştırır. Kurulum artık kolay ama beklentiyi ayarlayın: Küçük modeller hızlı, büyükleri belleğinizi zorlar ve bulut hizmetlerinin cevap kalitesini beklemeyin.

## Güncelleme

- **4 Aralık 2026:** Yıldız 136.347 → 137.286, son sürüm v1.1.1 (4 Aralık 2026).
- **26 Kasım 2026:** Yıldız 134.909 → 136.347, son sürüm v1.1.0 (26 Kasım 2026).
- **14 Kasım 2026:** Yıldız 133.399 → 134.909, son sürüm v1.0.0 (13 Kasım 2026).
- **5 Kasım 2026:** Yıldız 132.691 → 133.399, son sürüm v0.9.0 (4 Kasım 2026).

## Ne kazandırır?

- Büyük dil modellerini standart donanımlarda verimli çalıştırır.
- Düşük bellek kullanımı ile yüksek performans sağlar.
- Yerel cihazlarda yapay zekâ modellerini çalıştırmayı kolaylaştırır.

## Kurulum

**Kaynak kodunu klonla**

```
git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp
```

## Çalıştırma

**GGUF modeli çalıştır**

```
llama-cli -m my_model.gguf
```

**Kaynak:** Resmî kaynak: https://github.com/ggml-org/llama.cpp

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

Bilgisayarımda yerel olarak büyük dil modellerini çalıştırmak istiyorum. Llama.cpp aracını kullanarak 'llama-cli -m my_model.gguf' komutuyla kendi model dosyamı nasıl çalıştırabilirim veya 'llama-cli -hf ggml-org/gemma-3-1b-it-GGUF' komutuyla Hugging Face üzerinden doğrudan bir modeli nasıl indirip başlatabilirim? Bu süreçte dikkat etmem gereken donanım gereksinimleri veya model seçimi konusunda bana yardımcı olur musun?

Depo: https://github.com/ggml-org/llama.cpp. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** Büyük dil modellerini kendi donanımı üzerinde, internete bağımlı kalmadan çalıştırmak isteyen kullanıcılar içindir.
- **Lisans:** MIT

## Bağlantılar

- [GitHub deposu →](https://github.com/ggml-org/llama.cpp)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-06-08 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [GGUF](https://trescout.com/dictionary/gguf/)
- [Inference](https://trescout.com/dictionary/inference/)
- [Large Language Models](https://trescout.com/dictionary/large-language-models/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/llama-cpp/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
