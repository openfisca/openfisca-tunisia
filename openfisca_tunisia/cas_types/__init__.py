"""Cas types canoniques : ménages fictifs définis par leurs seuls attributs législatifs.

Les définitions (``canoniques.yaml``) donnent les salaires et la pension en multiples du SMIG mensuel
(régime 48 h, ``marche_travail.smig_48h_mensuel`` au 1er janvier de l'année simulée), la composition du
ménage et le régime de sécurité sociale. :func:`situation` les traduit en situation OpenFisca (variables
natives du modèle : ``salaire_de_base``, ``marie``, ``male``, ``regime_securite_sociale_cotisant``…) ; tout
le reste (salaire imposable, nombre d'enfants à charge, qualité de chef de famille, impôts, transferts) est
calculé par le modèle.

Un cas amendé est un cas de base plus des modifications explicites :
``situation("couple_2_enfants", 2024, salaires_smig=[3, 1])``.

Conventions : voir l'en-tête de ``canoniques.yaml``. La valeur des cas pour une année est contrôlée par
``tests/test_cas_types_canoniques.py``.
"""

from __future__ import annotations

from pathlib import Path

import yaml

FICHIER = Path(__file__).with_name("canoniques.yaml")
REGIMES = ("rsna", "salarie_cnrps")
CHAMPS = {
    "libelle",
    "salaires_smig",
    "pension_smig",
    "ages_enfants",
    "regime",
    "transfert_monetaire_permanent",
}
DEFAUTS = {
    "pension_smig": 0,
    "ages_enfants": [],
    "regime": "rsna",
    "transfert_monetaire_permanent": False,
}


def definitions() -> dict[str, dict]:
    """Définitions canoniques, valeurs par défaut comprises, dans l'ordre du fichier."""
    brutes = yaml.safe_load(FICHIER.read_text(encoding="utf-8"))
    return {nom: _valider(nom, {**DEFAUTS, **cas}) for nom, cas in brutes.items()}


def _valider(nom: str, cas: dict) -> dict:
    inconnus = set(cas) - CHAMPS
    if inconnus:
        raise ValueError(f"{nom} : champs inconnus {sorted(inconnus)}")
    if cas["regime"] not in REGIMES:
        raise ValueError(
            f"{nom} : régime {cas['regime']!r} inconnu (attendu : {REGIMES})"
        )
    salaires = cas["salaires_smig"]
    if len(salaires) not in (1, 2):
        raise ValueError(
            f"{nom} : un ou deux salaires attendus (personne de référence, conjoint)"
        )
    if (
        min(salaires) < 0
        or cas["pension_smig"] < 0
        or min(cas["ages_enfants"], default=0) < 0
    ):
        raise ValueError(f"{nom} : montants et âges positifs attendus")
    return cas


def smig_mensuel(tax_benefit_system, annee: int) -> float:
    return float(
        tax_benefit_system.parameters(f"{annee}-01-01").marche_travail.smig_48h_mensuel
    )


def situation(nom: str, annee: int, tax_benefit_system=None, **modifications) -> dict:
    """Situation OpenFisca (entités) du cas ``nom`` pour l'année ``annee``, amendée par ``modifications``
    (champs de ``canoniques.yaml``)."""
    if tax_benefit_system is None:
        from openfisca_tunisia import TunisiaTaxBenefitSystem

        tax_benefit_system = TunisiaTaxBenefitSystem()
    cas = _valider(nom, {**definitions()[nom], **modifications})
    smig = smig_mensuel(tax_benefit_system, annee)
    mois = [f"{annee}-{m:02d}" for m in range(1, 13)]
    an = str(annee)
    couple = len(cas["salaires_smig"]) == 2
    pension = cas["pension_smig"] * smig

    def adulte(age: int, male: bool, salaire: float, pension: float = 0.0) -> dict:
        individu = {
            "date_naissance": {"ETERNITY": f"{annee - age}-01-01"},
            "male": {"ETERNITY": male},
            "marie": {an: couple},
            "salaire_de_base": {m: salaire for m in mois},
            "regime_securite_sociale_cotisant": {
                m: cas["regime"] if salaire > 0 else "neant" for m in mois
            },
        }
        if pension > 0:
            individu["pension_de_retraite"] = {m: pension for m in mois}
            individu["regime_securite_sociale_retraite"] = {m: "rsna" for m in mois}
        return individu

    age_reference = 67 if pension > 0 else 40
    individus = {
        "reference": adulte(
            age_reference, True, cas["salaires_smig"][0] * smig, pension
        )
    }
    foyer_reference = {"declarants": ["reference"], "personnes_a_charge": []}
    foyers = {"foyer_reference": foyer_reference}
    menage = {"personne_de_reference": ["reference"], "enfants": []}
    if couple:
        individus["conjoint"] = adulte(38, False, cas["salaires_smig"][1] * smig)
        foyers["foyer_conjoint"] = {"declarants": ["conjoint"]}
        menage["conjoint"] = ["conjoint"]
    for i, age in enumerate(cas["ages_enfants"]):
        enfant = f"enfant_{i + 1}"
        # né un 15 décembre : même âge révolu au 1er de chaque mois de l'année
        individus[enfant] = {"date_naissance": {"ETERNITY": f"{annee - age - 1}-12-15"}}
        foyer_reference["personnes_a_charge"].append(enfant)
        menage["enfants"].append(enfant)
    if cas["transfert_monetaire_permanent"]:
        menage["transfert_monetaire_permanent_eligible"] = {m: True for m in mois}
    return {
        "individus": individus,
        "foyers_fiscaux": foyers,
        "menages": {"menage": menage},
    }
