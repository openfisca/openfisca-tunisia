"""Libellés arabes des paramètres : extraction en CSV de relecture, puis application au YAML.

    uv run --with ruamel.yaml python scripts/libelles_ar.py extraire  # -> scripts/libelles_ar.csv
    uv run --with ruamel.yaml python scripts/libelles_ar.py appliquer # CSV -> metadata.label_ar

Le CSV, trié et dédoublonné par libellé français, est la source de relecture : colonnes
`fr` (description du paramètre), `ar` (libellé arabe), `statut` (`valide` : terme du
glossaire bilingue ou de l'édition arabe du JORT ; `provisoire` : traduction à relire),
`source` (clé du glossaire, texte du JORT ou `traduction`), `parametres` (noms, séparés
par `;`). Seules les lignes dont `ar` est rempli sont appliquées. Les conventions
collectives et la fonction publique (≈ 32 000 libellés de grilles) relèvent de
`libelles_ar_grilles.py`, qui compose leurs libellés par motifs.
`appliquer` est idempotent : il écrit ou remplace `label_ar` dans `metadata` par édition
de lignes, sans réécrire le reste du fichier, et relit chaque fichier modifié.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from ruamel.yaml import YAML

RACINE = Path(__file__).resolve().parent.parent / "openfisca_tunisia" / "parameters"
CSV = Path(__file__).resolve().parent / "libelles_ar.csv"
EXCLUS = ("marche_travail/conventions_collectives", "fonction_publique")
NON_ENFANTS = {"metadata", "values", "brackets", "reference", "documentation", "description"}
COLONNES = ["fr", "ar", "statut", "source", "parametres"]


def fichiers(grilles: bool = False):
    """Fichiers YAML du lot : hors grilles (défaut) ou grilles seules (`grilles=True`)."""
    for chemin in sorted(RACINE.rglob("*.yaml")):
        relatif = chemin.relative_to(RACINE).as_posix()
        if relatif.startswith(EXCLUS) != grilles:
            continue
        yield chemin, relatif


def nom_de_fichier(relatif: str) -> list[str]:
    parties = relatif[: -len(".yaml")].split("/")
    return parties[:-1] if parties[-1] == "index" else parties


def noeuds(donnee, nom: list[str]):
    """(nom, mapping) de chaque nœud portant une description, dans un fichier."""
    if not isinstance(donnee, dict):
        return
    if isinstance(donnee.get("description"), str):
        yield ".".join(nom), donnee
    for cle, valeur in donnee.items():
        if cle not in NON_ENFANTS and isinstance(valeur, dict):
            yield from noeuds(valeur, [*nom, str(cle)])


def extraire() -> None:
    existant = {}
    if CSV.exists():
        with CSV.open(encoding="utf-8") as f:
            existant = {ligne["fr"]: ligne for ligne in csv.DictReader(f)}
    par_libelle: dict[str, list[str]] = {}
    yaml = YAML(typ="safe")
    for chemin, relatif in fichiers():
        for nom, noeud in noeuds(yaml.load(chemin.read_text(encoding="utf-8")), nom_de_fichier(relatif)):
            fr = " ".join(noeud["description"].split())
            par_libelle.setdefault(fr, []).append(nom)
    with CSV.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.DictWriter(f, COLONNES, lineterminator="\n")
        ecrivain.writeheader()
        for fr in sorted(par_libelle):
            ancien = existant.get(fr, {})
            ecrivain.writerow({
                "fr": fr,
                "ar": ancien.get("ar", ""),
                "statut": ancien.get("statut", ""),
                "source": ancien.get("source", ""),
                "parametres": ";".join(sorted(par_libelle[fr])),
            })
    print(f"{len(par_libelle)} libellés distincts -> {CSV.name}")


def scalaire(texte: str) -> str:
    """Scalaire YAML d'une ligne : nu si sûr, sinon entre guillemets doubles."""
    if texte[:1] in "-?!&*|>%@`'\"[]{}#" or any(c in texte for c in ":#\"'\\") or texte != texte.strip():
        return json.dumps(texte, ensure_ascii=False)
    return texte


def indentation(ligne: str) -> int:
    return len(ligne) - len(ligne.lstrip(" "))


def appliquer(traductions: dict[str, str] | None = None, grilles: bool = False) -> None:
    """Insère ou remplace `metadata.label_ar` par édition de lignes (le reste du fichier intact)."""
    if traductions is None:
        with CSV.open(encoding="utf-8") as f:
            traductions = {ligne["fr"]: ligne["ar"].strip() for ligne in csv.DictReader(f) if ligne["ar"].strip()}
    yaml = YAML()
    modifies = ecrits = 0
    for chemin, relatif in fichiers(grilles):
        texte = chemin.read_text(encoding="utf-8")
        lignes = texte.split("\n")
        editions = []  # (ligne, nombre de lignes remplacées, nouvelles lignes)
        for nom, noeud in noeuds(yaml.load(texte), nom_de_fichier(relatif)):
            ar = traductions.get(" ".join(noeud["description"].split()))
            if ar is None:
                continue
            ld, colonne = noeud.lc.key("description")
            metadata = noeud.get("metadata")
            if isinstance(metadata, dict) and "label_ar" in metadata:
                ll, cl = metadata.lc.key("label_ar")
                if metadata["label_ar"] != ar:
                    editions.append((ll, 1, [" " * cl + "label_ar: " + scalaire(ar)]))
            elif isinstance(metadata, dict) and len(metadata) == 0:
                lm, cm = noeud.lc.key("metadata")
                if lignes[lm].strip() != "metadata: {}":
                    raise SystemExit(f"{relatif} {nom} : metadata vide inattendue")
                editions.append((lm, 1, [" " * cm + "metadata:", " " * (cm + 2) + "label_ar: " + scalaire(ar)]))
            elif isinstance(metadata, dict) and metadata.fa.flow_style():
                raise SystemExit(f"{relatif} {nom} : metadata en style en ligne")
            elif isinstance(metadata, dict):
                lm, _ = noeud.lc.key("metadata")
                _, cl = metadata.lc.key(next(iter(metadata)))
                editions.append((lm + 1, 0, [" " * cl + "label_ar: " + scalaire(ar)]))
            elif metadata is None and "metadata" not in noeud:
                fin = ld + 1
                while fin < len(lignes) and (not lignes[fin].strip() or indentation(lignes[fin]) > colonne):
                    fin += 1
                while fin > ld + 1 and not lignes[fin - 1].strip():
                    fin -= 1
                editions.append((fin, 0, [" " * colonne + "metadata:", " " * (colonne + 2) + "label_ar: " + scalaire(ar)]))
            else:
                raise SystemExit(f"{relatif} {nom} : metadata vide ou inattendue")
        if not editions:
            continue
        for ligne, n, nouvelles in sorted(editions, reverse=True):
            lignes[ligne : ligne + n] = nouvelles
        nouveau = "\n".join(lignes)
        verifie = {n: d.get("metadata", {}).get("label_ar") for n, d in noeuds(YAML(typ="safe").load(nouveau), nom_de_fichier(relatif))}
        for n, d in noeuds(YAML(typ="safe").load(nouveau), nom_de_fichier(relatif)):
            attendu = traductions.get(" ".join(d["description"].split()))
            if attendu is not None and verifie[n] != attendu:
                raise SystemExit(f"{relatif} {n} : relu {verifie[n]!r}, attendu {attendu!r}")
        chemin.write_text(nouveau, encoding="utf-8")
        modifies += 1
        ecrits += len(editions)
    print(f"{ecrits} label_ar écrits dans {modifies} fichiers")

if __name__ == "__main__":
    {"extraire": extraire, "appliquer": appliquer}[sys.argv[1]]()
