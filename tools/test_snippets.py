#!/usr/bin/env python3
"""Execute les snippets Python auto-contenus des lessons (hors reseau, hors fichiers data/).

Chaque entree de SNIPPETS designe un fichier et les index de ses blocs ```python
qui sont executables tels quels : imports standard ou des bibliotheques du
parcours, input() simule, matplotlib en backend Agg, reseau bloque, ecritures
dans un dossier temporaire.

Un snippet qui cesse de s'executer (erreur, variable externe, fichier manquant)
fait echouer le script : mettre a jour la liste SNIPPETS si le bloc a ete
volontairement modifie.

Usage : python3 tools/test_snippets.py
"""

import builtins
import contextlib
import io
import os
import re
import socket
import sys
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

RACINE = Path(__file__).resolve().parent.parent

SNIPPETS = {
    "01-fondamentaux/01-types-operateurs.md": [
        0,
        1,
        2,
        3,
        4
    ],
    "01-fondamentaux/02-structures-donnees.md": [
        0,
        1,
        2,
        3
    ],
    "01-fondamentaux/03-controle-flux.md": [
        0,
        1,
        2,
        3
    ],
    "01-fondamentaux/04-fonctions.md": [
        0,
        1,
        2,
        3,
        4
    ],
    "01-fondamentaux/05-comprehensions-chaines.md": [
        0,
        1,
        2,
        3
    ],
    "01-fondamentaux/06-gestion-erreurs.md": [
        0,
        1,
        2
    ],
    "03-lecture-fichiers/README.md": [
        0
    ],
    "04-numpy/01-ndarray-operations.md": [
        0,
        1,
        3,
        4
    ],
    "04-numpy/02-indexing-slicing.md": [
        0,
        1,
        2,
        3
    ],
    "04-numpy/03-algebre-lineaire-random.md": [
        0,
        2
    ],
    "04-numpy/README.md": [
        0
    ],
    "05-pandas/01-series-dataframe.md": [
        0,
        1
    ],
    "05-pandas/03-indexing-filtrage.md": [
        0
    ],
    "05-pandas/04-groupby-agregation.md": [
        0
    ],
    "05-pandas/05-merge-join.md": [
        0
    ],
    "05-pandas/06-reshape.md": [
        0,
        1,
        2
    ],
    "05-pandas/README.md": [
        0
    ],
    "06-nettoyage/01-valeurs-manquantes.md": [
        0
    ],
    "06-nettoyage/04-texte.md": [
        0,
        2
    ],
    "07-eda/01-stats-descriptives.md": [
        0
    ],
    "08-visualisation/01-matplotlib.md": [
        0,
        1
    ],
    "08-visualisation/03-plotly.md": [
        0
    ],
    "09-web/02-beautifulsoup.md": [
        4
    ],
    "10-sql/02-sqlite3-sqlalchemy.md": [
        0
    ],
    "11-polars/README.md": [
        0
    ],
    "14-sujets-avances/04-tests-pytest.md": [
        0
    ],
    "15-reseaux-neurones/01-neurone-tenseurs.md": [
        0,
        1,
        2,
        3
    ],
    "15-reseaux-neurones/02-gradient-backprop.md": [
        0
    ]
}


def namespace_de_base():
    ns = {}
    for imp in [
        "import numpy as np",
        "import pandas as pd",
        "import matplotlib.pyplot as plt",
        "import seaborn as sns",
        "import plotly.express as px",
        "import polars as pl",
        "import duckdb",
        "from pathlib import Path",
        "import sqlite3",
        "import json",
        "import csv",
        "import re",
        "from datetime import datetime",
    ]:
        try:
            exec(imp, ns)
        except ImportError:
            pass
    return ns


def main():
    namespace_de_base()  # force les imports AVANT de bloquer le reseau (ssl en dépend)

    def bloque_reseau(*args, **kwargs):
        raise OSError("reseau bloque pendant les tests de snippets")

    socket.socket = bloque_reseau
    socket.create_connection = bloque_reseau
    entrees = iter(["1995", "100", "0.20", "12", "15", "8", "17"] * 200)

    def faux_input(prompt=""):
        try:
            return next(entrees)
        except StopIteration:
            return "42"

    failures = []
    total = 0
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        for chemin, index in SNIPPETS.items():
            texte = (RACINE / chemin).read_text(encoding="utf-8")
            blocs = re.findall(r"```python\n(.*?)```", texte, re.S)
            for i in index:
                total += 1
                code = blocs[i]
                ns = namespace_de_base()
                ns["__name__"] = "__main__"
                ancien_input = builtins.input
                builtins.input = faux_input
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        exec(compile(code, chemin, "exec"), ns)
                except Exception as e:
                    failures.append(f"{chemin} bloc {i}: {type(e).__name__}: {e}")
                finally:
                    builtins.input = ancien_input

    for f in failures:
        print("ECHEC", f)
    print(f"{total} snippets executes, {len(failures)} echec(s).")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
