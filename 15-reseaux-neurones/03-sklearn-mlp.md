# Neurones 3 — MLPClassifier avec scikit-learn

## Objectifs

- Entraîner un `MLPClassifier` sur un dataset classique (iris, digits).
- Évaluer un modèle avec un split train/test et l'accuracy.
- Tracer la courbe de loss avec `loss_curve_`.

## Rappel : l'API fit/predict

Comme pour la régression linéaire du [module 14](../14-sujets-avances/02-scipy-sklearn.md), le pattern sklearn est identique : `fit` pour entraîner, `predict` pour prédire. `MLPClassifier` ajoute juste la notion d'**architecture** (`hidden_layer_sizes`).

## Premier MLP sur iris

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

modele = MLPClassifier(hidden_layer_sizes=(8,), max_iter=2000, random_state=42)
modele.fit(X_train, y_train)

print("Accuracy test :", accuracy_score(y_test, modele.predict(X_test)))
# Accuracy test : 1.0
```

- `hidden_layer_sizes=(8,)` : une couche cachée de 8 neurones. La virgule dans `(8,)` est indispensable pour écrire un tuple à un élément.
- `max_iter=2000` : nombre maximal d'époques. Sans cela, l'optimiseur adam peut s'arrêter avant la convergence (`ConvergenceWarning`) ; augmente `max_iter` si tu le vois.
- `random_state=42` : résultat reproductible.

Autres datasets prêts à l'emploi : `load_digits()` (chiffres 8×8), `load_breast_cancer()`.

## Courbe de loss

`modele.loss_curve_` contient la loss à chaque itération d'entraînement :

```python
import matplotlib.pyplot as plt

plt.plot(modele.loss_curve_)
plt.xlabel("Itération")
plt.ylabel("Loss")
plt.title("Courbe de loss — MLPClassifier")
plt.show()
```

Une loss qui **diminue** signale un apprentissage qui progresse. Pour sauvegarder la figure au lieu de l'afficher : `plt.savefig("loss.png")`.

## Exercices (à faire seul)

1. Entraîne le MLP sur iris avec `hidden_layer_sizes=(8,)` ; affiche l'accuracy sur le test.
2. Compare `(8,)`, `(16,)` et `(32,)` : l'accuracy change-t-elle ? Le temps d'entraînement aussi ?
3. Trace `modele.loss_curve_` avec matplotlib et vérifie qu'elle diminue.
4. Bonus : refais l'exercice 1 avec `load_digits()`.

## Pour aller plus loin

- [scikit-learn : MLPClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html)
- [scikit-learn : réseau de neurones supervisé](https://scikit-learn.org/stable/modules/neural_networks_supervised.html)
