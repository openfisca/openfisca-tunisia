"""Grandeurs non juridiques utiles à l'analyse d'incidence 2015 : coût de revient STEG, subventions carburants."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tax_benefit_system = TunisiaTaxBenefitSystem()
parameters = tax_benefit_system.parameters


def test_cout_de_revient_electricite_2015():
    cout = parameters.energie.electricite.cout_de_revient
    assert cout("2015-01-01") == pytest.approx(218.4)
    assert cout("2015-12-31") == pytest.approx(218.4)
    for date in ("2014-12-31", "2016-01-01", "2021-06-01"):
        assert cout(date) is None


@pytest.mark.parametrize("nom, valeur", [("essence", 0.186), ("gasoil", 0.334), ("gpl", 1.220)])
def test_subvention_unitaire_carburants_mai_2014(nom, valeur):
    parametre = getattr(parameters.produits_subventionnes.carburants.subvention_unitaire, nom)
    assert parametre("2014-05-01") == pytest.approx(valeur)
    assert parametre("2014-12-31") == pytest.approx(valeur)
    for date in ("2014-04-30", "2015-01-01", "2015-06-01"):
        assert parametre(date) is None
