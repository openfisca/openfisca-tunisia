"""Droit valable en 2015 : droits de consommation sur les carburants, liste TVA à 12 %."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tax_benefit_system = TunisiaTaxBenefitSystem()


def at(date):
    return tax_benefit_system.get_parameters_at_instant(date)


@pytest.mark.parametrize("nom, avant, apres", [
    ("essence_super_sans_plomb", 19.9615, 41.382),
    ("gaz_oil", 5.8309, 12.116),
])
def test_droit_consommation_carburants(nom, avant, apres):
    """LF 2016, art. 44 et 92 : nouveau tarif au 1er janvier 2016."""
    assert getattr(at("2015-06-01").fiscalite_indirecte.accises.produits_petroliers, nom) == pytest.approx(avant)
    assert getattr(at("2016-06-01").fiscalite_indirecte.accises.produits_petroliers, nom) == pytest.approx(apres)
    assert getattr(at("2015-12-31").fiscalite_indirecte.accises.produits_petroliers, nom) == pytest.approx(avant)
    assert getattr(at("2016-01-01").fiscalite_indirecte.accises.produits_petroliers, nom) == pytest.approx(apres)


@pytest.mark.parametrize("nom, valeur", [
    ("propane_butane_bouteilles_13kg_ou_moins", 8.256),
    ("propane_butane_vrac_ou_bouteilles_plus_13kg", 44.7),
])
def test_gpl_inchange_2015_2016(nom, valeur):
    for date in ("2015-06-01", "2016-06-01"):
        assert getattr(at(date).fiscalite_indirecte.accises.produits_petroliers, nom) == pytest.approx(valeur)


def test_taux_tva_2015_2016():
    for date in ("2015-06-01", "2016-06-01"):
        tva = at(date).fiscalite_indirecte.tva
        assert tva.taux_reduit.taux == pytest.approx(0.06)
        assert tva.taux_intermediaire.taux == pytest.approx(0.12)
        assert tva.taux_normal.taux == pytest.approx(0.18)


def test_liste_tva_intermediaire_2015():
    liste = at("2015-06-01").fiscalite_indirecte.tva.taux_intermediaire.produits
    assert {"gasoil_pour_vehicule", "petrole", "gaz_en_bouteille", "depense_d_electricite_steg"} <= set(liste)
    assert {"gaz_pour_vehicule", "frais_de_notaire", "repas_dans_restaurant", "frais_d_hotel"} <= set(liste)
