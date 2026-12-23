# Checklist — exercices recommandés par thème

Coche chaque case au fur et à mesure : `- [x]`. Les exercices sont ceux des leçons du parcours (section « Exercices (à faire seul) » de chaque fichier), à faire **seul, sans IA** — voir les [règles du jeu](projets/README.md).

## 00 — Setup : préparer ta machine

- [ ] Installer Python 3, pip et venv : [Linux](00-setup/linux.md) ou [Windows](00-setup/windows.md)
- [ ] Configurer VSCodium : [00-setup/vscodium.md](00-setup/vscodium.md)
- [ ] Créer un venv et installer les bibliothèques : `pip install -r requirements.txt`
- [ ] Initier Git et faire un premier commit : [00-setup/git.md](00-setup/git.md)

## 01 — Fondamentaux

### [Leçon 1 — Types de données et opérateurs](01-fondamentaux/01-types-operateurs.md)
- [ ] Demander à l'utilisateur son année de naissance (`input()`), calculer et afficher son âge approximatif
- [ ] Demander un prix HT et un taux de TVA (ex. 20), afficher le prix TTC
- [ ] Écrire une fonction `est_pair(n)` qui renvoie `True` si `n` est pair (utilise `%`)
- [ ] Demander trois notes, afficher la moyenne avec 2 décimales (`print(f"{moyenne:.2f}")`)

### [Leçon 2 — Structures de données](01-fondamentaux/02-structures-donnees.md)
- [ ] Créer une liste de 5 prénoms, afficher le premier et le dernier, en ajouter un sixième, trier la liste (`ma_liste.sort()`)
- [ ] À partir d'une liste de nombres avec doublons, créer un `set` et afficher le nombre de valeurs uniques
- [ ] Créer un dictionnaire représentant un livre (`titre`, `auteur`, `annee`, `prix`), afficher le prix, ajouter la clé `lu`
- [ ] Compter les occurrences de chaque lettre dans une phrase (dictionnaire + boucle `for`)

### [Leçon 3 — Contrôle de flux (conditions et boucles)](01-fondamentaux/03-controle-flux.md)
- [ ] Demander un nombre, afficher s'il est positif, négatif ou nul
- [ ] Afficher la table de multiplication de 7 (de 1 à 10) avec une boucle
- [ ] Parcourir une liste de notes et compter combien sont >= 10 (sans `sum`)
- [ ] Trouver le plus grand nombre d'une liste avec une boucle
- [ ] Boucle infinie contrôlée : demander un mot de passe jusqu'à ce qu'il soit correct (`while True` + `break`)

### [Leçon 4 — Fonctions](01-fondamentaux/04-fonctions.md)
- [ ] Écrire `moyenne(notes)` qui renvoie la moyenne d'une liste
- [ ] Écrire `statistiques(notes)` qui renvoie `(min, max, moyenne)` sous forme de tuple
- [ ] Écrire `filtrer_pairs(*nombres)` qui renvoie la liste des nombres pairs passés en argument
- [ ] Utiliser `sorted` avec une `lambda` pour trier une liste de dictionnaires de livres par prix croissant
- [ ] Écrire une fonction `fibonacci(n)` qui renvoie les `n` premiers termes de la suite de Fibonacci

### [Leçon 5 — Compréhensions de listes et manipulation de chaînes](01-fondamentaux/05-comprehensions-chaines.md)
- [ ] Convertir des températures Celsius en Fahrenheit par compréhension, et ne garder que celles au-dessus de 25 °C
- [ ] Demander une phrase, compter ses voyelles (compréhension + `in "aeiouy"`)
- [ ] Transformer une liste de noms propres en une chaîne séparée par des virgules, première lettre en majuscule
- [ ] Créer un dictionnaire `{phrase: nombre_de_mots}` par dict comprehension

### [Leçon 6 — Gestion des erreurs avec `try / except`](01-fondamentaux/06-gestion-erreurs.md)
- [ ] Diviser deux nombres saisis au clavier en gérant `ValueError` et `ZeroDivisionError` avec des messages distincts
- [ ] Écrire `moyenne(notes)` qui lève `ValueError` si la liste est vide, et l'attraper avec `try / except`
- [ ] Protéger la lecture d'un CSV avec `try / except FileNotFoundError`

## [02 — Gestion des packages et des environnements](02-gestion-packages/README.md)

- [ ] Créer un venv de test, y installer `requests`, vérifier avec `pip show requests`, puis figer dans un `requirements.txt`
- [ ] Recréer le même environnement dans un autre dossier uniquement à partir du `requirements.txt`
- [ ] Tester `uv venv` + `uv pip install` et comparer la vitesse avec pip

## [03 — Lecture et écriture de fichiers](03-lecture-fichiers/README.md)

- [ ] Créer `data/produits.csv` à la main (5 lignes), le lire avec `csv.DictReader`, afficher le prix total de chaque ligne
- [ ] Convertir ce CSV en JSON (liste de dictionnaires) avec `json.dump`
- [ ] Relire le même CSV avec `pd.read_csv` (module 05) et comparer

## 04 — NumPy

### [NumPy 1 — Tableaux `ndarray` et opérations](04-numpy/01-ndarray-operations.md)
- [ ] Créer un tableau de 0 à 99 (`np.arange`) ; calculer somme, moyenne, écart-type
- [ ] Créer une matrice 3×3 d'entiers aléatoires entre 0 et 9 ; afficher la somme de chaque ligne et de chaque colonne
- [ ] Convertir des températures Celsius en Fahrenheit en une seule opération vectorisée : `f = c * 9/5 + 32`
- [ ] Créer un vecteur de 1000 valeurs entre 0 et 1, compter combien sont > 0.5 (`np.sum(v > 0.5)`)

### [NumPy 2 — Indexing et slicing](04-numpy/02-indexing-slicing.md)
- [ ] Matrice 4×4 de 1 à 16 : extraire la diagonale, la dernière colonne, la sous-matrice centrale 2×2
- [ ] Dans un vecteur de 100 nombres aléatoires, remplacer par -1 les valeurs < 0.1, puis compter les -1
- [ ] Trier un vecteur avec `np.sort`, trouver les indices des 3 plus grandes valeurs (`np.argsort`)
- [ ] Dans une matrice 5×3, sélectionner les lignes dont la moyenne dépasse la moyenne globale

### [NumPy 3 — Algèbre linéaire et module random](04-numpy/03-algebre-lineaire-random.md)
- [ ] Générer (graine 0) 10 000 valeurs d'une loi normale (moyenne 50, écart-type 10) ; vérifier `.mean()` et `.std()`
- [ ] Produit matriciel de deux matrices 3×3 aléatoires ; vérifier que `(A @ B).T == B.T @ A.T`
- [ ] Simuler 1000 lancers de dé et compter la fréquence de chaque face
- [ ] Normaliser un vecteur aléatoire de taille 100 pour que sa norme euclidienne fasse 1

## 05 — Pandas

### [Pandas 1 — Series et DataFrame](05-pandas/01-series-dataframe.md)
- [ ] Créer un DataFrame de 5 élèves (`nom`, `note_maths`, `note_francais`) ; afficher `describe()`
- [ ] Créer une Series de températures indexées par des dates ; afficher la température max et le jour (`idxmax()`)
- [ ] Ajouter une colonne `moyenne` = moyenne des deux notes

### [Pandas 2 — Lire et écrire des données](05-pandas/02-lecture-ecriture.md)
- [ ] Créer un CSV de 10 lignes et 4 colonnes, le lire avec `pd.read_csv`, afficher `info()` et `describe()`
- [ ] Relire le fichier en forçant la colonne date avec `parse_dates`, vérifier le `dtype`
- [ ] Écrire un DataFrame filtré dans un CSV **et** un Parquet ; comparer les tailles de fichiers

### [Pandas 3 — Indexing, slicing et filtrage](05-pandas/03-indexing-filtrage.md)
- [ ] Sur un DataFrame de ventes, sélectionner les ventes de janvier 2024 pour le produit « X »
- [ ] Compter les lignes avec au moins une valeur manquante (`df.isna().any(axis=1).sum()`)
- [ ] Remplacer les salaires < 2000 par la médiane des salaires
- [ ] Trier par catégorie puis par montant décroissant, garder les 10 premières lignes (`head(10)`)

### [Pandas 4 — GroupBy et agrégation](05-pandas/04-groupby-agregation.md)
- [ ] Calculer le chiffre d'affaires total par vendeur, puis trouver le vendeur au plus gros CA
- [ ] Par catégorie : nombre d'articles, prix min, max, moyen
- [ ] `crosstab` ville × produit avec somme des quantités et marges (`margins=True`)
- [ ] Part de chaque produit dans le CA total de sa ville (`groupby` + `transform("sum")` puis division)

### [Pandas 5 — Merging et joining](05-pandas/05-merge-join.md)
- [ ] Jointure produits × ventes pour obtenir le nom du produit de chaque vente
- [ ] Identifier les produits jamais vendus (`how="left"` + `isna()`, ou `indicator=True`)
- [ ] Concaténer 3 CSV mensuels avec une colonne `mois`, puis groupby par mois
- [ ] Jointure entre DataFrames dont les clés ont des noms différents (`left_on`/`right_on`)

### [Pandas 6 — Reshaping](05-pandas/06-reshape.md)
- [ ] DataFrame large (client, jan, fev, mar, avr) → `melt` en long → `pivot_table` retour au départ
- [ ] Tableau croisé mois × catégorie avec le CA moyen, rempli de 0 sans vente
- [ ] Aplatir un DataFrame à colonnes MultiIndex avec `stack`

## 06 — Nettoyage de données

### [Nettoyage 1 — Valeurs manquantes](06-nettoyage/01-valeurs-manquantes.md)
- [ ] DataFrame avec 20 % de manquants : % par colonne, supprimer les colonnes > 50 %, imputer le reste par la médiane
- [ ] Série temporelle de températures avec des trous : comparer `ffill`, `bfill`, `interpolate`
- [ ] Imputer une colonne catégorielle par son mode

### [Nettoyage 2 — Détection des outliers](06-nettoyage/02-outliers.md)
- [ ] 1000 salaires normaux + 5 valeurs aberrantes : détecter avec IQR et z-score, comparer
- [ ] Écrêter les quantités négatives et les prix > Q3 + 3*IQR
- [ ] Compter les outliers par catégorie (masque IQR appliqué par groupe)

### [Nettoyage 3 — Conversion de types et parsing de dates](06-nettoyage/03-types-dates.md)
- [ ] Convertir une colonne `date` au format « 13/02/2024 » et un `prix` au format « 1 234,56 € »
- [ ] Extraire année, mois, jour de la semaine ; grouper les ventes par jour de la semaine
- [ ] Calculer l'ancienneté en jours entre `date_inscription` et aujourd'hui (`pd.Timestamp.now()`)

### [Nettoyage 4 — Nettoyage de texte](06-nettoyage/04-texte.md)
- [ ] Colonne `nom` sale (espaces, casse, « NOM Prénom » inversé) : nettoyer et séparer en deux colonnes
- [ ] Colonne `prix` du type « 1 234,56 € » → float
- [ ] Colonne `code` du type « A-12-B » → extraire la partie numérique avec une regex

### [Nettoyage 5 — Encodage des catégories](06-nettoyage/05-categories.md)
- [ ] Normaliser « Rouge » / « rouge " / « ROUGE » puis convertir en `category`
- [ ] S/M/L/XL mélangés à « s », « m » : nettoyer, définir un ordre, vérifier que "L" > "M"
- [ ] One-hot encoding d'une colonne `departement` avec `get_dummies`, puis reconstituer la colonne d'origine

## 07 — EDA (analyse exploratoire)

### [EDA 1 — Statistiques descriptives](07-eda/01-stats-descriptives.md)
- [ ] DataFrame de 100 lignes (taille, poids, âge) : moyenne/médiane/écart-type ; comparer moyenne vs médiane avec un outlier ajouté
- [ ] Corrélation entre deux colonnes fortement liées et entre deux colonnes indépendantes ; interpréter
- [ ] Trouver la colonne la plus corrélée avec une colonne cible (ex. `prix`)

### [EDA 2 — Analyse des distributions](07-eda/02-distributions.md)
- [ ] 1000 valeurs d'une loi normale (100, 15) : histogramme, superposer la courbe théorique ou comparer moyenne/écart-type empiriques
- [ ] Boxplot d'une colonne par catégorie ; identifier la catégorie à la médiane la plus haute
- [ ] Comparer l'histogramme d'une loi normale et d'une loi uniforme

### [EDA 3 — Analyse des relations entre variables](07-eda/03-relations.md)
- [ ] Trouver la paire de variables la plus corrélée (|corr| max) et tracer leur scatterplot
- [ ] Heatmap de corrélation ; identifier les corrélations fortes (> 0.7 ou < -0.7)
- [ ] Salaire moyen par catégorie en barplot et boxplot ; quelle visualisation te parle le plus ?
- [ ] `crosstab` normalisé entre deux colonnes catégorielles ; interpréter

## 08 — Visualisation

### [Visualisation 1 — Matplotlib](08-visualisation/01-matplotlib.md)
- [ ] Tracer `sin(x)` pour x de 0 à 2π, avec titre et labels
- [ ] Figure 1×3 : courbe, barres, histogramme sur des données aléatoires (graine fixée)
- [ ] Scatterplot personnalisé : couleur par catégorie, taille par valeur, légende, sauvegarde en PNG à 200 dpi

### [Visualisation 2 — Seaborn](08-visualisation/02-seaborn.md)
- [ ] Sur `tips` : distribution de `total_bill` par `day` (boxplot + violin), sauvegarde en PNG
- [ ] Heatmap de corrélation annotée des variables numériques de `iris`
- [ ] `regplot` de `tip` vs `total_bill`, coloré par `smoker` ; que remarques-tu ?
- [ ] `pairplot` de `iris` ; quelles paires semblent corrélées ?

### [Visualisation 3 — Plotly (interactif)](08-visualisation/03-plotly.md)
- [ ] Scatter interactif sur `px.data.gapminder()` : PIB/habitant vs espérance de vie, animation par année
- [ ] Boxplot interactif d'une colonne par catégorie sur ton propre DataFrame ; sauvegarder en HTML
- [ ] Heatmap de corrélation interactive avec `px.imshow`

## 09 — Web

### [Web 1 — Appeler des API avec `requests`](09-web/01-apis-requests.md)
- [ ] Météo actuelle de 3 villes avec Open-Meteo : température + vent
- [ ] REST Countries : capitale, population, superficie de la France dans un DataFrame
- [ ] 10 premiers posts de JSONPlaceholder : extraire `userId` et `title`, compter les posts par utilisateur
- [ ] Ajouter un `time.sleep(1)` entre les appels d'une boucle de 5 requêtes

### [Web 2 — Scraper du HTML avec BeautifulSoup](09-web/02-beautifulsoup.md)
- [ ] Scraper books.toscrape.com : titre, prix, note des 20 livres dans un DataFrame
- [ ] Convertir les notes (« One » à « Five ») en entiers et calculer le prix moyen par note
- [ ] Scraper 3 pages (pagination) et sauvegarder en CSV
- [ ] Liste des pays via l'API REST Countries, puis même exercice en scrapant une page HTML simple

### [Web 3 — Scrapy (aperçu)](09-web/03-scrapy-apercu.md)
- [ ] Installer scrapy, réécrire le scraping de books.toscrape.com en spider avec pagination sur 3 pages, export CSV
- [ ] Utiliser `scrapy shell` pour trouver le sélecteur CSS des prix

### [Web 4 — Clés API, variables d'environnement et `.env`](09-web/04-cles-api-secrets.md)
- [ ] Lire `MA_CLE` avec `os.environ` et afficher un message clair si la variable est absente
- [ ] Charger un `.env` avec `python-dotenv` et vérifier que `git status` l'ignore
- [ ] Adapter un appel d'API pour lire ses paramètres depuis l'environnement

## 10 — SQL

### [SQL 1 — Fondamentaux](10-sql/01-sql-fondamentaux.md)
- [ ] Créer une table `produits` (id, nom, categorie, prix), insérer 10 lignes
- [ ] Produits « Électronique » triés par prix décroissant, limités à 5
- [ ] Prix moyen et nombre de produits par catégorie (GROUP BY + HAVING > 2 produits)
- [ ] Jointure `ventes` × `produits` pour avoir le nom du produit de chaque vente

### [SQL 2 — sqlite3 (stdlib) et SQLAlchemy](10-sql/02-sqlite3-sqlalchemy.md)
- [ ] Base `bibliotheque.db` (tables `livres` et `auteurs`) + jointure livres/auteur
- [ ] Charger un CSV avec pandas, l'écrire dans sqlite avec `to_sql`, relire avec `pd.read_sql_query` + GROUP BY
- [ ] Refaire l'exercice 2 avec SQLAlchemy (`create_engine` + `text`)

### [SQL 3 — DuckDB : du SQL sur des fichiers](10-sql/03-duckdb.md)
- [ ] CSV de 1M de lignes : CA par mois et par catégorie en DuckDB, comparer le temps avec pandas
- [ ] Jointure CSV clients × Parquet commandes directement en SQL DuckDB
- [ ] Exporter le résultat d'une requête en Parquet avec `COPY (SELECT ...) TO ... (FORMAT PARQUET)`

## [11 — Polars](11-polars/README.md)

- [ ] CSV de 1M de lignes lu avec `pl.scan_csv`, filtre + agrégation en lazy, comparer le temps avec pandas
- [ ] Refaire l'analyse du module 05 (groupby + tri) en Polars, comparer la lisibilité
- [ ] Convertir un DataFrame pandas en Polars, faire un `group_by().agg()`, reconvertir en pandas

## 12 — Dashboards

### [Dashboards 1 — Streamlit](12-dashboards/01-streamlit.md)
- [ ] Dashboard météo : 14 jours de prévisions Open-Meteo, ville en `selectbox`, métriques + graphique Plotly
- [ ] Dashboard sur ton propre CSV : filtres par catégorie/date, tableau filtré, 2 graphiques, métriques clés
- [ ] Ajouter un `file_uploader` pour charger n'importe quel CSV et afficher ses stats

### Aperçus (lecture)
- [ ] Lire [Dashboards 2 — Dash (aperçu)](12-dashboards/02-dash.md)
- [ ] Lire [Dashboards 3 — Power BI, Tableau et outils BI (aperçu)](12-dashboards/03-outils-bi.md)

## 13 — Big data & pipelines (aperçus)

- [ ] Lire [Big data 1 — Dask](13-big-data-pipelines/01-dask.md)
- [ ] Lire [Big data 2 — PySpark (aperçu)](13-big-data-pipelines/02-pyspark.md)
- [ ] Lire [Big data 3 — Airflow (aperçu)](13-big-data-pipelines/03-airflow.md)

## 14 — Sujets avancés

### [Avancé 1 — POO pour l'analyse de données](14-sujets-avances/01-poo.md)
- [ ] Classe `Dataset` avec méthodes `charger`, `nb_lignes`, `colonnes`, `stats`, `sauvegarder`
- [ ] `DatasetCSV(Dataset)` et `DatasetAPI(Dataset)` qui implémentent `charger` différemment

### [Avancé 2 — SciPy et scikit-learn (aperçu)](14-sujets-avances/02-scipy-sklearn.md)
- [ ] Test t entre deux groupes de notes (`stats.ttest_ind`) : différence significative ?
- [ ] Régression linéaire simple (`stats.linregress`) : prix d'un logement selon la surface
- [ ] Premier modèle sklearn : prédire `tip` à partir de `total_bill` sur `tips` ; afficher R²

### Aperçu (lecture)
- [ ] Lire [Avancé 3 — Analyse géospatiale (aperçu)](14-sujets-avances/03-geo.md)

### [Avancé 4 — Tester son code avec pytest](14-sujets-avances/04-tests-pytest.md)
- [ ] Écrire `est_pair(n)` et ses tests pytest (pair, impair, négatif)
- [ ] Paramétrer les tests de `moyenne` avec au moins 4 listes et leurs moyennes attendues
- [ ] Ajouter pytest à `requirements.txt` et relancer les tests après chaque modification

## Projets solo (à faire sans IA, dans l'ordre)

- [ ] [Projet 1 — Analyse de tes dépenses personnelles](projets/01-depenses-personnelles.md) ⭐
- [ ] [Projet 2 — Statistiques de notes de classe](projets/02-notes-de-classe.md) ⭐
- [ ] [Projet 3 — Météo d'une ville sur 14 jours](projets/03-meteo-open-meteo.md) ⭐⭐
- [ ] [Projet 4 — Scraper et analyser un catalogue de livres](projets/04-scraping-books.md) ⭐⭐
- [ ] [Projet 5 — EDA complète du Titanic](projets/05-titanic-eda.md) ⭐⭐
- [ ] [Projet 6 — Benchmark : pandas vs Polars](projets/06-pandas-vs-polars.md) ⭐⭐
- [ ] [Projet 7 — Mini-ETL : CSV → base SQL → rapport](projets/07-etl-sql.md) ⭐⭐
- [ ] [Projet 8 — Dashboard interactif avec Streamlit](projets/08-dashboard-streamlit.md) ⭐⭐⭐
- [ ] [Projet 9 — Nettoyer un dataset volontairement sale](projets/09-dataset-sale.md) ⭐⭐⭐
- [ ] [Projet 10 — Rapport automatisé (script + planification)](projets/10-rapport-automatise.md) ⭐⭐⭐

## Bonus — ton premier réseau de neurones

Objectif final du parcours : concevoir un exemple de réseau neuronal. Le [module 15](15-reseaux-neurones/README.md) prépare ces exercices.

### [Neurones 1 — Neurone et tenseurs](15-reseaux-neurones/01-neurone-tenseurs.md)
- [ ] Crée une couche dense avec 8 exemples de 4 features et 3 neurones (ReLU) ; affiche la forme de `Z` et de `A`
- [ ] Implémente la sigmoïde sur un vecteur `z` et compare ses valeurs à ReLU sur les mêmes entrées
- [ ] Vérifie que `b` doit avoir `n_neurones` éléments : que se passe-t-il avec un biais de taille différente ?

### [Neurones 2 — Descente de gradient et backpropagation](15-reseaux-neurones/02-gradient-backprop.md)
- [ ] Entraîne le réseau from scratch sur XOR (graine 42) : la loss passe de 0.79 à moins de 0.01 et les 4 prédictions sont correctes
- [ ] Varie le learning rate (`0.01`, `0.1`, `1.0`) et observe la vitesse de convergence
- [ ] Trace la liste `losses` avec matplotlib et vérifie qu'elle diminue au fil des époques

### [Neurones 3 — MLPClassifier avec scikit-learn](15-reseaux-neurones/03-sklearn-mlp.md)
- [ ] Entraîne le MLP sur iris (`hidden_layer_sizes=(8,)`) et affiche l'accuracy sur le test
- [ ] Compare `(8,)`, `(16,)` et `(32,)` en accuracy et temps d'entraînement
- [ ] Trace `modele.loss_curve_` avec matplotlib et vérifie qu'elle diminue
- [ ] Bonus : refais l'exercice 1 avec `load_digits()`
