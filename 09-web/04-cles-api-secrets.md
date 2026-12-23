# Web 4 — Clés API, variables d'environnement et `.env`

## Objectifs

- Comprendre pourquoi une clé API ne doit **jamais** être commitée.
- Lire une clé depuis une variable d'environnement avec `os.environ`.
- Charger un fichier `.env` local avec `python-dotenv`.

## Le problème

Une clé API dans le code source est une fuite garantie dès que le projet est publié ou commité sur GitHub. Une clé exposée est récupérée et utilisée abusivement en quelques minutes.

```python
# À NE JAMAIS FAIRE
r = requests.get("https://api.exemple.com", headers={"Authorization": "Bearer ma_cle_super_secrete"})
```

## Solution 1 : variable d'environnement

```bash
# Linux / macOS (session en cours)
export MA_CLE="ma_cle_super_secrete"

# Windows PowerShell
$env:MA_CLE = "ma_cle_super_secrete"
```

```python
import os
import requests

cle = os.environ["MA_CLE"]          # KeyError si la variable est absente
r = requests.get("https://api.exemple.com", headers={"Authorization": f"Bearer {cle}"})
```

## Solution 2 : fichier `.env` local (développement)

```bash
pip install python-dotenv
```

Fichier `.env` **à la racine de ton projet** (jamais commité — le `.gitignore` du parcours l'exclut) :

```dotenv
MA_CLE=ma_cle_super_secrete
```

```python
from dotenv import load_dotenv
import os

load_dotenv()                       # charge le .env du dossier courant
cle = os.environ["MA_CLE"]
```

## Règles de sécurité

- `.env` dans `.gitignore`, **jamais** de clé en dur dans le code.
- Sur un serveur ou une plateforme (Streamlit Cloud, etc.), utilise les variables d'environnement de l'interface, pas un fichier `.env` commité.
- Si une clé a fuité : révoque-la immédiatement sur le site du fournisseur et régénère-en une.

## Exercices (à faire seul)

1. Crée un script qui lit `MA_CLE` avec `os.environ` et affiche un message d'erreur clair si la variable est absente (au lieu d'un `KeyError` brut).
2. Installe `python-dotenv`, crée un `.env` avec une fausse clé, charge-la avec `load_dotenv()` et vérifie que `git status` ne montre pas le `.env`.
3. Modifie l'exemple Open-Meteo de la leçon 1 pour lire d'éventuels paramètres depuis l'environnement.

## Pour aller plus loin

- [python-dotenv — documentation](https://pypi.org/project/python-dotenv/)
- [The Twelve-Factor App — Config (FR)](https://12factor.net/fr/config)
- [GitHub — Protéger tes secrets](https://docs.github.com/fr/authentication/keeping-your-account-and-data-secure)

Module suivant : [10 — SQL](../10-sql/README.md).
