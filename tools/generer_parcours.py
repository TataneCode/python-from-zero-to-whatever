#!/usr/bin/env python3
"""Genere parcours-complet.md depuis les lessons du depot.

Usage :
    python3 tools/generer_parcours.py          # reecrit parcours-complet.md
    python3 tools/generer_parcours.py --check  # echoue si le fichier n'est pas a jour (CI)

Transformations appliquees a chaque source :
- titres ATX : ajout d'une ancre {#slug}. Slug = minuscules sans accents,
  underscores supprimes, suites de caracteres non alphanumeriques remplacées
  par un tiret. En cas de doublon dans le document, suffixe -1, -2, ... ;
- liens internes [label](chemin.md) : reecrits en [label](#slug-du-titre-H1-cible).

Les blocs de code (```) ne sont pas modifies.
Ordre des sources : README.md, modules 00 a 14 (tri alpha), projets/, module 15.
checklist.md et parcours-complet.md sont exclus.
"""

import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "parcours-complet.md"
EXCLUS = {"parcours-complet.md", "checklist.md"}

ENTETE = (
    "# Parcours complet — Python de zéro à l'analyse de données"
    " {#parcours-complet-python-de-zero-a-l-analyse-de-donnees}\n"
    "> Concaténation de toutes les leçons du parcours, dans l'ordre de la roadmap"
    " (du setup jusqu'aux projets). Généré pour la lecture sur liseuse.\n"
)

FENCE = re.compile(r"^\s*(```|~~~)")
TITRE = re.compile(r"^(#{1,6})\s+(.*)$")
LIEN = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")


def slug(texte):
    texte = unicodedata.normalize("NFD", texte.lower())
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    texte = texte.replace("_", "")
    return re.sub(r"^-+|-+$", "", re.sub(r"[^a-z0-9]+", "-", texte))


def cle_tri(chemin):
    """README.md en premier dans chaque dossier, puis tri alpha des fichiers."""
    dossier, _, nom = chemin.rpartition("/")
    return (dossier, nom != "README.md", nom)


def sources():
    fichiers = [
        p.relative_to(RACINE).as_posix()
        for p in RACINE.rglob("*.md")
        if ".git" not in p.parts and p.name not in EXCLUS and "tools" not in p.parts
    ]
    modules = sorted((f for f in fichiers if not f.startswith("projets/") and f != "README.md"), key=cle_tri)
    projets = sorted((f for f in fichiers if f.startswith("projets/")), key=cle_tri)
    idx = next(i for i, f in enumerate(modules) if f.startswith("15-"))
    return ["README.md"] + modules[:idx] + projets + modules[idx:]


def titres(chemin):
    """Liste (niveau, texte) des titres ATX hors blocs de code."""
    resultat = []
    in_fence = False
    for ligne in (RACINE / chemin).read_text(encoding="utf-8").split("\n"):
        if FENCE.match(ligne):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = TITRE.match(ligne)
        if m:
            resultat.append((len(m.group(1)), m.group(2)))
    return resultat


def analyser():
    """Passe 1 : attribue un slug dedoublonne a chaque titre, dans l'ordre du document.

    Retourne {chemin: {"slugs": [...], "h1": slug-du-premier-H1}}.
    """
    compteurs = {}
    analyse = {}
    for chemin in sources():
        slugs = []
        h1 = None
        for niveau, texte in titres(chemin):
            base = slug(texte)
            if base in compteurs:
                compteurs[base] += 1
                s = f"{base}-{compteurs[base]}"
            else:
                compteurs[base] = 0
                s = base
            slugs.append(s)
            if niveau == 1 and h1 is None:
                h1 = s
        if h1 is None:
            raise ValueError(f"Aucun titre H1 dans {chemin}")
        analyse[chemin] = {"slugs": slugs, "h1": h1}
    return analyse


def resoudre(chemin, url):
    parties = []
    for part in (Path(chemin).parent / url).parts:
        if part == "..":
            parties.pop()
        elif part != ".":
            parties.append(part)
    return "/".join(parties)


def transformer(chemin, analyse):
    slugs = iter(analyse[chemin]["slugs"])

    def remplacer_lien(m):
        label, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        cible = resoudre(chemin, url)
        return f"[{label}](#{analyse[cible]['h1']})"

    resultat = []
    in_fence = False
    for ligne in (RACINE / chemin).read_text(encoding="utf-8").split("\n"):
        if FENCE.match(ligne):
            in_fence = not in_fence
            resultat.append(ligne)
            continue
        if in_fence:
            resultat.append(ligne)
            continue
        if TITRE.match(ligne):
            niveau, texte = TITRE.match(ligne).groups()
            ligne = f"{niveau} {texte} {{#{next(slugs)}}}"
        resultat.append(LIEN.sub(remplacer_lien, ligne))
    return "\n".join(resultat)


def generer():
    analyse = analyser()
    parties = [ENTETE]
    for chemin in sources():
        parties.append(f"\n\n---\n\n<!-- source : {chemin} -->\n\n")
        parties.append(transformer(chemin, analyse))
    return "".join(parties)


def main():
    contenu = generer()
    if "--check" in sys.argv:
        if not SORTIE.exists() or SORTIE.read_text(encoding="utf-8") != contenu:
            print("parcours-complet.md n'est pas a jour : lancer python3 tools/generer_parcours.py")
            sys.exit(1)
        print("parcours-complet.md est a jour.")
        return
    SORTIE.write_text(contenu, encoding="utf-8")
    print(f"parcours-complet.md regenere ({len(sources())} sources).")


if __name__ == "__main__":
    main()
