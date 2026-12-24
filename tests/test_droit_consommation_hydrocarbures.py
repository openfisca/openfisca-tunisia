"""Droit de consommation sur les hydrocarbures : décret n° 94-816 (JORT n° 30 du 19/04/1994, p. 628)
et tableau de l'article 44 de la loi de finances pour 2016 (JORT n° 104 du 29/12/2015, p. 3150-3151)."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tax_benefit_system = TunisiaTaxBenefitSystem()


def tarif(date, nom):
    return getattr(tax_benefit_system.get_parameters_at_instant(date).fiscalite_indirecte.accises.produits_petroliers, nom)


@pytest.mark.parametrize("nom, avant, fin_1993, a_1994", [
    ("essence_super", 18.9456, 22.1327, 22.0242),
    ("essence_normale", 16.4888, 19.6759, 19.5794),
    ("petrole_lampant", 2.9839, 2.4532, 2.4412),
    ("gaz_oil", 4.7456, 4.2149, 4.1942),
    ("fuel_oil_domestique", 7.137, 6.7905, 6.7573),
    ("fuel_oil_lourd", 2.1836, 2.0851, 2.0749),
    ("propane_butane", 27.386, 27.386, 27.252),
])
def test_decret_94_816(nom, avant, fin_1993, a_1994):
    assert tarif("1993-10-08", nom) == pytest.approx(avant)
    assert tarif("1993-10-09", nom) == pytest.approx(fin_1993)
    assert tarif("1993-12-31", nom) == pytest.approx(fin_1993)
    assert tarif("1994-01-01", nom) == pytest.approx(a_1994)
    assert tarif("1999-04-21", nom) == pytest.approx(a_1994)


def test_sans_plomb_94_816():
    assert tarif("1993-10-09", "essence_super_sans_plomb") == pytest.approx(22.5141)
    assert tarif("1994-01-01", "essence_super_sans_plomb") == pytest.approx(22.4037)
    assert tarif("1999-04-22", "essence_super_sans_plomb") == pytest.approx(19.9615)


@pytest.mark.parametrize("nom, avant, apres", [
    ("essence_super", 23.6325, 23.632),
    ("essence_normale", 21.8013, 21.801),
    ("petrole_lampant", 3.5404, 3.540),
    ("fuel_oil_domestique", 8.1904, 8.190),
    ("fuel_oil_lourd", 2.0749, 2.074),
])
def test_tableau_lf_2016(nom, avant, apres):
    assert tarif("2015-12-31", nom) == pytest.approx(avant)
    assert tarif("2016-01-01", nom) == pytest.approx(apres)


@pytest.mark.parametrize("nom, valeur", [
    ("gaz_oil_teneur_reduite_soufre", 29.6181),
    ("gaz_naturel_carburant", 0.113),
])
def test_lignes_nouvelles_2016(nom, valeur):
    assert tarif("2016-01-01", nom) == pytest.approx(valeur)
    assert tarif("2021-06-01", nom) == pytest.approx(valeur)
