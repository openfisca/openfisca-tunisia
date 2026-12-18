"""6. Revenus de valeurs mobilières et de capitaux mobiliers"""

from openfisca_tunisia.variables.base import *  # noqa analysis:ignore
from openfisca_tunisia.variables.prelevements_obligatoires.impot_revenu.revenus_categoriels import (
    somme_membres as _somme_membres,
)


class rvcm(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Revenus de valeurs mobilières et de capitaux mobiliers"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        capm_banq = _somme_membres(foyer_fiscal, "capm_banq", period)
        capm_cent = _somme_membres(foyer_fiscal, "capm_cent", period)
        capm_caut = _somme_membres(foyer_fiscal, "capm_caut", period)
        capm_part = _somme_membres(foyer_fiscal, "capm_part", period)
        capm_oblig = _somme_membres(foyer_fiscal, "capm_oblig", period)
        capm_caisse = _somme_membres(foyer_fiscal, "capm_caisse", period)
        capm_plfcc = _somme_membres(foyer_fiscal, "capm_plfcc", period)
        capm_epinv = _somme_membres(foyer_fiscal, "capm_epinv", period)
        capm_aut = _somme_membres(foyer_fiscal, "capm_aut", period)

        return (
            capm_banq
            + capm_cent
            + capm_caut
            + capm_part
            + capm_oblig
            + capm_caisse
            + capm_plfcc
            + capm_epinv
            + capm_aut
        )
