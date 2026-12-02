# Kubernetes dağıtımlarını otomatikleştirin

Argo CD, Kubernetes ortamları için bildirimsel sürekli dağıtım (declarative continuous deployment) süreçlerini yöneten bir araçtır. Uygulama durumlarını Git depolarıyla senkronize ederek altyapı üzerinde otomatik güncellemeler sağlar.

- ★ 24.734
- Go
- GitHub Trending · 2026-07-09

## Güncelleme

- **2 Aralık 2026:** Yıldız 24.681 → 24.734, son sürüm v3.6.4 (2 Aralık 2026).
- **24 Kasım 2026:** Yıldız 24.639 → 24.681, son sürüm v3.6.3 (24 Kasım 2026).
- **18 Kasım 2026:** Yıldız 24.545 → 24.639, son sürüm v3.6.2 (18 Kasım 2026).
- **5 Kasım 2026:** Yıldız 24.532 → 24.545, son sürüm v3.6.1 (4 Kasım 2026).

## Ne kazandırır?

- Git depoları ile otomatik uygulama senkronizasyonu
- Bildirimsel ve izlenebilir dağıtım süreçleri
- Kubernetes ortamlarında kolaylaştırılmış yaşam döngüsü yönetimi

## Kurulum

**Namespace oluştur**

```
kubectl create namespace argocd
```

**Resmî manifesti uygula**

```
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
```

## Çalıştırma

**Arayüze eriş**

```
kubectl port-forward svc/argocd-server -n argocd 8080:443
```

**Kaynak:** Argo CD resmî manifesti (argoproj/argo-cd · stable)

## Nasıl başlanır?

Argo CD kullanmaya başlamak için resmî dokümantasyon sayfasını ziyaret ederek kurulum adımlarını takip edebilirsiniz. Projenin nasıl çalıştığını anlamak için hazırlanan canlı demoyu inceleyebilir ve kapsamlı rehberlere ulaşmak için Argo CD dokümantasyon sitesine göz atabilirsiniz.

- [Resmî kaynak →](https://argo-cd.readthedocs.io)

- **Kimin için:** Kubernetes üzerinde çalışan uygulamalarının dağıtım ve yaşam döngüsü süreçlerini otomatize etmek isteyen yazılım ve DevOps ekipleri için uygundur.
- **Lisans:** Apache-2.0

## Bağlantılar

- [GitHub deposu →](https://github.com/argoproj/argo-cd)

TreScout bu aracı geliştirmedi · GitHub trendlerinde keşfedip Türkçe tanıttı. Tanıtım metni deponun kendi belgelerinden yapay zekâ ile hazırlandı. Bu sayfa deponun 2026-07-09 tarihindeki hâlini anlatır: Yıldız sayısı ve yazdığımız metin o güne aittir, depo sonrasında değişmiş olabilir. Güncel durum için depo bağlantısına bakın.

## İlgili sözlük terimleri

- [Declarative Continuous Deployment](https://trescout.com/dictionary/declarative-continuous-deployment/)
- [Continuous Deployment](https://trescout.com/dictionary/continuous-deployment/)
- [Declarative](https://trescout.com/dictionary/declarative/)
- [Deployment](https://trescout.com/dictionary/deployment/)
- [Artificial Intelligence](https://trescout.com/dictionary/artificial-intelligence/)

---
Kaynak: TreScout Keşif · https://trescout.com/discover/argo-cd/
TreScout her gün GitHub, Hacker News ve Hugging Face'te öne çıkanları Türkçe özetler.
