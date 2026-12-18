from openfisca_tunisia.variables.base import *  # noqa analysis:ignore


class impots_directs(Variable):
    value_type = float
    entity = Individu
    label = "Impôts directs (montant négatif : IRPP du foyer pour le déclarant principal, retenue à la source pour le conjoint)"
    definition_period = YEAR

    def formula(individu, period):
        # L'IRPP du foyer fiscal ne porte que sur les revenus du déclarant principal
        # (revenu_assimile_salaire) : il n'est porté que par lui, pour ne pas être recopié sur
        # les autres membres, et il est négatif puisque revenu_disponible_individuel additionne
        # ses composantes. revenus_du_travail est brut de la retenue à la source sur salaires :
        # retrancher l'IRPP ne fait pas double compte avec elle.
        # Le conjoint déclaré dans le même foyer n'entre pas dans l'IRPP du foyer : on lui
        # retranche sa propre retenue à la source sur salaires (exacte pour un salaire seul,
        # approchée s'il a d'autres revenus), faute d'IRPP calculé par déclarant.
        irpp = individu.foyer_fiscal("irpp", period=period)
        retenue_a_la_source = individu("irpp_salarie_preleve_a_la_source", period, options=[ADD])
        declarant_principal = individu.has_role(FoyerFiscal.DECLARANT_PRINCIPAL)
        conjoint = individu.has_role(FoyerFiscal.CONJOINT)

        return where(declarant_principal, -irpp, where(conjoint, -retenue_a_la_source, 0))


class prestations_sociales(Variable):
    value_type = float
    entity = Individu
    label = "Prestations sociales"
    definition_period = YEAR


class revenu_disponible(Variable):
    value_type = float
    entity = Menage
    label = "Revenu disponible du ménage"
    definition_period = YEAR

    def formula(menage, period):
        revenu_disponible_individuels = menage.members(
            "revenu_disponible_individuel", period=period
        )
        return menage.sum(revenu_disponible_individuels)


class revenu_disponible_individuel(Variable):
    value_type = float
    entity = Individu
    label = "Revenu disponible individuel"
    definition_period = YEAR

    def formula(individu, period):
        revenus_du_travail = individu("revenus_du_travail", period=period)
        revenu_assimile_pension = individu("revenu_assimile_pension", period=period)
        revenus_du_capital = individu("revenus_du_capital", period=period)
        prestations_sociales = individu("prestations_sociales", period=period)
        impots_directs = individu("impots_directs", period=period)

        return (
            revenus_du_travail
            + revenu_assimile_pension
            + revenus_du_capital
            + prestations_sociales
            + impots_directs
        )


class revenus_du_capital(Variable):
    value_type = float
    entity = Individu
    label = "Revenus du capital"
    definition_period = YEAR

    def formula(individu, period):
        revenus_fonciers = individu.foyer_fiscal("revenus_fonciers", period=period)
        return revenus_fonciers


class revenus_du_travail(Variable):
    value_type = float
    entity = Individu
    label = "Revenus du travail"
    definition_period = YEAR

    def formula(individu, period):
        salaire_imposable = individu("salaire_imposable", period=period, options=[ADD])
        contribution_sociale_solidarite = individu(
            "contribution_sociale_solidarite_prelevee_a_la_source",
            period=period,
            options=[ADD],
        )
        return (
            salaire_imposable - contribution_sociale_solidarite
        )  # + beap + bic + bnc  TODO
