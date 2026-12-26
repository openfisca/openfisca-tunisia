"""Every variable with a formula computes for every survey or typical-case year, in every regime.

Template from the socle (public-policy-guides/core, docs/conventions/tests-modeles.md), after
openfisca-senegal 0.29.17. Depends on openfisca-core only.

Why: a parameter that dies out (null value from a date on) breaks every formula that is not split
by regime; a single typical-case year never sees it.
"""

import pytest
from openfisca_core.simulation_builder import SimulationBuilder

from openfisca_tunisia import CountryTaxBenefitSystem

# 1. Survey years (ENBCV 2010, 2015, 2021) and typical-case years used by the guide; 1997 is the
#    first year after the social security law n° 97-4 (rates by branch from 1 October 1996).
YEARS = ["1997", "2010", "2015", "2021", "2024", "2026"]

# 2. Variables whose input comes from another package. None for now.
OUTSIDE_MODEL: set[str] = set()

# 3. The model has no inversion mode.
MODES = {"direct": {}}

# 4. Gross income of the first person, and the social security regimes, which change the scales.
INCOMES = {"direct": {"salaire_de_base": 1500}}
REGIMES = [
    "neant", "rsna", "rsa", "rsaa", "rtns", "rtte", "re", "rtfr", "raci", "salarie_cnrps",
    "pensionne_cnrps",
]
PERSON_CASES = {regime: {"regime_securite_sociale_cotisant": regime} for regime in REGIMES}

_TBS = {}


def _tbs(mode):
    if mode not in _TBS:
        _TBS[mode] = CountryTaxBenefitSystem(**MODES[mode])
    return _TBS[mode]


def _situation(mode: str, year: str, case: dict) -> dict:
    """Couple, one child: the first person earns the income."""
    month = f"{year}-01"
    person = {name: {month: value} for name, value in {**INCOMES[mode], **case}.items()}
    return {
        "individus": {"a": person, "b": {}, "c": {}},
        # Spouses are taxed separately (one taxpayer per foyer fiscal).
        "foyers_fiscaux": {
            "f": {"declarants": ["a"], "personnes_a_charge": ["c"]},
            "g": {"declarants": ["b"]},
        },
        "menages": {"m": {"personne_de_reference": ["a"], "conjoint": ["b"], "enfants": ["c"]}},
    }


@pytest.mark.parametrize("case", sorted(PERSON_CASES))
@pytest.mark.parametrize("year", YEARS)
@pytest.mark.parametrize("mode", sorted(MODES))
def test_every_formula_computes(mode, year, case):
    tbs = _tbs(mode)
    simulation = SimulationBuilder().build_from_entities(tbs, _situation(mode, year, PERSON_CASES[case]))
    errors = {}
    for name, variable in sorted(tbs.variables.items()):
        if not variable.formulas or name in OUTSIDE_MODEL:
            continue
        period = year if variable.definition_period in ("year", "eternity") else f"{year}-01"
        try:
            simulation.calculate(name, period)
        except Exception as error:  # noqa: BLE001 - every failure is reported, none stops the scan
            errors[name] = f"{type(error).__name__}: {error}"[:200]
    assert not errors, errors
