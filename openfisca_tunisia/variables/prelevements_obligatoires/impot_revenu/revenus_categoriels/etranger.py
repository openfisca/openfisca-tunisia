"""7. revenus de source étrangère"""

from openfisca_tunisia.variables.base import *  # noqa analysis:ignore
from openfisca_tunisia.variables.prelevements_obligatoires.impot_revenu.revenus_categoriels import (
    somme_membres as _somme_membres,
)


class revenus_source_etrangere(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Autres revenus (revenus de source étrangère n’ayant pas subi l’impôt dans le pays d'origine)"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        salaire_etranger = _somme_membres(foyer_fiscal, "salaire_etranger", period)
        pension_etranger_transferee = _somme_membres(
            foyer_fiscal, "pension_etranger_transferee", period
        )
        pension_etranger_non_transferee = _somme_membres(
            foyer_fiscal, "pension_etranger_non_transferee", period
        )
        autres_revenus_etranger = _somme_membres(
            foyer_fiscal, "autres_revenus_etranger", period
        )
        tspr = parameters(period.start).impot_revenu.tspr
        abattement_frais_professionnels = min_(
            salaire_etranger * tspr.abat_sal, tspr.max_abat_sal
        )

        return (
            salaire_etranger
            - abattement_frais_professionnels
            + pension_etranger_non_transferee * (1 - tspr.abat_pen)
            + pension_etranger_transferee * (1 - tspr.abat_pen_etr)
            + autres_revenus_etranger
        )
