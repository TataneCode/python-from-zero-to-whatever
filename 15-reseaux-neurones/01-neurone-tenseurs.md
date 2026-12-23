# Neurones 1 — Neurone et tenseurs

## Objectifs

- Comprendre le rôle d'un neurone : poids, biais, fonction d'activation.
- Manipuler des tenseurs NumPy pour traiter plusieurs exemples à la fois.
- Implémenter une couche dense (fully connected) vectorisée.

## Le neurone : une somme pondérée

Un neurone prend des entrées `x`, les multiplie par des **poids** `w`, ajoute un **biais** `b`, puis applique une **fonction d'activation** :

```python
import numpy as np

x = np.array([2, 3, 5])       # features d'un exemple
w = np.array([0.5, -1, 2])    # un poids par feature
b = 0.1                       # un biais

z = x @ w + b                 # 2*0.5 + 3*(-1) + 5*2 + 0.1
print(z)                      # 8.1
```

- `z` est la **sortie pré-activation**.
- Les poids s'apprennent pendant l'entraînement (leçon 2) ; ici ils sont choisis à la main.
- `@` est le produit matriciel NumPy (voir leçon 04).

## Fonctions d'activation

Sans activation, empiler des couches reviendrait à une seule couche linéaire : l'activation introduit de la **non-linéarité**.

```python
z = np.array([-2.0, -0.5, 0.0, 0.5, 2.0])

relu = np.maximum(0, z)               # garde le positif, zéro sinon
sigmoid = 1 / (1 + np.exp(-z))        # compresse dans ]0, 1[

print(relu)                           # [0.  0.  0.  0.5 2. ]
print(np.round(sigmoid, 3))           # [0.119 0.378 0.5   0.622 0.881]
```

Pour la **classification multi-classes**, on utilise le **softmax** en sortie : il transforme des scores en probabilités qui somment à 1.

```python
logits = np.array([2.0, 1.0, 0.1])
probas = np.exp(logits) / np.sum(np.exp(logits))

print(np.round(probas, 3))            # [0.659 0.242 0.099]
print(probas.sum())                   # 1.0
```

> En pratique, on soustrait le max avant l'exponentielle pour éviter les débordements numériques : `np.exp(logits - logits.max())`. La leçon 2 utilise cette version stable.

## Couche dense vectorisée

On traite un **batch** d'exemples à la fois : `X` est une matrice `(n_exemples, n_features)`, `W` une matrice `(n_features, n_neurones)`.

```python
rng = np.random.default_rng(42)

X = rng.normal(size=(4, 3))     # 4 exemples, 3 features
W = rng.normal(size=(3, 5))     # 3 features -> 5 neurones
b = np.zeros(5)                 # un biais par neurone

Z = X @ W + b                   # (4, 5) : le biais est diffusé (broadcasting)
A = np.maximum(0, Z)            # ReLU élément par élément

print(Z.shape)                  # (4, 5)
print(A.shape)                  # (4, 5)
```

- `X @ W` projette chaque exemple sur les `n_neurones` colonnes de `W`.
- `b` a `5` éléments : NumPy le diffuse sur les `4` lignes (broadcasting, leçon 04).
- `A` sera l'entrée de la couche suivante : on empile les couches.

Leçon suivante : [Neurones 2 — Descente de gradient et backpropagation](02-gradient-backprop.md).

## Exercices (à faire seul)

1. Crée une couche dense avec 8 exemples de 4 features et 3 neurones (ReLU) ; affiche la forme de `Z` et de `A`.
2. Implémente la sigmoïde sur un vecteur `z` et compare ses valeurs à ReLU sur les mêmes entrées.
3. Vérifie que `b` doit avoir `n_neurones` éléments : que se passe-t-il si tu donnes un biais de taille différente ?

## Pour aller plus loin

- [NumPy : quickstart officiel](https://numpy.org/doc/stable/user/quickstart.html)
- [3Blue1Brown — Neural networks (vidéos)](https://www.3blue1brown.com/topics/neural-networks)
