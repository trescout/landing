# Isolation du système en couches basée sur des politiques avec Rust

Développé par Microsoft, MXC est une solution d'isolation et de confinement en couches basée sur des politiques et écrite en langage Rust. Il est conçu pour limiter en toute sécurité les ressources système et augmenter la sécurité des applications.

- ★ 3 237
- Rust
- GitHub Trending · 2026-06-07

## Mises à jour

- **5 décembre 2026:** Étoiles 3,142 → 3,237, dernière version v1.2.0 (5 décembre 2026).
- **15 novembre 2026:** Étoiles 2,882 → 3,142, dernière version v1.1.0 (15 novembre 2026).
- **17 octobre 2026:** Étoiles 2,506 → 2,882, dernière version v1.0.1 (17 octobre 2026).
- **10 octobre 2026:** Étoiles 1,398 → 2,506, dernière version v1.0.0 (7 octobre 2026).

## Ce que ça vous apporte

- Exécute du code non fiable en toute sécurité dans des environnements isolés.
- Contrôle l’accès aux fichiers, au réseau et aux interfaces avec des politiques basées sur JSON.
- Il propose plusieurs backends d'isolation sur Windows, Linux et macOS.

## Installation

**Compilation sous Linux**

```
./build.sh
```

**Construire sur macOS**

```
./build-mac.sh
```

## Exécution

**Exécuter avec un binaire natif**

```
wxc-exec.exe config.json
```

## Si vous ne codez pas

Collez ceci dans votre agent (Claude Code · Codex · Antigravity)

Je souhaite exécuter un extrait de code non fiable dans un conteneur isolé à l'aide de l'outil MXC développé par Microsoft. Selon la documentation du référentiel GitHub du projet, je dois préparer un fichier de configuration basé sur JSON et utiliser le binaire approprié à ma plateforme. Pouvez-vous créer un exemple de fichier de configuration JSON pour moi qui me permettra d'exécuter un script Python avec un système de fichiers et un accès réseau restreints, et expliquer étape par étape comment exécuter cette configuration avec wxc-exec.exe ?

Dépôt : https://github.com/microsoft/mxc. Base-toi sur les instructions officielles du fichier README de ce dépôt pour l'installation et l'exécution.

Avant de commencer, vérifie quel système d'exploitation nous utilisons et si les outils nécessaires (ex: Python, Node.js, Git, Docker) sont installés. Installe ceux qui manquent étape par étape selon ce système.

Crée un nouveau dossier vide pour travailler. Ne touche pas aux fichiers en dehors de ce dossier et ne supprime rien. Avant chaque commande, décris ce que tu vas faire en une phrase.

Dis-moi ce que je devrais voir à l'écran à la fin de chaque étape. Si une erreur survient, je te copierai le message d'erreur tel quel et nous la corrigerons ensemble.

## Termes liés du glossaire

- [Rust](https://trescout.com/fr/dictionary/rust/)
- [Artificial Intelligence](https://trescout.com/fr/dictionary/artificial-intelligence/)

- **Pour qui:** Pour les développeurs qui souhaitent exécuter du code, des plugins ou des outils non fiables dans un environnement isolé tout en préservant les ressources système.
- **Licence:** MIT

## Liens

- [Dépôt GitHub →](https://github.com/microsoft/mxc)
- [Lire en turc →](https://trescout.com/discover/mxc/)

TreScout n'a pas développé cet outil · nous l'avons repéré dans les tendances GitHub et présenté. Cette page décrit le dépôt tel qu'il était le 2026-06-07 : Le nombre d'étoiles et notre texte datent de ce jour, le dépôt a pu changer depuis. Consultez le lien du dépôt pour l'état actuel. Le texte de présentation a été préparé avec l’IA à partir de la propre documentation du dépôt et cette page a été **traduite automatiquement** depuis l’original turc · la version turque fait foi.

---
Source : TreScout Découvrir · https://trescout.com/fr/discover/mxc/
