"""Cas types canoniques (openfisca_tunisia/cas_types) : valeurs attendues par année, recalculées à la main.

Les montants sont annuels (somme des douze mois pour les variables mensuelles). Ordre des valeurs : individus
(référence, conjoint, enfants), foyers fiscaux (référence, conjoint), ménage.

Règles appliquées (vérification à la main) :
- SMIG 48 h mensuel au 1er janvier : 429,312 DT (2021), 459,264 DT (2024) ;
- cotisations salariales : RSNA 9,18 % ; CNRPS 12,95 % (retraite 9,2 + maladie 2,75 + décès 1) + UGTT 3 DT/mois ;
- revenu net : abattement de 10 % sur le salaire imposable, de 25 % sur les pensions ;
- déduction pour charges de famille : chef de famille 300 DT, 100 DT par enfant (quatre premiers) ;
- IRPP (barème en vigueur en 2021 et 2024) : 0 % jusqu'à 5 000 DT, 26 % de 5 000 à 20 000 DT ;
- contribution sociale de solidarité : barème de l'IRPP majoré de 1 point (2021) ou 0,5 point (2024), nulle si le
  revenu net imposable ne dépasse pas 5 000 DT ;
- transfert monétaire permanent : 180 DT (2021) ou 240 DT (2024) par mois + 10 DT par enfant de 6 à 18 ans.
"""

import pytest
from openfisca_core.simulation_builder import SimulationBuilder

from openfisca_tunisia import TunisiaTaxBenefitSystem
from openfisca_tunisia.cas_types import definitions, situation

tax_benefit_system = TunisiaTaxBenefitSystem()

MENSUELLES = {
    "salaire_de_base",
    "pension_de_retraite",
    "cotisations_salarie",
    "salaire_imposable",
    "transfert_monetaire_permanent",
}

ATTENDU = {
    # 2021, SMIG 429,312 : 12 × 429,312 = 5 151,744 ; cotisations 9,18 % = 472,930 ; imposable 4 678,814 ;
    # revenu net 4 210,933 ≤ 5 000 : ni IRPP ni CSS.
    ("celibataire_smig", 2021): {
        "salaire_de_base": [5151.744],
        "cotisations_salarie": [472.930],
        "salaire_imposable": [4678.814],
        "chef_de_famille": [False],
        "nb_enf": [0],
        "rng": [4210.933],
        "irpp": [0],
        "contribution_sociale_solidarite": [0],
    },
    # 3 SMIG : 15 455,232 ; cotisations 1 418,790 ; imposable 14 036,442 ; net 12 632,798 ;
    # déduction 300 + 2 × 100 = 500 ; IRPP 26 % × (12 132,798 − 5 000) = 1 854,527 ; CSS 1 % × 12 132,798 = 121,328.
    ("couple_2_enfants", 2021): {
        "salaire_de_base": [15455.232, 0, 0, 0],
        "cotisations_salarie": [1418.790, 0, 0, 0],
        "chef_de_famille": [True, False],
        "nb_enf": [2, 0],
        "deduction_famille": [500, 0],
        "rng": [12632.797, 0],
        "irpp": [1854.527, 0],
        "contribution_sociale_solidarite": [121.328, 0],
        "transfert_monetaire_permanent": [0],
    },
    # CNRPS, 4 + 2 SMIG : 20 606,976 et 10 303,488 ; cotisations 12 × (1 717,248 × 12,95 % + 3) = 2 704,603 et
    # 12 × (858,624 × 12,95 % + 3) = 1 370,301 ; nets 16 112,136 et 8 039,868 ; référence : déduction 400,
    # IRPP 26 % × 10 712,136 = 2 785,155, CSS 157,121 ; conjoint (non chef de famille) : IRPP 26 % × 3 039,868 =
    # 790,366, CSS 80,399.
    ("bi_actifs_public", 2021): {
        "salaire_de_base": [20606.976, 10303.488, 0],
        "cotisations_salarie": [2704.603, 1370.301, 0],
        "chef_de_famille": [True, False],
        "nb_enf": [1, 0],
        "deduction_famille": [400, 0],
        "rng": [16112.136, 8039.868],
        "irpp": [2785.155, 790.366],
        "contribution_sociale_solidarite": [157.121, 80.399],
    },
    # Pension 2 SMIG : 10 303,488 ; abattement 25 % : 7 727,616 ; IRPP 26 % × 2 727,616 = 709,180 ; CSS 77,276.
    ("retraite", 2021): {
        "pension_de_retraite": [10303.488],
        "cotisations_salarie": [0],
        "chef_de_famille": [False],
        "rng": [7727.616],
        "irpp": [709.180],
        "contribution_sociale_solidarite": [77.276],
    },
    # Enfants de 9, 6 et 3 ans : deux de 6 à 18 ans ; TMP 12 × (180 + 2 × 10) = 2 400 ; déduction 300 + 3 × 100.
    ("menage_tmp", 2021): {
        "salaire_de_base": [5151.744, 0, 0, 0, 0],
        "nb_enf": [3, 0],
        "deduction_famille": [600, 0],
        "irpp": [0, 0],
        "contribution_sociale_solidarite": [0, 0],
        "transfert_monetaire_permanent": [2400],
    },
    # 2024, SMIG 459,264 : 5 511,168 ; cotisations 505,925 ; imposable 5 005,243 ; net 4 504,718.
    ("celibataire_smig", 2024): {
        "salaire_de_base": [5511.168],
        "cotisations_salarie": [505.925],
        "salaire_imposable": [5005.243],
        "rng": [4504.718],
        "irpp": [0],
        "contribution_sociale_solidarite": [0],
    },
    # 16 533,504 ; cotisations 1 517,776 ; net 13 514,154 − 500 = 13 014,154 ; IRPP 26 % × 8 014,154 = 2 083,680 ;
    # CSS 0,5 % × 13 014,154 = 65,071.
    ("couple_2_enfants", 2024): {
        "salaire_de_base": [16533.504, 0, 0, 0],
        "cotisations_salarie": [1517.776, 0, 0, 0],
        "deduction_famille": [500, 0],
        "rng": [13514.154, 0],
        "irpp": [2083.680, 0],
        "contribution_sociale_solidarite": [65.071, 0],
    },
    # 22 044,672 et 11 022,336 ; cotisations 12 × (1 837,056 × 12,95 % + 3) = 2 890,785 et 1 463,392 ;
    # nets 17 238,498 et 8 603,049 ; IRPP 26 % × 11 838,498 = 3 078,010 et 26 % × 3 603,049 = 936,793 ;
    # CSS 0,5 % × 16 838,498 = 84,192 et 0,5 % × 8 603,049 = 43,015.
    ("bi_actifs_public", 2024): {
        "salaire_de_base": [22044.672, 11022.336, 0],
        "cotisations_salarie": [2890.785, 1463.392, 0],
        "rng": [17238.498, 8603.049],
        "irpp": [3078.010, 936.793],
        "contribution_sociale_solidarite": [84.192, 43.015],
    },
    # 11 022,336 ; net 8 266,752 ; IRPP 26 % × 3 266,752 = 849,356 ; CSS 0,5 % × 8 266,752 = 41,334.
    ("retraite", 2024): {
        "pension_de_retraite": [11022.336],
        "rng": [8266.752],
        "irpp": [849.356],
        "contribution_sociale_solidarite": [41.334],
    },
    # TMP 12 × (240 + 2 × 10) = 3 120.
    ("menage_tmp", 2024): {
        "nb_enf": [3, 0],
        "deduction_famille": [600, 0],
        "irpp": [0, 0],
        "transfert_monetaire_permanent": [3120],
    },
}


def calculer(nom, annee, variable, **modifications):
    simulation = SimulationBuilder().build_from_entities(
        tax_benefit_system, situation(nom, annee, tax_benefit_system, **modifications)
    )
    if variable in MENSUELLES:
        return simulation.calculate_add(variable, str(annee))
    return simulation.calculate(variable, str(annee))


def test_cinq_cas():
    assert list(definitions()) == [
        "celibataire_smig",
        "couple_2_enfants",
        "bi_actifs_public",
        "retraite",
        "menage_tmp",
    ]


@pytest.mark.parametrize(("nom", "annee"), sorted(ATTENDU))
def test_valeurs_attendues(nom, annee):
    for variable, attendu in ATTENDU[(nom, annee)].items():
        assert calculer(nom, annee, variable).tolist() == pytest.approx(
            attendu, abs=0.01
        ), variable


def test_amendement():
    """Un cas amendé = cas de base + modifications explicites : l'épouse prend un emploi au SMIG."""
    salaires = calculer(
        "couple_2_enfants", 2024, "salaire_de_base", salaires_smig=[3, 1]
    )
    assert salaires.tolist() == pytest.approx([16533.504, 5511.168, 0, 0], abs=0.01)
    assert calculer(
        "couple_2_enfants", 2024, "chef_de_famille", salaires_smig=[3, 1]
    ).tolist() == [True, False]


def test_champ_inconnu():
    with pytest.raises(ValueError, match="champs inconnus"):
        situation("retraite", 2024, tax_benefit_system, sexe="femme")
