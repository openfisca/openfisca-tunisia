"""Impôt sur le revenu au titre de la plus-value immobilière (code de l'IRPP et de l'IS, articles 27,
paragraphe 2, 28, paragraphe IV, et 44, paragraphe III).

L'impôt est dû à un taux propre, sur une déclaration distincte : il n'entre ni dans `rng` ni dans
`irpp`. Les formules commencent le 17 août 1998 (loi n° 98-73), première date des deux taux et de
la durée qui les sépare dans les paramètres (`impot_revenu.foncier.plus_value_immobiliere`) ;
le taux unique d'avant 1998 n'est pas versé. Ne sont pas modélisés : la retenue à la source de
2,5 % (elle dépend de l'acquéreur et s'impute sur l'impôt), la plus-value des lots de terres
domaniales à vocation agricole (article 27, paragraphe 3) et les variations du champ selon la
nature du bien (terrains, terres agricoles) : la variable d'entrée suppose le bien dans le champ.
"""

from openfisca_tunisia.variables.base import *  # noqa analysis:ignore


class plus_value_immobiliere_prix_cession(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Prix de cession déclaré (ou révisé après vérification fiscale) de l'immeuble cédé"
    definition_period = YEAR


class plus_value_immobiliere_prix_revient(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Prix de revient d'acquisition, de donation, d'échange ou de construction, terrain compris"
    definition_period = YEAR


class plus_value_immobiliere_impenses(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Montants justifiés des impenses ajoutés au prix de revient"
    definition_period = YEAR


class plus_value_immobiliere_duree_detention(Variable):
    value_type = int
    entity = FoyerFiscal
    label = "Durée de détention de l'immeuble cédé depuis la date de possession (années complètes)"
    definition_period = YEAR


class plus_value_immobiliere_hors_champ(Variable):
    value_type = bool
    entity = FoyerFiscal
    label = "Cession hors du champ de la plus-value (conjoint, ascendants, descendants, expropriation, biens hérités, réserves foncières)"
    definition_period = YEAR
    reference = "Code de l'impôt sur le revenu des personnes physiques et de l'impôt sur les sociétés, article 27, paragraphe 2"


class plus_value_immobiliere_local_habitation(Variable):
    value_type = bool
    entity = FoyerFiscal
    label = "L'immeuble cédé est le local d'habitation ouvrant droit à l'exclusion"
    definition_period = YEAR


class plus_value_immobiliere_superficie(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Superficie globale du local d'habitation cédé, dépendances bâties et non bâties comprises (m²)"
    definition_period = YEAR


class plus_value_immobiliere_exclue(Variable):
    value_type = bool
    entity = FoyerFiscal
    label = "Cession exclue de l'impôt sur la plus-value immobilière"
    definition_period = YEAR
    reference = "Code de l'impôt sur le revenu des personnes physiques et de l'impôt sur les sociétés, article 27, paragraphe 2"
    documentation = """
    Cession hors du champ, ou cession du local d'habitation dans la limite de la superficie
    maximale ; à partir du 1er janvier 2023, l'exclusion du local d'habitation exige en outre un
    prix de cession inférieur au seuil (décret-loi n° 2022-79, article 43) : au-delà, elle est
    perdue en entier.
    """

    def formula_1998_08_17(foyer_fiscal, period, parameters):
        p = parameters(period.start).impot_revenu.foncier.plus_value_immobiliere.exclusion_logement
        superficie = foyer_fiscal("plus_value_immobiliere_superficie", period)
        logement = foyer_fiscal("plus_value_immobiliere_local_habitation", period) * (superficie <= p.superficie_maximum)
        return foyer_fiscal("plus_value_immobiliere_hors_champ", period) + logement

    def formula_2023_01_01(foyer_fiscal, period, parameters):
        p = parameters(period.start).impot_revenu.foncier.plus_value_immobiliere.exclusion_logement
        superficie = foyer_fiscal("plus_value_immobiliere_superficie", period)
        prix_cession = foyer_fiscal("plus_value_immobiliere_prix_cession", period)
        logement = (
            foyer_fiscal("plus_value_immobiliere_local_habitation", period)
            * (superficie <= p.superficie_maximum)
            * (prix_cession < p.prix_cession_seuil)
            )
        return foyer_fiscal("plus_value_immobiliere_hors_champ", period) + logement


class plus_value_immobiliere_imposable(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Plus-value immobilière imposable"
    definition_period = YEAR
    reference = "Code de l'impôt sur le revenu des personnes physiques et de l'impôt sur les sociétés, article 28, paragraphe IV"
    documentation = """
    Prix de cession moins le prix de revient majoré des impenses justifiées et de 10 % (du prix de
    revient) par année de détention ; nulle si négative ou si la cession est exclue.
    """

    def formula_1998_08_17(foyer_fiscal, period, parameters):
        p = parameters(period.start).impot_revenu.foncier.plus_value_immobiliere
        prix_cession = foyer_fiscal("plus_value_immobiliere_prix_cession", period)
        prix_revient = foyer_fiscal("plus_value_immobiliere_prix_revient", period)
        impenses = foyer_fiscal("plus_value_immobiliere_impenses", period)
        duree = foyer_fiscal("plus_value_immobiliere_duree_detention", period)
        exclue = foyer_fiscal("plus_value_immobiliere_exclue", period)
        majore = prix_revient * (1 + p.majoration_annuelle_prix_de_revient * duree) + impenses
        return max_(prix_cession - majore, 0) * not_(exclue)


class impot_plus_value_immobiliere(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt sur le revenu au titre de la plus-value immobilière"
    definition_period = YEAR
    reference = "Code de l'impôt sur le revenu des personnes physiques et de l'impôt sur les sociétés, article 44, paragraphe III"
    documentation = """
    Taux avant l'expiration de la durée de détention, taux après au-delà. La cession intervenue le
    jour anniversaire n'est pas tranchée par le texte : une durée en années complètes égale au seuil
    est traitée comme une cession après l'expiration.
    """

    def formula_1998_08_17(foyer_fiscal, period, parameters):
        p = parameters(period.start).impot_revenu.foncier.plus_value_immobiliere
        plus_value = foyer_fiscal("plus_value_immobiliere_imposable", period)
        duree = foyer_fiscal("plus_value_immobiliere_duree_detention", period)
        taux = where(duree >= p.duree_detention_seuil, p.taux_apres_seuil, p.taux_avant_seuil)
        return plus_value * taux
