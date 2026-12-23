# Leçon 6 — Gestion des erreurs avec `try / except`

## Objectifs

- Attraper les erreurs avec `try` / `except` au lieu de laisser le programme planter.
- Choisir l'exception adaptée et n'attraper que celles qu'on sait traiter.
- Utiliser `else` et `finally`.
- Lever ses propres exceptions avec `raise`.

## Attraper une erreur

Sans protection, une conversion impossible fait planter le programme :

```python
age = int(input("Ton âge : "))   # ValueError si l'utilisateur tape "vingt"
```

Avec `try / except`, on réagit proprement :

```python
try:
    age = int(input("Ton âge : "))
except ValueError:
    print("Merci de saisir un nombre entier.")
else:
    print(f"L'année prochaine, tu auras {age + 1} ans.")  # seulement si pas d'erreur
finally:
    print("Fin de la saisie.")  # toujours exécuté, erreur ou non
```

- `except` : code exécuté **uniquement en cas d'erreur**.
- `else` : code exécuté **si aucune erreur** n'a eu lieu.
- `finally` : code exécuté **dans tous les cas** (utile pour fermer une ressource).

## N'attrape que les exceptions prévues

`except:` seul (sans type) attrape **toutes** les erreurs, y compris celles qu'on ne sait pas traiter. Préfère toujours une exception précise :

```python
try:
    valeur = int("abc")
except ValueError:
    print("Conversion impossible")     # correct
# except:                       # à éviter : masque les bugs (TypeError, NameError...)
```

Les exceptions fréquentes à connaître :

| Exception | Cause typique |
|---|---|
| `ValueError` | valeur incorrecte (`int("abc")`) |
| `TypeError` | type inadapté (`"2" + 3`) |
| `FileNotFoundError` | fichier absent (`open("data/x.csv")`) |
| `KeyError` | clé absente d'un dict (`d["absent"]`) |
| `IndexError` | index hors liste (`[1][5]`) |
| `ZeroDivisionError` | division par zéro |

## Lever ses propres exceptions

`raise` permet de signaler une valeur invalide dès l'entrée d'une fonction :

```python
def racine(n):
    if n < 0:
        raise ValueError("n doit être positif ou nul")
    return n ** 0.5

racine(-4)   # lève ValueError : n doit être positif ou nul
```

On attrape ensuite cette exception à l'appel si besoin :

```python
try:
    print(racine(-4))
except ValueError as e:
    print("Erreur :", e)
```

## Exercices (à faire seul)

1. Écris un programme qui demande deux nombres à l'utilisateur et affiche leur division, en gérant `ValueError` (saisie non numérique) et `ZeroDivisionError` (division par zéro) avec des messages distincts.
2. Écris `moyenne(notes)` qui lève `ValueError` si la liste est vide, puis teste-la avec une liste vide attrapée par `try / except`.
3. Reprends l'exercice de lecture de CSV du module 03 : entoure la lecture d'un `try / except FileNotFoundError` qui propose de créer le fichier.

## Pour aller plus loin

- [Tutoriel officiel — gestion des exceptions](https://docs.python.org/fr/3/tutorial/errors.html#handling-exceptions)
- [Hiérarchie des exceptions intégrées](https://docs.python.org/fr/3/library/exceptions.html#exception-hierarchy)

Module suivant : [02 — Gestion des packages](../02-gestion-packages/README.md).
