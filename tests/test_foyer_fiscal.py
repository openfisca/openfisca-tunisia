"""Un foyer fiscal = un contribuable (Code de l'IRPP et de l'IS, art. 2 et 5)."""

import pytest
from openfisca_core.errors import SituationParsingError
from openfisca_core.simulation_builder import SimulationBuilder

from openfisca_tunisia import CountryTaxBenefitSystem

tax_benefit_system = CountryTaxBenefitSystem()


def test_deux_declarants_refuses():
    situation = {
        "individus": {"a": {}, "b": {}},
        "foyers_fiscaux": {"f": {"declarants": ["a", "b"]}},
        "menages": {"m": {"personne_de_reference": ["a"], "conjoint": ["b"]}},
    }
    with pytest.raises(SituationParsingError, match="at most 1 declarant"):
        SimulationBuilder().build_from_entities(tax_benefit_system, situation)


def test_epoux_chacun_son_foyer():
    situation = {
        "individus": {"a": {}, "b": {}, "c": {}},
        "foyers_fiscaux": {
            "f_a": {"declarants": ["a"], "personnes_a_charge": ["c"]},
            "f_b": {"declarants": ["b"]},
        },
        "menages": {"m": {"personne_de_reference": ["a"], "conjoint": ["b"], "enfants": ["c"]}},
    }
    simulation = SimulationBuilder().build_from_entities(tax_benefit_system, situation)
    assert simulation.foyer_fiscal.count == 2
