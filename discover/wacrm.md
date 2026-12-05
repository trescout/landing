# Kendi sunucunuzda WhatsApp müşteri yönetimi

ArnasDon/wacrm, WhatsApp üzerinden müşteri ilişkileri yönetimi (CRM) süreçlerini yürütmek için geliştirilmiş kendi sunucunuzda barındırabileceğiniz (self-hostable) bir şablondur. Paylaşımlı gelen kutusu, satış hunileri ve kod yazmadan otomasyon oluşturma gibi özellikleriyle işletmelere özelleştirilebilir bir iletişim altyapısı sunar.

- ★ 3.090
- TypeScript
- GitHub Trending · 2026-12-05

## Ne kazandırır?

- Resmî WhatsApp Business altyapısıyla ortak gelen kutusu kurarak tüm ekibin tek numaradan iletişim kurmasını sağlar.
- Görsel arayüzle kod yazmadan tetikleyiciler, bekleme süreleri ve koşullu dallanmalar içeren otomatik iş akışları oluşturur.
- Kendi veri tabanınızda çalışan yapay zekâ asistanı sayesinde sık sorulan sorulara belgelerinizden beslenen yanıt taslakları üretir.

## Kurulum

**Projeyi klonlama, bağımlılıkları yükleme**

```
# Fork on GitHub first: https://github.com/ArnasDon/wacrm → Fork
git clone https://github.com/<your-username>/wacrm.git
cd wacrm
npm install
cp .env.local.example .env.local   # fill in Supabase + Meta creds
npm run dev
```

## Kod bilmiyorsanız

Yapay zekâ ajanınıza (Claude Code · Codex · Antigravity) yapıştırın

WhatsApp müşteri ilişkileri yönetimi aracı olan wacrm projesini bilgisayarımda çalıştırmak istiyorum. Bu işlem için sırasıyla şu komut bloğunu eksiksiz yürüt: # Fork on GitHub first: https://github.com/ArnasDon/wacrm → Fork
git clone https://github.com/\<your-username>/wacrm.git
cd wacrm
npm install
cp .env.local.example .env.local # fill in Supabase + Meta creds
npm run dev. Kurulum adımlarını izleyip yerel sunucuyu hazır duruma getir.

Depo: https://github.com/ArnasDon/wacrm. Kurulum ve çalıştırmada bu deponun README dosyasındaki resmî talimatları esas al.

Başlamadan önce hangi işletim sisteminde çalıştığımızı ve gerekli araçların (ör. Python, Node.js, Git, Docker) kurulu olup olmadığını kontrol et; eksik olanları bu sisteme göre adım adım kur.

Çalışmak için yeni ve boş bir klasör oluştur. Bu klasörün dışındaki dosyalarıma dokunma, hiçbir şeyi silme. Her komutu çalıştırmadan önce ne yapacağını bir cümleyle söyle.

Bir API anahtarı gerekirse onu sohbete yazmamı isteme. .env dosyasına nasıl ekleyeceğimi göster ve bu dosyanın Git'e gönderilmediğinden emin ol.

Her adımın sonunda ekranda ne görmem gerektiğini söyle. Bir hata oluşursa hata mesajını sana olduğu gibi yapıştıracağım, birlikte düzeltelim.

- **Kimin için:** WhatsApp üzerinden müşteri desteği ve satış süreçlerini tek merkezden yönetmek, verilerini kendi sunucusunda tutmak isteyen ekipler içindir.
- **Lisans:** MIT

## Bağlantılar

- [GitHub deposu →](https://github.com/ArnasDon/wacrm)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-12-05 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Self-hostable](https://trescout.com/dictionary/self-hostable/)
- [CRM](https://trescout.com/dictionary/crm/)
- [Local](https://trescout.com/dictionary/local/)
- [Fork](https://trescout.com/dictionary/fork/)
- [Clone](https://trescout.com/dictionary/clone/)
- [API](https://trescout.com/dictionary/api/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/wacrm/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
