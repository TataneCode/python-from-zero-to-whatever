# 15 — Réseaux de neurones

Objectif final du parcours : comprendre comment fonctionne un réseau de neurones et en construire un exemple, **from scratch en NumPy** puis avec scikit-learn.

Prérequis : [04 — NumPy](../04-numpy/README.md) (tenseurs, produit matriciel) et [14 — Sujets avancés](../14-sujets-avances/README.md) (premier modèle sklearn).

## Leçons

1. [Neurone et tenseurs](01-neurone-tenseurs.md) — poids, biais, fonctions d'activation, couche dense vectorisée.
2. [Descente de gradient et backpropagation](02-gradient-backprop.md) — fonction de coût, gradients, réseau from scratch sur XOR.
3. [MLPClassifier avec scikit-learn](03-sklearn-mlp.md) — entraîner un MLP sur iris, accuracy, courbe de loss.

```bash
pip install numpy scikit-learn matplotlib
```

Ces leçons préparent les exercices du bonus « ton premier réseau de neurones » de `checklist.md`.
