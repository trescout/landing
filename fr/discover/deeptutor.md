# Formation personnalisée basée sur l'intelligence artificielle

DeepTutor est un système de tutorat privé basé sur l'apprentissage tout au long de la vie qui propose des processus éducatifs personnalisés utilisant les données des étudiants. Le projet vise à optimiser l’expérience d’apprentissage grâce à des méthodes de tutorat individualisé basées sur l’intelligence artificielle.

- ★ 64 233
- Python
- GitHub Trending · 2026-07-16

## Mises à jour

- **29 novembre 2026:** Étoiles 61,163 → 64,233, dernière version v1.7.4 (20 novembre 2026).
- **21 novembre 2026:** Étoiles 59,553 → 61,163, dernière version v1.7.4 (20 novembre 2026).
- **16 novembre 2026:** Étoiles 58,993 → 59,553, dernière version v1.7.3 (15 novembre 2026).
- **14 novembre 2026:** Étoiles 56,036 → 58,993, dernière version v1.7.2 (6 novembre 2026).

## Ce que ça vous apporte

- Système de cours particuliers axé sur l'apprentissage tout au long de la vie
- Interaction avec des agents d'intelligence artificielle personnalisés
- Base de connaissances avancée et prise en charge de RAG

## Installation

**Installation rapide**

```
mkdir -p my-deeptutor && cd my-deeptutor
pip install -U deeptutor
deeptutor init     # prompts for ports + LLM provider + optional embedding
deeptutor start    # starts backend + frontend; keep the terminal open
```

**Exécuter avec Docker**

```
docker run --rm --name deeptutor \
  -p 127.0.0.1:3782:3782 \
  -v deeptutor-data:/app/data \
  ghcr.io/hkuds/deeptutor:latest
```

## Exécution

**Initialisation du système**

```
deeptutor start    # starts backend + frontend; keep the terminal open
```

## Si vous ne codez pas

Collez ceci dans votre agent (Claude Code · Codex · Antigravity)

Comment puis-je personnaliser mon processus d'apprentissage à l'aide du système DeepTutor ? Expliquez les étapes de base que je dois suivre pour créer mes propres partenaires d'IA et optimiser mon expérience d'apprentissage tout au long de la vie en intégrant mes supports de formation personnalisés dans ce système.

Dépôt : https://github.com/HKUDS/DeepTutor. Base-toi sur les instructions officielles du fichier README de ce dépôt pour l'installation et l'exécution.

Avant de commencer, vérifie quel système d'exploitation nous utilisons et si les outils nécessaires (ex: Python, Node.js, Git, Docker) sont installés. Installe ceux qui manquent étape par étape selon ce système.

Crée un nouveau dossier vide pour travailler. Ne touche pas aux fichiers en dehors de ce dossier et ne supprime rien. Avant chaque commande, décris ce que tu vas faire en une phrase.

Dis-moi ce que je devrais voir à l'écran à la fin de chaque étape. Si une erreur survient, je te copierai le message d'erreur tel quel et nous la corrigerons ensemble.

## Termes liés du glossaire

- [Lifelong Learning](https://trescout.com/fr/dictionary/lifelong-learning/)
- [Personalized Tutoring](https://trescout.com/fr/dictionary/personalized-tutoring/)
- [Tutoring](https://trescout.com/fr/dictionary/tutoring/)
- [RAG](https://trescout.com/fr/dictionary/rag/)
- [Artificial Intelligence](https://trescout.com/fr/dictionary/artificial-intelligence/)

- **Pour qui:** Il convient aux étudiants et aux professeurs qui souhaitent créer leur propre assistant pédagogique privé et établir un environnement d'apprentissage personnalisé.
- **Licence:** Apache-2.0

## Liens

- [Dépôt GitHub →](https://github.com/HKUDS/DeepTutor)
- [Lire en turc →](https://trescout.com/discover/deeptutor/)

TreScout n'a pas développé cet outil · nous l'avons repéré dans les tendances GitHub et présenté. Cette page décrit le dépôt tel qu'il était le 2026-07-16 : Le nombre d'étoiles et notre texte datent de ce jour, le dépôt a pu changer depuis. Consultez le lien du dépôt pour l'état actuel. Le texte de présentation a été préparé avec l’IA à partir de la propre documentation du dépôt et cette page a été **traduite automatiquement** depuis l’original turc · la version turque fait foi.

---
Source : TreScout Découvrir · https://trescout.com/fr/discover/deeptutor/
