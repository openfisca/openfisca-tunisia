"""Grille résidentielle du gaz naturel de la STEG (basse pression BP1), datée de 2017 à 2022."""

import numpy as np
import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tax_benefit_system = TunisiaTaxBenefitSystem()


def grille(date):
    return tax_benefit_system.get_parameters_at_instant(date).energie.gaz.tarifs_par_tranche


@pytest.mark.parametrize("date, prix", [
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
