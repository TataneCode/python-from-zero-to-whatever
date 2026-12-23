# Neurones 2 — Descente de gradient et backpropagation

## Objectifs

- Définir une fonction de coût (cross-entropy) et comprendre qu'on la minimise.
- Implémenter une descente de gradient.
- Calculer les gradients d'un réseau from scratch (backpropagation) et l'entraîner sur XOR.

## Pourquoi XOR ?

Le dataset XOR n'est **pas linéairement séparable** : aucune couche unique ne peut le résoudre. Il faut au moins une **couche cachée** pour apprendre des frontières non linéaires.

| Entrée | Cible (one-hot, 2 classes) |
|---|---|
| `[0, 0]` | `[1, 0]` |
| `[0, 1]` | `[0, 1]` |
| `[1, 0]` | `[0, 1]` |
| `[1, 1]` | `[1, 0]` |

## Fonction de coût : cross-entropy

Avec une sortie **softmax** (probabilités `A2`, forme `(n_exemples, 2)`) et des cibles **one-hot** (`Y`, même forme), on utilise la cross-entropy : on pénalise fortement les mauvaises probabilités, avec `loss = -np.mean(np.sum(Y * np.log(A2 + 1e-12), axis=1))`.

- On somme sur les classes, puis on moyenne sur les exemples.
- `1e-12` évite `log(0)` si une probabilité vaut exactement 0.
- Objectif de l'entraînement : faire **diminuer** cette loss.

## Descente de gradient et backpropagation

La **descente de gradient** met à jour chaque poids dans le sens qui réduit la loss : `W = W - lr * dW`, où `lr` est le *learning rate* et `dW` le gradient.

La **backpropagation** calcule ces gradients en remontant le réseau de la sortie vers l'entrée. Pour une couche dense avec ReLU en caché et softmax + cross-entropy en sortie, les formules se simplifient :

| Gradient | Formule |
|---|---|
| `dZ2` (sortie) | `(A2 - Y) / n` |
| `dW2`, `db2` | `A1.T @ dZ2`, `dZ2.sum(axis=0)` |
| `dZ1` (cachée) | `(dZ2 @ W2.T) * (Z1 > 0)` — dérivée de ReLU |
| `dW1`, `db1` | `X.T @ dZ1`, `dZ1.sum(axis=0)` |

## Réseau from scratch sur XOR

Exemple complet : une couche cachée de 4 neurones (ReLU), une sortie softmax (2 classes), entraîné 5 000 époques.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
Y = np.array([[1, 0], [0, 1], [0, 1], [1, 0]])  # cibles one-hot

rng = np.random.default_rng(42)
W1 = rng.normal(size=(2, 4))     # 2 features -> 4 neurones cachés
b1 = np.zeros((1, 4))
W2 = rng.normal(size=(4, 2))     # 4 neurones cachés -> 2 sorties
b2 = np.zeros((1, 2))

lr = 0.5                         # learning rate
n = len(X)
losses = []

for epoch in range(5000):
    # --- Forward pass ---
    Z1 = X @ W1 + b1
    A1 = np.maximum(0, Z1)       # ReLU (couche cachée)
    Z2 = A1 @ W2 + b2
    exp_z = np.exp(Z2 - Z2.max(axis=1, keepdims=True))  # stabilité numérique
    A2 = exp_z / exp_z.sum(axis=1, keepdims=True)       # softmax

    # --- Fonction de coût : cross-entropy ---
    loss = -np.mean(np.sum(Y * np.log(A2 + 1e-12), axis=1))
    losses.append(loss)

    # --- Backward pass : gradients ---
    dZ2 = (A2 - Y) / n
    dW2 = A1.T @ dZ2
    db2 = dZ2.sum(axis=0)
    dZ1 = (dZ2 @ W2.T) * (Z1 > 0)  # dérivée de ReLU
    dW1 = X.T @ dZ1
    db1 = dZ1.sum(axis=0)

    # --- Descente de gradient ---
    W1 -= lr * dW1
    b1 -= lr * db1
    W2 -= lr * dW2
    b2 -= lr * db2

    if epoch % 1000 == 0:
        print(f"epoch {epoch:4d} : loss = {loss:.4f}")

print("Prédictions :", A2.argmax(axis=1))   # [0 1 1 0]
print("Cibles      :", Y.argmax(axis=1))    # [0 1 1 0]
```

Avec la graine 42, la loss descend de ~0.69 à moins de 0.01 et les 4 prédictions sont correctes.

Leçon suivante : [Neurones 3 — MLPClassifier avec scikit-learn](03-sklearn-mlp.md).

## Exercices (à faire seul)

1. Entraîne le réseau sur XOR avec la graine 42 ; vérifie que la loss passe de ~0.69 à moins de 0.01 et que les 4 prédictions sont correctes.
2. Varie le learning rate (`0.01`, `0.1`, `1.0`) : que observes-tu sur la vitesse de convergence ? Un `lr` trop grand peut-il bloquer l'apprentissage ?
3. Trace la liste `losses` avec matplotlib et vérifie qu'elle diminue au fil des époques.

## Pour aller plus loin

- [3Blue1Brown — Neural networks (dont backpropagation)](https://www.3blue1brown.com/topics/neural-networks)
- [Wikipedia — Backpropagation](https://en.wikipedia.org/wiki/Backpropagation)
