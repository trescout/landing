# Gestion de la clientèle WhatsApp sur votre propre serveur

ArnasDon/wacrm est un modèle auto-hébergeable (self-hostable) conçu pour gérer les processus de gestion de la relation client (CRM) via WhatsApp. Il offre aux entreprises une infrastructure de communication personnalisable grâce à des fonctionnalités telles qu'une boîte de réception partagée, des entonnoirs de vente et la création d'automatisations sans code.

- ★ 3 090
- TypeScript
- GitHub Trending · 2026-12-05

## Ce que ça vous apporte

- Il permet à toute l'équipe de communiquer à partir d'un numéro unique en établissant une boîte de réception partagée grâce à l'infrastructure officielle de WhatsApp Business.
- Il crée des flux de travail automatisés comprenant des déclencheurs, des délais d'attente et des branchements conditionnels sans écrire de code, grâce à une interface visuelle.
- Grâce à un assistant d'intelligence artificielle fonctionnant sur votre propre base de données, il génère des brouillons de réponses aux questions fréquentes alimentés par vos documents.

## Installation

**Cloner le projet, installer les dépendances**

```
# Fork on GitHub first: https://github.com/ArnasDon/wacrm → Fork
git clone https://github.com/<your-username>/wacrm.git
cd wacrm
npm install
cp .env.local.example .env.local   # fill in Supabase + Meta creds
npm run dev
```

## Si vous ne codez pas

Collez ceci dans votre agent (Claude Code · Codex · Antigravity)

Je souhaite exécuter le projet wacrm, un outil de gestion de la relation client WhatsApp, sur mon ordinateur. Pour cette opération, exécutez intégralement le bloc de commandes suivant dans l'ordre :

# Fork on GitHub first: https://github.com/ArnasDon/wacrm → Fork
git clone https://github.com/\<your-username>/wacrm.git
cd wacrm
npm install
cp .env.local.example .env.local # fill in Supabase + Meta creds
npm run dev.

Suivez les étapes d'installation et rendez le serveur local prêt à l'emploi.

Dépôt : https://github.com/ArnasDon/wacrm. Base-toi sur les instructions officielles du fichier README de ce dépôt pour l'installation et l'exécution.

Avant de commencer, vérifie quel système d'exploitation nous utilisons et si les outils nécessaires (ex: Python, Node.js, Git, Docker) sont installés. Installe ceux qui manquent étape par étape selon ce système.

Crée un nouveau dossier vide pour travailler. Ne touche pas aux fichiers en dehors de ce dossier et ne supprime rien. Avant chaque commande, décris ce que tu vas faire en une phrase.

Si une clé API est nécessaire, ne me demande pas de l'écrire dans la conversation. Montre-moi comment l'ajouter au fichier .env et assure-toi que ce fichier n'est pas envoyé sur Git.

Dis-moi ce que je devrais voir à l'écran à la fin de chaque étape. Si une erreur survient, je te copierai le message d'erreur tel quel et nous la corrigerons ensemble.

## Termes liés du glossaire

- [Self-hostable](https://trescout.com/fr/dictionary/self-hostable/)
- [CRM](https://trescout.com/fr/dictionary/crm/)
- [Local](https://trescout.com/fr/dictionary/local/)
- [Fork](https://trescout.com/fr/dictionary/fork/)
- [Clone](https://trescout.com/fr/dictionary/clone/)
- [API](https://trescout.com/fr/dictionary/api/)

- **Pour qui:** Il s'adresse aux équipes qui souhaitent gérer le support client et les processus de vente via WhatsApp depuis un point central tout en conservant leurs données sur leur propre serveur.
- **Licence:** MIT

## Liens

- [Dépôt GitHub →](https://github.com/ArnasDon/wacrm)
- [Lire en turc →](https://trescout.com/discover/wacrm/)

TreScout n'a pas développé cet outil · nous l'avons repéré dans les tendances GitHub et présenté. Cette page décrit le dépôt tel qu'il était le 2026-12-05 : Le nombre d'étoiles et notre texte datent de ce jour, le dépôt a pu changer depuis. Consultez le lien du dépôt pour l'état actuel. Le texte de présentation a été préparé avec l’IA à partir de la propre documentation du dépôt et cette page a été **traduite automatiquement** depuis l’original turc · la version turque fait foi.

---
Source : TreScout Découvrir · https://trescout.com/fr/discover/wacrm/
