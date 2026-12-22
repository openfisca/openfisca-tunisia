"""Remonte au nœud d'une grille les références que ses cases partagent (conventions collectives).

Chaque case (`echelon_N`, `stage`…) d'un fichier de grille portait, pour chacune de ses dates, la
référence entière du texte qui publie la grille : titre et lien de l'avenant, note (JORT, page, date
d'effet). Ces références sont les mêmes pour toutes les cases d'une grille à une date ; seule la note
citait en plus la valeur lue (« échelle 12, échelon 1 : 293,894 dinars par mois »), qui double
`values`. Le nœud pesait 21 Mo, aux trois quarts en références répétées.

Ce script, par fichier de grille et par date :

1. retire de chaque note le segment qui recopie la valeur de la case (« ; <ligne>, <échelon> :
   <montant> dinar(s) par mois|heure ») ;
2. porte au nœud du fichier (`metadata.reference`, dictionnaire daté) la référence la plus fréquente
   parmi ses cases, si deux cases au moins la partagent ;
3. retire cette date des cases qui la partagent ; une case dont la référence diffère (une remarque
   qui lui est propre : case illisible, lecture sans recoupement…) garde la sienne, qui l'emporte.

La référence d'une case à une date est donc la sienne si elle en a une, sinon celle du nœud
ancêtre le plus proche qui en porte une à cette date (une liste non datée, au nœud d'une branche,
cite les sources générales et ne vaut pour aucune date). Le script vérifie, avant d'écrire, que cette
référence effective est la référence d'origine au segment près.

Une grille rangée en dossier (une case par fichier, comme le personnel occasionnel du bâtiment) est
traitée de même : ses cases sont les fichiers du dossier et son nœud est l'`index.yaml` du dossier.
Une grille rangée une échelle par fichier l'est en deux temps : les cases d'une échelle vers le nœud
du fichier, puis les échelles vers l'`index.yaml` du dossier de la grille. La référence d'une case se
lit alors sur trois niveaux au plus (case, échelle, grille), par la même règle.

Idempotent. Lancement, depuis la racine du dépôt :

    uv run --with ruamel.yaml python scripts/remonter_references_conventions.py
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from io import StringIO
from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.comments import CommentedMap
from ruamel.yaml.scalarstring import ScalarString

RACINE = Path(__file__).resolve().parents[1] / "openfisca_tunisia/parameters/marche_travail/conventions_collectives"

# « ; catégorie III-2, échelon 4 : 1,234 dinar par heure », « ; échelle 12, 13e échelon : 1 234,500 dinars par mois »
SEGMENT = re.compile(r"\s*;\s*[^.;]*?:\s*\d[\d\s]*(?:,\d+)?\s*dinars? par (?:mois|heure)")


def sans_segment(reference: dict) -> dict:
    r = dict(reference)
    note = r.get("note")
    if isinstance(note, str):
        nouvelle = SEGMENT.sub("", note, count=1)
        # le style d'écriture d'origine (`"…"`) est gardé
        r["note"] = type(note)(nouvelle) if isinstance(note, ScalarString) else nouvelle
    return r


def cle(references: list) -> tuple:
    return tuple(tuple(sorted(r.items())) for r in references)


def remonter(noeud: CommentedMap, cases: dict | None = None, herite: dict | None = None) -> tuple[int, int]:
    """Remonte les références partagées des cases de ``noeud`` ; rend (dates remontées, dates gardées).

    Les cases sont les enfants de ``noeud`` qui portent des ``values`` ; pour une grille rangée en
    dossier (une case par fichier), ``cases`` les donne et ``noeud`` est l'``index.yaml`` du dossier.
    ``herite`` ({date (texte): références}) : ce que les ancêtres de ``noeud`` portent déjà ; une date
    qu'ils portent n'est pas remontée au nœud, les cases qui la partagent la perdent (relance).
    """
    herite = herite or {}
    if cases is None:
        cases = {k: v for k, v in noeud.items() if isinstance(v, dict) and "values" in v}
    origine = {}
    par_date: dict = {}
    for nom, case in cases.items():
        refs = (case.get("metadata") or {}).get("reference")
        if not isinstance(refs, dict):
            continue
        for date, liste in refs.items():
            reduite = [sans_segment(r) for r in liste]
            origine[(nom, str(date))] = reduite
            par_date.setdefault(str(date), (date, []))[1].append((nom, reduite))
    if not par_date:
        return 0, 0
    meta = noeud.setdefault("metadata", CommentedMap())
    au_noeud = meta.get("reference")
    if au_noeud is not None and not isinstance(au_noeud, dict):
        raise SystemExit(f"référence non datée au nœud d'une grille : {list(noeud)[:3]}")
    au_noeud = au_noeud if au_noeud is not None else CommentedMap()
    remontees = gardees = 0
    for _texte, (date, lst) in sorted(par_date.items()):
        compte = Counter(cle(r) for _, r in lst)
        choisie, n = compte.most_common(1)[0]
        deja = au_noeud.get(date)
        if deja is None and str(date) in herite:   # relance : un ancêtre porte déjà cette date
            deja = herite[str(date)]
        if deja is not None:                       # relance : le nœud porte déjà cette date
            choisie, n = cle([dict(r) for r in deja]), 2
        for nom, reduite in lst:
            refs_case = cases[nom]["metadata"]["reference"]
            if n >= 2 and cle(reduite) == choisie:
                del refs_case[date]
            else:
                refs_case[date] = [_comme(r, ancien) for r, ancien in zip(reduite, refs_case[date])]
                gardees += 1
        if n >= 2 and deja is None:
            au_noeud[date] = _liste_noeud(lst, choisie)
            remontees += 1
    for case in cases.values():
        m = case.get("metadata")
        if m is not None and "reference" in m and not m["reference"]:
            del m["reference"]
        if m is not None and not m:
            del case["metadata"]
    if au_noeud:
        meta["reference"] = CommentedMap(sorted(au_noeud.items(), key=lambda kv: str(kv[0])))
    _verifier(noeud, cases, origine, herite)
    return remontees, gardees


def _comme(reduite: dict, ancien) -> CommentedMap:
    """``reduite`` dans l'ordre des clés de la référence d'origine."""
    m = CommentedMap()
    for k in (list(ancien) if ancien is not None else []) + list(reduite):
        if k in reduite and k not in m:
            m[k] = reduite[k]
    return m


def _liste_noeud(lst, choisie) -> list:
    for _nom, reduite in lst:
        if cle(reduite) == choisie:
            return [_comme(r, r) for r in reduite]
    raise AssertionError


def _verifier(noeud, cases, origine, herite) -> None:
    au_noeud = (noeud.get("metadata") or {}).get("reference") or {}
    au_noeud = {**herite, **{str(d): v for d, v in au_noeud.items()}}
    for (nom, date), attendue in origine.items():
        propres = {str(d): v for d, v in ((cases[nom].get("metadata") or {}).get("reference") or {}).items()}
        effective = propres.get(date, au_noeud.get(date))
        if effective is None or cle([dict(r) for r in effective]) != cle(attendue):
            raise SystemExit(f"référence effective changée : {nom} {date}")


def main() -> int:
    yaml = YAML()
    yaml.preserve_quotes = True
    yaml.width = 10_000
    yaml.indent(mapping=2, sequence=2, offset=0)
    yaml.representer.add_representer(   # `value: null` reste écrit (aller-retour à l'identique)
        type(None), lambda r, _d: r.represent_scalar("tag:yaml.org,2002:null", "null"))
    total = [0, 0, 0]

    def ecrire(fichier: Path, texte: str, noeud) -> None:
        sortie = StringIO()
        yaml.dump(noeud, sortie)
        if sortie.getvalue() != texte:
            fichier.write_text(sortie.getvalue(), encoding="utf-8")
            total[0] += 1

    def herite_de(dossier: Path) -> dict:
        """Références datées des index.yaml de ``dossier`` et de ses ancêtres (le plus proche l'emporte)."""
        h: dict = {}
        while True:
            index = dossier / "index.yaml"
            if index.exists():
                ref = ((yaml.load(index.read_text(encoding="utf-8")) or {}).get("metadata") or {}).get("reference")
                if isinstance(ref, dict):
                    h = {**{str(d): v for d, v in ref.items()}, **h}
            if dossier == RACINE:
                return h
            dossier = dossier.parent

    # grilles rangées en un fichier : les cases sont les enfants du nœud du fichier
    for fichier in sorted(RACINE.rglob("*.yaml")):
        if fichier.name == "index.yaml":
            continue
        texte = fichier.read_text(encoding="utf-8")
        noeud = yaml.load(texte)
        if not isinstance(noeud, dict):
            continue
        remontees, gardees = remonter(noeud, herite=herite_de(fichier.parent))
        if not remontees and not gardees:
            continue
        ecrire(fichier, texte, noeud)
        total[1] += remontees
        total[2] += gardees
    # grilles rangées en dossier : le nœud est l'index.yaml du dossier, les « cases » ses fichiers,
    # qu'ils soient des cases (une case par fichier) ou des échelles (nœuds de fichier qui portent,
    # après la passe précédente, les références de leurs cases)
    for index in sorted(RACINE.rglob("index.yaml")):
        fichiers = {f: f.read_text(encoding="utf-8") for f in sorted(index.parent.glob("*.yaml")) if f != index}
        charges = {f: yaml.load(t) for f, t in fichiers.items()}
        cases = {
            f.stem: n for f, n in charges.items()
            if isinstance(n, dict)
            and ("values" in n or isinstance((n.get("metadata") or {}).get("reference"), dict))
        }
        if len(cases) < 2:
            continue
        texte_index = index.read_text(encoding="utf-8")
        noeud = yaml.load(texte_index)
        remontees, gardees = remonter(noeud, cases, herite_de(index.parent.parent) if index.parent != RACINE else {})
        if not remontees and not gardees:
            continue
        ecrire(index, texte_index, noeud)
        for f, n in charges.items():
            if f.stem in cases:
                ecrire(f, fichiers[f], n)
        total[1] += remontees
        total[2] += gardees
    print(f"{total[0]} fichier(s) réécrit(s), {total[1]} date(s) remontée(s) au nœud, "
          f"{total[2]} référence(s) de case gardée(s) (propres à la case)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
