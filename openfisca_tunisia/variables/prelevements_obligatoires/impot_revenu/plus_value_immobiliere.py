"""Plus-value immobilière des personnes physiques (impôt libératoire).

Articles 27 et 28 du code de l'IRPP et de l'IS. L'impôt est distinct de l'IRPP
sur le revenu global (régime libératoire, déclaration spécifique) : il n'entre
donc pas dans `rng` ni dans `irpp`.
"""

from openfisca_tunisia.variables.base import *  # noqa analysis:ignore


class plus_value_immobiliere_prix_cession(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Prix de cession de l'immeuble cédé"
    definition_period = YEAR


class plus_value_immobiliere_prix_acquisition(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Prix d'acquisition de l'immeuble cédé"
    definition_period = YEAR


class plus_value_immobiliere_frais(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Frais d'acquisition et travaux justifiés, ajoutés au prix de revient"
    definition_period = YEAR


class plus_value_immobiliere_duree_detention(Variable):
    value_type = int
    entity = FoyerFiscal
    label = "Durée de détention de l'immeuble cédé (années complètes)"
    definition_period = YEAR


class plus_value_immobiliere_exoneree(Variable):
    value_type = bool
    entity = FoyerFiscal
    label = "Cession exonérée (résidence principale, etc.)"
    definition_period = YEAR
    documentation = """
    Exonérations de l'article 27 (notamment la cession d'une seule habitation
    principale, et les cessions au conjoint/ascendants/descendants). Modélisées
    ici par un simple indicateur d'entrée : si vrai, l'impôt est nul.
    """


class plus_value_immobiliere_imposable(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Plus-value immobilière imposable"
    definition_period = YEAR
    reference = "Article 28 du code de l'IRPP et de l'IS"

    def formula_2021(foyer_fiscal, period, parameters):
        prix_cession = foyer_fiscal("plus_value_immobiliere_prix_cession", period)
        prix_acquisition = foyer_fiscal("plus_value_immobiliere_prix_acquisition", period)
        frais = foyer_fiscal("plus_value_immobiliere_frais", period)
        duree = foyer_fiscal("plus_value_immobiliere_duree_detention", period)
        exoneree = foyer_fiscal("plus_value_immobiliere_exoneree", period)

        params = parameters(period).impot_revenu.plus_value_immobiliere
        # Prix de revient majoré de 10 % par année de détention (art. 28).
        prix_revient = (prix_acquisition + frais) * (1 + params.majoration_annuelle * duree)
        plus_value = max_(prix_cession - prix_revient, 0)
        return plus_value * (1 - exoneree)


class impot_plus_value_immobiliere(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt sur la plus-value immobilière (libératoire)"
    definition_period = YEAR
    reference = "Article 27 du code de l'IRPP et de l'IS"

    def formula_2021(foyer_fiscal, period, parameters):
        plus_value = foyer_fiscal("plus_value_immobiliere_imposable", period)
        duree = foyer_fiscal("plus_value_immobiliere_duree_detention", period)
        params = parameters(period).impot_revenu.plus_value_immobiliere
        # Taux long au-delà du seuil de détention, taux court en deçà (art. 27).
        detention_longue = duree >= params.seuil_duree
        taux = where(detention_longue, params.taux_long, params.taux_court)
        return plus_value * taux
