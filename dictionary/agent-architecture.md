# Agent Architecture nedir?

*Yapay Zekâ · Son güncelleme: 6 Aralık 2026*

Yapay zekâ ajanlarının algılama, akıl yürütme, hafıza yönetimi ve eylem adımlarını koordine eden yapısal sistem tasarımıdır.

## Tanım

Ajan mimarisi (agent architecture), bağımsız çalışan bir yapay zekâ yazılımının verilen hedeflere ulaşmak için hangi bileşenleri nasıl kullanacağını belirleyen organizasyon düzenidir. Bu yapı; büyük dil modelleri, uzun veya kısa vadeli hafıza katmanları, araç çağırma arayüzleri ve planlama mekanizmalarını tek bir uyumlu döngüde bir araya getirir. Böylece yapay zekâ tek seferlik bir yanıt üretmek yerine çevresini analiz eder, strateji kurar, araçları çalıştırır ve hatalardan ders çıkararak hedefine ilerler.

*Bir şirketin operasyonel organizasyon şemasına benzer: Beyin hedefleri analiz edip görev dağıtır, hafıza departmanı arşivden geçmiş deneyimleri çeker, saha çalışanları ise dış dünyadaki işleri tamamlar.*

## Nasıl çalışır?

Geliştiriciler; algılama, düşünme, araç kullanma ve değerlendirme basamaklarını birbirine bağlayan döngüsel şablonlar tasarlar. Ajan bir hedef aldığında, mimari önce hafızayı sorgulayarak bağlam toplar, yapay zekâ modelini kullanarak alt görevler çıkarır ve dış dünya API bağlantılarını çalıştırarak elde ettiği çıktıyı doğrular.

## Nerede kullanılır?

Otonom yazılım geliştirme araçlarında, çoklu ajan (multi-agent) orkestrasyon sistemlerinde, finansal analiz botlarında ve gelişmiş müşteri destek platformlarında yaygın olarak karşınıza çıkar.

## Sık karıştırılanlar

Model mimarisiyle (örneğin Transformer mimarisi) karıştırılmamalıdır. Model mimarisi sinir ağının iç matematiksel katmanlarını tanımlarken ajan mimarisi bu modeli merkeze alan dış yazılım, hafıza ve karar verme düzenini ifade eder.

## Sorular ve yanıtlar

**Tek bir yapay zekâ modeli tek başına bir ajan mimarisi oluşturur mu?**

Hayır, model sadece düşünen çekirdektir. Ajan mimarisi olabilmesi için modelin hafıza, araç kullanımı, ortam algısı ve kendi kendini denetleme döngüleriyle donatılması gerekir.

**En yaygın ajan mimarisi türleri nelerdir?**

ReAct (akıl yürütme ve eylem döngüsü), Plan-and-Solve (planla ve çöz), Reflexion (öz yansıma) ve hiyerarşik çoklu ajan mimarileri günümüzde en sık tercih edilen yaklaşımlardır.

## İlgili terimler

- [AI Agent](https://trescout.com/dictionary/ai-agent/)
- [Agentic AI](https://trescout.com/dictionary/agentic-ai/)
- [Autonomous Agent](https://trescout.com/dictionary/autonomous-agent/)
- [Multi-agent LLM](https://trescout.com/dictionary/multi-agent-llm/)
- [Memory Engine](https://trescout.com/dictionary/memory-engine/)

## İlgili araçlar

- [Icm Architect](https://trescout.com/discover/icm-architect/)

Bu açıklama TreScout için yapay zekâ ile sade dille hazırlandı · yanlış ya da eksik gördüğünüz bir şey olursa [hello@trescout.com](mailto:hello@trescout.com). TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.

---
Kaynak: TreScout Teknoloji Sözlüğü · https://trescout.com/dictionary/agent-architecture/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
