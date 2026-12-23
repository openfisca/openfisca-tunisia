"""Droit de consommation 1994-2017 : café et thé, tabac, boissons non alcoolisées (listes de produits datées)."""

import pytest

from openfisca_tunisia import TunisiaTaxBenefitSystem

tax_benefit_system = TunisiaTaxBenefitSystem()
accises = tax_benefit_system.parameters.fiscalite_indirecte.accises

CAFE_THE_1994 = {'autres_cafe', 'cafe_nature_melange', 'cafe_nature_pur', 'capsule_cafe', 'the_infusion',
                 'the_noir', 'the_verte'}


@pytest.mark.parametrize('date, attendu', [
    ('1994-01-01', CAFE_THE_1994),
    ('2004-12-31', CAFE_THE_1994),
    ('2005-01-01', CAFE_THE_1994 | {'cafe'}),        # café soluble, Ex 21.01 (LF 2005, art. 73)
    ('2015-06-30', CAFE_THE_1994 | {'cafe'}),
    ('2016-01-01', set()),                           # ni 09.01, ni 09.02, ni Ex 21.01 au tableau de la LF 2016
    ('2017-12-31', set()),
    ('2018-01-01', {'autres_cafe', 'cafe', 'capsule_cafe', 'the_infusion'}),  # café soluble : 21.01
    ])
def test_cafe_the_25pct(date, attendu):
    assert set(accises.cafe_the.taux_25pct.produits(date)) == attendu
    assert accises.cafe_the.taux_25pct.taux(date) == pytest.approx(0.25)


@pytest.mark.parametrize('date', ['1994-01-01', '2015-06-30', '2017-12-31', '2021-06-01'])
def test_tabac_135pct(date):
    assert set(accises.tabac.produits(date)) == {'autre_tabac', 'cigarette', 'nefa', 'paquet_de_cigarette'}
    assert accises.tabac.taux(date) == pytest.approx(1.35)


@pytest.mark.parametrize('date, jus, legmi', [
    ('1994-01-01', False, False),
    ('1997-08-04', False, True),
    ('2015-06-30', False, True),
    ('2016-01-01', True, True),
    ('2018-01-01', True, True),
    ])
def test_boissons_25pct(date, jus, legmi):
    produits = set(accises.boissons.produits(date))
    assert {'autres_boissons', 'boisson_energitique', 'boisson_gazeuse', 'boisson_non_gazeuse_sucre'} <= produits
    assert ({'jus_de_fruits', 'jus_de_legumes'} <= produits) is jus
    assert ('legmi_fermente' in produits) is legmi
    assert accises.boissons.taux(date) == pytest.approx(0.25)


def test_avant_1994_sans_valeur():
    for parametre in (accises.cafe_the.taux_25pct.taux, accises.tabac.taux, accises.boissons.taux):
        assert parametre('1993-12-31') is None
