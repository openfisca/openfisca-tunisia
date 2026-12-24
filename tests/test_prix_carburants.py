"""Prix de vente au public administrés des carburants (produits_subventionnes.carburants.prix_de_vente)."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

parameters = TunisiaTaxBenefitSystem().parameters


@pytest.mark.parametrize("date, essence, gasoil, gpl", [
    ("2015-01-01", 1.670, 1.250, 7.400),
    ("2021-01-01", 1.915, 1.470, 7.700),
    ("2021-12-31", 2.095, 1.605, 7.700),
    ("2024-01-01", 2.525, 1.985, 8.800),
])
def test_prix_de_vente(date, essence, gasoil, gpl):
    prix = parameters(date).produits_subventionnes.carburants.prix_de_vente
    assert prix.essence_sans_plomb == pytest.approx(essence)
    assert prix.gasoil == pytest.approx(gasoil)
    assert prix.gpl_bouteille_13kg == pytest.approx(gpl)


def test_taux_ad_valorem_reconstitue_2021():
    """Droit de consommation spécifique (D/hl) rapporté au prix de vente (DT/l) en fin d'année : en 2021,
    41,382 D/hl / 2,095 DT/l = 19,75 % du prix pour l'essence sans plomb."""
    p = parameters("2021-12-31")
    dc = p.fiscalite_indirecte.accises.produits_petroliers.essence_super_sans_plomb / 100
    assert dc / p.produits_subventionnes.carburants.prix_de_vente.essence_sans_plomb == pytest.approx(0.19753, abs=1e-5)
