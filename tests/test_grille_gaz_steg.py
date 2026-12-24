"""Grille résidentielle du gaz naturel de la STEG (basse pression BP1), datée de 2008 à 2022."""

import numpy as np
import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tax_benefit_system = TunisiaTaxBenefitSystem()


def grille(date):
    return tax_benefit_system.get_parameters_at_instant(date).energie.gaz.tarifs_par_tranche


@pytest.mark.parametrize("date, prix", [
    ("2008-09-01", [210, 238, 250, 250]),
    ("2010-05-31", [210, 238, 250, 250]),
    ("2010-06-01", [213, 243, 257, 257]),
    ("2014-04-30", [213, 243, 257, 257]),
    ("2014-05-01", [223, 280, 342, 401]),
    ("2015-06-30", [223, 280, 342, 401]),
    ("2016-12-31", [223, 280, 342, 401]),
    ("2017-06-01", [231, 290, 375, 439]),
    ("2018-08-10", [231, 290, 375, 439]),
    ("2018-08-11", [231, 309, 403, 504]),
    ("2019-05-31", [231, 309, 403, 504]),
    ("2021-01-01", [231, 341, 447, 557]),
    ("2022-04-30", [231, 341, 447, 557]),
    ("2022-05-01", [231, 368, 556, 824]),
    ("2024-01-01", [231, 368, 556, 824]),
])
def test_prix_par_tranche(date, prix):
    g = grille(date)
    assert list(g.thresholds) == [0, 30, 60, 150]

    def prix_de(m3):
        # Une consommation égale à une borne appartient à la tranche inférieure (1-30, 31-60, ...).
        return np.array(g.amounts)[np.searchsorted(g.thresholds[1:], m3, side='left')]

    assert [prix_de(m3) for m3 in (30, 60, 150, 151)] == prix
    assert [prix_de(m3) for m3 in (1, 31, 61, 400)] == prix


@pytest.mark.parametrize("date, redevance", [
    ("2010-06-01", 5), ("2014-05-01", 10), ("2018-08-31", 10), ("2018-09-01", 15), ("2024-01-01", 15),
])
def test_redevance_de_debit(date, redevance):
    assert tax_benefit_system.get_parameters_at_instant(date).energie.gaz.redevance_de_debit == redevance


def test_parametres_retires():
    p = tax_benefit_system.get_parameters_at_instant("2024-01-01").energie
    for noeud, nom in ((p.gaz, "prix"), (p.gaz, "reduction_puissance"), (p.electricite, "reduction_puissance")):
        with pytest.raises(Exception):
            getattr(noeud, nom)
