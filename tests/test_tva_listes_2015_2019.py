"""Listes de produits de la TVA datées de 2015 à 2019 (mouvements des lois de finances 2015 à 2019)."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tva = TunisiaTaxBenefitSystem().parameters.fiscalite_indirecte.tva
LISTES = ('taux_nul', 'taux_reduit', 'taux_intermediaire', 'taux_normal')


def liste_de(slug, date):
    trouvees = [nom for nom in LISTES if slug in getattr(tva, nom).produits(date)]
    assert len(trouvees) == 1, (slug, date, trouvees)
    return trouvees[0]


@pytest.mark.parametrize('date', ['2015-01-01', '2015-06-01', '2015-08-29', '2016-01-01', '2016-09-01',
                                  '2017-01-01', '2018-01-01', '2019-01-01', '2021-01-01'])
def test_partition(date):
    """Chaque produit est dans une seule liste, et les listes couvrent les mêmes produits qu'en 2021."""
    produits = [slug for nom in LISTES for slug in getattr(tva, nom).produits(date)]
    assert len(produits) == len(set(produits))
    assert set(produits) == {slug for nom in LISTES for slug in getattr(tva, nom).produits('2021-01-01')}


@pytest.mark.parametrize('slug, mouvements', [
    ('frais_d_hotel', [('2015-06-01', 'taux_intermediaire'), ('2015-08-29', 'taux_reduit')]),   # LFC 2015, art. 20
    ('cahier_et_autres_fournitures_scolaires_pour_rentree_scolaire',
     [('2015-06-01', 'taux_normal'), ('2016-01-01', 'taux_intermediaire'), ('2017-01-01', 'taux_reduit')]),
    ('frais_de_scolarite', [('2016-08-31', 'taux_nul'), ('2016-09-01', 'taux_reduit')]),         # LF 2016, art. 31
    ('sucre_en_morceau', [('2016-12-31', 'taux_nul'), ('2017-01-01', 'taux_reduit')]),           # LF 2017, art. 16, 19
    ('repas_dans_restaurant', [('2016-12-31', 'taux_intermediaire'), ('2017-01-01', 'taux_reduit')]),
    ('depenses_abonnement_internet',
     [('2016-12-31', 'taux_intermediaire'), ('2017-01-01', 'taux_normal'), ('2019-01-01', 'taux_reduit')]),
    ('achat_de_logement', [('2017-12-31', 'taux_nul'), ('2018-01-01', 'taux_intermediaire')]),  # LF 2018, art. 44
    ('gaz_pour_vehicule', [('2015-01-01', 'taux_intermediaire')]),                               # LF 2015, art. 36
    ('depense_de_gaz_de_ville_steg', [('2020-12-31', 'taux_normal'), ('2021-01-01', 'taux_intermediaire')]),
    ('gros_pain_de_boulangerie', [('2015-01-01', 'taux_nul')]),
    ])
def test_mouvements(slug, mouvements):
    for date, attendue in mouvements:
        assert liste_de(slug, date) == attendue, (slug, date)


def test_avant_2015_sans_liste():
    assert tva.taux_nul.produits('2014-12-31') is None
