"""Régime des salariés agricoles."""

# Third Party
from openfisca_core.model_api import ADD, YEAR, Variable, max_

# First Party
from openfisca_tunisia_pension.entities import Individu
from openfisca_tunisia_pension.regimes.regime import AbstractRegimeEnAnnuites
from openfisca_tunisia_pension.variables.helpers import pension_generique


class RegimeRSA(AbstractRegimeEnAnnuites):
    name = "Régime des salariés agricoles"
    variable_prefix = "rsa"
    parameters_prefix = "rsa"

    class salaire_de_reference(Variable):
        value_type = float
        entity = Individu
        label = "Salaires de référence du régime des salariés agricoles"
        definition_period = YEAR

        def formula_1981_01_01(individu, period, parameters):
            """Article 50 de la loi n° 81-6 du 12 février 1981 (JORT n° 9, p. 270).

            Moyenne des salaires des trois ou des cinq dernières années précédant
            l'ouverture du droit, la période la plus avantageuse étant retenue. Ces
            années précèdent l'année d'ouverture du droit, laquelle n'est donc pas
            comptée : ses salaires peuvent être renseignés sans jouer. Le texte exprime
            le salaire de référence en SMAG (base de 300 jours) multiplié par le
            coefficient moyen des cotisations ; le modèle ne porte pas ce coefficient et
            moyenne les salaires de base annuels. TODO : plafonner les salaires.
            """
            salaire_reference = parameters(
                period
            ).retraite.regime_name.salaire_reference

            def moyenne_annuelle(nombre_annees):
                nombre_annees = int(nombre_annees)
                total = sum(
                    individu(
                        "regime_name_salaire_de_base",
                        period=period.offset(-rang, "year"),
                        options=[ADD],
                    )
                    for rang in range(1, nombre_annees + 1)
                )
                return total / nombre_annees

            return max_(
                moyenne_annuelle(salaire_reference.periode_courte_annees),
                moyenne_annuelle(salaire_reference.periode_longue_annees),
            )

    class pension(Variable):
        value_type = float
        entity = Individu
        label = "Salaires de référence du régime des salariés agricoles"
        definition_period = YEAR

        def formula(individu, period, parameters):
            rsa = parameters(period).retraite.regime_name
            taux_annuite_base = rsa.taux_annuite_base
            taux_annuite_supplementaire = rsa.taux_annuite_supplementaire
            duree_stage = rsa.stage_requis
            age_elig = rsa.age_legal
            periode_remplacement_base = rsa.periode_remplacement_base
            plaf_taux_pension = rsa.plaf_taux_pension
            smag = parameters(period).marche_travail.smag * 25
            duree_stage_validee = (
                duree_assurance >= 4 * duree_stage
            )  # stage atteint : >= (120 mois ouvrent le droit)
            pension_min = rsa.pension_min
            salaire_reference = individu("regime_name_salaire_de_reference", period)

            montant = pension_generique(
                duree_assurance,
                sal_ref,
                taux_annuite_base,
                taux_annuite_supplementaire,
                duree_stage,
                age_elig,
                periode_remplacement_base,
                plaf_taux_pension,
            )

            elig_age = age > age_elig
            elig = duree_stage_validee * elig_age * (salaire_reference > 0)
            montant_percu = max_(montant, pension_min * smag)
            pension = elig * montant_percu
            return pension
