# Avancé 4 — Tester son code avec pytest

## Objectifs

- Écrire des tests simples avec `pytest` et l'instruction `assert`.
- Structurer un fichier de tests et le lancer.
- Paramétrer les tests pour couvrir plusieurs cas.

## Pourquoi tester ?

Un script qui « marche » une fois peut casser au prochain changement. Un test automatise la vérification : tu modifies le code, tu relances les tests, tu sais immédiatement si tu as cassé quelque chose.

## Premier test

Installe pytest :

```bash
pip install pytest
```

Code à tester (`stats.py`) :

```python
def moyenne(notes):
    if not notes:
        raise ValueError("liste vide")
    return sum(notes) / len(notes)
```

Test (`test_stats.py`, du même dossier) :

```python
import pytest
from stats import moyenne

def test_moyenne_simple():
    assert moyenne([12, 15, 9]) == 12

def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])
```

Lancement :

```bash
pytest              # exécute tous les fichiers test_*.py du dossier
pytest -v           # mode verbeux, un test par ligne
```

`assert` vérifie une condition : si elle est fausse, le test échoue. `pytest.raises` vérifie qu'une exception est bien levée.

## Paramétrer les tests

Pour tester plusieurs cas sans dupliquer le code :

```python
@pytest.mark.parametrize("notes,attendu", [
    ([12, 15, 9], 12),
    ([10, 10], 10),
    ([0, 20], 10),
])
def test_moyenne_parametree(notes, attendu):
    assert moyenne(notes) == attendu
```

## Tests et projets du parcours

Applique pytest à un de tes [projets solo](../projets/README.md) : extrais une fonction pure (entrée → sortie, sans `input()` ni fichier) et teste-la. C'est le meilleur moyen de vérifier que tes fonctions `moyenne`, `statistiques`, etc. sont correctes.

## Exercices (à faire seul)

1. Écris `est_pair(n)` (leçon 1) dans un fichier `nombres.py`, puis ses tests dans `test_nombres.py` avec un cas pair, un cas impair et un cas négatif.
2. Paramètre les tests de `moyenne` avec au moins 4 listes de notes et leurs moyennes attendues.
3. Ajoute pytest à `requirements.txt` et relance tes tests après chaque modification d'une fonction.

## Pour aller plus loin

- [pytest — prise en main](https://docs.pytest.org/en/stable/getting-started.html)
- [pytest — documentation complète](https://docs.pytest.org/en/stable/)
