"""Libellés arabes des grilles (fonction publique, conventions collectives), composés par motifs.

    uv run --with ruamel.yaml python scripts/libelles_ar_grilles.py composer  # -> libelles_ar_grilles_composes.csv
    uv run --with ruamel.yaml python scripts/libelles_ar_grilles.py appliquer # -> metadata.label_ar

Les ≈ 32 000 descriptions des grilles se ramènent à quelques motifs :
- fonction publique : « Traitement de base mensuel [de l'échelon N] des {grade} » et « Indemnité spécifique
  mensuelle [de l'échelon N] des {grade} », plus les titres des nœuds grade et corps. Seules les unités (grade,
  titre) sont traduites, dans `libelles_ar_grilles.csv` (colonnes `fr,type,corps,ar,statut,source`) ; un grade
  {g} donne `رتبة {g}`, `المرتب الأساسي الشهري [للدرجة N من رتبة|لرتبة] {g}`, `المنحة الخصوصية الشهرية …` ;
- conventions collectives : « Secteur - segment - …, échelon N : salaire … de base … », traduits segment par
  segment (dictionnaire et expressions ci-dessous).
Termes : الرتبة (grade), الدرجة (échelon), المرتب الأساسي (traitement de base), المنحة الإضافية المؤقتة, valides au
glossaire du dépôt public-policy-guides/tunisia ; le reste est provisoire (à relire avec les statuts particuliers et
les conventions en arabe du JORT). `composer` écrit le CSV de relecture complet (fr, ar) et échoue si une
description n'est couverte par aucun motif.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

from ruamel.yaml import YAML

import libelles_ar as base

ICI = Path(__file__).resolve().parent
UNITES = ICI / "libelles_ar_grilles.csv"
COMPOSES = ICI / "libelles_ar_grilles_composes.csv"

ARTICLE = r"(?:des |du |de la |de l'|d')"
FP = [
    (re.compile(rf"^Traitement de base mensuel de l'échelon (\d+) {ARTICLE}(.+)$"), "المرتب الأساسي الشهري للدرجة {n} من رتبة {g}"),
    (re.compile(rf"^Traitement de base mensuel {ARTICLE}(.+)$"), "المرتب الأساسي الشهري لرتبة {g}"),
    (re.compile(rf"^Indemnité spécifique mensuelle de l'échelon (\d+) {ARTICLE}(.+)$"), "المنحة الخصوصية الشهرية للدرجة {n} من رتبة {g}"),
    (re.compile(rf"^Indemnité spécifique mensuelle {ARTICLE}(.+)$"), "المنحة الخصوصية الشهرية لرتبة {g}"),
]

# Conventions collectives : segments fixes, puis expressions à nombres.
SEGMENTS = {
    "Conventions collectives sectorielles": "الاتفاقيات المشتركة القطاعية",
    "Convention collective nationale, puis sectorielle, des assurances": "الاتفاقية المشتركة الوطنية ثم القطاعية للتأمين",
    "Convention collective nationale, puis sectorielle, du bâtiment et des travaux publics": "الاتفاقية المشتركة الوطنية ثم القطاعية للبناء والأشغال العمومية",
    "Convention collective nationale, puis sectorielle, du textile": "الاتفاقية المشتركة الوطنية ثم القطاعية للنسيج",
    "Assurances": "التأمين",
    "Bâtiment et travaux publics": "البناء والأشغال العمومية",
    "Textile": "النسيج",
    "agents payés au mois": "الأعوان المأجورون بالشهر",
    "agents payés à l'heure": "الأعوان المأجورون بالساعة",
    "personnel administratif et technique": "الأعوان الإداريون والفنيون",
    "personnel occasionnel": "العملة العرضيون",
    "grille des agents payés au mois": "جدول أجور الأعوان المأجورين بالشهر",
    "grille des agents payés à l'heure (personnel d'exécution)": "جدول أجور الأعوان المأجورين بالساعة (أعوان التنفيذ)",
    "grille du personnel administratif et technique à traitement mensuel": "جدول أجور الأعوان الإداريين والفنيين المأجورين بالشهر",
    "grille du personnel occasionnel": "جدول أجور العملة العرضيين",
    "salaires de base des grilles annexées à la convention": "الأجور الأساسية حسب الجداول الملحقة بالاتفاقية",
    "salaires mensuels de base de la grille annexée à la convention": "الأجور الأساسية الشهرية حسب الجدول الملحق بالاتفاقية",
    "aide-ouvrier": "مساعد عامل",
    "manœuvre ordinaire": "عامل يدوي عادي",
    "manœuvre spécialisé": "عامل يدوي مختص",
    "ouvrier hautement qualifié": "عامل ذو كفاءة عالية",
    "ouvrier hautement qualifié I": "عامل ذو كفاءة عالية I",
    "ouvrier hautement qualifié II": "عامل ذو كفاءة عالية II",
}
CATEGORIES_ASSURANCES = {
    "cadres de direction": "إطارات التسيير",
    "cadres supérieurs": "الإطارات العليا",
    "personnel d'encadrement": "أعوان التأطير",
    "agents d'exécution": "أعوان التنفيذ",
    "agents de services et assimilés": "أعوان الخدمات ومن شابههم",
}
MOIS = {"janvier": "جانفي", "février": "فيفري", "mars": "مارس", "avril": "أفريل", "mai": "ماي", "juin": "جوان",
        "juillet": "جويلية", "août": "أوت", "septembre": "سبتمبر", "octobre": "أكتوبر", "novembre": "نوفمبر",
        "décembre": "ديسمبر"}


def date(texte: str) -> str:
    """« 1er juin 2019 » -> « غرة جوان 2019 »."""
    jour, mois, annee = texte.split()
    jour = "غرة" if jour in ("1er", "1re") else jour
    return f"{jour} {MOIS[mois]} {annee}"


DATE = r"(\d+(?:er|re)? [a-zéû]+ \d{4})"
EXPRESSIONS = [
    (rf"^salaires mensuels de base de la grille n° (\d+) du {DATE} \(entreprises ayant appliqué l'avenant n° (\d+)\), hors indemnité complémentaire provisoire$",
     lambda m: f"الأجور الأساسية الشهرية حسب جدول الأجور عدد {m[1]} بتاريخ {date(m[2])} (المؤسسات التي طبّقت الملحق التعديلي عدد {m[3]})، دون اعتبار المنحة الإضافية المؤقتة"),
    (rf"^salaires mensuels de base des grilles antérieures au {DATE}$",
     lambda m: f"الأجور الأساسية الشهرية حسب الجداول السابقة ل{date(m[1])}"),
    (r"^échelle (\d+)$", lambda m: f"السلم {m[1]}"),
    (r"^échelle (\d+) \(catégorie ([IV]+), (.+)\)$", lambda m: f"السلم {m[1]} (الصنف {m[2]}، {CATEGORIES_ASSURANCES[m[3]]})"),
    (r"^échelle (\d+), échelon (\d+)$", lambda m: f"السلم {m[1]}، الدرجة {m[2]}"),
    (r"^échelle (\d+), (\d+)e échelon$", lambda m: f"السلم {m[1]}، الدرجة {m[2]}"),
    (r"^ligne « Exceptionnel »$", lambda m: "السطر « استثنائي »"),
    (r"^ligne « Exceptionnel » \(catégorie ([IV]+), (.+)\)$", lambda m: f"السطر « استثنائي » (الصنف {m[1]}، {CATEGORIES_ASSURANCES[m[2]]})"),
    (r"^ligne « Exceptionnel », échelon (\d+)$", lambda m: f"السطر « استثنائي »، الدرجة {m[1]}"),
    (r"^catégorie ([0-9IVAB-]+)$", lambda m: f"الصنف {m[1]}"),
    (r"^catégorie ([0-9IVAB-]+), stage$", lambda m: f"الصنف {m[1]}، التربص"),
    (r"^catégorie ([0-9IVAB-]+), échelon (\d+)$", lambda m: f"الصنف {m[1]}، الدرجة {m[2]}"),
    (r"^catégorie ([0-9IVAB-]+), échelon (\d+) \(confirmation\)$", lambda m: f"الصنف {m[1]}، الدرجة {m[2]} (الترسيم)"),
    (r"^ouvrier qualifié de (\d+)(?:re|e) catégorie$", lambda m: f"عامل مختص من الصنف {m[1]}"),
    (r"^chef d'équipe du (\d+)(?:er|e) degré$", lambda m: f"رئيس فريق من المستوى {m[1]}"),
    # Suffixes (après « : »).
    (r"^salaire (mensuel|horaire) de base(, par échelon)?$",
     lambda m: ("الأجر الأساسي الشهري" if m[1] == "mensuel" else "الأجر الأساسي بالساعة") + ("، حسب الدرجة" if m[2] else "")),
    (rf"^salaire mensuel de base avant le {DATE}(, par échelon)?$",
     lambda m: f"الأجر الأساسي الشهري قبل {date(m[1])}" + ("، حسب الدرجة" if m[2] else "")),
    (rf"^salaire mensuel de base de la grille n° (\d+) du {DATE}, hors indemnité complémentaire provisoire(, par échelon)?$",
     lambda m: f"الأجر الأساسي الشهري حسب جدول الأجور عدد {m[1]} بتاريخ {date(m[2])}، دون اعتبار المنحة الإضافية المؤقتة"
     + ("، حسب الدرجة" if m[3] else "")),
]
EXPRESSIONS = [(re.compile(motif), rendu) for motif, rendu in EXPRESSIONS]


def segment(texte: str) -> str:
    if texte in SEGMENTS:
        return SEGMENTS[texte]
    for motif, rendu in EXPRESSIONS:
        if m := motif.match(texte):
            return rendu(m)
    raise KeyError(texte)


def convention(fr: str) -> str:
    tete, _, suffixe = fr.partition(" : ")
    ar = " - ".join(segment(partie) for partie in tete.split(" - "))
    return f"{ar} : {segment(suffixe)}" if suffixe else ar


def unites() -> tuple[dict[str, str], dict[str, str]]:
    """(grades, titres) : clés en minuscules pour les grades (le titre du nœud grade est capitalisé)."""
    grades, titres = {}, {}
    with UNITES.open(encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            ar = ligne["ar"].strip()
            if ar:
                (grades if ligne["type"] == "grade" else titres)[ligne["fr"].lower() if ligne["type"] == "grade" else ligne["fr"]] = ar
    return grades, titres


def traduire(fr: str, grades: dict[str, str], titres: dict[str, str]) -> str | None:
    if fr in titres:
        return titres[fr]
    if fr.lower() in grades:
        return f"رتبة {grades[fr.lower()]}"
    for motif, gabarit in FP:
        if m := motif.match(fr):
            g = grades.get(m.groups()[-1].lower())
            return None if g is None else gabarit.format(n=m[1], g=g)
    try:
        return convention(fr)
    except KeyError:
        return None


def descriptions() -> list[str]:
    yaml = YAML(typ="safe")
    vues = []
    for chemin, relatif in base.fichiers(grilles=True):
        for _, noeud in base.noeuds(yaml.load(chemin.read_text(encoding="utf-8")), base.nom_de_fichier(relatif)):
            vues.append(" ".join(noeud["description"].split()))
    return vues


def composer() -> dict[str, str]:
    grades, titres = unites()
    traductions, manquants = {}, []
    for fr in descriptions():
        ar = traduire(fr, grades, titres)
        if ar is None:
            manquants.append(fr)
        else:
            traductions[fr] = ar
    with COMPOSES.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.writer(f, lineterminator="\n")
        ecrivain.writerow(["fr", "ar"])
        ecrivain.writerows(sorted(traductions.items()))
    print(f"{len(traductions)} libellés composés -> {COMPOSES.name} ; {len(manquants)} sans motif")
    for fr in manquants[:20]:
        print("  sans motif :", fr)
    if manquants:
        raise SystemExit(1)
    return traductions


if __name__ == "__main__":
    if sys.argv[1] == "composer":
        composer()
    else:
        base.appliquer(composer(), grilles=True)
