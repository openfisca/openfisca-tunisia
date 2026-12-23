"""Listes de produits de la TVA datées de 2015 à 2023 (mouvements des lois de finances 2015 à 2023)."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tva = TunisiaTaxBenefitSystem().parameters.fiscalite_indirecte.tva
LISTES = ('taux_nul', 'taux_reduit', 'taux_intermediaire', 'taux_normal')


def liste_de(slug, date):
    trouvees = [nom for nom in LISTES if slug in getattr(tva, nom).produits(date)]
    assert len(trouvees) == 1, (slug, date, trouvees)
    return trouvees[0]


@pytest.mark.parametrize('date', ['2015-01-01', '2015-06-01', '2015-08-29', '2016-01-01', '2016-09-01',
                                  '2017-01-01', '2018-01-01', '2019-01-01', '2021-01-01', '2023-01-01'])
def test_partition(date):
    """Chaque produit est dans une seule liste, et les listes couvrent les mêmes produits qu'en 2021."""
    produits = [slug for nom in LISTES for slug in getattr(tva, nom).produits(date)]
    assert len(produits) == len(set(produits))
    assert set(produits) == {slug for nom in LISTES for slug in getattr(tva, nom).produits('2021-01-01')}


@pytest.mark.parametrize('slug, mouvements', [
    ('frais_d_hotel', [('2015-06-01', 'taux_intermediaire'), ('2015-08-29', 'taux_reduit')]),   # LFC 2015, art. 20
    ('cahier_et_autres_fournitures_scolaires_pour_rentree_scolaire',
     [('2015-06-01', 'taux_normal'), ('2016-01-01', 'taux_intermediaire'), ('2017-01-01', 'taux_reduit'),
      ('2021-01-01', 'taux_reduit')]),                                                         # B I n° 12 bis
    ('frais_de_scolarite', [('2016-08-31', 'taux_nul'), ('2016-09-01', 'taux_reduit')]),         # LF 2016, art. 31
    ('sucre_en_morceau', [('2016-12-31', 'taux_nul'), ('2017-01-01', 'taux_reduit')]),           # LF 2017, art. 16, 19
    # LF 2017, art. 27 §3 et §5 : B bis abrogé, B II n° 4 limité à la 1re catégorie (JORT n° 105/2016, p. 3836)
    ('repas_dans_restaurant', [('2016-12-31', 'taux_intermediaire'), ('2017-01-01', 'taux_normal')]),
    ('frais_de_transport_de_bagage_et_de_porte_faix_demenagement',
     [('2016-12-31', 'taux_intermediaire'), ('2017-01-01', 'taux_reduit')]),
    ('depenses_abonnement_internet',
     [('2016-12-31', 'taux_intermediaire'), ('2017-01-01', 'taux_normal'), ('2019-01-01', 'taux_reduit')]),
    # Carte internet (mobile, probable) : B bis n° 14 limité à l'internet fixe (LFC 2015, art. 13), B II n° 29 aussi
    ('achat_carte_internet', [('2015-08-28', 'taux_intermediaire'), ('2015-08-29', 'taux_normal'),
                              ('2016-01-01', 'taux_normal'),
                              ('2021-01-01', 'taux_normal'), ('2024-01-01', 'taux_normal')]),
    ('achat_de_logement', [('2017-12-31', 'taux_nul'), ('2018-01-01', 'taux_intermediaire')]),  # LF 2018, art. 44
    ('gaz_pour_vehicule', [('2015-01-01', 'taux_intermediaire')]),                               # LF 2015, art. 36
    ('depense_de_gaz_de_ville_steg', [('2015-01-01', 'taux_normal'), ('2021-01-01', 'taux_normal')]),
    ('facture_telephone_fixe', [('2018-12-31', 'taux_normal'), ('2019-01-01', 'taux_reduit')]),  # LF 2019, art. 64
    ('achat_d_appareil_telephone_fixe', [('2021-01-01', 'taux_normal')]),
    ('frais_de_chirurgie_esthetique_lifting_liposuccion_et_autres_operations_esthetiques',
     [('2021-01-01', 'taux_reduit'), ('2023-01-01', 'taux_normal')]),                         # LF 2023, art. 44
    ('frais_de_notaire', [('2022-12-31', 'taux_intermediaire'), ('2023-01-01', 'taux_normal')]),  # LF 2023, art. 44 §1
    ('frais_d_avocat_huissier_notaire_ecrivain_public', [('2023-01-01', 'taux_normal')]),
    ('autres_frais_de_tribunaux', [('2023-01-01', 'taux_intermediaire')]),
    ('theatre', [('2015-01-01', 'taux_nul'), ('2021-01-01', 'taux_nul')]),                     # tableau A II n° 6
    ('transport_rural', [('2021-01-01', 'taux_nul')]),                                         # tableau A II n° 7 d
    ('achat_de_bicyclette', [('2015-01-01', 'taux_normal'), ('2021-01-01', 'taux_normal')]),
    ('glace_gervais_thelja', [('2016-12-31', 'taux_intermediaire'), ('2017-01-01', 'taux_normal')]),
    ('gros_pain_de_boulangerie', [('2015-01-01', 'taux_nul')]),
    ])
def test_mouvements(slug, mouvements):
    for date, attendue in mouvements:
        assert liste_de(slug, date) == attendue, (slug, date)


def test_avant_2015_sans_liste():
    assert tva.taux_nul.produits('2014-12-31') is None
