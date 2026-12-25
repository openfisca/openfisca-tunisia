"""Fichiers de paramètres : tout fichier sous `parameters/` doit porter l'extension `.yaml`.

OpenFisca ignore sans le dire un fichier sans cette extension : le paramètre disparaît de
l'arbre (issue #473, régimes spéciaux des membres du gouvernement, des députés et des
gouverneurs).
"""

# Standard Library
import datetime
from pathlib import Path

# First Party
import openfisca_tunisia
from openfisca_tunisia import TunisiaTaxBenefitSystem

PARAMETERS_DIR = Path(openfisca_tunisia.__file__).parent / 'parameters'


def test_tous_les_fichiers_de_parametres_sont_en_yaml():
    intrus = sorted(
        str(path.relative_to(PARAMETERS_DIR))
        for path in PARAMETERS_DIR.rglob('*')
        if path.is_file() and path.suffix != '.yaml' and '__pycache__' not in path.parts
        )
    assert not intrus, f'Fichiers ignorés par OpenFisca (extension .yaml manquante) : {intrus}'


def test_regime_gouvernement_deputes_gouverneurs_charge():
    regime = (
        TunisiaTaxBenefitSystem()
        .parameters.prelevements_sociaux.cotisations_sociales.secteur_public
        .regimes_speciaux.gouvernement_deputes_gouverneurs
        )
    instant = datetime.date(2020, 1, 1)
    salarie = regime.cotisations_salarie.retraite(instant)
    employeur = regime.cotisations_employeur.retraite(instant)
    # Loi n° 2019-37, art. 4 : régime général (loi 85-12) seulement ; ce régime reste aux taux de 2009/2011.
    assert salarie.rates == [0.132]
    assert employeur.rates == [0.205]
