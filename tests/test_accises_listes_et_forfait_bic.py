"""Accises (listes de produits à 10 % et 135 %) et barème du forfait BIC (annexe II).

Aucune variable ne lit ces paramètres : le test les lit directement.
Sources : loi n° 2017-66 (art. 45, 67 § 1), loi n° 2020-46 (art. 22, 42 § 1),
loi n° 92-122 (art. 101), loi n° 2005-106 (art. 44, 62).
"""

# Third Party
import pytest

# First Party
from openfisca_tunisia import TunisiaTaxBenefitSystem

PARAMETRES = TunisiaTaxBenefitSystem().parameters
AUTRES = PARAMETRES.fiscalite_indirecte.accises.autres


def liste(taux, date):
    return list(AUTRES.children[taux].produits(date))


@pytest.mark.parametrize("date", ["2018-01-01", "2020-12-31"])
def test_maassel_135_pct_2018_2020(date):
    assert liste("taux_135pct", date) == ["maassel_chicha"]
    assert "maassel_chicha" not in liste("taux_10pct", date)
    assert "vape_recharge" not in liste("taux_10pct", date)


def test_listes_depuis_2021():
    assert liste("taux_135pct", "2021-01-01") == []
    dix = liste("taux_10pct", "2021-01-01")
    assert "maassel_chicha" in dix and "vape_recharge" in dix


def test_vape_et_confiture_jamais_a_135_ni_confiture_a_10():
    for date in ["2018-01-01", "2021-01-01", "2024-06-01"]:
        assert "vape_recharge" not in liste("taux_135pct", date)
        assert "confiture_et_compote_de_fruits" not in liste("taux_10pct", date)


@pytest.mark.parametrize(
    "chemin",
    [
        "alcool.taux",
        "cosmetiques.taux",
        "autres.taux_25pct.taux",
        "autres.taux_135pct.taux",
    ],
)
def test_taux_lf_2018_en_vigueur_au_2018(chemin):
    noeud = PARAMETRES.fiscalite_indirecte.accises
    for morceau in chemin.split("."):
        noeud = noeud.children[morceau]
    assert noeud("2018-01-01") == noeud("2024-01-01") > 0


MONTANTS_1993 = [15, 45, 75, 120, 180, 260, 360, 460, 580, 700]
SEUILS = [0, 3000, 6000, 9000, 12000, 15000, 18000, 21000, 24000, 27000]


@pytest.mark.parametrize(
    "date,premier",
    [("1993-01-01", 15), ("2005-12-31", 15), ("2006-01-01", 25), ("2010-12-31", 25)],
)
def test_bareme_forfait_bic(date, premier):
    bareme = PARAMETRES.impot_revenu.bic.forf.bareme
    assert [t.threshold(date) for t in bareme.brackets] == SEUILS
    assert [t.amount(date) for t in bareme.brackets] == [premier] + MONTANTS_1993[1:]


def test_bareme_forfait_bic_abroge_2011():
    bareme = PARAMETRES.impot_revenu.bic.forf.bareme
    assert all(
        t.amount("2011-01-01") is None or str(t.amount("2011-01-01")) == "nan"
        for t in bareme.brackets
    )
