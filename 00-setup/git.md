# Initiation à Git (versionner son code)

## Objectifs

- Installer et configurer `git` avec ton identité.
- Créer un dépôt, suivre les fichiers et **committer par étapes qui marchent**.
- Comprendre branches et remote, puis pousser sur GitHub.

Git est indispensable dès les [projets solo](../projets/README.md) : la règle y est « un commit par étape qui marche ».

## 1. Installer et configurer

```bash
# Linux (Debian/Ubuntu)
sudo apt install git

# Windows : winget install Git.Git

git config --global user.name "Ton Nom"
git config --global user.email "ton@email.fr"
git config --global init.defaultBranch main
```

## 2. Le cycle de base

```bash
mkdir mon-projet && cd mon-projet
git init                          # initialise le dépôt local

# après avoir écrit du code qui fonctionne :
git add mon_script.py             # prépare un fichier pour le commit
git commit -m "Lit le CSV et affiche le total"   # fige une étape qui marche

git status                        # voit ce qui a changé
git log --oneline                 # historique des commits
```

Bonnes pratiques :

- Un commit = **une étape qui fonctionne**, avec un message explicite.
- Ne committe jamais de secrets (`.env`, clés) ni de dossier `.venv/` : le [`.gitignore`](https://git-scm.com/docs/gitignore) du dépôt du parcours les exclut déjà.
- `git add -p` permet de ne committer que certaines modifications d'un fichier.

## 3. Branches et remote GitHub

```bash
git checkout -b ma-fonctionnalite   # crée et passe sur une branche
# ... du travail, des commits ...
git checkout main                   # revient sur la branche principale
```

Pour publier sur GitHub :

1. Crée un dépôt **vide** sur [github.com/new](https://github.com/new) (sans README ni .gitignore).
2. Relie-le et pousse :

```bash
git remote add origin https://github.com/<toi>/<depot>.git
git push -u origin main
```

Ensuite, pour chaque nouvelle fonctionnalité : une branche `ma-fonctionnalite`, des commits, `git push -u origin ma-fonctionnalite`, puis une **pull request** sur GitHub pour relire et fusionner.

## Exercices (à faire seul)

1. Initialise un dépôt git dans le dossier de ton projet du module 03, configure ton identité, et fais un premier commit avec ton script.
2. Fais trois commits successifs (lecture du CSV, calcul du total, graphique) en vérifiant `git log --oneline` à chaque fois.
3. Crée un dépôt GitHub vide, pousse ton projet dessus, puis crée une branche `experiment` avec un commit et une pull request vers `main`.

## Pour aller plus loin

- [Git — documentation officielle](https://git-scm.com/doc)
- [GitHub Skills — introduction à Git](https://skills.github.com/)
- [Pro Git (livre gratuit)](https://git-scm.com/book/fr/v2)
