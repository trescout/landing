# Nettoyez votre système Windows des éléments inutiles

Win11Debloat est un script PowerShell qui permet de supprimer les applications préinstallées et de désactiver les données de télémétrie sur les systèmes d'exploitation Windows 10 et 11. Il permet aux utilisateurs de personnaliser leurs systèmes et d'effectuer un débloquage du système en supprimant les composants inutiles.

- ★ 64 458
- GitHub Trending · 2026-06-16

**Note TreScout :** Il supprime les applications indésirables fournies avec Windows et désactive les paramètres qui collectent des données en arrière-plan. Lisez ce qu'il fait avant de l'exécuter : Il n'est pas facile de ramener certaines pièces supprimées. Ne l'utilisez pas sur un ordinateur personnel, sur un appareil d'entreprise ou sur un ordinateur que vous partagez avec quelqu'un d'autre.

## Mises à jour

- **5 décembre 2026:** Étoiles 61,323 → 64,458, dernière version 2026.10.30 (31 octobre 2026).
- **31 octobre 2026:** Étoiles 59,184 → 61,323, dernière version 2026.10.30 (31 octobre 2026).
- **13 octobre 2026:** Étoiles 56,315 → 59,184, dernière version 2026.08.24 (24 août 2026).
- **27 août 2026:** Étoiles 54,506 → 56,315, dernière version 2026.08.24 (24 août 2026).

*Kaynak: github.com/Raphire/Win11Debloat · MIT*

## Ce que ça vous apporte

- Supprime rapidement les applications préinstallées inutiles.
- Désactive les données de télémétrie et de suivi.
- Désactive les fonctionnalités et les publicités basées sur l'IA.

## Installation

**Télécharger l'archive GitHub**

```
Invoke-WebRequest -Uri https://github.com/Raphire/Win11Debloat/archive/refs/heads/master.zip -OutFile Win11Debloat.zip
```

**Ouvrir l'archive**

```
Expand-Archive -Path .\Win11Debloat.zip -DestinationPath .\Win11Debloat
```

## Exécution

**Exécuter le script après revue**

```
Set-Location .\Win11Debloat\Win11Debloat-master
.\Win11Debloat.ps1
```

## Si vous ne codez pas

Collez ceci dans votre agent (Claude Code · Codex · Antigravity)

Je souhaite désinstaller les applications inutiles sur mon système d'exploitation Windows 11, désactiver les données de télémétrie et désactiver des fonctionnalités telles que Copilot alimenté par l'IA. Comment puis-je rendre mon système plus léger et plus axé sur la confidentialité à l'aide de l'outil Win11Debloat ? Veuillez expliquer étape par étape ce à quoi je dois faire attention pour maintenir la stabilité du système lors de l'utilisation de cet outil et comment je peux le personnaliser en toute sécurité.

Dépôt : https://github.com/Raphire/Win11Debloat. Base-toi sur les instructions officielles du fichier README de ce dépôt pour l'installation et l'exécution.

Avant de commencer, vérifie quel système d'exploitation nous utilisons et si les outils nécessaires (ex: Python, Node.js, Git, Docker) sont installés. Installe ceux qui manquent étape par étape selon ce système.

Crée un nouveau dossier vide pour travailler. Ne touche pas aux fichiers en dehors de ce dossier et ne supprime rien. Avant chaque commande, décris ce que tu vas faire en une phrase.

Dis-moi ce que je devrais voir à l'écran à la fin de chaque étape. Si une erreur survient, je te copierai le message d'erreur tel quel et nous la corrigerons ensemble.

## Termes liés du glossaire

- [Artificial Intelligence](https://trescout.com/fr/dictionary/artificial-intelligence/)

- **Pour qui:** Il s'adresse aux utilisateurs qui utilisent le système d'exploitation Windows 10 ou 11 et souhaitent nettoyer leur système des composants inutiles et contrôler leurs paramètres de confidentialité.
- **Licence:** MIT

## Liens

- [Dépôt GitHub →](https://github.com/Raphire/Win11Debloat)
- [Lire en turc →](https://trescout.com/discover/win11debloat/)

TreScout n'a pas développé cet outil · nous l'avons repéré dans les tendances GitHub et présenté. Cette page décrit le dépôt tel qu'il était le 2026-06-16 : Le nombre d'étoiles et notre texte datent de ce jour, le dépôt a pu changer depuis. Consultez le lien du dépôt pour l'état actuel. Le texte de présentation a été préparé avec l’IA à partir de la propre documentation du dépôt et cette page a été **traduite automatiquement** depuis l’original turc · la version turque fait foi.

---
Source : TreScout Découvrir · https://trescout.com/fr/discover/win11debloat/
