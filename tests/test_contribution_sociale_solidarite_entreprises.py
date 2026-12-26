"""Contribution sociale de solidarité des sociétés au taux de 35 % : majoration de 2 ou 3 points,
puis 4 points, et minimums datés par l'année des bénéfices.

Valeurs écrites en clair, d'après la loi de finances pour 2020 (article 39, JORT n° 104 du
27 décembre 2019, p. 4435) et le décret-loi n° 2022-79 (article 22, JORT n° 141 du
23 décembre 2022, p. 3559). Les deux textes visent les bénéfices dont le délai de déclaration
tombe l'année suivante : 2020 à 2022 pour le premier (bénéfices 2019 à 2021), 2023 à 2025 pour
le second (bénéfices 2022 à 2024).
"""

# Third Party
import pytest

# First Party
from openfisca_tunisia import TunisiaTaxBenefitSystem

CSS = TunisiaTaxBenefitSystem().parameters.prelevements_sociaux.contribution_sociale_solidarite.entreprise


def taux(noeud, date):
    return noeud.brackets[0].rate(date)


@pytest.mark.parametrize(("date", "attendu"), [
    ("2018-06-01", 0.01), ("2019-06-01", 0.02), ("2021-12-31", 0.02), ("2022-01-01", 0.04),
])
def test_autres_societes_35(date, attendu):
    assert taux(CSS.taux_is_35_pc.bareme, date) == pytest.approx(attendu)


@pytest.mark.parametrize(("date", "attendu"), [
    ("2019-06-01", 0.03), ("2021-12-31", 0.03), ("2022-01-01", 0.04),
])
def test_societes_trois_points(date, attendu):
    assert taux(CSS.taux_is_35_pc.bareme_trois_points, date) == pytest.approx(attendu)


@pytest.mark.parametrize(("noeud", "avant", "apres"), [
    ("taux_is_35_pc", 300, 500),
    ("taux_is_15_20_25_pc", 200, 400),
    ("taux_is_10_pc", 100, 200),
])
def test_minimums_releves_aux_benefices_2022(noeud, avant, apres):
    minimum = getattr(CSS, noeud).montant_minimum
    assert minimum("2021-12-31") == avant
    assert minimum("2022-01-01") == apres
